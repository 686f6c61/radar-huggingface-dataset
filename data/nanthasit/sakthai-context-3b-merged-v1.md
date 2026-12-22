# Nanthasit/sakthai-context-3b-merged-v1

## Resumen

SakThai-Context-3B-Merged-v1 es un modelo de lenguaje de 3.085 millones de parametros (3,09B) desarrollado por Nanthasit, especializado en tool calling y seleccion de funciones para agentes. Se construye como un fine-tuning completo (merged) del modelo base Qwen/Qwen2.5-3B-Instruct, con pesos en BF16 y licencia Apache 2.0.

El modelo esta disenado para el ecosistema de agentes que necesitan decidir que funcion invocar, con que argumentos y cuando no invocar ninguna, en conversaciones multi-turno y en llamadas paralelas. Su propuesta diferencial es el soporte bilingue ingles-thai y su enfasis en la seleccion de herramientas, no solo en la generacion de texto libre.

Es relevante ahora porque los modelos de 3B con buen rendimiento en function calling permiten desplegar agentes en hardware modesto (una sola GPU consumer o incluso CPU con cuantizacion), y porque publica resultados en BFCL v3 y en su propio benchmark sakthai-bench-v2, lo que facilita la comparacion con alternativas de su tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, familia Qwen2.5) |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct; el autor no la declara explicitamente) |
| Tipos de cuantizacion | BF16 en el repo; no se declaran versiones GGUF ni cuantizaciones alternativas para esta variante concreta |
| Idiomas soportados | Ingles (en) y thai (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, merged) |
| Libreria | transformers |
| Tamano del repositorio | 6,2 GB |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Dataset de entrenamiento | Nanthasit/sakthai-cycle-suite-v1 |
| Pipeline | text-generation |
| Descargas | 1.042 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3,09B parametros con atencion por ventana deslizante y RoPE, y se somete a un proceso de fine-tuning completo cuyos pesos resultantes se fusionan (merged) en un unico checkpoint BF16. No es un adaptador LoRA: el repositorio contiene los pesos completos, lo que simplifica el despliegue con transformers y text-generation-inference.

El entrenamiento utiliza el dataset Nanthasit/sakthai-cycle-suite-v1 (el autor indica que el dataset se ha actualizado a la version v1.4.0). La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. La especializacion declarada es la seleccion de herramientas (tool selection) y la generacion de argumentos en formato de llamada a funcion, con soporte para conversaciones multi-turno, llamadas paralelas y deteccion de irrelevancia (casos en los que no debe invocarse ninguna herramienta).

El prompt se formatea en estilo ChatML, segun las etiquetas declaradas en el repositorio.

## Capacidades

- Generacion de texto conversacional en ingles y thai.
- Function calling y tool use: seleccion de la funcion correcta entre un conjunto de herramientas proporcionadas.
- Generacion de argumentos para la funcion seleccionada (con precision estricta y parcial reportada en benchmarks).
- Razonamiento multi-turno: mantiene el contexto de la conversacion para decidir la siguiente llamada.
- Llamadas paralelas: puede emitir varias invocaciones a funciones en un mismo turno.
- Deteccion de irrelevancia: decide no invocar ninguna herramienta cuando ninguna es aplicable, tanto con herramientas presentes como sin ellas.
- Capacidad agentica de seleccion de funciones para pipelines automatizados.
- No se declaran capacidades de vision, audio, ni modo de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Agentes de atencion al cliente con herramientas: el modelo decide si la consulta del usuario requiere invocar una funcion (consulta de pedido, cambio de direccion, etc.) o responder directamente, con una tasa de seleccion simple reportada del 96,7% en sakthai-bench-v2.
- Orquestacion de APIs en produccion: integrado como planificador de llamadas en un pipeline donde recibe el esquema de herramientas y el historial de conversacion y devuelve la llamada en formato estructurado.
- Asistentes bilingues thai-ingles: para productos dirigidos al mercado thailandes que necesitan atender en ambos idiomas y ejecutar acciones sobre sistemas internos.
- Enrutado de consultas en sistemas multi-agente: el modelo actua como capa de seleccion que decide que sub-agente o herramienta debe atender cada peticion, con un 89,0% de seleccion global en sakthai-bench-v2.
- Automatizacion de flujos con llamadas paralelas: para escenarios donde una sola peticion del usuario requiere varias invocaciones simultaneas (por ejemplo, consultar disponibilidad y precio a la vez), con un 78,0% de seleccion en el modo paralelo del benchmark propio.
- Despliegue en edge o en una unica GPU consumer: al ser un modelo de 3B en BF16 (6,2 GB de pesos), puede servirse con cuantizacion de 8 o 4 bits en GPUs de 8-16 GB para agentes de bajo coste.
- Evaluacion de pipelines de function calling: util como modelo de referencia ligero para comparar estrategias de prompting y esquemas de herramientas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) en sakthai-bench-v2 (500 filas, multiset-selection-v2, BF16):

