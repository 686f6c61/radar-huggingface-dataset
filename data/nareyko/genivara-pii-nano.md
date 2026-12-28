# nareyko/genivara-pii-nano

## Resumen

Genivara-PII nano es un modelo de clasificación de texto ultracompacto para detección de información personal identificable (PII) en múltiples idiomas, desarrollado por Vadim Nareyko (Arviser Sp. z o.o.) como parte de su línea de I+D abierta "Open Proof". Deriva de `distilbert-base-multilingual-cased` mediante destilación de conocimiento, poda extrema de vocabulario (de 119.547 a 20.000 tokens) y cuantización INT8, lo que reduce el tamaño de 511 MB a 8,2 MB y permite ejecución íntegra en navegador vía WebAssembly (ONNX Runtime Web) sin llamadas a servidor.

El modelo está pensado como prueba de concepto de investigación y demostración en privacidad por diseño: clasifica fragmentos de texto en ventanas de 64 tokens para determinar si contienen PII, con una AUROC agrupada de 0,9928 en 26 idiomas (media por idioma 0,9706) y una latencia mediana de 15,28 ms en WASM. Su relevancia actual reside en que propone alternativas técnicas concretas (Hybrid Consistency, Uncertainty Plateau) a dos problemas conocidos de los modelos pequeños de clasificación: el aumento de falsos positivos al añadir contexto y la calibración de umbrales para detectar ofuscación.

