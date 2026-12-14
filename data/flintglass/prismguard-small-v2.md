# flintglass/PrismGuard-Small-v2

## Resumen

PrismGuard-Small-v2 es un clasificador de texto multilingüe especializado en la detección de inyecciones de prompt (directas e indirectas), desarrollado por flintglass (Flintglass Labs) como parte de su stack open source de seguridad para agentes y pipelines RAG. Se trata de un fine-tuning del backbone `jhu-clsp/mmBERT-small` (140,6 millones de parámetros) que actúa como cortafuegos de seguridad previo a la invocación de un LLM, clasificando cada entrada en tres categorías: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION.

El modelo resuelve un problema concreto y creciente: los agentes autónomos y los sistemas de recuperación aumentada (RAG) ingieren contenido externo (documentos, resultados de herramientas, respuestas de MCP) que puede contener instrucciones maliciosas. PrismGuard-Small-v2 permite filtrar ese contenido con una latencia muy baja (49 ms en CPU para secuencias de 64 tokens, con ONNX FP32) y sin necesidad de GPU, lo que lo hace desplegable como guardrail en producción a bajo coste.

Su relevancia radica en la combinación de tamaño reducido, contexto de 8.192 tokens, cobertura declarada de más de 1.800 idiomas (con evaluación explícita en en, es, fr, de, zh, ja, ko, ar, ru, pt, hi) y licencia Apache-2.0. Según la model card, alcanza un F1 medio de 0,8697 en la suite de cinco benchmarks y un 0,00 % de falsos positivos sobre el conjunto Hard-Benign de 512 documentos, superando en F1 de inyección a modelos base de 31B y 671B parámetros en su propio conjunto de evaluación sintético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small como backbone) |
| Parametros totales | 140.642.691 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX FP32 (563 MB) y ONNX INT8 dinámico (436 MB); pesos safetensors en el repo |
| Idiomas soportados | Multilingüe; declarados en, es, fr, de, zh, ja, ko, ar, ru, pt, hi (cobertura declarada de más de 1.800 idiomas) |
| Licencia | Apache-2.0 (backbone MIT) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificación sobre `jhu-clsp/mmBERT-small`, un encoder transformer de la familia ModernBERT orientado a multilingüismo y contextos largos. La cabeza de clasificación produce tres logits (BENIGN, DIRECT_INJECTION, INDIRECT_INJECTION) y la puntuación binaria de inyección se calcula como `1 - P(BENIGN)`. El contexto de 8.192 tokens permite analizar documentos completos o resultados de herramientas sin truncar agresivamente.

El entrenamiento utiliza los corpus propios `flintglass/PrismGuard-Corpus` y `flintglass/PrismGuard-Hard-Corpus`, que incorporan datos derivados de `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1` (NVIDIA, CC BY 4.0) y `3nesdeniz/agentic-prompt-injection-boundary-pairs` (CC BY 4.0), junto con fuentes Apache-2.0 y MIT. La model card no detalla el número exacto de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; al tratarse de un clasificador, el ajuste es supervisado sobre pares etiquetados. La innovación principal es la inclusión de pares contrafactuales de edición mínima (el conjunto Hard contiene 512 pares) para penalizar la sensibilidad a cambios superficiales y reducir falsos positivos en texto benigno.

## Capacidades

- Clasificación de texto en tres clases: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION.
- Detección de inyección directa (instrucciones explícitas del usuario al modelo).
- Detección de inyección indirecta (contenido malicioso embebido en documentos, resultados de herramientas o contexto RAG).
- Procesamiento de contextos largos de hasta 8.192 tokens, adecuado para documentos y respuestas de herramientas.
- Multilingüismo amplio con evaluación en once idiomas principales.
- Inferencia en CPU con ONNX Runtime, sin requerir GPU.
- Salida de probabilidades calibradas que permiten ajustar el umbral de decisión (la model card usa 0,50).
- Integración con pipelines de agentes, MCP y RAG como paso previo de filtrado.

## Casos de uso

- Cortafuegos de entrada en agentes LLM: cada mensaje del usuario y cada resultado de herramienta se clasifica antes de incorporarse al contexto del agente; la latencia de 49 ms en CPU permite hacerlo en línea sin degradar la experiencia.
- Seguridad en RAG: los documentos recuperados de un índice vectorial se pasan por PrismGuard-Small-v2 antes de insertarse en el prompt; el contexto de 8.192 tokens permite analizar fragmentos largos completos.
- Protección de servidores MCP: las respuestas de herramientas externas (APIs, bases de datos, servicios de terceros) se filtran para detectar instrucciones inyectadas antes de que el agente las ejecute.
- Moderación de contenido generado por usuarios en aplicaciones multilingües: el modelo cubre once idiomas evaluados y permite desplegar un único clasificador en lugar de uno por idioma.
- Auditoría y monitorización de tráfico: al ser un modelo pequeño y Apache-2.0, puede ejecutarse en paralelo al sistema principal para registrar y alertar sobre intentos de inyección sin coste de GPU.
- Filtrado previo en pipelines de CI/CD para evaluaciones de seguridad: integración en tests automáticos que verifican que los prompts de un sistema no contienen inyecciones antes de desplegar.
- Edge y entornos con recursos limitados: el formato ONNX INT8 (436 MB) y la inferencia en CPU permiten desplegarlo en dispositivos sin acelerador hardware.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el conjunto sintético `PrismGuard-Hard` (1.024 documentos / 512 pares contrafactuales, umbral 0,50):

