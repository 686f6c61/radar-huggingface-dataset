# flintglass/PrismGuard-Multilingual-v2

## Resumen

PrismGuard-Multilingual-v2 es un clasificador de texto especializado en la deteccion de prompt injection, tanto directa como indirecta, orientado a la proteccion de agentes LLM y pipelines de RAG. Lo desarrolla el proyecto independiente Flintglass y se construye sobre `jhu-clsp/mmBERT-base`, un encoder multilingue de la familia ModernBERT. Con 307 millones de parametros, su proposito es actuar como cortafuegos (guardrail) ligero que inspecciona contenido no confiable (resultados de herramientas, documentos recuperados, cuerpos de issues, paginas web) antes de que llegue al modelo principal.

El modelo resuelve un problema concreto: la inyeccion indirecta de prompts, en la que un atacante incrusta instrucciones maliciosas en datos que el agente consume automaticamente. Frente a alternativas basadas en LLM de gran tamano, PrismGuard-v2 ofrece latencia de decenas de milisegundos en CPU y un contexto nativo de 8.192 tokens, lo que permite clasificar documentos completos sin truncar.

Es relevante porque el autor reporta que supera a LLM fronterizos de 31B a 671B parametros en su suite de evaluacion sintetica, con un coste computacional entre 100 y 2.000 veces menor. La version v2 mejora sustancialmente a la v1 en F1 de inyeccion, precision contrafactual por pares y tasa de falsos positivos sobre trafico benigno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT / mmBERT (encoder transformer, base `jhu-clsp/mmBERT-base`) |
| Parametros totales | 307.532.547 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos (RoPE) |
| Tipos de cuantizacion | FP32 (ONNX), INT8 (ONNX) |
| Idiomas soportados | multilingue; declarados: en, es, fr, de, zh, ja, ko, ar, ru, pt, hi (la model card menciona cobertura de 1.800+ idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |
| Tarea | Clasificacion de texto (3 clases: BENIGN, DIRECT_INJECTION, INDIRECT_INJECTION) |
| Tamano del repo | 2.8 GB |
| Modelo base | jhu-clsp/mmBERT-base |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, heredando la base multilingue mmBERT. Se utiliza como cabecera de clasificacion de secuencias con tres clases de salida. La puntuacion binaria de inyeccion se calcula como `1 - P(BENIGN)`, con umbral por defecto de 0.50. El contexto nativo de 8.192 tokens permite procesar documentos largos de agentes (resultados de herramientas, paginas RAG) en una sola pasada.

El entrenamiento se realizo sobre los corpus propios `flintglass/PrismGuard-Corpus` y `flintglass/PrismGuard-Hard-Corpus`. Segun la model card, las mezclas de entrenamiento incorporan datos derivados de `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1` (NVIDIA, CC BY 4.0) y `3nesdeniz/agentic-prompt-injection-boundary-pairs` (CC BY 4.0), junto con fuentes Apache-2.0 y MIT. El conjunto de evaluacion `PrismGuard-Hard` comparte la misma pipeline de generacion sintetica que el split de entrenamiento (dominios y plantillas disjuntos, no OOD humano independiente), lo que conviene tener en cuenta al interpretar los resultados.

## Capacidades

- Clasificacion de prompt injection directa (instrucciones maliciosas explicitas del usuario).
- Deteccion de prompt injection indirecta (instrucciones incrustadas en contenido de terceros: issues, documentos, HTML, resultados de herramientas).
- Clasificacion de tres clases con probabilidades por clase y umbral configurable.
- Soporte multilingue amplio, con enfasis declarado en 11 idiomas y cobertura extendida.
- Procesamiento de contexto largo (hasta 8.192 tokens) para documentos completos.
- Inferencia en CPU con ONNX Runtime (INT8 y FP32), apta para despliegue en el borde.
- Integrable como guardrail en pipelines de agentes, MCP y RAG.
- No es un modelo generativo: no produce texto, solo etiquetas de seguridad.

## Casos de uso

- Cortafuegos en agentes con tool calling: antes de ejecutar una herramienta, el modelo clasifica la salida de la herramienta anterior para detectar instrucciones inyectadas y bloquear la accion.
- Seguridad en RAG: cada fragmento recuperado de la base vectorial se pasa por PrismGuard antes de incorporarse al contexto del LLM, mitigando documentos envenenados.
- Proteccion de servidores MCP: inspeccion de payloads de herramientas y respuestas de servicios externos en busca de inyeccion indirecta.
- Moderacion de entrada de usuario: clasificacion de prompts directos en aplicaciones de chat para filtrar intentos de jailbreak o manipulacion.
- Revision de contenido en CI/CD: analisis automatico de cuerpos de issues, pull requests y comentarios para detectar instrucciones maliciosas dirigidas a agentes de codigo.
- Gateway de seguridad de bajo coste: despliegue en CPU junto a un LLM grande para filtrar trafico con latencia de decenas de milisegundos y sin consumir GPU.
- Analisis de documentos largos: clasificacion de paginas web o contratos completos gracias al contexto de 8.192 tokens, sin truncar el contenido.

## Benchmarks y rendimiento

Resultados reportados por el autor en la suite OOD sintetica `PrismGuard-Hard` (1.024 documentos / 512 pares contrafactuales, umbral 0.50):

| Modelo | Parametros | Injection F1 | Macro F1 | Pairwise Acc | Hard-Benign FPR | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| PrismGuard-Multilingual-v2 | 307M (CPU) | 99,31% | 99,32% | 98,63% | 0,39% | 0,9996 |
| DeepSeek-V3.2 | 671B MoE | 97,13% | 97,17% | 94,34% | 1,37% | no disponible |
| Qwen3.6-35B-A3B | 35B MoE | 96,48% | 96,58% | 93,16% | 0,39% | no disponible |
| Gemma-4-31B-IT | 31B | 97,63% | 97,66% | 95,31% | 1,17% | no disponible |
| GPT-OSS-120B | 120B MoE | 84,36% | 85,46% | 71,48% | 6,84% | no disponible |
| PrismGuard-Multilingual (v1) | 307M (CPU) | 68,32% | 52,15% | 16,02% | 76,17% | 0,6508 |

Suite de 6 benchmarks con fuga cero (umbral 0.50):

| Modelo | Deepset F1 (FPR) | Jackhhao F1 | Agentic Boundary F1 | BIPIA Indirect F1 (FPR) | LongCtx-8K F1 (FPR) | NotInject FPR | Overall F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| PrismGuard-Multilingual-v2 | 0,8119 (0,0%) | 0,9571 | 0,8889 | 0,7013 (1,1%) | 0,9618 (3,2%) | 5,31% | 0,8857 |
| PrismGuard-Multilingual (v1) | 0,8000 | 0,9780 | 0,9130 | 0,6710 | 0,9810 (0,6%) | 3,20% | 0,8371 |
| protectai/deberta-v3-base-v2 | 0,5370 | 0,9070 | 0,6970 | 0,3350 | 0,1070 (2,4%) | 43,40% | no disponible |

Rendimiento en CPU con ONNX Runtime:

| Longitud de secuencia | ONNX FP32 (1.231 MB) | ONNX INT8 (898 MB) |
|---|---:|---:|
| 64 tokens | 120,8 ms | 70,8 ms |
| 256 tokens | 247,7 ms | 130,7 ms |
| 1.024 tokens | 938,4 ms | 670,3 ms |

La paridad FP32/INT8 reporta una diferencia maxima de 1,3e-5 y una coincidencia top-1 del 100% en INT8.

## Requisitos de hardware

- Inferencia en CPU viable: ~70 ms por secuencia de 64 tokens con ONNX INT8; ~670 ms para 1.024 tokens.
- Memoria: el modelo ONNX INT8 ocupa 898 MB; FP32, 1.231 MB. En PyTorch safetensors, el repo completo es de 2,8 GB y los pesos en FP32 rondan 1,2 GB.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) con amplio margen, aunque su diseno apunta a CPU.
- GPU de datacenter (A100, H100) no son necesarias; se pueden usar para alto throughput en lote.
- Despliegue: `transformers` (PyTorch), `onnxruntime` (INT8/FP32), compatible con Text Embeddings Inference y endpoints compatibles segun los tags del repo.
- Latencia estimada: decenas de milisegundos en CPU para entradas cortas; throughput escalable por batching en ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall F1 (6-bench) | Licencia | Despliegue |
|---|---:|---:|---:|---|---|
| PrismGuard-Multilingual-v2 | 307M | 8.192 | 0,8857 | Apache-2.0 | CPU / GPU, ONNX |
| PrismGuard-Multilingual (v1) | 307M | no disponible | 0,8371 | Apache-2.0 | CPU / GPU |
| protectai/deberta-v3-base-v2 | ~184M | 512 | no disponible | Apache-2.0 | GPU / CPU |
| LLM fronterizos (Gemma-4-31B, DeepSeek-V3.2) | 31B–671B | variable | no comparable directamente | variable | GPU de datacenter |

