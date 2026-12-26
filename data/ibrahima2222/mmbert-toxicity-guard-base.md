# ibrahima2222/mmbert-toxicity-guard-base

## Resumen

mmbert-toxicity-guard-base es un clasificador de texto multilingüe para moderación de contenido y seguridad de LLM, desarrollado por el usuario ibrahima2222 sobre el modelo base jhu-clsp/mmBERT-base. Cuenta con 307,5 millones de parámetros y una tarea concreta: asignar una puntuación de toxicidad o inseguridad a textos de entrada, tanto de usuarios sociales como de indicaciones y respuestas de modelos de lenguaje.

El modelo combina tres fuentes de entrenamiento muy distintas: moderación social (google/civil_comments), seguridad de prompts y respuestas de LLM (nvidia/Aegis-AI-Content-Safety-Dataset-2.0) y toxicidad multilingüe en 15 idiomas (textdetox/multilingual_toxicity_dataset). Se publica con licencia Apache-2.0, exportaciones ONNX en FP32 e int8 (QUInt8) y soporte para transformers.js, lo que permite desplegarlo tanto en servidores como en el navegador o en CPU sin GPU.

Su relevancia actual radica en que cubre un hueco habitual en guardrails open source: un único clasificador multilingüe y ligero que sirve tanto para moderar entradas de usuarios como para filtrar salidas de LLM, con contexto de 1.024 tokens y resultados de ROC-AUC competitivos frente a modelos XLM-R y RoBERTa más grandes en la mayoría de los benchmarks publicados por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT) |
| Parámetros totales | 307.531.778 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens en el modelo publicado (RoPE nativo hasta 8.192) |
| Tipos de cuantización | FP32 (PyTorch y ONNX), QUInt8 (ONNX cuantizado) |
| Idiomas soportados | Multilingüe: en, de, fr, es, it, ru, uk, zh, ja, ar, hi, he, am, tt (15 idiomas en el conjunto TextDetox) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se construye sobre jhu-clsp/mmBERT-base, un encoder de tipo ModernBERT adaptado a multilingüismo, con 307,5 millones de parámetros. Se trata de un clasificador de secuencia con cabecera de clasificación de texto, entrenado para la tarea binaria (o de puntuación de probabilidad) de toxicidad. El contexto declarado es de 1.024 tokens en el checkpoint publicado, aunque el modelo base soporta ventanas de hasta 8.192 tokens mediante RoPE.

El entrenamiento se realizó con 260.620 ejemplos deduplicados y sin solapamiento con los conjuntos de evaluación retenidos. Las fuentes combinadas son CivilComments (moderación social en inglés), NVIDIA Aegis AI Content Safety Dataset 2.0 (peligrosidad de prompts y respuestas de LLM) y TextDetox (multilingüe en 15 idiomas). El autor indica que el conjunto Jigsaw Toxic Comments se mantuvo al 100 % sin ver durante el entrenamiento, para medir rendimiento zero-shot. No se detalla si hubo RLHF, DPO ni la composición exacta de pesos por dataset en la información disponible. Existe un modelo hermano de menor tamaño, mmbert-toxicity-guard-small, de 140,6 millones de parámetros.

## Capacidades

