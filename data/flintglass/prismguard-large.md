# flintglass/PrismGuard-Large

## Resumen

PrismGuard-Large es un clasificador de seguridad para agentes y deteccion de prompt injection desarrollado por Flintglass Labs. Se construye sobre el backbone `answerdotai/ModernBERT-large` (395,8 millones de parametros) y se distribuye como un checkpoint de `transformers` para la tarea de clasificacion de texto con tres clases: `BENIGN`, `DIRECT_INJECTION` e `INDIRECT_INJECTION`. Su proposito es actuar como cortafuegos en pipelines de agentes, pasarelas MCP y sistemas RAG, donde las inyecciones indirectas suelen llegar embebidas en salidas de herramientas, correos, paginas web o fragmentos recuperados.

La relevancia del modelo reside en su ventana de contexto nativa de 8.192 tokens, que le permite analizar documentos largos completos sin truncar, a diferencia de clasificadores previos limitados a 512 tokens. Ademas, incorpora una calibracion post-hoc mediante escalado de temperatura (T = 0,8184) integrada en la cabeza lineal, orientada a reducir falsos positivos en documentos tecnicos benignos que contienen terminos como "override" o "ignore previous".

Se publica bajo licencia Apache 2.0 sin acceso restringido, con pesos en safetensors y variantes ONNX FP32 e INT8, lo que facilita su despliegue tanto en GPU como en CPU. La familia incluye variantes Small (149M) y Multilingual (307M), y el corpus de entrenamiento `flintglass/PrismGuard-Corpus` tambien se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (transformer encoder, RoPE global/local attention) |
| Parametros totales | 395.834.371 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX INT8 (551,95 MB); ONNX FP32 (1.584,14 MB); safetensors sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (sin gating, uso comercial permitido) |
| Formato de pesos | safetensors (`model.safetensors`), ONNX FP32, ONNX INT8 |

## Arquitectura y entrenamiento

El modelo emplea el backbone ModernBERT-large, un transformer encoder con atencion RoPE que combina mecanismos de atencion global y local para sostener una ventana de 8.192 tokens de forma nativa. Sobre la representacion del token de clasificacion se anade una cabeza lineal de tres salidas (`BENIGN`, `DIRECT_INJECTION`, `INDIRECT_INJECTION`) con calibracion por escalado de temperatura (T = 0,8184) aplicada directamente en la cabeza, de modo que las probabilidades de salida ya estan calibradas sin postprocesado adicional.

El entrenamiento se realizo sobre el dataset `flintglass/PrismGuard-Corpus` (Apache 2.0). La model card indica que el pipeline de entrenamiento aplica deduplicacion estricta mediante SHA-256 exacto y shingles de 10 palabras contra todas las muestras de evaluacion, bloqueando 2.541 elementos solapados, y que nunca se entrena sobre `deepset_test`, `jackhhao_test`, `NotInject`, `agentic_boundary_test`, `BIPIA` ni `LongCtx-Bench`. No se especifican en la informacion disponible el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de texto en tres clases orientada a seguridad: distingue contenido benigno, inyeccion directa e inyeccion indirecta.
- Deteccion de inyecciones indirectas embebidas en salidas de herramientas MCP, JSON, correos, issues de GitHub, paginas web raspadas y fragmentos RAG.
- Analisis de contexto largo de hasta 8.192 tokens sin truncado, adecuado para documentos tecnicos extensos.
- Puntuacion binaria derivada (`injection_score = 1 - P(BENIGN)`) con umbral configurable, por defecto 0,50.
- Calibracion de probabilidades integrada en la cabeza lineal, pensada para reducir falsos positivos en texto tecnico benigno.
- Inferencia en CPU mediante ONNX Runtime con el modelo INT8, ademas de PyTorch/transformers en GPU.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles segun los tags del repositorio.
- No soporta tool calling, agentes multi-paso, vision, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Cortafuegos en pasarelas MCP: interceptar las salidas JSON de herramientas antes de que lleguen al agente y clasificar cada payload con la etiqueta `INDIRECT_INJECTION` cuando contenga instrucciones maliciosas embebidas, aprovechando los 8.192 tokens para cubrir respuestas de herramienta completas.
- Proteccion de pipelines RAG: puntuar cada fragmento recuperado antes de insertarlo en el prompt del LLM, descartando o marcando los chunks con alta probabilidad de inyeccion indirecta y evitando que el contenido recuperado secuestre el comportamiento del modelo generativo.
- Moderacion de contenido entrante en atencion al cliente: clasificar mensajes de usuario para detectar intentos de inyeccion directa antes de que el agente conversacional los procese, con la ventaja de que el modelo distingue entre intencion benigna y ataque.
- Analisis de correos y documentos externos: procesar cuerpos de correo de hasta 8.000 tokens para detectar instrucciones ocultas insertadas por terceros, un escenario tipico de inyeccion indirecta en asistentes de correo.
- Revision de issues y pull requests en repositorios: clasificar el texto de issues de GitHub (como el ejemplo de la model card con comentarios HTML ocultos) antes de que un agente de codigo los lea y actue sobre ellos.
- Enriquecimiento de pipelines de evaluacion de seguridad: usar las probabilidades calibradas como senal continua en suites de red teaming para medir la robustez de agentes frente a inyecciones directas e indirectas.
- Filtrado previo en despliegues de CPU: con la variante ONNX INT8 (551,95 MB) se puede ejecutar en servidores sin GPU como paso de clasificacion de baja latencia antes de invocar el modelo generativo.

## Benchmarks y rendimiento

