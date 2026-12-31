# litert-community/LFM2.5-Encoder-350M-PII-Detector

## Resumen

LFM2.5-Encoder-350M-PII-Detector es un modelo encoder de 350 millones de parámetros de LiquidAI, especializado en detección de información personal identificable (PII) mediante etiquetado de tokens (token classification). La versión analizada aquí es la conversión a LiteRT (`.tflite`) publicada por la comunidad `litert-community`, diseñada para inferencia íntegramente en dispositivo (on-device), sin conexión y sin que los datos salgan del dispositivo.

El modelo detecta aproximadamente 40 tipos de información personal en 16 idiomas, mediante un esquema BIOES de 161 etiquetas que incluye categorías como correo electrónico, teléfono, nombres de persona y otras entidades sensibles. Es relevante ahora porque permite aplicar redacción automática de datos sensibles localmente en móviles y portátiles: procesa una secuencia de 128 tokens en 34,9 ms en un Apple M4 Max y 52 ms en un iPhone 17 Pro, con un peso de 364 MB en cuantización int8 dinámica. El repositorio se actualizó el 30 de diciembre de 2026 e incluye advertencias de corrección sobre su esquema de etiquetas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder (familia LFM2.5); artefacto LiteRT en formato TFLite con dos firmas de forma fija, `pii_128` y `pii_512` |
| Parámetros totales | 350M (según nombre del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 o 512 tokens según la firma seleccionada, con relleno a la derecha (batch 1) |
| Tipos de cuantización | int8 dynamic-range (`wi8fc`, lineal + embedding en int8, convoluciones en float; 364 MB) y fp16 (pesos fp16, cálculo float; 712 MB) |
| Idiomas soportados | 16 idiomas (el repositorio no publica la lista; la model card no detalla cuáles) |
| Licencia | lfm1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | `.tflite` (LiteRT); incluye `tokenizer.json` y `label_schema.json` |
| Etiquetas | 161 etiquetas BIOES (id 0 = `O`, "no es información personal") |
| Tamaño del repo | 3,1 GB |

## Arquitectura y entrenamiento

El modelo base es `LiquidAI/LFM2.5-Encoder-350M-PII-Detector`, un encoder de la familia LFM2.5 de LiquidAI adaptado a token classification (NER para PII). El artefacto publicado aquí es la conversión cuantizada a LiteRT: dos ficheros `.tflite` con dos firmas de forma fija, `pii_128` y `pii_512`, que aceptan `input_ids` (int32, `[1, S]`) y `attention_mask` (int32, `[1, S]`) y devuelven `output_0` (float32, `[1, S, 161]`) con logits BIOES a cero en posiciones de relleno.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La innovación principal del artefacto es la conversión a LiteRT con cuantización int8 dinámica para ejecución con XNNPACK en CPU de móviles y escritorios, con firmas de forma fija que garantizan latencia constante independiente del idioma o contenido. La model card advierte de dos errores conocidos en integraciones: un `label_schema.json` con `num_labels` 109 carece de 52 etiquetas y nombra mal otras 84, y limitar el argmax a 109 columnas impide devolver los identificadores 109–160, que incluyen nombres de persona.

## Capacidades

- Etiquetado de tokens (token classification) para detección de PII: decodificación de spans BIOES sobre 161 etiquetas.
- Detección de aproximadamente 40 tipos de información personal, entre ellos correo electrónico, teléfono y nombres de persona.
- Soporte multilingüe en 16 idiomas sobre el mismo espacio de etiquetas.
- Inferencia completamente offline en dispositivo, sin envío de texto a servidores externos.
- Dos ventanas de entrada fijas: 128 y 512 tokens, con atención enmascarada mediante `attention_mask`.
- Ejecución mediante LiteRT (`ai-edge-litert` en Python, y SignatureRunner en C, Kotlin y Swift para Android/iOS) con XNNPACK.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un modelo discriminativo de etiquetado.

## Casos de uso

- Redacción de PII en teclados y aplicaciones móviles: el modelo marca correos, teléfonos y nombres antes de que el texto se envíe o se registre, con latencia de 52 ms por pasada de 128 tokens en un iPhone 17 Pro y sin salida de datos del dispositivo.
- Cumplimiento de RGPD en formularios y correos corporativos: integrado en un cliente de correo o en un backend de escritorio, aplica una segunda capa de detección antes del envío para bloquear o enmascarar datos personales.
- Anonimización de logs y tickets de soporte: se ejecuta en lotes sobre eventos de registro o conversaciones de atención al cliente para sustituir entidades por marcadores de posición antes de almacenarlas o enviarlas a un sistema de analítica.
- Enmascarado previo en pipelines de datos para entrenamiento: antes de incorporar texto de usuarios a un dataset, el modelo etiqueta PII y permite eliminarla o reemplazarla con identificadores sintéticos.
- Monitorización de cumplimiento en dispositivos de campo: en terminales con conectividad intermitente, la inferencia local evita depender de servicios en la nube y mantiene una latencia fija gracias a las firmas de forma constante.
- Filtrado de conversaciones en asistentes locales: el detector se sitúa delante de un LLM local para censurar o avisar sobre datos sensibles antes de que el texto llegue al modelo generativo o a su memoria.
- Auditoría de documentos en escritorio: con la variante fp16 (712 MB) se obtiene fidelidad cercana a los pesos originales para revisiones de contratos o mensajes en lotes sobre un Mac o un PC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican mediciones de latencia y de fidelidad de la cuantización:

| Métrica | Valor |
|---|---|
| Latencia `pii_128`, Apple M4 Max, 8 hilos, CPU, int8 | 34,9 ms (mediana de 20 ejecuciones en caliente) |
| Latencia `pii_512`, Apple M4 Max, 8 hilos, CPU, int8 | 111,9 ms (mediana de 20 ejecuciones en caliente) |
| Latencia `pii_128`, iPhone 17 Pro, 6 hilos, CPU, int8 | 52 ms (una sola ejecución, no mediana) |
| Preparación del grafo en la primera inferencia (Mac) | 376 ms; no se repite para firmas posteriores |
| Carga del modelo en iPhone | 0,38 s |
| Fidelidad fp16 frente a pesos originales | 9.309 de 9.312 tokens con la misma etiqueta; 1.747 de 1.748 tokens etiquetados como PII |
| Fidelidad int8 (`wi8fc`) frente a pesos originales | 9.228 de 9.312 tokens con la misma etiqueta (99,1 %); 1.688 de 1.748 tokens etiquetados como PII |

La evaluación de fidelidad se realizó con 175 textos sintéticos en inglés (9.312 tokens evaluados, ventana `pii_128`, sobre todas las 161 etiquetas) en CPU x86 con Linux. Los pesos originales etiquetan 1.748 de esos tokens como información personal.

## Requisitos de hardware

- VRAM o memoria: 364 MB de pesos en int8 (`wi8fc`) y 712 MB en fp16, más las activaciones de las firmas de forma fija (batch 1, hasta 512 tokens).
- Despliegue en móvil: la variante int8 está pensada para Android e iOS con XNNPACK; la fp16 no se recomienda en móvil por los límites de memoria derivados del desempaquetado fp32 por firma en XNNPACK.
- Despliegue en escritorio: la variante fp16 ofrece máxima fidelidad en equipos con suficiente memoria; la int8 es la opción de referencia para CPU.
- Cabe en cualquier CPU de consumidor moderna y en GPU de consumidor, aunque la ejecución demostrada es solo en CPU; no se han publicado cifras con aceleración por GPU.
- Opciones de despliegue: runtime LiteRT (`ai-edge-litert` 2.1.6 en Python, y SignatureRunner con la API C de TFLite, Kotlin o Swift). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 34,9 ms (`pii_128`) y 111,9 ms (`pii_512`) en Apple M4 Max con 8 hilos; 52 ms (`pii_128`) en iPhone 17 Pro con 6 hilos. La primera inferencia tras cargar el modelo añade 376 ms de preparación del grafo en Mac.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada; la tabla refleja únicamente los datos disponibles.

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| LFM2.5-Encoder-350M-PII-Detector (LiteRT) | 350M | 128 / 512 tokens | lfm1.0 | TFLite (LiteRT) | 34,9 ms / 111,9 ms en M4 Max, CPU int8 |
| LiquidAI/LFM2.5-Encoder-350M-PII-Detector (PyTorch) | 350M | no disponible | lfm1.0 | pesos PyTorch | no disponible |
| Otros detectores de PII | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de error en la cuantización int8: sobre la muestra evaluada, la fidelidad es del 99,1 % por token, pero en tokens marcados como PII baja a 1.688 de 1.748 (96,6 %), es decir, se pierden aproximadamente 60 etiquetas positivas; en tareas de redacción esto implica falsos negativos.
- Advertencia de esquema: si el `label_schema.json` descargado indica `num_labels` 109, está desactualizado (faltan 52 etiquetas y 84 tienen nombre incorrecto). Limitar el argmax a 109 columnas impide detectar los identificadores 109–160, que incluyen nombres de persona.
- Entrada truncada: la firma `pii_128` solo procesa 128 tokens; los textos más largos deben dividirse o usar `pii_512`, con el coste de latencia asociado.
- La erratura de evaluación de fidelidad del int8 se corta en la model card en el punto "1.688 of the 1.748 tagged tok"; no se dispone del resto de la cifra ni de otras métricas de precisión, recuerdo o F1.
- No se publican métricas por idioma ni la lista de los 16 idiomas; el rendimiento multilingüe no está verificado en la información disponible.
- Sesgos y riesgos de alucinación: no hay información sobre sesgos demográficos ni sobre tasas de falsos positivos por tipo de entidad.
- Licencia `lfm1.0`: es una licencia propia de LiquidAI, con condiciones que deben revisarse antes de uso comercial; el repositorio la etiqueta como `license: other` y no se detallan los términos en la información disponible.
- Modelo derivado de terceros: la conversión la publica `litert-community`, no LiquidAI; las garantías de entrenamiento y evaluación corresponden al modelo base.
- Primera llamada lenta: la preparación inicial del grafo añade 376 ms en Mac; en aplicaciones interactivas conviene precalentar el modelo.

## Enlaces

- Repositorio LiteRT en Hugging Face: https://huggingface.co/litert-community/LFM2.5-Encoder-350M-PII-Detector
- Modelo base (LiquidAI): https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-PII-Detector
- Demo Space de detección de PII: https://huggingface.co/spaces/LiquidAI/pii-detection
- Licencia LFM1.0: https://huggingface.co/litert-community/LFM2.5-Encoder-350M-PII-Detector/blob/main/LICENSE