- Clasificación de texto para detección de toxicidad y contenido inseguro, con salida de etiqueta y puntuación.
- Moderación de comentarios sociales y conversaciones de usuarios.
- Guardrails de seguridad para prompts y respuestas de LLM, gracias al entrenamiento con Aegis 2.0.
- Evaluación multilingüe en 15 idiomas, incluidos español, francés, alemán, italiano, ruso, ucraniano, árabe, hindi, chino, japonés, hebreo, amárico y tártaro.
- Ejecución en CPU y en navegador mediante las exportaciones ONNX y transformers.js.
- Integración con la librería transformers (pipeline de text-classification) y con text-embeddings-inference / endpoints compatibles.
- No incluye generación de texto, tool calling, capacidades de agente, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Moderación de comentarios en plataformas sociales: clasificar comentarios entrantes en inglés y otros 14 idiomas antes de publicarlos, usando la ventana de 1.024 tokens para mensajes largos y la cuantización int8 para desplegar en CPU con bajo coste.
- Guardrails de entrada en aplicaciones con LLM: filtrar prompts sobre instrucciones peligrosas o contenido sensible antes de enviarlos al modelo generador, aprovechando el entrenamiento específico con Aegis 2.0.
- Guardrails de salida de asistentes conversacionales: puntuar las respuestas generadas para bloquear descalificaciones o contenido abusivo antes de mostrarlas al usuario, algo útil porque el modelo está entrenado también con respuestas de asistente.
- Moderación en foros técnicos y comunidades de desarrolladores: detectar ataques personales en revisiones de código o discusiones de pull requests, con latencia de ~118 ms por lote de 128 tokens en CPU.
- Ejecución en el cliente (navegador o app de escritorio): con la exportación transformers.js y el modelo QUInt8 de 309,3 MB, filtrar contenido localmente sin enviar texto a servidores, útil por privacidad.
- Filtrado previo de datasets de entrenamiento: puntuar y descartar ejemplos tóxicos en corpus etiquetados para afinar modelos propios, dado el soporte multilingüe en 15 idiomas.
- Sistemas de confianza y seguridad en español: usar la puntuación de toxicidad como componente de un pipeline de content safety en aplicaciones hispanohablantes, si bien conviene validar el umbral con datos propios.

## Benchmarks y rendimiento

Resultados de clasificación (ROC-AUC) publicados por el autor en la model card:

| Benchmark (ROC-AUC) | Este modelo (base, 307M) | Small (141M) | Horizon base (307M) | TextDetox XLM-R-L (560M) | Unitary XLM-R (278M) | Unitary BERT EN (110M) | s-nlp RoBERTa EN (125M) |
|---|---:|---:|---:|---:|---:|---:|---:|
| CivilComments test oficial (2.500) | 0,9581 | 0,9635 | 0,9834 | 0,9235 | 0,9754 | 0,9444 | 0,9877 |
| NVIDIA Aegis 2.0 LLM Safety (2.500) | 0,8701 | 0,8776 | 0,7425 | 0,6808 | 0,6935 | 0,7145 | 0,7238 |
| TextDetox 15 idiomas (held-out) | 0,9344 | 0,9341 | 0,8600 | 0,9926 | 0,7210 | 0,5895 | 0,5910 |
| Jigsaw Toxic Comments zero-shot (2.000) | 0,9704 | 0,9668 | 0,9826 | 0,9655 | 0,9905 | 0,9964 | 0,9896 |
| Macro ROC-AUC (4 benchmarks) | 0,9333 | 0,9355 | 0,8921 | 0,8906 | 0,8451 | 0,8112 | 0,8230 |
| Macro F1 @ 0,50 (4 benchmarks) | 0,8647 | 0,8622 | 0,5313 | 0,7753 | 0,5957 | 0,5035 | 0,5581 |

Rendimiento por idioma en TextDetox (ROC-AUC, modelo base):

| Idioma | Este modelo | TextDetox XLM-R-L (560M) | Unitary XLM-R (560M) |
|---|---:|---:|---:|
| am | 0,8480 | 0,9756 | 0,5512 |
| ar | 0,8543 | 0,9806 | 0,4496 |
| de | 0,9462 | 0,9963 | 0,6719 |
| en | 0,9943 | 0,9985 | 0,9900 |
| es | 0,9423 | 0,9990 | 0,8531 |
| fr | 0,9885 | 0,9995 | 0,9859 |
| he | 0,8046 | 0,9668 | 0,4683 |
| hi | 0,9736 | 0,9950 | 0,6497 |
| hin | 0,8264 | 0,9694 | 0,6489 |
| it | 0,9110 | 0,9931 | 0,8358 |
| ja | 0,9250 | 0,9899 | 0,5412 |
| ru | 0,9949 | 1,0000 | 0,8019 |
| tt | 0,9534 | 0,9959 | 0,5857 |
| uk | 0,9442 | 0,9964 | 0,6620 |
| zh | 0,8064 | 0,9647 | 0,5712 |

