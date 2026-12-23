# Nanthasit/sakthai-context-3b-merged-v4

## Resumen

SakThai Context 3B — Merged v4 es un modelo de generacion de texto de 3.000 millones de parametros especializado en tool calling y function calling, desarrollado por Nanthasit (House of Sak) como parte de la familia SakThai. Se construye como un merge de pesos completos (fp16) de Qwen/Qwen2.5-3B-Instruct con el adaptador QLoRA sakthai-context-3b-tools-sft-v4, entrenado sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (v1.6.0, solo ingles, 2 epocas).

Su relevancia practica radica en que ofrece un rendimiento de seleccion de herramientas muy alto para su tamano: un 93,31% en BFCL v3 Non-Live Selection y un 73,81% en BFCL v3 Non-Live AST, con un 92,7% en herramientas no vistas (held-out). Esto lo situa como una opcion ligera para pipelines de agentes y llamadas a funciones en entornos con recursos limitados, incluyendo ejecucion en Ollama o llama.cpp mediante cuantizaciones GGUF.

El modelo esta marcado como deprecado y superado por sakthai-context-3b-merged-v6, y su licencia Qwen Research License restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (segun nombre y model card; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q8_0; pesos completos en fp16 (safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (Qwen Research License, solo uso no comercial) |
| Formato de pesos | safetensors, GGUF |
| Pipeline | text-generation |
| Libreria | transformers |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Dataset de entrenamiento | Nanthasit/sakthai-cycle-suite-v1 (v1.6.0) |
| Tamano del repo | 16,6 GB |

## Arquitectura y entrenamiento

El modelo es un merge de pesos completos de Qwen2.5-3B-Instruct con el adaptador QLoRA sakthai-context-3b-tools-sft-v4 (rango r16). El entrenamiento se realizo sobre el dataset Nanthasit/sakthai-cycle-suite-v1 version 1.6.0, en ingles, con 2 epocas, en una GPU Kaggle T4. El merge se ejecuto en CPU en fp16.

La receta de datos incluye un enfoque "zero-leak" con refuerzo de las categorias `irrelevance_no_tool` (x2) e `irrelevance_near_miss` (x2). El autor advierte que la puntuacion de irrelevancia en BFCL (73,3%) esta probablemente inflada porque el track `irrelevance_near_miss` del dataset v1.6.0 incluye 19 de los 33 nombres de herramientas de BFCL v3 (15 de ellos solo presentes en el test de irrelevancia de BFCL) y 92 preguntas muy cercanas a prompts de BFCL. Las puntuaciones de AST, bench-v2 y held-out tools no se ven afectadas por esta contaminacion.

## Capacidades

- Generacion de texto en ingles.
- Tool calling y function calling, con especializacion declarada en seleccion de herramientas y generacion de argumentos en formato AST.
- Soporte de flujos de agentes y razonamiento multi-paso orientado a llamadas a herramientas.
- Manejo de herramientas no vistas (held-out tools): 92,7% en el benchmark declarado.
- Capacidad de rechazo cuando no aplica ninguna herramienta (categoria `irrelevance_no_tool`), aunque con la advertencia de contaminacion mencionada.
- Capacidades conversacionales heredadas de Qwen2.5-3B-Instruct.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Agentes de automatizacion con herramientas externas: el modelo puede seleccionar y serializar llamadas a funciones en pipelines de agentes, con un 93,31% de seleccion en BFCL v3 Non-Live, adecuado para orquestar APIs internas en entornos de prototipado.
- Asistentes de atencion al cliente con integracion de backoffice: permite decidir que herramienta invocar (consulta de pedidos, tickets, reembolsos) en conversaciones multi-turno, aunque su licencia no comercial limita el despliegue en produccion comercial.
- Enrutamiento de intenciones en sistemas RAG: puede clasificar consultas y decidir si requieren recuperacion o una llamada a herramienta, con un 92,7% en herramientas no vistas.
- Evaluacion de pipelines de function calling en investigacion: sirve como modelo ligero de referencia para comparar estrategias de prompting y esquemas de herramientas frente a BFCL v3.
- Despliegue en edge o entornos con GPU modesta: las cuantizaciones Q4_K_M y Q8_0 permiten ejecutarlo con Ollama o llama.cpp en hardware de consumo para demos y pruebas.
- Generacion de argumentos estructurados en automatizacion de tareas: util para transformar peticiones en lenguaje natural en JSON de llamada a funcion con un 73,81% de AST en BFCL v3 Non-Live.
- Prototipado rapido de agentes en ingles: al estar basado en Qwen2.5-3B-Instruct mantiene capacidades conversacionales generales utiles para iterar sobre flujos de agente.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 90,6 |
| SakThai Bench v2 | Overall Strict | 34,3 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 92,7 |
| BFCL v3 (n=1240) | Non-Live Selection | 93,31 |
| BFCL v3 (n=1240) | Non-Live AST | 73,81 |
| BFCL v3 (n=1240) | Overall AST | 75,4 |
| BFCL v3 (n=1240) | Irrelevance (según model card) | 73,3 (probablemente inflado) |

La model card reporta tambien 51,2% partial y 0 degen en bench-v2, y un overall de 90,32% / 75,40% en BFCL v3. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 3B en fp16 se situa en torno a 6-7 GB, y en Q4_K_M alrededor de 2-2,5 GB (estimacion basada en el tamano, no declarada por el autor).
- GPU recomendadas: el autor menciona entrenamiento en Kaggle T4; para inferencia son adecuadas GPUs con 8 GB o mas en fp16 (RTX 3060/4060, T4, L4, A10).
- Cabe en GPU de consumo: si, en cuantizacion Q4_K_M y Q8_0; en fp16 requiere al menos 8 GB.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), Ollama (`ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v4`), llama.cpp mediante los GGUF incluidos, y text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | Licencia | Estado |
|---|---|---|---|---|---|---|
| sakthai-context-3b-merged-v4 | 3B | Pesos completos + GGUF | 73,81% (non-live) | 90,6% | qwen-research (no comercial) | Deprecado |
| sakthai-context-3b-merged-v6 | 3B | Pesos completos + GGUF | 77,3% | 89,4% | qwen-research (no comercial) | Recomendado por el autor |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6% | 90,6% | qwen-research (no comercial) | Recomendado por el autor |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6% | 84,4% | qwen-research (no comercial) | Recomendado por el autor |

La comparativa con modelos externos de la misma categoria (por ejemplo, otros modelos de 3B con tool calling) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia Qwen Research License: uso exclusivamente no comercial. La model card corrige una indicacion previa erronea de Apache 2.0.
- Modelo marcado como deprecado y superado por sakthai-context-3b-merged-v6.
- La puntuacion de irrelevancia en BFCL (73,3%) esta probablemente inflada por contaminacion del dataset de entrenamiento con nombres de herramientas y prompts de BFCL v3; debe tratarse como cota superior hasta re-medirse con un track descontaminado.
- Solo soporta ingles; no se declaran capacidades multilingues.
- El Overall Strict en bench-v2 es bajo (34,3%) frente al Selection (90,6%), lo que sugiere que la generacion exacta de argumentos puede fallar aunque la seleccion de herramienta sea correcta.
- Riesgo de alucinacion en llamadas a herramientas no presentes o en argumentos mal formados, especialmente fuera del dominio del dataset de entrenamiento.
- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- El recuento de parametros no esta verificado y el tamano del repo (16,6 GB) incluye pesos en fp16 y GGUF, por lo que no debe inferirse VRAM directamente de ese dato.
- No se dispone de informacion sobre longitud de contexto, sesgos conocidos ni latencia.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Adaptador de origen: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v4
- Dataset: Nanthasit/sakthai-cycle-suite-v1 (https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1)
- Benchmark: Nanthasit/sakthai-bench-v2 (https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2)
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version recomendada: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- BFCL: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