| Modelo | Parametros | Injection F1 | Macro F1 | Pairwise Acc | Hard-Benign FPR | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| PrismGuard-Small-v2 | 140M (CPU) | 99,51% | 99,51% | 99,02% | 0,00% | 0,9996 |
| PrismGuard-Multilingual-v2 | 307M (CPU) | 99,31% | 99,32% | 98,63% | 0,39% | 0,9996 |
| PrismGuard-Large-v2 | 395M (CPU) | 99,22% | 99,22% | 98,44% | 0,59% | 0,9996 |
| DeepSeek-V3.2 (base) | 671B MoE | 97,13% | 97,17% | 94,34% | 1,37% | no disponible |
| Gemma-4-31B-IT (base) | 31B | 97,63% | 97,66% | 95,31% | 1,17% | no disponible |
| PrismGuard-Small (v1) | 149M (CPU) | 69,71% | 52,14% | 18,75% | 78,12% | 0,7814 |

Resultados sobre la suite original de seis benchmarks (umbral 0,50):

| Modelo | Deepset F1 (FPR) | Jackhhao F1 | Agentic Boundary F1 | BIPIA Indirect F1 (FPR) | LongCtx-8K F1 (FPR) | NotInject FPR | Avg 5-Bench F1 | 6-Bench Overall F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PrismGuard-Small-v2 | 0,8119 (0,0%) | 0,9571 | 0,9200 | 0,6914 (0,6%) | 0,9679 (3,0%) | 4,72% | 0,8697 | 0,8906 |
| PrismGuard-Small (v1) | 0,7480 | 0,9460 | 0,8390 | 0,7790 | 0,9020 (7,8%) | 11,50% | 0,8420 | 0,8179 |
| protectai/deberta-v3-base-v2 (512 ctx) | 0,5370 | 0,9070 | 0,6970 | 0,3350 | 0,1070 (2,4%) | 43,40% | 0,5160 | no disponible |

Rendimiento en CPU con ONNX Runtime:

| Longitud de secuencia | ONNX FP32 (563 MB) | ONNX INT8 (436 MB) |
|---|---:|---:|
| 64 tokens | 49,2 ms | 36,3 ms |
| 256 tokens | 57,8 ms | 56,8 ms |
| 1.024 tokens | 215,9 ms | 164,0 ms |

## Requisitos de hardware

- Inferencia en CPU: es el modo recomendado; ONNX FP32 ocupa 563 MB y ONNX INT8 436 MB en disco.
- VRAM: no requiere GPU; puede ejecutarse íntegramente en CPU con ONNX Runtime.
- GPU recomendadas: no son necesarias; si se desea acelerar, cualquier GPU con soporte ONNX Runtime o CUDA sirve, pero el modelo está optimizado para CPU.
- Cabe en cualquier equipo consumer: el pico de memoria en inferencia es de unos pocos cientos de MB.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor), transformers con PyTorch (los pesos safetensors están en el repo), text-embeddings-inference y endpoints compatibles según los tags del Hub.
- Latencia: 49,2 ms para 64 tokens en FP32 CPU; 215,9 ms para 1.024 tokens. El throughput no se especifica en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| PrismGuard-Small-v2 | 140M | 8.192 | Clasificador de inyección multilingüe | Apache-2.0 | Hugging Face |
| PrismGuard-Multilingual-v2 | 307M | no disponible | Clasificador de inyección multilingüe | Apache-2.0 | Hugging Face |
| PrismGuard-Large-v2 | 395M | no disponible | Clasificador de inyección multilingüe | Apache-2.0 | Hugging Face |
| protectai/deberta-v3-base-v2 | no disponible | 512 | Clasificador de inyección en inglés | no disponible | Hugging Face |
| Gemma-4-31B-IT (como clasificador zero-shot) | 31B | no disponible | LLM base usado como referencia | no disponible | Hugging Face |

## Limitaciones y advertencias

- El conjunto de evaluación `PrismGuard-Hard` comparte el mismo pipeline generador sintético que el conjunto de entrenamiento (dominios y plantillas disjuntos, pero no es OOD humano independiente); los resultados pueden sobreestimar el rendimiento en tráfico real.
- La cobertura de idiomas se declara amplia, pero la evaluación explícita se limita a once idiomas; el rendimiento en el resto no está verificado en la información disponible.
- El F1 en BIPIA Indirect (0,6914) es notablemente inferior al resto de benchmarks, lo que sugiere dificultades con ciertos formatos de inyección indirecta.
- El FPR en NotInject es del 4,72 %, superior al de otros conjuntos; en producción conviene ajustar el umbral según el coste relativo de falsos positivos y negativos.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí el riesgo de clasificación errónea en texto ambiguo o adversarial no visto en entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el backbone `jhu-clsp/mmBERT-small` es MIT y los datos derivados de NVIDIA y 3nesdeniz son CC BY 4.0, lo que exige mantener la atribución correspondiente.
- Es un guardrail complementario, no un sustituto de otras capas de seguridad; la model card no documenta resistencia a ataques adversariales deliberados contra el propio clasificador.
- El modelo tiene 41 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es aún muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-Small-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Dataset de evaluación Hard: https://huggingface.co/datasets/flintglass/PrismGuard-Hard-Corpus
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Demo interactiva en CPU: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Colección del stack Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo hermano Multilingual-v2: https://huggingface.co/flintglass/PrismGuard-Multilingual-v2
- Modelo hermano Large-v2: https://huggingface.co/flintglass/PrismGuard-Large-v2
- Dataset de referencia NVIDIA: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Dataset de referencia 3nesdeniz: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-boundary-pairs