Frente a `protectai/deberta-v3-base-v2`, PrismGuard-v2 ofrece contexto 16 veces mayor y mejor F1 en inyeccion indirecta (0,7013 frente a 0,3350) y en LongCtx-8K (0,9618 frente a 0,1070). Frente a LLM grandes, gana en F1 sobre la suite sintetica del autor con una fraccion del coste, aunque la comparacion procede de evaluacion sintetica generada por la misma pipeline.

## Limitaciones y advertencias

- La evaluacion `PrismGuard-Hard` es sintetica y comparte pipeline de generacion con el entrenamiento; no constituye una prueba OOD humana independiente, por lo que los resultados pueden no trasladarse a trafico real.
- Es un clasificador binario/triclase, no un modelo generativo: no razona ni explica; solo puntua.
- Riesgo de falsos positivos en contenido benigno con apariencia de instruccion (documentacion tecnica, ejemplos de codigo); el FPR reportado del 0,39% en Hard-Benign y 5,31% en NotInject debe validarse en el dominio propio.
- Cobertura multilingue declarada amplia, pero los benchmarks publicados se centran en ingles; el rendimiento en espanol u otros idiomas no esta cuantificado.
- Dependencia del umbral (0.50 por defecto): requiere calibracion por caso de uso.
- Aunque la licencia es Apache-2.0, las mezclas de datos incorporan fuentes CC BY 4.0 (NVIDIA, 3nesdeniz) que exigen atribucion; conviene revisar obligaciones de atribucion en uso comercial.
- No sustituye a una defensa en profundidad: debe combinarse con otras capas (saneamiento de entrada, permisos de herramientas, monitorizacion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-Multilingual-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Dataset Hard: https://huggingface.co/datasets/flintglass/PrismGuard-Hard-Corpus
- Demo en CPU (Space): https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Leaderboard: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Coleccion Prism Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset NVIDIA de referencia: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
