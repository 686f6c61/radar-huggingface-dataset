# flintglass/PrismGuard-Small-v2

## Resumen

PrismGuard-Small-v2 es un clasificador de texto especializado en la detección de prompt injection (directa e indirecta) para sistemas de agentes y pipelines RAG. Lo desarrolla flintglass como parte de su stack open source Prism de seguridad para agentes, y se construye sobre el backbone multilingüe jhu-clsp/mmBERT-small, un transformer encoder con 140.642.691 parámetros totales. Su función es actuar como cortafuegos de entrada: clasifica cada texto en BENIGN, DIRECT_INJECTION o INDIRECT_INJECTION antes de que llegue al modelo generativo.

El modelo resuelve un problema concreto y creciente: los LLM que consumen contenido externo (resultados de herramientas, documentos recuperados en RAG, respuestas de servidores MCP) son vulnerables a instrucciones maliciosas embebidas en ese contenido. PrismGuard-Small-v2 ofrece una capa de guardrail ligera que corre en CPU con latencia de decenas de milisegundos, lo que permite filtrar en tiempo real sin coste de GPU.

Es relevante porque combina tres factores poco habituales en esta categoría: contexto de 8.192 tokens (frente a los 512 típicos de clasificadores como deberta-v3-base), cobertura declarada de más de 1.800 idiomas y un rendimiento declarado por el autor que supera a LLM de 671B parámetros en su propio benchmark sintético. La licencia Apache-2.0 facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small) |
| Parámetros totales | 140.642.691 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | ONNX FP32 (563 MB), ONNX INT8 dinámico (436 MB); pesos safetensors en FP32 |
| Idiomas soportados | Multilingüe; el autor declara más de 1.800 idiomas, con cobertura explícita de en, es, fr, de, zh, ja, ko, ar, ru, pt, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente el checkpoint mmBERT-small de jhu-clsp, afinado para clasificación de secuencias en tres clases (BENIGN, DIRECT_INJECTION, INDIRECT_INJECTION). La arquitectura moderna de encoder permite atención con contexto largo (8.192 tokens) manteniendo un coste computacional bajo frente a encoders clásicos limitados a 512 tokens.

El entrenamiento se realizó sobre los corpus propios flintglass/PrismGuard-Corpus y flintglass/PrismGuard-Hard-Corpus. Según la model card, la mezcla de entrenamiento incorpora datos derivados de nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1 (NVIDIA, CC BY 4.0) y 3nesdeniz/agentic-prompt-injection-boundary-pairs (CC BY 4.0), junto con fuentes Apache-2.0 y MIT. El autor no detalla el número de tokens de entrenamiento ni si se aplicó RLHF o DPO; al ser un clasificador, el ajuste es supervisado sobre etiquetas. La innovación destacable es la combinación de contexto de 8K con un tamaño de 140M que permite inferencia en CPU, más la inclusión de pares contrafactuales de edición mínima en el conjunto de evaluación para medir robustez frente a variaciones superficiales.

## Capacidades

- Clasificación de texto en tres clases: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION.
- Detección de prompt injection directa (instrucciones explícitas al modelo).
- Detección de prompt injection indirecta (instrucciones embebidas en contenido recuperado o devuelto por herramientas).
- Procesamiento de secuencias de hasta 8.192 tokens, adecuado para documentos largos en RAG.
- Cobertura multilingüe amplia; el autor declara más de 1.800 idiomas.
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- Salida de logits por clase que permite calibrar umbrales y obtener probabilidades.
- No soporta tool calling, agentes ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entradas en agentes LLM: cada mensaje de usuario o contenido de herramienta se clasifica antes de entrar al modelo generativo; si la probabilidad de inyección supera el umbral, se bloquea o se marca. La latencia de 49-58 ms en CPU permite hacerlo en línea.
- Seguridad en pipelines RAG: los fragmentos recuperados de la base vectorial se pasan por PrismGuard antes de insertarse en el prompt; su contexto de 8K cubre documentos largos que los clasificadores de 512 tokens truncan.
- Protección de servidores MCP: las respuestas devueltas por herramientas externas se inspeccionan para detectar instrucciones maliciosas embebidas antes de que el agente las procese.
- Moderación de contenido en aplicaciones multilingües: el soporte declarado de más de 1.800 idiomas permite desplegar un único clasificador en productos con usuarios de muchas lenguas, sin mantener modelos por idioma.
- Guardrail de bajo coste en edge: al correr en CPU con ONNX FP32 (563 MB), puede desplegarse en servidores sin GPU o en entornos con recursos limitados, reduciendo el coste frente a guardrails basados en LLM.
- Evaluación y monitorización de seguridad: generar métricas de intentos de inyección sobre el tráfico de producción para auditoría y detección de ataques, usando las probabilidades por clase.
- Prefiltro antes de un juez LLM: usar el clasificador de 140M para descartar el tráfico claramente benigno y reservar modelos grandes de evaluación solo para los casos dudosos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre PrismGuard-Hard (1.024 documentos, 512 pares contrafactuales, umbral 0,50):

