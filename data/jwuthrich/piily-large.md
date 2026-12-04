# Jwuthrich/piily-large

## Resumen

PiiLy large es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en texto multilingüe. Lo desarrolla Jwuthrich y se distribuye bajo licencia Apache-2.0. Su función es localizar en el texto entidades sensibles —nombres, correos, teléfonos, direcciones, identificadores, datos bancarios, contraseñas, datos de salud, etc.— para que puedan enmascararse o anonimizarse antes de procesar el texto con otros sistemas.

El modelo se construye sobre `jhu-clsp/mmBERT-base`, un transformer encoder de tipo ModernBERT con 22 capas, y cuenta con 307.638.669 parámetros totales. Reconoce 70 clases de PII en seis idiomas (inglés, francés, español, alemán, italiano y portugués) y está pensado para ejecutarse en CPU, con un fichero ONNX cuantizado de 308,8 MB como opción más ligera.

Es relevante ahora porque la anonimización de datos personales es un requisito habitual en pipelines de datos, cumplimiento normativo (RGPD) y entrenamiento de modelos, y PiiLy large ofrece una cobertura de clases muy amplia (70) con métricas de precisión y recall altas sobre sus propios conjuntos de prueba, además de una variante INT8 que cabe en entornos sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base `jhu-clsp/mmBERT-base`, 22 capas |
| Parámetros totales | 307.638.669 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP32 (ONNX), FP16 (ONNX), INT8 (ONNX); safetensors en precisión original para PyTorch |
| Idiomas soportados | en, fr, es, de, it, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`model.onnx`, `model_fp16.onnx`, `model_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde `jhu-clsp/mmBERT-base` y adaptado a una cabeza de clasificación de tokens con 70 clases de PII. La arquitectura es la propia de un modelo bidireccional de codificación, orientada a etiquetado por token más que a generación, lo que explica su bajo coste de inferencia en CPU.

Los datos de entrenamiento declarados incluyen el dataset propio `Jwuthrich/piily-dataset`, además de `ai4privacy/pii-masking-openpii-1m` y `nvidia/Nemotron-PII`. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo de clasificación). Tampoco se especifica la innovación técnica más allá del uso de la base ModernBERT y de la exportación a ONNX con variantes FP16 e INT8 para despliegue.

## Capacidades

- Detección de PII por token con 70 clases distintas, incluyendo nombres de persona, correo, teléfono, dirección, identificadores nacionales, datos bancarios, tarjetas de pago, contraseñas, claves API, datos biométricos, coordenadas geográficas, IP, MAC/IMEI, pasaporte, permiso de conducir, datos de salud, etc.
- Enmascaramiento configurable: por defecto enmascara 38 clases (las que identifican a una persona o dan acceso a algo) y permite añadir, quitar o seleccionar clases concretas mediante parámetros (`add`, `remove`, `classes`).
- Umbral de confianza ajustable (`threshold`, por defecto 0,5) para equilibrar precisión y recall.
- Multilingüe: inglés, francés, español, alemán, italiano y portugués.
- Ejecución en CPU mediante ONNX Runtime, con ficheros de distinto tamaño según el compromiso precisión/velocidad.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso; su salida son spans `(start, end, class)`.

## Casos de uso

- Anonimización previa a entrenamiento de modelos: antes de usar un corpus con datos de clientes para ajustar un LLM, se pasa cada documento por PiiLy large para enmascarar nombres, correos, teléfonos e identificadores y reducir el riesgo de memorización de PII.
- Cumplimiento del RGPD en pipelines de datos: integración en el proceso de ingesta para detectar y enmascarar datos personales antes de almacenarlos o compartirlos con terceros, con registro de las clases detectadas.
- Redacción de documentos para soporte y atención al cliente: enmascarar datos personales en transcripciones de chat o correos antes de enviarlos a un sistema de análisis o a un proveedor externo.
- Saneamiento de logs y telemetría: detección de IP, MAC, correos, tokens de API y contraseñas en logs de aplicación antes de archivarlos o enviarlos a un SIEM.
- Preparación de datasets públicos: limpieza de PII en corpus que se van a publicar o compartir con la comunidad, con control fino sobre qué clases se enmascaran (por ejemplo, conservar `ORGANIZATION` y `DATE` y enmascarar solo datos identificativos).
- Preprocesado para sistemas de moderación o análisis de salud: enmascarar datos de salud e identificadores de paciente en textos clínicos antes de procesarlos con otros modelos.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con el fichero INT8 (308,8 MB) o FP32 (1231,3 MB), encaja en servicios contenerizados sin acelerador, con latencias de unos 200 ms por documento de ~270 tokens en 4 hilos de CPU.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 5 conjuntos de prueba no vistos en entrenamiento (4 públicos y 1 propio), umbral por defecto 0,5. P = precisión, R = recall, F1 en porcentaje.

| Fichero | Tamaño | Uso | P | R | F1 | Tiempo por documento |
|---|---|---|---|---|---|---|
| `onnx/model.onnx` | 1231,3 MB | CPU, mejor precisión | 95,6 | 97,0 | 96,3 | 215 ms |
| `onnx/model_fp16.onnx` | 616,2 MB | GPU | 95,6 | 97,0 | 96,3 | no disponible |
| `onnx/model_int8.onnx` | 308,8 MB | CPU, fichero más pequeño | 95,7 | 95,8 | 95,8 | 198 ms |
| bardsai (INT8), comparación | 308,6 MB | CPU | 95,4 | 92,5 | 94,0 | 75 ms |

Tiempos medidos como mediana de 200 documentos reales (~270 tokens cada uno), 4 hilos de CPU, Intel Xeon Platinum 8570.

Además, la model card reporta una prueba por clase sobre 3.048 documentos en los 6 idiomas con las 70 clases (umbral 0,5, fichero `onnx/model.onnx`): con las clases por defecto el modelo enmascara el 98,8 % de los datos personales de esa prueba. Algunos ejemplos por clase (P / R / F1 en %):

| Clase | P | R | F1 |
|---|---|---|---|
| `EMAIL` | 99,9 | 100,0 | 99,9 |
| `DATE_OF_BIRTH` | 99,9 | 99,7 | 99,8 |
| `PERSON_NAME` | 99,8 | 99,2 | no disponible |
| `PAYMENT_CARD` | 95,4 | 99,8 | 97,5 |
| `PASSWORD` | 97,0 | 96,3 | 96,6 |
| `ONLINE_ID` | 97,9 | 50,8 | 66,9 |
| `API_KEY_TOKEN` | 63,6 | 98,9 | 77,4 |

Nota: los documentos de la prueba por clase fueron generados por un modelo de IA para el proyecto, no son documentos reales, por lo que el rendimiento en texto real puede ser inferior.

## Requisitos de hardware

- VRAM estimada: no aplica para las variantes CPU; para `model_fp16.onnx` orientado a GPU, el fichero pesa 616,2 MB, por lo que cabe holgadamente en cualquier GPU con más de ~1-2 GB de VRAM libre.
- GPU recomendadas: cualquier GPU moderna (RTX 4090, A100, H100) para la variante FP16; no se especifican requisitos mínimos concretos.
- Cabe en GPU de consumo: sí, cualquier GPU de consumo actual puede ejecutar la variante FP16 por su reducido tamaño.
- Despliegue: ONNX Runtime (versión 1.32.0 según la model card), con `tokenizers` 0.23.3 y `numpy` 2.5.5; también hay `model.safetensors` para PyTorch/transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~215 ms por documento de ~270 tokens con `model.onnx` y ~198 ms con `model_int8.onnx`, en 4 hilos de CPU (Intel Xeon Platinum 8570). No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento (F1) | Disponibilidad |
|---|---|---|---|---|---|---|
| PiiLy large | 307,6 M | no disponible | 6 | Apache-2.0 | 96,3 (FP32) / 95,8 (INT8) | Hugging Face, ONNX + safetensors |
| PiiLy (medium) | no disponible | no disponible | no disponible | Apache-2.0 (según model card) | algo menor que large | Hugging Face |
| PiiLy small | no disponible | no disponible | no disponible | Apache-2.0 (según model card) | algo menor que large | Hugging Face |
| bardsai/eu-pii-anonimization-multilang-v3 | no disponible | no disponible | multilingüe (no detallado) | no disponible | 94,0 (INT8, misma prueba) | Hugging Face |

## Limitaciones y advertencias

- Los conjuntos de prueba por clase se generaron con un modelo de IA, no son documentos reales; el rendimiento en texto real puede ser inferior al reportado.
- Clases con recall bajo: `ONLINE_ID` (50,8 %), `HEALTH_ID` (73,7 %), `CUSTOMER_ID` (75,5 %), `DEVICE_ID` (81,8 %), `BIOMETRIC_ID` (84,2 %), `EMPLOYEE_STUDENT_ID` (85,8 %) y `CARD_SECURITY_CODE` (86,5 %), lo que implica PII no detectada en esos tipos.
- `API_KEY_TOKEN` tiene precisión baja (63,6 %), por lo que puede enmascarar texto que no es una clave.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la detección de spans.
- Solo cubre seis idiomas; el rendimiento en otros idiomas no está garantizado.
- La longitud de contexto no está documentada en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (`ai4privacy/pii-masking-openpii-1m`, `nvidia/Nemotron-PII`) si se redistribuye el modelo.
- El umbral por defecto (0,5) puede ajustarse; bajarlo reduce los falsos negativos pero enmascara más texto ordinario.
- No es un modelo generativo ni soporta tool calling ni agentes; su uso está limitado al etiquetado de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jwuthrich/piily-large
- Modelo PiiLy medium: https://huggingface.co/Jwuthrich/piily-medium
- Modelo PiiLy small: https://huggingface.co/Jwuthrich/piily-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset propio: https://huggingface.co/datasets/Jwuthrich/piily-dataset
- Dataset ai4privacy: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1m
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Modelo de comparación bardsai: https://huggingface.co/bardsai/eu-pii-anonimization-multilang-v3
