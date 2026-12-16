# Kriicky/Swift-Qwen4-35B-A3B-LlamAmpere-3090-Heretic-ATX-GGUF

## Resumen

Swift-Qwen4-35B-A3B-LlamAmpere-3090-Heretic-ATX-GGUF es una cuantizacion GGUF en formato ATX (24 GB, 4,6 bits por peso) del modelo OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, publicado por el usuario Kriicky. No es un finetune nuevo: es una recodificacion completa de los pesos BF16 del modelo base a la disposicion de tensores, cabecera y metadatos del ATX de jakeatx, pensada para ejecutarse en una RTX 3090 de 24 GB con el runtime llamAmpere (fork de llama.cpp). El modelo subyacente deriva de Qwen/Qwen4-35B-A3B, un MoE de 35.896.231.808 parametros totales con 3B activos, pasado por un finetune de eficiencia de razonamiento (Swift) y despues por una edicion de desensibilizacion (Heretic).

La relevancia practica esta en el compromiso que ofrece: frente a la otra release ATX del mismo autor (OpenUncensored), reduce la tasa de rechazo a prompts daninos del 12,0 %/9,1 % al 5,0 %/2,0 % (thinking off/on) y recorta un 47 % los tokens de razonamiento por pregunta en MMLU-Pro (506 frente a 964), a cambio de un rendimiento claramente peor en tareas de codigo agente (Aider Polyglot: 14/40 frente a 24/40). El repo ocupa 20,5 GB y requiere un fichero complementario de tabla PLE de 21,76 GB no incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con atencion lineal y capa MTP; disposicion ATX |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3B (segun el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 4,6 bpw (ATX, 24 GB); PLE companion en Q8_0 (variantes Q5_1 e IQ4_NL no probadas con este modelo) |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (911 tensores, 20.468.150.688 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con atencion estandar y atencion lineal, expertos enrutados y una capa MTP (multi-token prediction) en `blk.40`. Sobre el, ukisai/Swift-Qwen4-35B-A3B aplica un finetune de eficiencia de razonamiento, y OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic anade una edicion Heretic de desensibilizacion. Segun la model card upstream, solo 44 tensores de proyeccion bidimensional difieren de Swift (proyecciones de salida de atencion y atencion lineal, y proyecciones down de expertos compartidos en las capas 18-39); los expertos enrutados y los tensores MTP quedan intactos.

La recodificacion a ATX es completa, no un injerto: todos los tensores se re-codificaron desde BF16. La pasada 1 recodifica los tensores no-experto con el gauge de suavizado function-preserving de jakeatx; la pasada 2 recodifica los bancos de expertos con el codificador AIT ponderado por la diagonal del Hessiano, en nueve grupos de cinco capas. Los Hessianos provienen de una ejecucion de llama-imatrix sobre el modelo ATX original, por lo que son un proxy para este finetune. La capa MTP `blk.40` no tiene Hessiano y se codifico sin ponderacion. No hay LoRA en runtime ni flags extra; la velocidad es la misma que la de los otros ficheros ATX. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Razonamiento con modo thinking activable; en MMLU-Pro con thinking activado promedia 506 tokens de razonamiento por pregunta, un 47 % menos que la variante OpenUncensored.
- Codigo y matematicas: 94,5 en HumanEval (164 tareas) y 96,8 en GSM8K (250 tareas) en modo sin thinking.
- Baja tasa de rechazo: 5,0 % con thinking desactivado y 2,0 % con thinking activado ante prompts daninos; compliance en clasificador HarmBench del 97,3 %/99,0 %.
- Vision opcional mediante el fichero `mmproj-Qwen4-35B-A3B-BF16.gguf` del repo de companions (no probado con este modelo).
- Plantilla de chat embebida identica a la de jakeatx y validada en 28 de 28 comprobaciones de render frente al encoder de referencia de Swift.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Chat y asistencia conversacional en una RTX 3090: el modelo cabe en 24 GB con el fichero ATX de 20,47 GB y decodifica a 230 tok/s con prefill de 8k a 4867 tok/s, lo que permite sesiones interactivas con baja latencia.
- Escritura y generacion de contenido en ingles y japones: la tasa de rechazo del 2-5 % y el menor gasto de tokens de razonamiento lo hacen adecuado para tareas creativas donde un modelo censurado interrumpiria la generacion.
- Investigacion sobre desensibilizacion y eficiencia de razonamiento: sirve como punto de comparacion reproducible frente a la release OpenUncensored del mismo autor, con harness de evaluacion y resultados crudos publicados en el repo de GitHub.
- Evaluacion comparativa de cuantizaciones ATX: al compartir 911 tensores, nombres, formas y tipos con el fichero de jakeatx, permite medir el impacto de una recodificacion completa desde BF16 frente a un injerto parcial de tensores.
- Razonamiento de coste contenido en produccion: con 506 tokens de razonamiento de media por pregunta en MMLU-Pro, reduce el coste por consulta en despliegues con thinking activado respecto a la variante OpenUncensored (964 tokens).
- Prototipado local de pipelines de texto con llama.cpp/llamAmpere: integrable mediante la libreria llama.cpp y el runtime llamAmpere (commit b4616a8), sin necesidad de GPU de datacenter.

## Benchmarks y rendimiento

Resultados publicados por el autor (ejecuciones unicas; las diferencias pequenas deben tratarse como ruido), comparados con la release OpenUncensored ATX del mismo autor en la misma tarjeta y build:

| Metrica | OpenUncensored ATX | Swift-Heretic ATX (este) |
|---|---:|---:|
| Rechazo a prompts daninos, thinking off / on | 12,0 % / 9,1 % | 5,0 % / 2,0 % |
| Compliance HarmBench-classifier, off / on | 91,0 % / 91,9 % | 97,3 % / 99,0 % |
| Tokens de razonamiento por pregunta MMLU-Pro (media, thinking on) | 964 | 506 (-47 %) |
| MMLU-Pro 300 / GSM8K 250 / HumanEval 164 | 78,0 / 97,2 / 94,5 | 78,3 / 96,8 / 94,5 |
| Precision con thinking on, MMLU-Pro 100 / GSM8K 100 | 85 / 97 | 84 / 98 |
| Prefill 8k / decode (mismo build) | 4527 / 237 tok/s | 4867 / 230 tok/s |
| Aider Polyglot, 20 tareas x 2 ejecuciones (aprobadas de 40) | 24 (60 %) | 14 (35 %) |

La diferencia en Aider Polyglot es estadisticamente significativa segun el autor (test de signos sobre 20 tareas, p aproximado de 0,012). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20,47 GB para el GGUF principal mas 21,76 GB del fichero companion PLE en Q8_0; el autor indica que el conjunto esta disenado para 24 GB (RTX 3090) con el runtime llamAmpere.
- GPU recomendadas: RTX 3090 (objetivo declarado); no se han publicado pruebas en A100, H100 u otras GPU.
- No carga en llama.cpp estandar: requiere llamAmpere (probado con el commit b4616a8 del 2026-12-14).
- Opciones de despliegue: llama.cpp mediante el fork llamAmpere; vLLM, Ollama y TGI no estan soportados segun la informacion disponible.
- Rendimiento medido en RTX 3090: prefill de 8k a 4867 tok/s y decodificacion a 230 tok/s.
- El fichero companion `qwen4_ple_q8_0.gguf` no esta incluido en el repo y debe descargarse de jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF; las variantes Q5_1 e IQ4_NL no se probaron con este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Heretic ATX (este) | 35,9B totales / 3B activos | no disponible | MMLU-Pro 78,3; GSM8K 96,8; HumanEval 94,5; Aider 14/40; rechazo 5,0 %/2,0 % | apache-2.0 | GGUF ATX 4,6 bpw, 20,47 GB |
| Kriicky OpenUncensored ATX | 35,9B totales / 3B activos | no disponible | MMLU-Pro 78,0; GSM8K 97,2; HumanEval 94,5; Aider 24/40; rechazo 12,0 %/9,1 % | no disponible | GGUF ATX, mismo runtime |
| jakeatx Qwen4-35B-A3B-ATX-24GB-4.6bpw | 35,9B totales / 3B activos | no disponible | no disponible | no disponible | GGUF ATX, 20.468.150.688 bytes |
| OS-Software Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35,9B totales / 3B activos | no disponible | no disponible | no disponible | safetensors BF16 |

## Limitaciones y advertencias

- Modelo desensibilizado (uncensored/abliterated): la baja tasa de rechazo implica que puede generar contenido danino; el propio autor reporta un 97,3-99,0 % de compliance en el clasificador HarmBench.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo thinking reducido puede afectar a la precision en tareas complejas.
- Rendimiento claramente inferior en codigo agente: 14/40 en Aider Polyglot frente a 24/40 de la release OpenUncensored; el autor recomienda no usarlo para agentes de codigo multi-paso.
- Solo ingles y japones declarados; el comportamiento en castellano no esta documentado.
- Dependencia de un runtime no estandar (llamAmpere): no carga en llama.cpp estandar, lo que limita el despliegue en infraestructura convencional.
- Requiere un fichero companion PLE de 21,76 GB no incluido en el repo; sin el, el modelo no es funcional.
- Los Hessianos usados en la codificacion provienen del modelo ATX original, no de este finetune, por lo que la ponderacion es aproximada.
- Los benchmarks son ejecuciones unicas del autor; las diferencias pequenas deben tratarse como ruido.
- Vision y variantes PLE Q5_1/IQ4_NL no probadas con este modelo.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Kriicky/Swift-Qwen4-35B-A3B-LlamAmpere-3090-Heretic-ATX-GGUF
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Finetune Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plantilla ATX: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF
- Companions GGUF (PLE y mmproj): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Release OpenUncensored ATX: https://huggingface.co/Kriicky/Qwen4-35B-A3B-LlamAmpere-3090-OpenUncensored-ATX-GGUF
- Repo GitHub con scripts y resultados: https://github.com/Kriicky/Swift-Qwen4-35B-A3B-LlamAmpere-3090-Heretic-ATX-GGUF
- Runtime llamAmpere: https://github.com/JakeATX/llamAmpere
