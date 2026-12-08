# flintglass/PrismCode-9B

## Resumen

PrismCode-9B es un ajuste fino de Qwen3.5-9B orientado a la generacion de codigo Python verificado por ejecucion, desarrollado por flintglass. El modelo parte de los pesos Apache-2.0 de Qwen/Qwen3.5-9B (8.953.803.264 parametros) y se entrena mediante RLVR (Reinforcement Learning with Verifiable Rewards) con el algoritmo GRPO en su variante PPO-clipped, usando como recompensa la ejecucion real de tests unitarios en un sandbox de Python 3.

La propuesta diferencial no es tanto el techo de rendimiento como la eficiencia: sobre 910 problemas de Python ejecutados en vivo, el modelo mejora la macro de tres benchmarks en +1,99 puntos respecto a la base y reduce el numero medio de tokens generados en problemas algoritmicos duros un 47 % (de 660,4 a 352,8 tokens), lo que se traduce en respuestas mas concisas y baratas de servir. En HumanEval+ alcanza un 82,93 % de Pass@1 y en el conjunto OOD PrismCode-Hard un 66,03 %.

Es relevante ahora porque demuestra que el ciclo RLVR con verificacion por ejecucion, aplicado sobre un modelo denso de ~9B y licencia permisiva, produce ganancias medibles en correccion y concision sin necesidad de modelos mas grandes. Forma parte de una suite de seis modelos de flintglass sobre la misma base (OCR, seguridad, verificacion RAG, agentes, text-to-SQL y codigo), todos Apache-2.0 y con cuantizaciones GGUF publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-9B, tag `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q6_K, Q8_0; pesos completos en bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-9B, un transformer decoder-only denso de 8,95B parametros con pesos publicados en safetensors y compatibilidad con la libreria `transformers` (clase `AutoModelForCausalLM`). El ajuste se realiza con RLVR puro on-policy usando GRPO con recorte tipo PPO: rango `r=32`, `alpha=32`, 40 pasos de entrenamiento y `K=8` rollouts por prompt. La senal de recompensa proviene de la ejecucion de tests unitarios de Python dentro de un sandbox aislado (`python3 -I`), de modo que solo se refuerzan soluciones que pasan las suites estrictas.

Los datos de entrenamiento combinan tareas de codigo con licencia permisiva Apache-2.0 y el split `train` del corpus flintglass/PrismCode-Hard-Corpus, sin solapamiento con EvalPlus ni con el split OOD `hard_test`. Parte del material de entrenamiento deriva de nvidia/OpenCodeInstruct, sujeto a atribucion CC BY 4.0. La innovacion tecnica principal es el bucle de verificacion por ejecucion en vivo como reward, que penaliza implicitamente soluciones incorrectas y favorece respuestas mas cortas cuando estas pasan los tests; el autor reporta una reduccion del 47 % en tokens medios en problemas duros.

## Capacidades

- Generacion de codigo Python: implementacion de funciones y algoritmos con manejo de casos limite (entradas vacias, listas desordenadas, extremos contiguos), segun el ejemplo de la model card.
- Razonamiento algoritmico verificado: entrenado para producir soluciones que superan suites de tests estrictas y aserciones de oraculo diferencial.
- Modo de generacion sin thinking: el chat template admite `enable_thinking=False`, orientado a respuestas directas de codigo.
- Concision controlada: menor longitud media de respuesta en problemas duros (352,8 frente a 660,4 tokens de la base).
- Generacion de texto general: pipeline `text-generation` con soporte conversacional y plantilla de chat.
- Capacidades multilingues: limitadas al ingles (`language: en`); el codigo Python es neutro respecto al idioma, pero las instrucciones y explicaciones se esperan en ingles.
- Tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de agente multi-paso: no documentadas para este modelo (la suite incluye PrismAgent-9B para ese fin).
- Vision, audio: no soportadas.

## Casos de uso

- Generacion de funciones Python en produccion: dado un enunciado con firma y requisitos, el modelo devuelve una implementacion autocontenida que se puede validar en CI con la misma suite de tests usada en entrenamiento; su tasa de 82,93 % en HumanEval+ lo hace adecuado como generador de primer borrador con verificacion automatica.
- Autocompletado y refactorizacion en IDE: con `enable_thinking=False` y salidas concisas (208,7 tokens medios en MBPP+), encaja en flujos interactivos donde la latencia y el coste por token importan.
- Generacion de tests unitarios y casos limite: el entrenamiento con oraculos diferenciales y suites EvalPlus ampliadas favorece que proponga aserciones de borde, util para aumentar cobertura en repos existentes.
- Reparacion de codigo (bug fixing) en pipelines automatizados: integrado tras un fallo de CI, puede recibir el traceback y el test que falla y proponer un parche que se revalida en el mismo sandbox.
- Ensenanza y evaluacion de programacion: como generador de soluciones de referencia para problemas algoritmicos, con la salvedad de que su conjunto de evaluacion comparte pipeline sintetico con el de entrenamiento.
- Despliegue en hardware modesto: con cuantizaciones Q4_K_M o Q5_K_M en GGUF, sirve tareas de codigo en una sola GPU de consumo, adecuado para equipos pequenos o entornos on-premise con requisitos de licencia permisiva.
- Componente de un stack RAG o de agentes: al ser Apache-2.0, puede incrustarse como submodelo de generacion de codigo dentro de sistemas mayores (por ejemplo, junto a PrismVerify-9B para validar groundedness).

## Benchmarks y rendimiento

Resultados Pass@1 sobre 910 tareas de Python ejecutadas en vivo (sandbox `python3 -I`), comparando la base Qwen/Qwen3.5-9B con PrismCode-9B:

| Benchmark | Tareas | Base | PrismCode-9B | Delta | Tokens medios (base -> Prism) |
|---|---:|---:|---:|---:|---:|
| HumanEval+ (EvalPlus) | 164 | 80,49 % (132/164) | 82,93 % (136/164) | +2,44 pts | 267,6 -> 234,9 (-12 %) |
| MBPP+ (EvalPlus) | 378 | 74,87 % (283/378) | 74,34 % (281/378) | -0,53 pts | 240,2 -> 208,7 (-13 %) |
| Macro EvalPlus | 542 | 77,68 % | 78,63 % | +0,95 pts | no disponible |
| PrismCode-Hard (OOD, oraculo diferencial) | 368 | 61,96 % (228/368) | 66,03 % (243/368) | +4,07 pts | 660,4 -> 352,8 (-47 %, 1,87x) |
| Macro 3 benchmarks | 910 | 72,44 % | 74,43 % | +1,99 pts | no disponible |

Baselines verificados en `leaderboard.json` sobre PrismCode-Hard, segun la model card: Gemma-4-31B-IT 90,76 %, GPT-OSS-120B 89,95 %, DeepSeek-V3.2 83,15 %, Qwen3.6-35B-A3B 83,15 %, Qwen3.8-27B 81,25 %. El autor advierte que las tareas de test de PrismCode-Hard comparten el mismo pipeline generador sintetico que el split de entrenamiento (problemas disjuntos, no OOD de autoria humana independiente) y que la seleccion de checkpoints monitorizo validacion y benchmarks.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 18 GB para pesos (17,9 GB de repo) mas overhead de activaciones y cache KV; en la practica, 20-24 GB en una sola GPU.
- VRAM con cuantizacion GGUF: Q8_0 en torno a 10 GB, Q6_K cerca de 7,5 GB, Q5_K_M alrededor de 6,5 GB y Q4_K_M en torno a 5,5 GB (estimaciones a partir del tamano de parametros; no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para servicio de alta concurrencia en bf16; RTX 4090 (24 GB) o L40S para bf16 en una sola tarjeta; RTX 3090/4080 y gamas de 8-12 GB con cuantizaciones Q4_K_M o Q5_K_M.
- Cabe en GPU de consumo: si, con GGUF Q4_K_M/Q5_K_M en tarjetas de 8 GB o mas; en bf16 requiere 24 GB.
- Opciones de despliegue: transformers (ejemplo oficial), llama.cpp y Ollama con los GGUF publicados, vLLM y TGI para servicio en bf16 (no verificados explicitamente en la model card).
- Latencia y throughput: no disponibles; la reduccion del 47 % en tokens medios en problemas duros implica menor coste por respuesta, pero no se publican medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ / PrismCode-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCode-9B | 8,95B denso | no disponible | 82,93 % / 66,03 % | Apache-2.0 | HF, GGUF |
| Qwen/Qwen3.5-9B (base) | 8,95B denso | no disponible | 80,49 % / 61,96 % | Apache-2.0 | HF |
| DeepSeek-V3.2 | no disponible | no disponible | no disponible / 83,15 % | no disponible | no disponible |
| Qwen3.8-27B | 27B (aprox.) | no disponible | no disponible / 81,25 % | no disponible | no disponible |
| Gemma-4-31B-IT | 31B (aprox.) | no disponible | no disponible / 90,76 % | no disponible | no disponible |

La comparacion directa solo es posible en PrismCode-Hard, donde modelos notablemente mayores (27B-120B) superan a PrismCode-9B; la ventaja del modelo esta en su relacion rendimiento/tamano y en la licencia Apache-2.0 con GGUF disponibles. No se dispone de datos de contexto ni de otros benchmarks para las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion parcialmente contaminada por diseno: el split de test de PrismCode-Hard comparte pipeline generador sintetico con el de entrenamiento y la seleccion de checkpoints monitorizo benchmarks, por lo que las cifras OOD deben tomarse con cautela.
- Rendimiento plano o ligeramente inferior en MBPP+ (-0,53 pts): la mejora no es uniforme en todos los tipos de problema.
- Idioma: solo ingles declarado; puede degradarse con instrucciones en castellano u otros idiomas.
- Longitud de contexto no documentada: no se debe asumir una ventana concreta para tareas de repositorios grandes sin verificacion previa.
- Riesgo de alucinacion en APIs y librerias: como todo modelo de codigo, puede inventar funciones o firmas; el uso en produccion debe acompanarse de ejecucion y tests.
- Restricciones de atribucion: parte de los datos de entrenamiento derivan de nvidia/OpenCodeInstruct bajo CC BY 4.0, lo que exige atribucion a NVIDIA OpenCodeInstruct en usos que redistribuyan el modelo o sus derivados.
- Sin soporte documentado de tool calling ni de agentes multi-paso; para esos casos la suite ofrece PrismAgent-9B.
- Modelo con pocas descargas (236) y sin likes: ecosistema de validacion externa muy limitado; conviene reproducir los benchmarks antes de adoptarlo.
- Especializado en Python: el rendimiento en otros lenguajes no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCode-9B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismCode-9B-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCode-Hard-Corpus
- Leaderboard en vivo: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Coleccion de la suite Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Otros modelos de la suite: https://huggingface.co/flintglass/PrismParse-9B, https://huggingface.co/flintglass/PrismGuard-9B, https://huggingface.co/flintglass/PrismVerify-9B, https://huggingface.co/flintglass/PrismAgent-9B, https://huggingface.co/flintglass/PrismSQL-9B-v2
