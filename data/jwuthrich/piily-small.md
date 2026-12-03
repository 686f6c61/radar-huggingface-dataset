# Jwuthrich/piily-small

## Resumen

PiiLy small es un modelo de clasificación de tokens especializado en la detección de información personal identificable (PII) en texto multilingüe. Lo desarrolla el autor independiente Jwuthrich y se distribuye bajo licencia Apache-2.0. Su función es localizar en el texto datos como nombres, correos electrónicos, teléfonos, direcciones, identificadores, datos bancarios, contraseñas o información de salud, de modo que puedan enmascararse o anonimizarse antes de su tratamiento o publicación.

El modelo se construye sobre `jhu-clsp/mmBERT-small`, un transformer encoder de tipo ModernBERT con 11 capas y aproximadamente 119,6 millones de parámetros. Detecta 70 clases de PII en seis idiomas (inglés, francés, español, alemán, italiano y portugués) y está pensado para ejecutarse en CPU, con una versión cuantizada a INT8 de solo 72,9 MB. Es relevante para flujos de cumplimiento de privacidad (RGPD), anonimización de datasets y saneamiento de registros antes de enviarlos a otros sistemas.

La pieza diferencial es su enfoque de enmascaramiento configurable: por defecto enmascara 38 clases que identifican directamente a una persona o dan acceso a algo, y deja las otras 32 (organizaciones, fechas, importes, condiciones de salud) disponibles bajo demanda. El modelo se publica con pesos en safetensors y en formato ONNX en varias precisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-small`), 11 capas |
| Parametros totales | 119.601.165 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (`model.onnx`, `model.safetensors`), FP16 (`model_fp16.onnx`), INT8 (`model_int8.onnx`) |
| Idiomas soportados | Ingles, frances, espanol, aleman, italiano, portugues |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente un ajuste fino de `jhu-clsp/mmBERT-small` con 11 capas y unos 119,6 millones de parámetros. La tarea es clasificación de tokens (token-classification), con 70 etiquetas de PII. Se distribuye tanto en safetensors para PyTorch/transformers como en ONNX en tres precisiones (FP32, FP16 e INT8), lo que permite inferencia en CPU con `onnxruntime`.

El entrenamiento combina tres fuentes de datos: el dataset propio `Jwuthrich/piily-dataset`, `ai4privacy/pii-masking-openpii-1m` y `nvidia/Nemotron-PII`. La model card no detalla el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; al tratarse de una tarea de etiquetado, lo habitual sería entrenamiento supervisado sobre anotaciones de spans. La evaluación reportada se hizo sobre cinco conjuntos de test no vistos en entrenamiento (cuatro públicos y uno propio), con umbral por defecto de 0,5.

## Capacidades

- Detección de PII en texto con 70 clases de entidad, incluyendo nombres de persona, correo, teléfono, direcciones, IBAN, tarjetas de pago, documentos de identidad, pasaportes, contraseñas, coordenadas, direcciones IP y datos de salud.
- Clasificación de tokens con salida de spans (inicio, fin, clase), apta para enmascarado selectivo.
- Multilingüe en seis idiomas: inglés, francés, español, alemán, italiano y portugués.
- Enmascaramiento configurable: 38 clases enmascaradas por defecto, 32 opcionales, o selección manual de clases y umbral.
- Inferencia en CPU gracias a las versiones ONNX, incluida una INT8 de 72,9 MB.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes. Su única función es el etiquetado de tokens.

## Casos de uso

- Saneamiento previo a envío a LLM: detectar y enmascarar PII en prompts de usuario antes de reenviarlos a un proveedor externo, reduciendo la exposición de datos personales.
- Cumplimiento del RGPD en pipelines de datos: anonimizar registros de clientes antes de almacenarlos o compartirlos con terceros, con control fino de qué clases se enmascaran.
- Redacción de documentos para publicación: eliminar nombres, contactos e identificadores de informes, actas o expedientes antes de su difusión.
- Anonimización de datasets de entrenamiento: limpiar corpus multilingües antes de usarlos para ajustar otros modelos.
- Registro y auditoría de logs: detectar credenciales, tokens de API y contraseñas en logs de aplicación para evitar fugas.
- Atención al cliente y soporte: enmascarar datos sensibles en transcripciones de conversaciones antes de su análisis o almacenamiento.
- Procesamiento en entornos con recursos limitados: al caber en CPU con la versión INT8, puede desplegarse en servidores sin GPU o en el borde.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre cinco conjuntos de test no vistos (cuatro públicos y uno propio), umbral 0,5, en porcentaje:

| Archivo | Tamano | Uso | Precision | Recall | F1 | Tiempo por documento |
|---|---|---|---|---|---|---|
| `onnx/model.onnx` | 478,7 MB | CPU, mejor precision | 94,9 | 96,0 | 95,4 | 49 ms |
| `onnx/model_fp16.onnx` | 239,7 MB | GPU | 94,9 | 96,0 | 95,4 | No disponible |
| `onnx/model_int8.onnx` | 72,9 MB | CPU, archivo mas pequeno | 94,8 | 94,7 | 94,7 | 47 ms |
| bardsai (INT8), comparacion | 308,6 MB | CPU | 95,4 | 92,5 | 94,0 | 67 ms |

El tiempo corresponde a la mediana de 200 documentos reales de unos 270 tokens, con 4 hilos de CPU sobre un Intel Xeon Platinum 8570. En el test de 3.048 documentos con las 70 clases, con las clases por defecto el modelo enmascara el 98,4 % de los datos personales. La model card advierte que esos documentos fueron generados por IA y que el texto real puede obtener puntuaciones inferiores. Los resultados por clase individual están detallados en la model card.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU la versión INT8 ocupa 72,9 MB y la FP32 478,7 MB en memoria.
- GPU recomendadas: cualquiera con suficiente memoria para la versión FP16 (239,7 MB); no se especifican modelos concretos.
- Cabe en cualquier GPU de consumo e incluso en CPU de un solo equipo; el autor indica explícitamente que funciona en CPU.
- Opciones de despliegue: `onnxruntime` (versión recomendada 1.32.0) con el paquete `piily_onnx`, o PyTorch/transformers con `model.safetensors`.
- Latencia: mediana de 47-49 ms por documento de unos 270 tokens en CPU Xeon con 4 hilos; el throughput no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| PiiLy small | 119,6 M | No disponible | 6 | Apache-2.0 | F1 95,4 en el test del autor; 72,9 MB en INT8 |
| PiiLy (completo) | No disponible | No disponible | 6 | Apache-2.0 | Segun el autor, unas 2 veces mas lento y mas preciso |
| bardsai/eu-pii-anonimization-multilang-v3 | No disponible | No disponible | Multilingue | No disponible | F1 94,0 en el mismo test; 308,6 MB en INT8; 67 ms por documento |

La comparación con bardsai procede de la propia model card, que lo ejecutó sobre los mismos tests. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los tests de evaluación incluyen documentos generados por IA; el propio autor advierte que el texto real puede obtener puntuaciones inferiores.
- Riesgo de falsos positivos y negativos: clases como `CUSTOMER_ID` (F1 65,0), `ONLINE_ID` (F1 65,9) o `API_KEY_TOKEN` (F1 76,4) tienen rendimiento notablemente inferior al de clases como `EMAIL` o `PERSON_NAME`.
- El umbral por defecto (0,5) puede ajustarse: bajarlo reduce los falsos negativos pero enmascara más texto ordinario.
- Solo cubre seis idiomas; el resto no está soportado.
- No es un modelo generativo ni de razonamiento; no debe usarse para tareas distintas del etiquetado de PII.
- La licencia Apache-2.0 permite uso comercial, pero el usuario es responsable del cumplimiento normativo (RGPD u otras) y de validar el modelo en su dominio concreto.
- No se detalla la longitud máxima de contexto soportada, lo que conviene verificar antes de procesar documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jwuthrich/piily-small
- Modelo completo PiiLy: https://huggingface.co/Jwuthrich/piily
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset propio: https://huggingface.co/datasets/Jwuthrich/piily-dataset
- Dataset ai4privacy: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1m
- Dataset NVIDIA Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Modelo de comparación bardsai: https://huggingface.co/bardsai/eu-pii-anonimization-multilang-v3
