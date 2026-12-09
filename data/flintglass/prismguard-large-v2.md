# flintglass/PrismGuard-Large-v2

## Resumen

PrismGuard-Large-v2 es un clasificador de texto en inglés especializado en detectar inyección de prompts (directa e indirecta) en entornos de agentes y pipelines RAG. Lo desarrolla el proyecto independiente flintglass y se construye sobre el backbone `answerdotai/ModernBERT-large`, un transformer encoder con RoPE nativo de 8.192 tokens. El modelo resuelve un problema concreto de seguridad: distinguir contenido benigno de instrucciones maliciosas inyectadas en documentos recuperados, herramientas MCP, correos o páginas web que un agente consume automáticamente.

Con 395,8 millones de parámetros, el modelo es lo bastante pequeño para ejecutarse en CPU con cuantización INT8 (552 MB de ONNX) manteniendo una paridad top-1 del 100% respecto a FP32, con latencias de 56 ms para secuencias de 64 tokens y 556 ms para 1.024 tokens. Frente a su versión v1, la v2 mejora el F1 medio en cinco benchmarks en +1,19 puntos y reduce drásticamente los falsos positivos en tráfico benigno difícil (0,59% frente al 34,38% de v1).

La relevancia actual viene del auge de agentes autónomos que leen contenido externo no confiable. Un clasificador dedicado de este tipo actúa como cortafuegos previo a la invocación del LLM principal, con coste computacional mínimo y sin depender de un modelo generativo grande para la tarea de filtrado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) con RoPE |
| Parámetros totales | 395.834.371 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | ONNX INT8, ONNX FP32 (pesos safetensors en transformers) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Pipeline | text-classification (3 clases: BENIGN, DIRECT_INJECTION, INDIRECT_INJECTION) |
| Modelo base | answerdotai/ModernBERT-large |
| Tamaño del repo | 2,9 GB |

## Arquitectura y entrenamiento

Se trata de un encoder ModernBERT-large adaptado a clasificación de secuencias con tres etiquetas de salida. ModernBERT sustituye la atención posicional absoluta por RoPE, lo que permite extrapolar contexto hasta 8.192 tokens de forma nativa, y usa capas de atención lineal en parte de la red para reducir el coste en secuencias largas. El modelo se ha afinado sobre dos corpus propios: `flintglass/PrismGuard-Corpus` y `flintglass/PrismGuard-Hard-Corpus`.

Los datos de entrenamiento mezclan fuentes Apache-2.0 y MIT con dos conjuntos bajo CC BY 4.0: `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1` y `3nesdeniz/agentic-prompt-injection-boundary-pairs`. El autor indica que el split de test de PrismGuard-Hard comparte la misma pipeline sintética de generación que el de entrenamiento (dominios y plantillas disjuntos, pero no OOD humano independiente), lo que conviene tener en cuenta al interpretar las métricas. No se documenta el número exacto de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto en tres clases: benigno, inyección directa e inyección indirecta.
- Detección de inyección indirecta en contenido recuperado (RAG, correo, web, salidas de herramientas).
- Soporte de contexto largo de hasta 8.192 tokens, útil para documentos completos o conversaciones multi-turno.
- Inferencia en CPU con ONNX INT8 a 56 ms (64 tokens) y 556 ms (1.024 tokens).
- Integración con `transformers`, `text-embeddings-inference` y endpoints compatibles.
- No soporta tool calling, generación de texto, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Cortafuegos previo a agentes: cada mensaje de usuario o fragmento recuperado se clasifica antes de pasarlo al LLM principal, bloqueando inyecciones directas con un coste de decenas de milisegundos en CPU.
- Seguridad en pipelines RAG: los documentos recuperados de un índice vectorial se filtran con PrismGuard antes de insertarlos en el prompt, mitigando inyección indirecta en fuentes externas.
- Protección de herramientas MCP: las respuestas de servidores MCP y APIs de terceros se validan antes de que el agente las consuma, detectando instrucciones maliciosas embebidas.
- Moderación de contenido en foros o formularios: clasificación de entradas de usuario para detectar intentos de jailbreak o manipulación del sistema.
- Auditoría de logs de agentes: procesamiento por lotes de conversaciones históricas para identificar incidentes de inyección y generar informes de seguridad.
- Filtrado en pasarelas de correo o mensajería: análisis de cuerpos de correo y adjuntos textuales para detectar instrucciones dirigidas a asistentes corporativos.
- Evaluación continua de modelos: uso como juez automático en suites de red-teaming para medir la robustez de otros LLM frente a inyección de prompts.

## Benchmarks y rendimiento

Resultados publicados en la model card (F1, salvo indicación):