Incluye además una implementación de referencia en forma de extensión de Chrome, artefactos de reproducibilidad con plantillas de datos sintéticos y una publicación asociada en Zenodo. Es un modelo de investigación, no un producto comercial ni un dispositivo sanitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT de 4 capas (hidden 256, 4 cabezas de atención) |
| Parametros totales | no disponible (no se declara el conteo exacto; el tamaño del artefacto INT8 es de 8,2 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantizacion | INT8 (única versión publicada) |
| Idiomas soportados | 26 idiomas en total; evaluados: en, ru, zh, ar, ja, hi, es, de |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (INT8); tokenizador compatible con `transformers` |

## Arquitectura y entrenamiento

El modelo es un DistilBERT reducido a 4 capas con dimensión oculta de 256 y 4 cabezas de atención, destilado del profesor `distilbert-base-multilingual-cased` sobre un corpus de PII. La compresión combina tres técnicas: destilación de conocimiento, poda de vocabulario de 119.547 a 20.000 tokens y cuantización a INT8, lo que pasa de 511 MB a 8,2 MB (reducción del 98,4%). Se desconoce el número exacto de tokens de entrenamiento y la composición completa del dataset (la model card menciona plantillas Python Faker con localización para el 58% del corpus sintético y un piloto multisectorial, sin cifras totales).

La contribución técnica principal es el posprocesado **Hybrid Consistency**, que resuelve el denominado "Context Paradox": en modelos pequeños, añadir contexto a la ventana de entrada amplifica el ruido y dispara los falsos positivos. La estrategia calcula la probabilidad por palabra individual, evalúa ventanas solapadas (por ejemplo, `w[i-1:i]` y `w[i:i+1]`) y solo acepta la puntuación contextual si la palabra base ya supera el umbral 0,78 o si la diferencia entre ventanas es estable (delta inferior a 0,3). Con 1 ventana el FPR en redes sociales es 0,38; con 2 baja a 0,19; con 3 llega a 0,00 sobre un piloto de 50 muestras.

El segundo hallazgo es el **Uncertainty Plateau**: las salidas para tokens fuera de vocabulario, leetspeak (por ejemplo `V4d1m`) o espaciado no estándar se agrupan en una banda estrecha con media cercana a 0,7811, lo que permite usar el umbral 0,78 como regla de detección de ofuscación zero-shot y justificar la elección del umbral con criterios estadísticos. No se documentan fases de RLHF ni DPO: el pipeline es de destilación supervisada más posprocesado determinista.

## Capacidades

- Clasificación de fragmentos de texto en probabilidad de PII (tarea `text-classification`, salida sigmoide sobre logits).
- Detección de entidades PII en 26 idiomas, con métricas detalladas para en, ru, zh, ar, ja, hi, es y de.
- Detección de ofuscación zero-shot vía el Uncertainty Plateau (leetspeak, tokens OOV, espaciado alterado).
- Posprocesado Hybrid Consistency implementado como lógica de gating entre puntuaciones por palabra y por ventana.
- Ejecución 100% en cliente mediante ONNX Runtime Web (WASM), sin dependencias de servidor.
- Inferencia en Python con `onnxruntime` y el tokenizador estándar de `transformers`.
- Integración en navegador mediante extensión de Chrome de referencia incluida en el repositorio fuente.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- No es un generador de texto: solo devuelve probabilidades por secuencia de clasificación.

## Casos de uso

- Redacción de formularios en navegador: insertar el modelo vía `onnxruntime-web` en un textarea para marcar campo a campo si el usuario está escribiendo un nombre, correo o documento antres de enviar el formulario, manteniendo los datos en el cliente y cumpliendo requisitos de minimización.
- Extensiones de privacidad: filtrar en local contenido de correos o chats antes de que el usuario los pegue en una herramienta web, usando la extensión de Chrome de referencia y la lógica Hybrid Consistency con 3 ventanas (FPR 0,00 en el piloto de redes sociales).
- Anonimización previa a registro de prompts: pipeline en Python que recorre un texto, puntúa ventanas de 64 tokens con `onnxruntime` y sustituye las subcadenas con probabilidad superior a 0,78 antes de enviar el prompt a un LLM externo.
- Análisis de sesiones de usuario en el borde: scoring de trazas de texto en dispositivos con WASM y 15,28 ms de latencia mediana para marcar eventos con PII sin sacar el dato del terminal.
- Detección de evasión en textos de usuario: aprovechar el Uncertainty Plateau para señalar fragmentos con leetspeak (`V4d1m`) que los modelos basados en regex y diccionarios no detectan.
- Auditoría de conformidad en entornos multilingües: ejecución sobre lotes en ocho idiomas (en, ru, zh, ar, ja, hi, es, de) con AUROC ≥ 0,9856 para estimar la exposición residual a PII en corpus históricos.
- Prototipado de filtros on-device en dispositivos de bajos recursos: 8,2 MB de huella y ejecución en CPU hacen viable embarcar el modelo en clientes ligeros donde no cabe un transformer de cientos de megabytes.

## Benchmarks y rendimiento

Precisión comparativa sobre el subconjunto en inglés (N = 4.337):

| Modelo | Precision | Recall | F1 | FPR | Latencia (WASM) |
|---|---|---|---|---|---|
| Teacher (DistilBERT) | 0,99 (±0,01) | 1,00 (±0,00) | 0,99 (±0,01) | 0,01 (±0,01) | 142,1 ms |
| Genivara-PII (Std) | 1,00 (±0,00) | 0,67 (±0,01) | 0,80 (±0,01) | 0,00 (±0,00) | 15,3 ms |
| MS Presidio v2.2 | 0,64 (±0,01) | 0,88 (±0,01) | 0,74 (±0,01) | 0,40 (±0,01) | no disponible |
| spaCy sm (NER) | 0,60 (±0,01) | 0,65 (±0,01) | 0,62 (±0,01) | 0,36 (±0,01) | no disponible |

Rendimiento multilingüe (AUROC agrupada 0,9928; media por idioma 0,9706):

| Idioma | ISO | AUROC [IC 95%] | Precision | Recall |
|---|---|---|---|---|
| Inglés | `en` | 0,9940 [0,9920; 0,9957] | 1,00 (±0,00) | 0,67 (±0,01) |
| Ruso | `ru` | 0,9995 [0,9991; 0,9998] | 1,00 (±0,00) | 0,53 (±0,02) |
| Chino | `zh` | 0,9974 [0,9955; 0,9991] | 1,00 (±0,00) | 0,58 (±0,02) |
| Árabe | `ar` | 0,9989 [0,9982; 0,9994] | 1,00 (±0,00) | 0,48 (±0,02) |
| Japonés | `ja` | 0,9995 [0,9986; 1,0000] | 1,00 (±0,00) | 0,49 (±0,02) |
| Hindi | `hi` | 0,9966 [0,9941; 0,9987] | 1,00 (±0,00) | 0,51 (±0,02) |
| Español | `es` | 0,9856 [0,9804; 0,9902] | 1,00 (±0,00) | 0,51 (±0,02) |
| Alemán | `de` | 0,9891 [0,9846; 0,9927] | 1,00 (±0,00) | 0,49 (±0,02) |
| Media 26 idiomas | -- | 0,9706 [0,9257; 0,9941] | 0,99 (±0,01) | 0,59 (±0,04) |

Ablación de número de ventanas (FPR en piloto de redes sociales, N = 50): 1 ventana = 0,38; 2 ventanas = 0,19; 3 ventanas = 0,00 (configuración recomendada).

## Requisitos de hardware

- VRAM para inferencia: el artefacto pesa 8,2 MB en INT8; cabe en GPU, en CPU y en memoria del navegador sin requisitos apreciables.
- GPU recomendadas: no se especifican. Por tamaño, cualquier GPU consumer (incluso iGPU) es suficiente; no hay dependencia de CUDA para el modo WASM.
- Compatibilidad con GPU consumer: total; el modelo está optimizado para CPU/WASM, no para aceleración tensor.
- Opciones de despliegue: `onnxruntime-web` en navegador (escenario principal), `onnxruntime` en Python, extensión de Chrome de referencia. No se documenta soporte de vLLM, TGI, llama.cpp ni formato GGUF (el modelo no es autorregresivo).
- Latencia: 15,28 ms de mediana en WASM, frente a 142,1 ms del profesor DistilBERT; no se publica throughput en lotes sobre CPU ni GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Precision / Recall (en) | F1 | Latencia WASM | Licencia |
|---|---|---|---|---|---|---|
| Genivara-PII nano | DistilBERT 4 capas, INT8 | 64 tokens | 1,00 / 0,67 | 0,80 | 15,3 ms | CC BY-SA 4.0 |
| Teacher (DistilBERT multilingüe cased) | DistilBERT 6 capas | 512 tokens aprox. | 0,99 / 1,00 | 0,99 | 142,1 ms | Apache 2.0 |
| MS Presidio v2.2 | Reglas + modelos NLP | por documento | 0,64 / 0,88 | 0,74 | no disponible | MIT |
| spaCy sm (NER) | NER estadístico | variable por idioma | 0,60 / 0,65 | 0,62 | no disponible | MIT |

La ventaja de Genivara-PII nano frente al profesor es la reducción de tamaño (98,4%) y latencia (~9x menor) a cambio de sacrificar recall (0,67 frente a 1,00). Frente a Presidio y spaCy gana en F1 y en falsos positivos (FPR 0,00 frente a 0,40 y 0,36), pero pierde en recall frente a Presidio.

## Limitaciones y advertencias

- El modelo es una demostración de investigación de "Open Proof"; el autor indica explícitamente que no es un SKU comercial de Arviser ni un dispositivo sanitario.
- Recall moderado: 0,67 en inglés y entre 0,48 y 0,58 en los otros idiomas evaluados a umbral 0,78; en la configuración de alta confianza el recall baja a 0,57 con FPR 0,01. Un recall de ~0,5 deja escapar la mitad de las entidades PII en textos reales.
- Con umbral 0,78 el recall de NAME es 0 porque los nombres caen dentro del Uncertainty Plateau; con 0,76 sube (0,48 en inglés), por lo que la elección del umbral cambia radicalmente el comportamiento.
- Contexto de solo 64 tokens: los documentos o mensajes largos requieren segmentación por ventanas con la lógica de posprocesado correspondiente; no hay clasificación de entidades a nivel de documento.
- Sesgos y alucinaciones: la model card no reporta análisis de sesgo. Al ser un clasificador, no alucina texto, pero sí puede generar falsos positivos y falsos negativos sistemáticos según dominio o idioma.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribución y a compartir las obras derivadas bajo la misma licencia (copyleft). Puede no encajar en productos propietarios.
- La mayoría de métricas provienen de un conjunto pilotado y de un 58% de datos sintéticos generados con Faker; el rendimiento sobre tráfico de producción real no está validado.
- La ablación de ventanas se realizó con N = 50 muestras, un tamaño demasiado pequeño para extraer conclusiones firmes.
- No se especifica el número exacto de parámetros ni el detalle del dataset de destilación, lo que limita la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nareyko/genivara-pii-nano
- Paper (Zenodo): https://doi.org/10.5281/zenodo.19118893
- Arviser Open Proof: https://arviser.com/#open-proof
