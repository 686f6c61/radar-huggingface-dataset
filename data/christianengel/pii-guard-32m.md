# christianengel/pii-guard-32m

## Resumen

pii-guard-32m es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) y credenciales en texto en inglés. Lo desarrolla el autor independiente christianengel y se construye mediante ajuste fino sobre `jhu-clsp/ettin-encoder-32m`, un encoder de la familia ModernBERT con atención rotatoria (RoPE). Con 32 millones de parámetros y una ventana de contexto de 8.192 tokens, resuelve el problema de la redacción de datos sensibles sin la sobrecarga de trocear el texto en ventanas de 512 tokens que imponen los modelos BERT clásicos.

El modelo detecta 12 categorías prácticas de PII y credenciales (25 etiquetas BIO en total), entre ellas PERSON, EMAIL, PHONE, ADDRESS, GOV_ID, FINANCIAL, MEDICAL, CREDENTIAL y NETWORK_DEVICE. Su relevancia actual radica en que ofrece una capa de guardarraíl ligera y permisiva (licencia Apache-2.0) que puede ejecutarse tanto en servidor como en el navegador mediante ONNX Runtime y WebGPU, con variantes cuantizadas INT8 y FP16 verificadas en paridad con PyTorch.

El modelo se distribuye con pesos en Safetensors y exportaciones ONNX (FP32, FP16 e INT8), lo que facilita su integración en pipelines de PyTorch, ONNX Runtime y transformers.js. Está pensado como una capa rápida de detección y redacción, no como sustituto de validadores deterministas en flujos de alta exigencia regulatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con RoPE, base `jhu-clsp/ettin-encoder-32m` |
| Parametros totales | 32.040.601 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32, FP16, INT8 (cuantizacion dinamica ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32/FP16/INT8) |
| Tarea | token-classification (25 etiquetas BIO, 12 categorias) |
| Tamano del repo | 0.4 GB |
| Modelo base | jhu-clsp/ettin-encoder-32m |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT con embeddings posicionales rotatorios (RoPE), heredado del checkpoint `jhu-clsp/ettin-encoder-32m`. Sobre esa base se aplica un ajuste fino para clasificación de tokens con esquema BIO de 25 etiquetas que cubren 12 categorías de entidades. La ventana de contexto nativa es de 8.192 tokens, lo que permite procesar documentos completos en una sola pasada sin el troceado a 512 tokens habitual en modelos BERT.

El entrenamiento utiliza el split oficial de 50.000 documentos de `gretelai/gretel-pii-masking-en-v1` (licencia Apache-2.0), con un 15 % de concatenación multi-documento de hasta 2.048 tokens para generalizar en contexto largo. La selección del checkpoint se hace sobre el split de validación de 5.000 documentos y la evaluación final sobre el split de test bloqueado de 5.000 documentos, más un test adicional de 1.000 secuencias concatenadas de 1K-2K tokens. La métrica de evaluación es F1 estricto a nivel de span con `seqeval`. No se documenta en la información disponible el uso de RLHF o DPO, algo esperable en un modelo de clasificación de tokens.

## Capacidades

- Detección de PII en texto en inglés: 12 categorías (PERSON, EMAIL, PHONE, ADDRESS, DATE_TIME, GOV_ID, FINANCIAL, MEDICAL, CREDENTIAL, NETWORK_DEVICE, ORG, ID_OTHER) con etiquetado BIO de 25 etiquetas.
- Detección de credenciales y secretos (categoría CREDENTIAL), orientada a redacción de claves y datos de acceso.
- Procesamiento de contexto largo: ventana de 8.192 tokens en una sola pasada, sin troceado a 512 tokens.
- Inferencia en navegador y WebGPU mediante ONNX y transformers.js.
- Exportaciones ONNX con paridad verificada frente a PyTorch (FP32, FP16 e INT8).
- No es un modelo generativo: no produce texto, solo etiquetas a nivel de token.
- No soporta tool calling ni razonamiento multi-paso; es una tarea única de clasificación.

## Casos de uso

- Redacción de PII en pipelines de datos: el modelo etiqueta spans sensibles en documentos de hasta 8.192 tokens en una sola pasada, lo que permite anonimizar registros antes de almacenarlos o enviarlos a un LLM.
- Guardarraíl previo a modelos generativos: se ejecuta como filtro rápido (23,95 ms p50 en CPU con INT8 para 256 tokens) para detectar y enmascarar datos personales antes de que el texto llegue a un modelo de lenguaje externo.
- Cumplimiento de privacidad en el navegador: gracias a la exportación ONNX y WebGPU, puede ejecutarse del lado del cliente en aplicaciones web para redactar formularios o chats sin enviar datos al servidor.
- Detección de secretos en repositorios y logs: la categoría CREDENTIAL permite marcar claves y tokens en volcados de registros o en revisiones de código antes de su publicación.
- Enmascarado en atención al cliente: procesamiento de transcripciones y correos multi-turno para eliminar nombres, teléfonos y direcciones antes del análisis o del archivado.
- Preprocesado para investigación clínica o financiera: la detección de las categorías MEDICAL y FINANCIAL permite anonimizar conjuntos de datos antes de compartirlos con terceros.
- Capa de validación en flujos de alta exigencia: combinado con validadores regex y de checksum deterministas, sirve como primera barrera de detección en entornos regulados.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test bloqueado de `gretelai/gretel-pii-masking-en-v1` (5.000 documentos, F1 estricto a nivel de span con `seqeval`):