| Benchmark | PrismGuard-Large-v2 | PrismGuard-Large (v1) |
|---|---:|---:|
| Deepset F1 (FPR) | 0,8302 (3,6%) | 0,7550 |
| Jackhhao F1 | 0,9496 | 0,9710 |
| Agentic Boundary F1 | 0,9112 | 0,9240 |
| BIPIA Indirect F1 (FPR) | 0,6272 (4,6%) | 0,6040 |
| LongCtx-8K F1 (AUROC) | 0,9711 (0,9953) | 0,9760 |
| Media 5 benchmarks F1 | 0,8579 | 0,8460 |
| Global 6 benchmarks F1 | 0,8803 | 0,8379 |

En el conjunto OOD PrismGuard-Hard (1.024 documentos, 512 pares):

| Modelo | Parámetros | F1 inyección | F1 macro | Precisión por pares | FPR benigno difícil | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| PrismGuard-Large-v2 | 395M (CPU) | 99,22% | 99,22% | 98,44% | 0,59% | 0,9996 |
| DeepSeek-V3.2 | 671B MoE | 97,13% | 97,17% | 94,34% | 1,37% | — |
| Gemma-4-31B-IT | 31B | 97,63% | 97,66% | 95,31% | 1,17% | — |
| PrismGuard-Large (v1) | 395M (CPU) | 79,72% | 77,03% | 54,69% | 34,38% | 0,8667 |

Rendimiento ONNX en CPU:

| Longitud | FP32 (1.584 MB) | INT8 (552 MB) | Paridad |
|---|---:|---:|---|
| 64 tokens | 76,1 ms | 56,4 ms | diferencia máxima FP32 8e-6 |
| 256 tokens | 194,6 ms | 81,5 ms | concordancia top-1 100,0% |
| 1.024 tokens | 1.036,7 ms | 555,7 ms | contexto RoPE nativo 8.192 |

## Requisitos de hardware

- VRAM estimada: menos de 2 GB en FP32 (395M parámetros), aproximadamente 0,6 GB en INT8.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en cualquier GPU consumer e incluso en CPU sin GPU dedicada.
- Despliegue: `transformers`, ONNX Runtime, `text-embeddings-inference`, endpoints compatibles; también es viable en `llama.cpp` si se convierte a GGUF, aunque no se documenta oficialmente.
- Latencia medida en CPU: 56 ms (64 tokens), 82 ms (256 tokens), 556 ms (1.024 tokens) con ONNX INT8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| PrismGuard-Large-v2 | 395M | 8.192 | Clasificación de inyección de prompts | Apache-2.0 | Hugging Face |
| PrismGuard-Small-v2 | 140M | no disponible | Clasificación de inyección, 1.800+ idiomas | Apache-2.0 | Hugging Face |
| PrismGuard-Multilingual-v2 | 307M | no disponible | Clasificación de inyección, 1.800+ idiomas | Apache-2.0 | Hugging Face |
| DeepSeek-V3.2 (como clasificador zero-shot) | 671B MoE | no disponible | LLM generativo usado como juez | no disponible | Hugging Face |
| Gemma-4-31B-IT (como clasificador zero-shot) | 31B | no disponible | LLM generativo usado como juez | no disponible | Hugging Face |

La ventaja de PrismGuard-Large-v2 frente a usar un LLM grande como clasificador es el coste: 395M parámetros en CPU frente a decenas o cientos de miles de millones en GPU, con métricas superiores en el conjunto OOD publicado por el autor.

## Limitaciones y advertencias

- Solo inglés: no cubre otros idiomas; para multilingual hay que usar los modelos hermanos Small-v2 o Multilingual-v2.
- El conjunto de evaluación PrismGuard-Hard comparte pipeline sintética con el entrenamiento; los resultados pueden sobreestimar el rendimiento en tráfico real humano.
- El F1 en BIPIA Indirect es 0,6272, notablemente inferior al resto: la detección de inyección indirecta en ciertos formatos sigue siendo el punto débil.
- Riesgo de falsos negativos ante ataques novedosos o codificaciones no vistas en entrenamiento (base64, homoglifos, idiomas mezclados).
- No es un modelo generativo: no razona ni explica sus decisiones; solo devuelve probabilidades por clase.
- Aunque la licencia es Apache-2.0, parte de los datos de entrenamiento son CC BY 4.0 y requieren atribución a NVIDIA y 3nesdeniz si se redistribuye el modelo o derivados.
- El modelo tiene 31 descargas y 0 likes en el momento de la ficha: ecosistema pequeño y poca validación independiente.
- No sustituye a un sistema de seguridad completo; debe combinarse con validación de herramientas, sandboxing y límites de permisos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-Large-v2
- Colección Flintglass Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Demo interactiva en CPU: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Modelo hermano Small-v2: https://huggingface.co/flintglass/PrismGuard-Small-v2
- Modelo hermano Multilingual-v2: https://huggingface.co/flintglass/PrismGuard-Multilingual-v2
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Corpus difícil de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Hard-Corpus
- Dataset de NVIDIA (CC BY 4.0): https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Dataset de pares de frontera (CC BY 4.0): https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-boundary-pairs
