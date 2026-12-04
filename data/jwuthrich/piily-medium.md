# Jwuthrich/piily-medium

## Resumen

PiiLy-medium es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en texto multilingüe. Lo desarrolla Jwuthrich y se distribuye bajo licencia Apache-2.0. Resuelve el problema de localizar datos personales en documentos para poder enmascararlos o anonimizarlos antes de almacenarlos, procesarlos o compartirlos, algo crítico para el cumplimiento del RGPD y otras normativas de privacidad.

El modelo se construye sobre jhu-clsp/mmBERT-small, un encoder ModernBERT multilingüe de 22 capas y unos 140 millones de parámetros. Detecta 70 clases de PII distintas (nombres, correos, teléfonos, direcciones, identificadores bancarios, contraseñas, datos de salud, etc.) en seis idiomas: inglés, francés, español, alemán, italiano y portugués. Su tamaño reducido permite ejecución en CPU, con el fichero cuantizado en INT8 ocupando solo 141,8 MB.

Es relevante ahora porque ofrece una alternativa ligera y de licencia permisiva para pipelines de anonimización en producción, con métricas publicadas por clase y una comparación directa frente a modelos similares como bardsai. La disponibilidad en formato ONNX y safetensors facilita su integración tanto en entornos de inferencia optimizados como en ecosistemas PyTorch/transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base jhu-clsp/mmBERT-small, 22 capas |
| Parametros totales | 140.695.821 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (ONNX), INT8 (ONNX); safetensors en precision original |
| Idiomas soportados | en, fr, es, de, it, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx, model_fp16.onnx, model_int8.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT con 22 capas, derivado de jhu-clsp/mmBERT-small mediante ajuste fino para la tarea de token classification. La cabeza de clasificación predice una de las 70 etiquetas de PII por token, y el pipeline agrupa los tokens en spans con clase asignada. Se distribuye en tres variantes ONNX (FP32, FP16 e INT8) además de los pesos safetensors equivalentes para PyTorch.

El entrenamiento se realizó sobre tres conjuntos de datos: julienwuthrich-anthropic/piily-dataset, ai4privacy/pii-masking-openpii-1m y nvidia/Nemotron-PII. No se especifica en la información disponible el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO (poco habituales en token classification). El autor indica que las puntuaciones por clase se evaluaron sobre cinco conjuntos de test no vistos en entrenamiento (cuatro públicos y uno propio), y advierte que los documentos de la evaluación por clase fueron generados por un modelo de IA, por lo que el texto real puede obtener puntuaciones inferiores.

## Capacidades

- Detección de 70 clases de PII, incluyendo nombres de persona, correo electrónico, teléfono, direcciones, identificadores nacionales, pasaporte, carné de conducir, datos bancarios (IBAN, BIC, tarjeta, CVV), criptomonederos, direcciones IP, coordenadas geográficas, contraseñas, PIN y códigos de un solo uso.
- Clases adicionales no enmascaradas por defecto pero detectables: organizaciones, fechas, importes, condiciones de salud, códigos postales, entre otras (32 clases).
- Enmascaramiento configurable: selección de clases por inclusión (`add`), exclusión (`remove`), conjunto completo (`classes="all"`) o lista explícita.
- Umbral de confianza ajustable (por defecto 0.5) para equilibrar precisión y recall.
- Multilingüe en seis idiomas: inglés, francés, español, alemán, italiano y portugués.
- Salida como lista de spans `(start, end, class)` y función `mask` que sustituye cada span por su etiqueta entre corchetes.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio; es un modelo exclusivamente de clasificación de tokens.

## Casos de uso

- Anonimización de registros de atención al cliente: el modelo detecta nombres, correos, teléfonos y números de cliente en conversaciones multi-turno antes de almacenarlas en sistemas analíticos, reduciendo el riesgo de exposición de PII en logs.
- Cumplimiento del RGPD en pipelines de datos: integrado como paso previo al almacenamiento o al envío a terceros, enmascara los 38 tipos de PII activos por defecto (datos que identifican a una persona o dan acceso a algo) de forma automática.
- Preprocesado de corpus para entrenamiento de modelos: elimina datos personales de datasets textuales multilingües antes de usarlos en ajuste fino, con la posibilidad de activar clases adicionales como organizaciones o fechas según la política de privacidad.
- Enmascaramiento de documentos legales o sanitarios: detecta identificadores de salud, números de paciente, datos bancarios y firmas de contacto en expedientes, permitiendo compartir versiones redactadas.
- Filtrado de PII en correos electrónicos y tickets de soporte: con alta precisión en EMAIL (F1 99,8) y PHONE (F1 98,9), puede ejecutarse en CPU sobre flujos de correo entrante para redactar datos antes del archivado.
- Despliegue en entornos con recursos limitados: la variante INT8 de 141,8 MB corre en CPU con unos 89 ms por documento de ~270 tokens en 4 hilos, lo que permite anonimización en tiempo casi real en servidores sin GPU.
- Detección de secretos y credenciales en repositorios o logs: las clases API_KEY_TOKEN, PASSWORD y PIN_OR_CODE permiten localizar claves y contraseñas filtradas en texto plano para su rotación o eliminación.