| Metrica | Valor |
|---|---|
| Entity Micro-F1 | 0.9708 |
| Entity Macro-F1 (12 clases) | 0.9726 |
| Entity Micro-Precision | 0.9677 |
| Entity Micro-Recall | 0.9739 |

Resultados por categoría (test bloqueado y test de contexto largo 1K-2K):

| Categoria | Precision | Recall | F1 test | Soporte | F1 contexto largo |
|---|---:|---:|---:|---:|---:|
| PERSON | 0.9060 | 0.9099 | 0.9080 | 3209 | 0.9044 |
| EMAIL | 0.9981 | 0.9990 | 0.9986 | 1049 | 0.9911 |
| PHONE | 0.9868 | 0.9956 | 0.9912 | 904 | 0.9923 |
| ADDRESS | 0.9598 | 0.9556 | 0.9577 | 1847 | 0.9444 |
| DATE_TIME | 0.9908 | 0.9947 | 0.9928 | 3805 | 0.9937 |
| GOV_ID | 0.9930 | 0.9973 | 0.9952 | 1854 | 0.9957 |
| FINANCIAL | 0.9701 | 0.9781 | 0.9741 | 1094 | 0.9626 |
| MEDICAL | 0.9688 | 0.9841 | 0.9764 | 2836 | 0.9765 |
| CREDENTIAL | 0.9739 | 0.9803 | 0.9771 | 457 | 0.9729 |
| NETWORK_DEVICE | 0.9767 | 0.9870 | 0.9819 | 1234 | 0.9872 |
| ORG | 0.9223 | 0.9622 | 0.9418 | 185 | 0.8765 |
| ID_OTHER | 0.9733 | 0.9807 | 0.9770 | 2904 | 0.9756 |

Latencia y paridad ONNX (entradas de 256 tokens, batch 1, mediana p50):

| Variante | Tamano | Max logit diff vs PT | Coincidencia argmax | CPU p50 | RTX 3090 p50 |
|---|---:|---:|---:|---:|---:|
| PyTorch FP32 | 128.2 MB | 0.000000 | 100.00 % | 35.10 ms | — |
| ONNX FP32 | 128.4 MB | 0.000090 | 100.00 % | 113.46 ms | 3.94 ms |
| ONNX FP16 | 64.5 MB | 0.017919 | 100.00 % | 103.26 ms | 3.86 ms |
| ONNX INT8 | 97.6 MB | 1.9879 | 98.72 % | 23.95 ms | — |

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 32 M de parámetros, la inferencia cabe holgadamente en cualquier GPU. En FP32 ocupa unos 128 MB de pesos; en FP16, unos 65 MB; en INT8, unos 98 MB.
- GPU recomendadas: cualquier GPU consumer reciente es suficiente; en la RTX 3090 se miden 3,86-3,94 ms p50 para 256 tokens. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Despliegue: PyTorch con `transformers`, ONNX Runtime (CPU o GPU), transformers.js con WebGPU en navegador.
- Latencia: CPU con INT8 23,95 ms p50 (256 tokens); CPU con PyTorch FP32 35,10 ms; ONNX FP32 en CPU 113,46 ms. En GPU (RTX 3090) en torno a 3,9 ms p50.
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de detección de PII en la información proporcionada. Como referencia de categoría, el modelo se posiciona frente a detectores genéricos de entidades (BERT-base NER) por su contexto de 8.192 tokens y su licencia Apache-2.0, pero no se aportan métricas de esos modelos alternativos.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| pii-guard-32m | 32 M | 8.192 | Apache-2.0 | safetensors, ONNX |
| Alternativas de NER genérico | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre documentos sintéticos de PII en inglés (`gretelai/gretel-pii-masking-en-v1`); el rendimiento en texto no inglés y en identificadores internos muy específicos de dominio puede tener menor recall.
- La categoría PERSON presenta el F1 más bajo (0.9080 en test, 0.9044 en contexto largo), por lo que los nombres son el punto más débil de la detección.
- La categoría ORG cae de forma notable en contexto largo (0.8765 frente a 0.9418 en test), lo que puede afectar a documentos concatenados.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la etiquetación; el autor recomienda combinarlo con validadores regex y de checksum deterministas en flujos de alta exigencia regulatoria.
- La cuantización INT8 reduce la coincidencia de argmax al 98,72 % frente a PyTorch, por lo que puede introducir pequeñas diferencias en los spans detectados.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- No es un modelo generativo ni soporta tool calling; su uso en producción debe limitarse a la tarea de clasificación de tokens para la que fue entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christianengel/pii-guard-32m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset de entrenamiento: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
