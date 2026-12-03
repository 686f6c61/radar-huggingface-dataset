# flintglass/PrismAgent-9B

## Resumen

PrismAgent-9B es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-9B orientado a tareas de agente: function calling, tool calling, salidas estructuradas (JSON Schema), text-to-SQL y generacion de codigo. Lo desarrolla el usuario de Hugging Face "flintglass" y forma parte de su stack open source "Prism", en el que este modelo ocupa el rol de capa de ejecucion (Execute). El modelo base aporta 9.653.104.368 parametros (9,65B) y una ventana de contexto de 262.144 tokens, y se distribuye con licencia Apache-2.0.

El problema que aborda es el de los agentes que se ejecutan en hardware de consumo: el autor afirma que el modelo funciona en portatiles, Macs con Apple Silicon y GPUs de 8-12 GB de VRAM, con un peso de aproximadamente 5,6 GB en cuantizacion Q4_K_M GGUF. Para ello se entrena con RLVR (Reinforcement Learning with Verifiable Rewards) usando una variante de GRPO con recorte tipo PPO y cuatro verificadores deterministas (coincidencia AST/argumentos, jsonschema, ejecucion en SQLite en memoria y tests ocultos de EvalPlus).

La relevancia actual esta en su enfoque de evaluacion: el autor publica resultados sobre 4.775 tareas estrictamente held-out y reporta una media de 81,70% en cinco benchmarks, con una reduccion de entre el 15% y el 32% en tokens de salida respecto al modelo base. Es un modelo de nicho, con solo 237 descargas en el momento de redactar esta ficha, por lo que sus cifras deben tratarse como declaraciones del autor y no como resultados replicados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B); detalles internos de atencion no disponibles |
| Parametros totales | 9.653.104.368 (9,65B) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0; LoRA PEFT r=64 |
| Idiomas soportados | Ingles y multilingue (sin listado de idiomas concretos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, adaptador LoRA PEFT |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only con 9,65B parametros y 262K de contexto. El ajuste fino se realiza mediante RLVR "pure on-policy" con PPO-Clipped GRPO y cuatro verificadores deterministas que comprueban la correccion de la salida de forma programatica: coincidencia de AST y argumentos para llamadas a funciones, validacion con jsonschema, ejecucion real de consultas en SQLite en memoria y tests unitarios ocultos de EvalPlus para codigo. Este esquema de recompensa verificable evita depender de un reward model aprendido y reduce el riesgo de recompensa espuria.

El dataset de entrenamiento es flintglass/PrismAgent-RLVR-Dataset, que el autor declara con licencias permisivas (Apache-2.0, MIT, CC-BY-4.0) y sin fuga de datos hacia los conjuntos de evaluacion. Se incluye tambien un adaptador LoRA independiente con rango 64. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de SFT o DPO.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.5-9B.
- Function calling y tool calling con soporte de llamadas simples, multiples y en paralelo.
- Salidas estructuradas validadas contra JSON Schema.
- Text-to-SQL: generacion de consultas SQLite ejecutables.
- Generacion de codigo en Python, evaluada con HumanEval+ y MBPP+.
- Modo de abstención ante peticiones irrelevantes (categoria live_irrelevance de BFCL).
- Capacidad multimodal declarada por el tag image-text-to-text del modelo base; el ajuste fino de este modelo se centra en texto.
- Soporte multilingue segun los metadatos, sin desglose de idiomas.
- Modo thinking desactivable mediante la plantilla de chat (enable_thinking=False en el ejemplo del autor).

## Casos de uso

- Agentes locales en portatil: con Q4_K_M (unos 5,6 GB) el modelo se puede ejecutar con llama.cpp u Ollama en equipos de 8-12 GB de VRAM, lo que permite prototipar agentes con tool calling sin depender de la nube.
- Automatizacion de consultas a bases de datos: el modelo genera SQL ejecutable para SQLite, util para asistentes internos que traducen preguntas en lenguaje natural a consultas sobre bases de datos de analitica o de aplicaciones.
- Integracion en pipelines de CI/CD: la generacion de codigo con soporte de tool calling permite usarlo como componente de agentes que proponen parches o tests, con la ventaja de que el autor reporta un 32% menos de tokens de salida en MBPP+, lo que abarata las llamadas.
- Salidas estructuradas para APIs: con JSONSchemaBench Test al 94,90% declarado, encaja en tareas de extraccion de datos y formateo de respuestas para backends que exigen esquemas estrictos.
- Atencion al cliente con herramientas: el modelo puede decidir cuando invocar funciones (busqueda de pedidos, consulta de estado) y cuando abstenerse, gracias a la categoria de irrelevancia de BFCL, lo que reduce llamadas innecesarias.
- Orquestacion de agentes multi-paso: con 262K de contexto puede mantener historiales largos de conversacion y resultados intermedios de herramientas en una sola ventana.
- Asistente de codigo en el editor: el rendimiento declarado en HumanEval+ (82,32%) y el bajo consumo de tokens lo hacen viable para autocompletado y generacion de funciones en local.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 4.775 tareas held-out, con temperatura 0,0 y modo no-thinking:

| Benchmark (tareas) | Qwen3.5-9B base | PrismAgent-8B | PrismAgent-9B | Delta vs base | Tokens medios |
|---|---:|---:|---:|---:|---:|
| BFCL v3 Live (2.233) | 73,13% | 77,43% | 74,88% | +1,75% | 74,7 -> 63,6 (-14,9%) |
| JSONSchemaBench Test (1.000) | 90,60% | 91,70% | 94,90% | +4,30% | 147,5 -> 105,2 (-28,7%) |
| SQLite Text-to-SQL (1.000) | 80,00% | 82,10% | 81,80% | +1,80% | 30,1 -> 32,2 |
| HumanEval+ (164) | 80,49% | 76,83% | 82,32% | +1,83% | 261,4 -> 238,6 |
| MBPP+ (378) | 74,87% | 72,49% | 74,60% | -0,27% | 238,2 -> 161,4 (-32,2%) |
| Media 5 benchmarks | 79,82% | 80,11% | 81,70% | +1,88% | ~21% menos tokens |

Desglose por categoria de BFCL v3 Live:

| Categoria | Tareas | Qwen3.5-9B base | PrismAgent-9B | Delta |
|---|---:|---:|---:|---:|
| live_simple | 258 | 76,36% | 76,36% | +0,00% |
| live_multiple | 1.053 | 68,76% | 72,08% | +3,32% |
| live_parallel | 16 | 87,50% | 93,75% | +6,25% |
| live_parallel_multiple | 24 | 66,67% | 66,67% | +0,00% |
| live_irrelevance | 882 | 77,32% | 77,66% | +0,34% |
| Media macro BFCL v3 Live | 2.233 | 75,32% | 77,30% | +1,98% |

No se han publicado resultados de benchmarks independientes en la informacion disponible; todas las cifras proceden de la model card del autor.

## Requisitos de hardware

- VRAM estimada: unos 5,6 GB en Q4_K_M GGUF; el repo completo en BF16 ocupa 20 GB, por lo que la inferencia en BF16 requiere aproximadamente 20-24 GB de VRAM.
- GPUs recomendadas: para BF16, A100 40 GB, H100 o RTX 4090 (24 GB); para cuantizaciones GGUF, cualquier GPU consumer con 8-12 GB de VRAM.
- Cabe en GPU consumer: si, segun el autor, en GPUs de 8-12 GB y en Macs con Apple Silicon.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, transformers con device_map="auto"; compatibilidad con vLLM y TGI no confirmada en la informacion disponible.
- Latencia y throughput: no disponibles. El autor solo reporta reducciones de tokens de salida del 15%-32% frente al base, que reducen el coste de generacion de forma indirecta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 5 benchmarks declarada | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PrismAgent-9B | 9,65B | 262K | 81,70% | Apache-2.0 | Hugging Face, GGUF y LoRA |
| Qwen3.5-9B (base) | 9,65B | 262K | 79,82% | Apache-2.0 | Hugging Face |
| PrismAgent-8B | no disponible | no disponible | 80,11% | Apache-2.0 | Hugging Face |

Las cifras de la comparativa proceden de la propia model card del autor y no de evaluaciones independientes. No se dispone de datos de otros modelos de agente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de benchmarks son declaraciones del autor sobre su propio conjunto de evaluacion; no hay validacion independiente y el numero de descargas (237) es muy bajo.
- El modelo base es Qwen3.5-9B; los sesgos de ese modelo se heredan y no se documentan mitigaciones especificas.
- Riesgo de alucinacion en tool calling: aunque el autor reporta cero regresion en las categorias de BFCL, un 66,67% en live_parallel_multiple indica margen de error en llamadas paralelas complejas.
- El soporte multilingue esta declarado pero no se detalla ni se evalua por idioma; el castellano no aparece como idioma garantizado.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el dataset de entrenamiento mas alla de su declaracion de licencias permisivas.
- El tag image-text-to-text proviene del modelo base; no hay evidencia de que el finetune mantenga capacidades de vision evaluadas.
- El contexto de 262K es el del modelo base; no se documenta si el finetune conserva el rendimiento en contextos largos.
- No hay informacion sobre latencia, throughput ni soporte en vLLM/TGI, lo que dificulta planificar un despliegue en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismAgent-9B
- GGUF cuantizados: https://huggingface.co/flintglass/PrismAgent-9B-GGUF
- Dataset de entrenamiento RLVR: https://huggingface.co/datasets/flintglass/PrismAgent-RLVR-Dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- PrismAgent-8B: https://huggingface.co/flintglass/PrismAgent-8B
- PrismAgent-27B: https://huggingface.co/flintglass/PrismAgent-27B
- PrismAgent-35B-A3B: https://huggingface.co/flintglass/PrismAgent-35B-A3B
- Inkling-2-Mini-PrismAgent: https://huggingface.co/flintglass/Inkling-2-Mini-PrismAgent
- PrismParse-4B: https://huggingface.co/flintglass/PrismParse-4B
- PrismParse-2B: https://huggingface.co/flintglass/PrismParse-2B
- PrismEmbed-Multilingual: https://huggingface.co/flintglass/PrismEmbed-Multilingual
- PrismEmbed-Large: https://huggingface.co/flintglass/PrismEmbed-Large
- PrismEmbed-Small: https://huggingface.co/flintglass/PrismEmbed-Small
- Demo PrismEmbed: https://huggingface.co/spaces/flintglass/PrismEmbed-Demo
- PrismRerank-Large: https://huggingface.co/flintglass/PrismRerank-Large
- PrismRerank-Multilingual: https://huggingface.co/flintglass/PrismRerank-Multilingual
- PrismRerank-Small: https://huggingface.co/flintglass/PrismRerank-Small
- Demo PrismRerank: https://huggingface.co/spaces/flintglass/PrismRerank-Demo
- PrismGuard-Multilingual: https://huggingface.co/flintglass/PrismGuard-Multilingual
- Demo PrismGuard: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- PrismVerify-4B: https://huggingface.co/flintglass/PrismVerify-4B
- PrismVerify-Large: https://huggingface.co/flintglass/PrismVerify-Large
- Demo PrismVerify: https://huggingface.co/spaces/flintglass/PrismVerify-Demo