## Benchmarks y rendimiento

El autor publica métricas agregadas sobre cinco conjuntos de test no vistos (cuatro públicos y uno propio), con umbral 0,5:

| Fichero | Tamano | Uso | Precision (%) | Recall (%) | F1 (%) | Tiempo por documento |
|---|---|---|---|---|---|---|
| onnx/model.onnx | 563,4 MB | CPU, mejor precision | 95,6 | 96,6 | 96,1 | 88 ms |
| onnx/model_fp16.onnx | 282,3 MB | GPU | 95,6 | 96,7 | 96,1 | no disponible |
| onnx/model_int8.onnx | 141,8 MB | CPU, fichero mas pequeno | 95,9 | 95,7 | 95,8 | 89 ms |
| bardsai (INT8), comparacion | 308,6 MB | CPU | 95,4 | 92,5 | 94,0 | 67 ms |

El tiempo corresponde a la mediana de 200 documentos reales de unos 270 tokens, con 4 hilos de CPU sobre Intel Xeon Platinum 8570. En el test por clase (3.048 documentos en los seis idiomas, todas las 70 clases, umbral 0,5), con las clases por defecto el modelo enmascara el 98,5 % de los datos personales. Algunos resultados destacados por clase: EMAIL (P 99,9 / R 99,7 / F1 99,8), PERSON_NAME (P 99,7 / R 99,3 / F1 99,5), DATE_OF_BIRTH (F1 99,3), GEO_COORDINATES (F1 99,4) y PAYMENT_CARD (F1 98,1). Las clases con peor rendimiento incluyen ONLINE_ID (F1 69,1) y CUSTOMER_ID (F1 75,3).

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 140 millones de parámetros, la inferencia en FP32 requiere aproximadamente 0,6 GB de memoria; en FP16 unos 0,3 GB; en INT8 unos 0,15 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; no requiere A100 ni H100. Las variantes FP16 están pensadas para GPU.
- CPU: el modelo está diseñado para ejecutarse en CPU; el fichero INT8 de 141,8 MB es la opción más ligera, con unos 89 ms por documento de ~270 tokens en 4 hilos.
- Despliegue: ONNX Runtime (versión 1.32.0 según el quick start), con la librería `piily_onnx`; también es posible usar transformers con los pesos safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un encoder de clasificación).
- Throughput y latencia: mediana de 88-89 ms por documento en CPU Xeon con 4 hilos; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (test del autor) | Licencia | Formato |
|---|---|---|---|---|---|
| PiiLy-medium (este) | 140,7 M | no disponible | 96,1 (FP32) / 95,8 (INT8) | Apache-2.0 | safetensors, ONNX |
| bardsai/eu-pii-anonimization-multilang-v3 | no disponible (fichero INT8 de 308,6 MB) | no disponible | 94,0 (INT8, medido por el autor) | no disponible en la informacion | no disponible |
| PiiLy small (del mismo autor) | no disponible | no disponible | no disponible (el autor indica ~2x mas rapido y algo menos preciso) | Apache-2.0 (segun enlace) | ONNX |

La comparación directa publicada por el autor sitúa a PiiLy-medium por delante de bardsai en F1 agregado (96,1 frente a 94,0) y en recall (96,6 frente a 92,5), con un fichero INT8 menos de la mitad de grande (141,8 MB frente a 308,6 MB), aunque bardsai es más rápido (67 ms frente a 89 ms por documento).

## Limitaciones y advertencias

- Las puntuaciones por clase se calcularon sobre documentos generados por IA, no sobre texto real; el propio autor advierte que el rendimiento en texto real puede ser inferior.
- Riesgo de alucinación de spans: con umbral bajo (por ejemplo 0,3) el modelo enmascara más texto ordinario, lo que puede degradar la calidad del texto resultante.
- Clases con recall bajo: ONLINE_ID (R 53,8), CUSTOMER_ID (R 71,2), HEALTH_ID (R 73,7), DEVICE_ID (R 76,1) y CARD_SECURITY_CODE (R 77,6) pueden dejar pasar datos personales si se confía solo en esas etiquetas.
- Cobertura limitada a seis idiomas; no se documenta soporte para otras lenguas.
- No se especifica la longitud máxima de contexto soportada, lo que obliga a validar el comportamiento con documentos largos.
- Es un modelo de clasificación de tokens, no generativo: no admite tool calling ni razonamiento multi-paso.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad para cumplimiento normativo; conviene validar con datos propios antes de producción.
- El número de descargas (30) y de likes (0) es muy bajo, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jwuthrich/piily-medium
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo small del mismo autor: https://huggingface.co/julienwuthrich-anthropic/piily-small
- Modelo de comparación bardsai: https://huggingface.co/bardsai/eu-pii-anonimization-multilang-v3
- Dataset piily-dataset: https://huggingface.co/datasets/julienwuthrich-anthropic/piily-dataset
- Dataset ai4privacy/pii-masking-openpii-1m: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1m
- Dataset nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
