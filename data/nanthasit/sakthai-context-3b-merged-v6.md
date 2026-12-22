# Nanthasit/sakthai-context-3b-merged-v6

## Resumen

SakThai Context 3B — Merged v6 es un modelo de generacion de texto de 3.000 millones de parametros derivado de Qwen/Qwen2.5-3B-Instruct mediante un merge de pesos completos con un adaptador QLoRA (r16) entrenado por Nanthasit sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (v1.8.0, solo ingles, 2 epocas). El modelo esta especializado en tool calling y function calling para agentes, con enfasis declarado en evitar fugas de contexto ("zero-leak") en conversaciones con herramientas.

Su relevancia radica en que ofrece un modelo pequeno (3B) con resultados declarados de 93,12 % en seleccion no-live y 78,15 % en AST global del BFCL v3, lo que lo situa como una opcion ligera para despliegues de agentes en hardware modesto. Se distribuye con pesos completos en safetensors y cuantizaciones GGUF (Q4_K_M y Q8_0) para Ollama y llama.cpp, bajo licencia Apache 2.0.

El modelo solo declara soporte de ingles y esta orientado a entornos de investigacion y prototipado de agentes; los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (según modelo base; tamano no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; safetensors en fp16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de la familia Qwen2 con 3.000 millones de parametros. Sobre esa base se entreno un adaptador QLoRA con rango 16 durante 2 epocas sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.8.0, en ingles y con un enfoque declarado de "zero-leak". El adaptador se fusiono con los pesos base mediante un merge de pesos completos en fp16 realizado en CPU (Colab).

El dataset de entrenamiento incluye 8 "tracks", con un sobremuestreo x2 de la variante parallel_complete. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. La innovacion principal declarada es la especializacion en tool calling y la gestion de contexto sin fugas, orientada a agentes multi-turno.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: seleccion de herramientas y generacion de argumentos en formato estructurado.
- Soporte para agentes y razonamiento multi-paso con llamadas encadenadas a herramientas.
- Manejo de llamadas paralelas a herramientas (track parallel_complete).
- Capacidad declarada de gestionar casos de irrelevancia (rechazo de llamadas cuando no procede), con 75,4 % en BFCL v3 irrelevance.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking).

## Casos de uso

- Agentes de automatizacion de tareas: el modelo puede seleccionar y encadenar herramientas en flujos multi-paso, adecuado por su entrenamiento especifico en function calling y su tamano reducido para despliegue en produccion.
- Asistentes de API y orquestacion: integracion en pipelines donde el modelo decide que endpoint invocar y con que parametros, aprovechando su rendimiento declarado en seleccion de herramientas (93,12 % en BFCL v3 no-live).
- Chatbots de atencion al cliente con integracion de sistemas: el modelo puede gestionar conversaciones multi-turno y disparar acciones (consultas de pedidos, tickets) mediante tool calling.
- Prototipado rapido de agentes en local: gracias a las cuantizaciones GGUF Q4_K_M y Q8_0, se puede ejecutar en portatiles o equipos consumer con Ollama o llama.cpp para validar disenos de agentes antes de escalar.
- Evaluacion y benchmarking de pipelines de function calling: util como baseline ligero en pruebas comparativas de seleccion de herramientas y generacion de argumentos.
- Automatizacion de consultas a bases de datos o servicios internos: el modelo traduce peticiones en lenguaje natural a llamadas estructuradas, con gestion de casos irrelevantes para evitar invocaciones erroneas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 89,4 |
| SakThai Bench v2 | Overall Strict | 34,0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 90,2 |
| BFCL v3 (n=1240) | Non-Live Selection | 93,12 |
| BFCL v3 (n=1240) | Non-Live AST | 77,31 |
| BFCL v3 (n=1240) | Overall AST | 78,15 |
| BFCL v3 (n=1240) | Irrelevance | 75,4 |

En la model card se menciona tambien un 47,8 % de "partial" en bench-v2 y 0 casos degenerados. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por tamano de modelo (3B) se situa en el rango de 2-3 GB en cuantizacion Q4 y 6-7 GB en fp16, aunque el autor no publica cifras.
- GPU recomendadas: no disponible. El entrenamiento y evaluacion se realizaron en Colab T4 y Kaggle T4 segun la model card.
- Compatibilidad con GPU consumer: previsible en tarjetas con 6-8 GB de VRAM en cuantizacion Q4_K_M, aunque no esta confirmado por el autor.
- Opciones de despliegue: transformers, llama.cpp, Ollama (comando `ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v6`), text-generation-inference (tag endpoints_compatible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 3B Merged v6 | 3B | no disponible | Tool calling (EN) | Apache 2.0 | HF + GGUF |
| Qwen2.5-3B-Instruct (base) | 3B | no disponible | Instrucciones generales | Apache 2.0 | HF |
| Modelos 3B de tool calling alternativos | no disponible | no disponible | Tool calling | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks frente a alternativas en la informacion proporcionada. El modelo base Qwen2.5-3B-Instruct es la referencia natural, pero no se publican comparativas directas entre ambos.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- Los resultados de benchmarks son declarados por el autor y no estan verificados; el "Overall Strict" de 34,0 en SakThai Bench v2 indica una tasa baja de coincidencia estricta en argumentos, lo que sugiere riesgo de errores en parametros.
- Riesgo de alucinacion en llamadas a herramientas no vistas durante el entrenamiento; el rendimiento en held-out tools (90,2 %) es declarado, pero conviene validar en el dominio propio.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias ni soporte del autor.
- El modelo esta orientado a tool calling; su rendimiento en tareas generales de generacion de texto, matematicas o codigo no esta documentado.
- Longitud de contexto no especificada; no se recomienda asumir ventanas largas sin validacion.
- Modelo con 0 likes y 1.075 descargas en el momento de la consulta; comunidad pequena y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Adaptador SFT: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- BFCL: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
