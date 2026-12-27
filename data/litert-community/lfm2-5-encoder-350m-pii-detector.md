# litert-community/LFM2.5-Encoder-350M-PII-Detector

## Resumen

LFM2.5-Encoder-350M-PII-Detector es un modelo encoder de 350 millones de parámetros desarrollado por LiquidAI para la detección de información personal identificable (PII) en texto, tarea que resuelve mediante token classification con esquema BIOES. La versión aquí descrita, publicada por la comunidad litert-community, es una conversión a LiteRT (`.tflite`) del modelo original de LiquidAI, diseñada para inferencia totalmente offline en dispositivos móviles y de escritorio sin que el texto salga del dispositivo.

El modelo detecta aproximadamente 40 tipos de información personal en 16 idiomas y se distribuye en dos artefactos: uno cuantizado en int8 dynamic-range (364 MB) orientado a móvil y escritorio, y otro en fp16 (712 MB) para escritorio con máxima fidelidad. El interés actual radica en que permite construir pipelines de redacción y anonimización de datos sensibles en el propio dispositivo, un requisito habitual en aplicaciones de salud, finanzas o cumplimiento normativo donde el envío de texto a la nube no es aceptable.

La arquitectura es de tipo encoder (no generativa), con dos firmas de longitud fija, `pii_128` y `pii_512` (128 y 512 tokens, batch 1), lo que simplifica el despliegue en runtimes móviles como LiteRT con XNNPACK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder (familia LFM2.5 Encoder de LiquidAI), token classification con esquema BIOES |
| Parametros totales | 350M (según nombre del modelo; no se detalla desglose en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 o 512 tokens según firma (`pii_128` / `pii_512`), forma fija |
| Tipos de cuantizacion | int8 dynamic-range (wi8fc: linears + embedding int8, convoluciones float) y fp16 |
| Idiomas soportados | 16 idiomas (lista concreta no disponible) |
| Licencia | lfm1.0 (identificador `other`, `license_name: lfm1.0`) |
| Formato de pesos | `.tflite` (LiteRT); tokenizer en `tokenizer.json`; esquema en `label_schema.json` |

Otros datos de la ficha: biblioteca `litert`, pipeline `token-classification`, tamaño del repositorio 3.1 GB, modelo base `LiquidAI/LFM2.5-Encoder-350M-PII-Detector` (relación `quantized`), 520 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base es un encoder de 350 millones de parámetros de la familia LFM2.5 de LiquidAI, adaptado como clasificador de tokens con etiquetado BIOES (Begin, Inside, Outside, End, Single) para identificar entidades de información personal. La cabeza de clasificación produce 161 logits por token, de los cuales solo los identificadores 0 a 108 están definidos en `label_schema.json` (109 etiquetas, con el id 0 correspondiente a `O`, "no es información personal"); el resto de columnas son slots sin uso y el argmax debe restringirse a las 109 primeras.

La conversión a LiteRT mantiene dos firmas de forma fija: `input_ids` (int32, `[1, S]`), `attention_mask` (int32, `[1, S]`) y `output_0` (float32, `[1, S, 161]`), con S igual a 128 o 512 y relleno a la derecha. El tokenizador añade el token `<|startoftext|>` al inicio. No se detalla en la información disponible el corpus de entrenamiento (número de tokens, composición, si hubo ajuste fino con RLHF/DPO ni técnicas como decodificación especulativa), más allá de la referencia a 16 idiomas y 40 tipos de PII del modelo original.

## Capacidades

- Detección y etiquetado de aproximadamente 40 tipos de información personal identificable (correo electrónico, teléfono, nombres y otras entidades, según el esquema del modelo base).
- Token classification con spans BIOES: soporta entidades de varios tokens (por ejemplo, direcciones de correo o números de teléfono completos).
- Procesamiento offline en dispositivo: no requiere conexión de red ni envío de datos a servidores.
- Soporte multilingüe: 16 idiomas (lista exacta no disponible en la información proporcionada).
- Inferencia de longitud fija con dos ventanas de 128 y 512 tokens.
- Redacción/anonimización como caso de uso derivado: identificar entidades para ocultarlas antes de registrar o compartir texto.

No se documenta soporte de tool calling, agentes, modo de razonamiento extendido (etiquetas think), visión ni audio: es un encoder de clasificación, no un modelo generativo.

## Casos de uso

- Redacción en el propio dispositivo: una app móvil ejecuta `pii_128` sobre mensajes o formularios antes de almacenarlos o sincronizarlos, garantizando que el texto sensible nunca abandona el teléfono.
- Cumplimiento normativo (RGPD y similares): detección de PII en borradores de correos o tickets antes de enviarlos a sistemas de terceros, usando `pii_512` para textos más largos.
- Anonimización de registros de salud o finanzas: etiquetado de nombres, correos y teléfonos en notas clínicas o extractos para generar datasets de investigación pseudonimizados.
- Filtrado previo a sistemas de IA generativa: pipeline que ejecuta el detector y sustituye entidades por marcadores antes de pasar el texto a un LLM en la nube.
- Enmascarado en clientes de chat o correo: aviso en tiempo real al usuario cuando el mensaje contiene datos personales, con latencia de decenas de milisegundos en CPU.
- Procesamiento de documentos en kioscos o dispositivos edge sin conectividad: escaneo de formularios en lugares sin red fiable, con el modelo int8 de 364 MB ejecutándose en CPU con XNNPACK.
- Auditoría de logs de aplicaciones: detección masiva de PII en registros antes de su retención o exportación, aprovechando la forma fija de las firmas para predecir el coste por lote.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks sobre corpus etiquetados en la información disponible. Lo único documentado es una comprobación puntual de paridad de tareas contra la referencia en PyTorch sobre una frase con nombre, correo y teléfono: fp32 y fp16 reproducen exactamente las etiquetas de entidad; int8 mantiene intactos todos los spans multi-token y perdió una sola etiqueta (un token de fin de entidad con margen de decisión de 0,53 logits en fp32). No es un benchmark, sino un control de una sola frase.

Rendimiento medido (una pasada sobre secuencia con relleno, solo CPU, archivo int8 `wi8fc`):

| Dispositivo | Hilos | `pii_128` | `pii_512` |
|---|---|---|---|
| Apple M4 Max (macOS) | 8 | 34,9 ms | 111,9 ms |
| iPhone 17 Pro | 6 | 52 ms | no medido |

En Mac las cifras son la mediana de 20 ejecuciones en caliente (`ai-edge-litert` 2.1.6, XNNPACK, máquina en reposo); la del iPhone es una sola ejecución. La primera inferencia tras cargar el modelo paga una preparación de grafo de 376 ms en Mac frente a un estado estable de 34,9 ms; las firmas posteriores no repiten ese coste (`pii_512` midió 110 ms en frío). La carga del modelo fue de 0,38 s en el iPhone. Al ser firmas de forma fija, el idioma y el contenido no alteran el tiempo.

## Requisitos de hardware

- Modelo int8 (`wi8fc`): 364 MB de pesos; cabe en móviles y GPU de consumo, ejecutado en CPU con XNNPACK según las mediciones publicadas.
- Modelo fp16: 712 MB de pesos; pensado para escritorio. En teléfono se advierte de límites de memoria por el desempaquetado fp32 por firma de XNNPACK.
- GPU recomendadas: no se especifican; las mediciones publicadas son en CPU (Apple M4 Max e iPhone 17 Pro). No hay datos para A100, H100 ni RTX 4090.
- Despliegue: runtime LiteRT (`ai-edge-litert` 2.1.6 en Python, TFLite C API con SignatureRunner en dispositivo) más `tokenizers` (<1) y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un `.tflite` de clasificación no son aplicables directamente.
- Latencia: 34,9 ms (`pii_128`) y 111,9 ms (`pii_512`) en M4 Max con 8 hilos; 52 ms (`pii_128`) en iPhone 17 Pro; carga del modelo 0,38 s en iPhone y primera llamada en frío de 376 ms en Mac.
- Throughput: aproximadamente 28,6 inferencias por segundo para `pii_128` y 8,9 por segundo para `pii_512` en M4 Max a partir de las cifras medidas (cálculo derivado de la latencia, no publicado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Despliegue on-device |
|---|---|---|---|---|---|
| litert-community/LFM2.5-Encoder-350M-PII-Detector | 350M | 128 / 512 tokens (forma fija) | PII token classification, 40 tipos, 16 idiomas | lfm1.0 | `.tflite` LiteRT, CPU móvil y escritorio |
| LiquidAI/LFM2.5-Encoder-350M-PII-Detector | 350M | no disponible | PII token classification (modelo base) | lfm1.0 | PyTorch (referencia); no es artefacto LiteRT |
| Modelos NER genéricos tipo BERT-encoder (no se especifica ninguno concreto en la información) | no disponible | no disponible | Reconocimiento de entidades nombradas | variable | no disponible |

La información disponible no facilita datos de modelos comparables concretos con parámetros, contexto o resultados de benchmarks, por lo que la comparativa se limita al par original y a la versión LiteRT de esta ficha. Cualquier otra comparación se indica como no disponible.

## Limitaciones y advertencias

- No se han documentado sesgos específicos ni evaluations sesgadas en la información disponible.
- Riesgo de alucinación no aplica como en un modelo generativo, pero sí hay riesgo de falsos positivos y falsos negativos en la clasificación de bordes: la cuantización int8 ya mostró una pérdida de una etiqueta en un caso con margen de 0,53 logits.
- El argmax debe restringirse a las columnas 0–108; las 161 columnas incluyen slots sin uso y no restringir puede producir etiquetas inválidas.
- La longitud está limitada a 128 o 512 tokens según la firma; textos más largos requieren partición previa. La forma es fija y el relleno se realiza a la derecha.
- En móviles se recomienda el archivo int8; el fp16 puede exceder límites de memoria por el desempaquetado fp32 de XNNPACK.
- La licencia lfm1.0 es "other" y requiere revisar `LICENSE` antes de uso comercial o redistribución; no se ofrecen aquí los términos detallados.
- La comprobación de precisión publicada es una sola frase; no hay benchmark sobre corpus etiquetado que garantice la cobertura de los 40 tipos de PII ni de los 16 idiomas.
- Para máxima exhaustividad en tokens límite se recomienda fp16 en escritorio; en dispositivos móviles el artefacto disponible es int8.
- La lista de idiomas y el listado completo de los 40 tipos de PII no están disponibles en la información proporcionada.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/litert-community/LFM2.5-Encoder-350M-PII-Detector
- Modelo base en Hugging Face: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-PII-Detector
- Demo Space: https://huggingface.co/spaces/LiquidAI/pii-detection