Las exportaciones ONNX muestran una concordancia del 100 % respecto a PyTorch. Con 128 tokens de entrada y 4 hilos, la latencia en CPU es de 118,42 ms en FP32 y 145,35 ms en QUInt8; el modelo cuantizado ocupa 309,3 MB frente a 1.230,7 MB del FP32.

## Requisitos de hardware

- Inferencia FP32: approximately 1,2 GB de pesos y en torno a 1,5-2 GB de RAM/VRAM para baterías de tamaño moderado; el modelo de 307M puede ejecutarse íntegramente en CPU.
- Inferencia QUInt8 ONNX: 309,3 MB de pesos, cabe holgadamente en un portátil, Raspberry Pi o incluso en el navegador vía transformers.js.
- GPU consumer: cabe en cualquier GPU con 4 GB o más de VRAM (RTX 3050, RTX 4090, GTX 1660, etc.); no se necesita A100 ni H100.
- Despliegue: transformers (pipeline de text-classification), text-embeddings-inference / endpoints compatibles, ONNX Runtime y transformers.js. No se mencionan soporte de vLLM, Ollama ni TGI en la información disponible.
- Latencia de referencia: 118,42 ms (FP32) y 145,35 ms (QUInt8) por entrada de 128 tokens en CPU a 4 hilos. Throughput en GPU no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Fortaleza principal según bench publicados |
|---|---:|---|---|---|
| mmbert-toxicity-guard-base | 307,5M | 1.024 | Apache-2.0 | Multilingüe + seguridad LLM, mejor macro ROC-AUC equilibrado |
| mmbert-toxicity-guard-small | 140,6M | No disponible | Apache-2.0 | Mejor rendimiento en Aegis 2.0 (0,8776) con menor tamaño |
| Horizon base | 307,5M | No disponible | No disponible | Mejor en CivilComments (0,9834) y Jigsaw (0,9826) |
| TextDetox XLM-R-L | 560M | No disponible | No disponible | Mejor en TextDetox multilingüe (0,9926) |
| Unitary BERT EN / s-nlp RoBERTa EN | 110M / 125M | No disponible | No disponible | Mejores en Jigsaw inglés (0,9964 / 0,9896) solo en inglés |

## Limitaciones y advertencias

- Riesgo de sesgo y falsos positivos en contextos legítimos (cita, sátira, discurso académico), habitual en clasificadores de toxicidad.
- El modelo devuelve una puntuación orientativa; no es un filtro determinista y conviene calibrar umbrales con datos propios antes de bloquear contenido en producción.
- Rendimiento claramente inferior al estado del arte en algunos idiomas (por ejemplo, am 0,8480, he 0,8046, zh 0,8064) frente a XLM-R-Large en TextDetox; el español muestra 0,9423, bueno pero inferior al 0,9990 de XLM-R-Large.
- No detecta capacidades generativas ni admite instrucciones; solo clasifica textos de hasta 1.024 tokens.
- Uso comercial permitido por la licencia Apache-2.0, pero con la obligación de mantener avisos de licencia y no reclamar patentes adicionales.
- Modelo publicado recientemente (26-12-2026) con 0 descargas y 0 likes; los benchmarks son declarados por el autor y no han sido verificados externamente.
- No se documentan procesos de red teaming, calibración de probabilidades ni métricas de F1 en umbrales distintos de 0,50.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibrahima2222/mmbert-toxicity-guard-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo hermano: https://huggingface.co/ibrahima2222/mmbert-toxicity-guard-small
- Repositorio de código: https://github.com/ibusnowden/cookbook
- Dataset CivilComments: https://huggingface.co/datasets/google/civil_comments
- Dataset NVIDIA Aegis 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset TextDetox multilingüe: https://huggingface.co/datasets/textdetox/multilingual_toxicity_dataset