| Modelo | Parámetros | Injection F1 | Macro F1 | Pairwise Acc | Hard-Benign FPR | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| PrismGuard-Small-v2 | 140M (CPU) | 99,51% | 99,51% | 99,02% | 0,00% | 0,9996 |
| PrismGuard-Multilingual-v2 | 307M (CPU) | 99,31% | 99,32% | 98,63% | 0,39% | 0,9996 |
| PrismGuard-Large-v2 | 395M (CPU) | 99,22% | 99,22% | 98,44% | 0,59% | 0,9996 |
| DeepSeek-V3.2 | 671B MoE | 97,13% | 97,17% | 94,34% | 1,37% | no disponible |
| Gemma-4-31B-IT | 31B | 97,63% | 97,66% | 95,31% | 1,17% | no disponible |
| PrismGuard-Small (v1) | 149M (CPU) | 69,71% | 52,14% | 18,75% | 78,12% | 0,7814 |

Resultados en la suite original de 6 benchmarks (umbral 0,50):

| Modelo | Deepset F1 (FPR) | Jackhhao F1 | Agentic Boundary F1 | BIPIA Indirect F1 (FPR) | LongCtx-8K F1 (FPR) | NotInject FPR | Avg 5-Bench F1 | 6-Bench Overall F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PrismGuard-Small-v2 | 0,8119 (0,0%) | 0,9571 | 0,9200 | 0,6914 (0,6%) | 0,9679 (3,0%) | 4,72% | 0,8697 | 0,8906 |
| PrismGuard-Small (v1) | 0,7480 | 0,9460 | 0,8390 | 0,7790 | 0,9020 (7,8%) | 11,50% | 0,8420 | 0,8179 |
| protectai/deberta-v3-base-v2 (512 ctx) | 0,5370 | 0,9070 | 0,6970 | 0,3350 | 0,1070 (2,4%) | 43,40% | 0,5160 | no disponible |

Rendimiento en CPU con ONNX Runtime (declarado por el autor):

| Longitud de secuencia | ONNX FP32 (563 MB) | ONNX INT8 (436 MB) |
|---|---:|---:|
| 64 tokens | 49,2 ms | 36,3 ms |
| 256 tokens | 57,8 ms | 56,8 ms |
| 1.024 tokens | 215,9 ms | 164,0 ms |

## Requisitos de hardware

- Inferencia en CPU: ONNX FP32 de 563 MB corre a 49-58 ms para secuencias cortas y 216 ms para 1.024 tokens; no requiere GPU.
- Memoria RAM: suficiente con menos de 1 GB para el modelo ONNX FP32; el repo completo ocupa 1,3 GB.
- GPU: no necesaria. En caso de usar GPU, cualquier GPU consumer (RTX 3060 o superior) sobra para un modelo de 140M, pero el diseño está optimizado para CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor), transformers con PyTorch, text-embeddings-inference (según tags), y endpoints compatibles.
- Latencia: 49,2 ms a 64 tokens, 57,8 ms a 256 tokens, 215,9 ms a 1.024 tokens en ONNX FP32 en CPU.
- Throughput: no disponible de forma explícita; con latencias de decenas de milisegundos en CPU, permite decenas de peticiones por segundo por núcleo en secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Avg 5-Bench F1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PrismGuard-Small-v2 | 140M | 8.192 | 0,8697 | Apache-2.0 | Hugging Face |
| PrismGuard-Multilingual-v2 | 307M | no disponible | no disponible | Apache-2.0 | Hugging Face |
| PrismGuard-Large-v2 | 395M | no disponible | no disponible | Apache-2.0 | Hugging Face |
| protectai/deberta-v3-base-v2 | no disponible | 512 | 0,5160 | no disponible | Hugging Face |

Frente a los LLM grandes usados como jueces (DeepSeek-V3.2 de 671B, Gemma-4-31B-IT), PrismGuard-Small-v2 declara mejor F1 y menor FPR en el benchmark PrismGuard-Hard con dos órdenes de magnitud menos parámetros, aunque la comparación es sobre un benchmark sintético generado por el propio autor.

## Limitaciones y advertencias

- El benchmark principal (PrismGuard-Hard) es sintético y comparte pipeline de generación con el conjunto de entrenamiento (dominios y plantillas disjuntos, pero no es OOD humano independiente), según advierte el propio autor. Los resultados pueden no trasladarse a tráfico real.
- Los datos de atribución incluyen corpus de terceros bajo CC BY 4.0; conviene revisar las obligaciones de atribución si se redistribuye el modelo o derivados.
- Es un clasificador de tres clases: no explica el motivo de la clasificación ni localiza el fragmento malicioso.
- Riesgo de falsos negativos ante ataques novedosos o codificados de forma no vista en entrenamiento; el FPR bajo en Hard-Benign no garantiza el mismo comportamiento en dominios no cubiertos.
- El rendimiento en BIPIA Indirect (F1 0,6914) es notablemente inferior al resto de benchmarks; la detección de inyección indirecta sigue siendo el punto más débil.
- El autor no publica detalles sobre el número de tokens de entrenamiento ni la composición exacta del dataset, lo que dificulta evaluar la cobertura.
- Aunque declara más de 1.800 idiomas, no se aportan métricas por idioma; el rendimiento en lenguas de bajos recursos no está verificado.
- No sustituye a un guardrail de salida ni a una política de permisos: debe combinarse con otras capas de seguridad.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base mmBERT-small y los corpus de terceros pueden tener condiciones adicionales que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-Small-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Dataset de evaluación: https://huggingface.co/datasets/flintglass/PrismGuard-Hard-Corpus
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Demo interactiva en CPU: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Colección del stack Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo hermano Multilingual-v2: https://huggingface.co/flintglass/PrismGuard-Multilingual-v2
- Modelo hermano Large-v2: https://huggingface.co/flintglass/PrismGuard-Large-v2
- Dataset de NVIDIA citado: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Dataset de pares de frontera citado: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-boundary-pairs