| Metrica | Valor |
|---|---|
| Overall Tool Selection | 89,0% |
| Overall Strict Argument Match | 36,7% |
| Partial Argument Match | 52,3% |
| Held-Out Tools Selection | 85,4% |
| Multi-Turn Selection | 92,7% |
| Simple Selection | 96,7% |
| Simple Strict Arguments | 36,0% |
| Parallel Selection | 78,0% |
| Parallel Strict Arguments | 37,3% |
| Irrelevance (Tools Provided) | 88,7% |
| Irrelevance (No Tools) | 100,0% |

Resultados declarados por el autor en Berkeley Function Calling Leaderboard v3 (Non-Live AST + Irrelevance, 1.240 filas, BF16):

| Metrica | Valor |
|---|---|
| Non-Live AST Macro-4 Selection | 89,8% |
| Non-Live AST Macro-4 AST | 68,8% |
| BFCL v3 Overall Micro-5 Selection | 85,4% |
| BFCL v3 Overall Micro-5 AST | 69,5% |
| BFCL v3 Simple Selection | 99,0% |
| BFCL v3 Simple AST | 84,5% |
| BFCL v3 Multiple Selection | 98,0% |
| BFCL v3 Multiple AST | 84,5% |
| BFCL v3 Parallel Selection | 84,0% |
| BFCL v3 Parallel AST | 56,0% |
| BFCL v3 Parallel Multiple Selection | 78,0% |
| BFCL v3 Parallel Multiple AST | 50,0% |
| BFCL v3 Irrelevance | 59,6% |

Lectura rapida: el modelo es fuerte en seleccion de funcion (89-99% en escenarios simples y multiples) pero flojo en coincidencia estricta de argumentos (36-37% en su propio benchmark) y en irrelevancia dentro de BFCL v3 (59,6%). Las llamadas paralelas son el punto mas debil (78% seleccion, 50-56% AST).

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 6,2 GB de pesos mas overhead de activaciones y KV cache; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM con cuantizacion: no se publican versiones GGUF de esta variante, pero al ser un modelo Qwen2 de 3B es convertible a 8 bits (unos 3,5 GB) o 4 bits (unos 2 GB) con herramientas estandar.
- GPUs recomendadas: cualquier GPU con 8 GB o mas en BF16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); en entornos de servidor, A10G, L4, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, en tarjetas de 8-12 GB en BF16 y en tarjetas de 6-8 GB con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (el repo esta marcado como endpoints_compatible), vLLM (compatible con arquitectura Qwen2), llama.cpp/Ollama tras conversion a GGUF (no se distribuye GGUF oficial en este repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai-Context-3B-Merged-v1 | 3,09B | No disponible | Tool calling bilingue EN/TH | Apache 2.0 | Hugging Face (safetensors BF16) |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (segun documentacion del modelo base) | Instrucciones generales, function calling | Apache 2.0 | Hugging Face |
| SakThai-Context-3B-Merged-v6 | 3B | No disponible | Tool calling, version mas reciente de la familia | Apache 2.0 | Hugging Face (incluye GGUF) |
| SakThai-Context-1.5B-Tools-SFT-v7 | 1,5B | No disponible | Tool calling, adaptador LoRA | Apache 2.0 | Hugging Face |

Segun la propia model card, la version v6 de la familia obtiene 77,3% en BFCL v3 AST y 89,4% en bench-v2 selection, frente al 68,8% AST y 89,0% selection de esta v1, por lo que la v6 es la recomendada por el autor para nuevos despliegues.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; el campo "verified" es false en el model-index.
- La coincidencia estricta de argumentos es baja (36-37% en sakthai-bench-v2), lo que implica que en produccion conviene validar y reparar los argumentos generados antes de ejecutar la funcion.
- El rendimiento en llamadas paralelas es el mas debil (78% seleccion, 50-56% AST en BFCL v3), por lo que no es adecuado para escenarios que dependan intensamente de invocaciones simultaneas.
- La deteccion de irrelevancia en BFCL v3 cae al 59,6%, aunque en el benchmark propio alcanza el 88,7% con herramientas y el 100% sin ellas; hay que considerar el riesgo de invocar herramientas cuando no procede.
- Solo se declaran ingles y thai; no hay soporte multilingue amplio verificado.
- La longitud de contexto no se declara en la model card; debe asumirse la del modelo base Qwen2.5-3B-Instruct y verificarse antes de usarlo con prompts largos.
- No se distribuyen pesos GGUF en este repositorio, por lo que el despliegue en llama.cpp/Ollama requiere conversion propia.
- Riesgo de alucinacion en la seleccion de funciones inexistentes o en la generacion de argumentos inventados, especialmente en dominios no cubiertos por el dataset de entrenamiento.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene revisar las obligaciones de atribucion del modelo base Qwen2.5-3B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Version v6 recomendada por el autor: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Version 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Version 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor en Hugging Face: https://huggingface.co/Nanthasit
- Repositorio GitHub: https://github.com/beer-sakthai
- Berkeley Function Calling Leaderboard (dataset): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