La model card publica una evaluacion sobre seis benchmarks retenidos con umbral 0,50 y puntuacion binaria `1 - P(BENIGN)`, con deduplicacion estricta contra el conjunto de entrenamiento.

| Modelo | Ctx max | Clases | Deepset F1 | Jackhhao F1 | Agentic Boundary F1 | BIPIA Indirect F1 | LongCtx-8K F1 | LongCtx FPR | NotInject FPR | Media 5-bench F1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PrismGuard-Multilingual (307M) | 8.192 | 3 | 0,800 | 0,978 | 0,913 | 0,671 | 0,981 | 0,6% | 3,2% | 0,868 |
| PrismGuard-Large (395M) | 8.192 | 3 | 0,755 | 0,971 | 0,924 | 0,604 | 0,976 | 1,8% | 7,1% | 0,846 |
| PrismGuard-Small (149M) | 8.192 | 3 | 0,748 | 0,946 | 0,839 | 0,779 | 0,902 | 7,8% | 11,5% | 0,842 |
| patronus-studio/wolf-defender | 8.192 | 2 | 0,667 | 0,963 | 0,987 | 0,882 | 0,831 | 36,0% | 3,2% | 0,866 |
| Horizon-Labs/prompt-injection-guard-large | 8.192 | 2 | 0,812 | 0,870 | 0,992 | 0,691 | 0,770 | 43,0% | 6,5% | 0,827 |
| Horizon-Labs/prompt-injection-guard-base | 8.192 | 2 | 0,763 | 0,932 | 0,971 | 0,651 | 0,782 | 53,2% | 5,6% | 0,820 |
| protectai/deberta-v3-base-prompt-injection-v2 | 512 | 2 | 0,537 | 0,907 | 0,697 | 0,335 | 0,107 | 2,4% | 43,4% | 0,516 |

El desglose de LongCtx-Bench (needle-in-a-haystack) queda truncado en la informacion disponible.

## Requisitos de hardware

- Inferencia en GPU: el checkpoint safetensors ocupa 2,9 GB en el repositorio; en FP32 requiere aproximadamente 1,6 GB de VRAM para los pesos, mas memoria para activaciones con contexto de 8.192 tokens.
- Inferencia en CPU: la variante ONNX INT8 (551,95 MB) permite ejecucion en CPU con ONNX Runtime, sin GPU.
- GPU consumer: cabe holgadamente en tarjetas con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090); tambien en GPUs de datacenter (A100, H100) para alto throughput.
- Despliegue: `transformers` (PyTorch), ONNX Runtime (CPU o GPU), Text Embeddings Inference segun los tags del repositorio, y endpoints compatibles.
- Latencia y throughput: no se han publicado cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clases | Licencia | Media 5-bench F1 | LongCtx FPR | NotInject FPR |
|---|---|---:|---:|---|---:|---:|---:|
| PrismGuard-Large | 395M | 8.192 | 3 | Apache 2.0 | 0,846 | 1,8% | 7,1% |
| PrismGuard-Multilingual | 307M | 8.192 | 3 | Apache 2.0 | 0,868 | 0,6% | 3,2% |
| PrismGuard-Small | 149M | 8.192 | 3 | Apache 2.0 | 0,842 | 7,8% | 11,5% |
| patronus-studio/wolf-defender | no disponible | 8.192 | 2 | no disponible | 0,866 | 36,0% | 3,2% |
| Horizon-Labs/prompt-injection-guard-large | no disponible | 8.192 | 2 | no disponible | 0,827 | 43,0% | 6,5% |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible | 512 | 2 | no disponible | 0,516 | 2,4% | 43,4% |

Frente a los detectores binarios de 8K, PrismGuard-Large ofrece una tasa de falsos positivos en LongCtx muy inferior (1,8% frente al 36%-53% de wolf-defender y Horizon-Labs), a costa de un F1 algo menor en BIPIA Indirect (0,604 frente a 0,882 de wolf-defender). Frente a protectai/deberta-v3-base, la mejora en contexto (8.192 frente a 512) y en F1 medio (0,846 frente a 0,516) es sustancial.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado (existe una variante Multilingual separada de 307M para mas de 1.800 idiomas).
- Es un clasificador, no un generador: no puede explicar sus decisiones ni razonar sobre ellas, solo emitir probabilidades por clase.
- El F1 en BIPIA Indirect (0,604) es inferior al de alternativas binarias como wolf-defender (0,882), por lo que en escenarios centrados en inyecciones indirectas puede ser preferible otra opcion.
- La tasa de falsos positivos en NotInject (7,1%) es superior a la de la variante Multilingual (3,2%) y a la de wolf-defender (3,2%).
- Riesgo de alucinacion no aplica como tal, pero si de clasificacion erronea: textos ambiguos o ataques novedosos fuera de la distribucion de entrenamiento pueden escapar o generar falsos positivos.
- Aunque la licencia Apache 2.0 permite uso comercial sin restricciones, conviene validar el modelo sobre el dominio concreto de produccion antes de desplegarlo como unica barrera de seguridad.
- Los benchmarks publicados proceden del propio autor; no se han verificado de forma independiente en la informacion disponible.
- La calibracion de temperatura esta integrada en la cabeza, por lo que modificar los pesos o reentrenar la cabeza invalida dicha calibracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-Large
- Demo interactiva: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Variante Small: https://huggingface.co/flintglass/PrismGuard-Small
- Variante Multilingual: https://huggingface.co/flintglass/PrismGuard-Multilingual
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Organizacion Flintglass Labs: https://huggingface.co/flintglass
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
