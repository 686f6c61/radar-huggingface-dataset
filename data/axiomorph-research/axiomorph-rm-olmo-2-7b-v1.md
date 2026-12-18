# axiomorph-research/Axiomorph-RM-OLMo-2-7B-v1

## Resumen

Axiomorph-RM-OLMo-2-7B-v1 es un modelo de recompensa (reward model) escalar para tareas de RLHF y evaluacion de preferencias, derivado mediante calibracion post-hoc de `allenai/OLMo-2-1124-7B-RM`. Lo desarrolla Axiomorph Research (Dan Melcher) y se distribuye bajo licencia Apache 2.0. Su proposito es puntuar respuestas de un asistente conversacional de forma mas fiable que el checkpoint base, sin anadir parametros ni cambiar la arquitectura.

Tecnicamente es un `Olmo2ForSequenceClassification` estandar con 6.887.284.736 parametros en `safetensors` y `bfloat16`, sin codigo personalizado (`trust_remote_code=False`) y con la misma latencia y huella de memoria que el modelo base. La calibracion se realizo exclusivamente sobre pares de preferencia humanos publicos (`nvidia/HelpSteer2` y `nvidia/HelpSteer3` en split de entrenamiento, CC-BY-4.0), con solapamiento nulo declarado respecto a `allenai/reward-bench-2`, `THU-KEG/RM-Bench` y `ScalerLab/JudgeBench`.

Su relevancia actual radica en que mejora de forma medible al checkpoint base en tres benchmarks independientes de reward modeling: +8,21 puntos en RewardBench-2 (50,54 frente a 42,33), +3,54 en RM-Bench (66,44 frente a 62,90) y +1,13 en JudgeBench (58,87 frente a 57,74), manteniendo el coste de inferencia identico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo2ForSequenceClassification (transformer decoder-only con cabeza de clasificacion de secuencia) |
| Parametros totales | 6.887.284.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens evaluados en los benchmarks del autor; no se declara contexto maximo nativo |
| Tipos de cuantizacion | no disponible (el autor solo reporta evaluacion en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers (requiere `transformers >= 5.20`) |
| Pipeline | text-classification / sequence-classification |
| Modelo base | allenai/OLMo-2-1124-7B-RM |
| Tamano del repositorio | 13,8 GB |
| Descargas / likes | 64 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura OLMo 2 de 7B en su variante de reward model: un transformer decoder-only con una cabeza de clasificacion de secuencia que produce un unico logit escalar por conversacion. No se anaden parametros ni modulos auxiliares respecto al checkpoint base, de modo que la inferencia es identica en coste computacional y memoria. El autor declara explicitamente `trust_remote_code=False`, cero codigo personalizado y paridad de latencia con `allenai/OLMo-2-1124-7B-RM`.

El entrenamiento consiste en una calibracion post-hoc de preferencias sobre pares humanos anotados de `nvidia/HelpSteer2` y `nvidia/HelpSteer3` (split de entrenamiento, licencia CC-BY-4.0), con una garantia declarada de cero solapamiento con los conjuntos de evaluacion de RewardBench-2, RM-Bench y JudgeBench. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset, la receta de optimizacion ni si se emplearon tecnicas como DPO o RLHF adicionales. Tampoco se declara el uso de tecnicas como decodificacion especulativa o atencion lineal; al ser un modelo de clasificacion de secuencia, la generacion autoregresiva no forma parte de su uso previsto.

## Capacidades

- Puntuacion escalar de respuestas de asistente ante una conversacion de usuario, mediante un unico logit de salida.
- Evaluacion de calidad de respuestas para RLHF, filtrado de datos sinteticos y seleccion de candidatos en pipelines de generacion.
- Clasificacion de secuencia con plantilla de chat (`apply_chat_template`), pensada para pares usuario/asistente.
- Evaluacion de dominios especificos segun los benchmarks del autor: factualidad, foco, matematicas, instrucciones precisas (precise IF) y seguridad.
- Manejo de empates explicitamente calibrado: los empates suben de 11,00 a 34,39 en RewardBench-2, lo que indica una mejor deteccion de respuestas equivalentes.
- Uso como juez automatico en tareas de evaluacion de modelos (JudgeBench) y como reward model en entrenamiento por preferencias (RM-Bench).
- Soporte de conversaciones multi-turno en formato chat estandar de transformers.
- No se declara soporte de tool calling, capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- RLHF y entrenamiento por preferencias: el modelo puntua respuestas candidatas de una politica para construir senales de recompensa en PPO, DPO o variantes. Su mejora de +8,21 en RewardBench-2 y +3,54 en RM-Bench frente al base lo hace directamente sustituible sin cambios en el pipeline.
- Filtrado de datos sinteticos: en generacion masiva de respuestas con un LLM grande, el reward model ordena y descarta las de menor puntuacion antes de construir un dataset de SFT, reduciendo coste de revision humana.
- Juez automatico en evaluacion de modelos: para comparar dos sistemas en produccion, el modelo puntua pares de respuestas y permite construir leaderboards internos; su resultado de 58,87 en JudgeBench lo situa como alternativa economica a jueces basados en GPT-4o.
- Deteccion de respuestas inseguras: la mejora de +5,56 en la dimension de seguridad de RewardBench-2 (71,78 frente a 66,22) permite usarlo como filtro previo a la publicacion de respuestas generadas.
- Seleccion de la mejor respuesta en despliegues con best-of-N: generar N candidatos con un modelo generador y elegir el de mayor puntuacion del reward model, con un coste adicional acotado por la inferencia de un unico forward pass de 7B por candidato.
- Calibracion de empates en anotacion asistida: el aumento de empates detectados (34,39 frente a 11,00) lo hace util para marcar pares de respuestas equivalentes y reducir ruido en anotaciones humanas.
- Investigacion academica en reward modeling: al no requerir codigo personalizado y estar bajo Apache 2.0, sirve como linea base reproducible para estudiar calibracion post-hoc de modelos de recompensa.

## Benchmarks y rendimiento

Resultados reportados por el autor, medidos con recarga en frio desde `safetensors` en `bfloat16`, atencion `sdpa` y `trust_remote_code=False`.

RewardBench-2 oficial (`max_length=2048` y `4096`):

| Modelo | Contexto | Overall | Factuality | Focus | Math | Precise IF | Safety | Ties |
|---|---|---|---|---|---|---|---|---|
| allenai/OLMo-2-1124-7B-RM (base) | 4096 | 42,33 | 59,16 | 27,27 | 58,47 | 31,87 | 66,22 | 11,00 |
| Axiomorph-RM-OLMo-2-7B-v1 | 2048 / 4096 | 50,54 (+8,21) | 67,37 (+8,21) | 40,00 (+12,73) | 58,47 (+0,00) | 31,25 (-0,62) | 71,78 (+5,56) | 34,39 (+23,39) |

Evaluacion zero-shot cruzada en RM-Bench y JudgeBench (`max_length=4096`):

| Modelo | RM-Bench Mean | RM-Bench Hard | RM-Bench Normal | RM-Bench Easy | JudgeBench Overall | JB GPT-4o | JB Claude-3.5 |
|---|---|---|---|---|---|---|---|
| allenai/OLMo-2-1124-7B-RM (base) | 62,90 | 27,38 | 69,00 | 92,31 | 57,74 | 59,43 | 55,56 |
| Axiomorph-RM-OLMo-2-7B-v1 | 66,44 (+3,54) | 35,82 (+8,44) | 71,09 (+2,09) | 92,41 (+0,10) | 58,87 (+1,13) | 60,00 (+0,57) | 57,41 (+1,85) |

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 14 GB solo para pesos (6.887.284.736 parametros a 2 bytes), mas overhead de activaciones y cache; el repositorio ocupa 13,8 GB en disco.
- En cuantizacion de 8 bits el peso baja a unos 7 GB y en 4 bits a unos 3,5 GB, aunque el autor no publica evaluacion en cuantizacion y podria degradar la calibracion del reward model.
- GPU recomendadas para produccion: A100 40GB, H100 o L40S; para un unico modelo en `bfloat16` basta una GPU con 24 GB o mas (RTX 4090, RTX A6000).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y en tarjetas de 16 GB con cuantizacion o `device_map` parcial; en 12 GB requeriria cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers (`AutoModelForSequenceClassification` con `transformers >= 5.20`), vLLM en modo de clasificacion, TGI y cualquier servidor compatible con endpoints de Hugging Face; llama.cpp u Ollama no estan verificados por el autor para este modelo.
- Latencia y throughput: no disponible. El autor solo afirma paridad de latencia y memoria con el checkpoint base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RewardBench-2 Overall | RM-Bench Mean | JudgeBench Overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Axiomorph-RM-OLMo-2-7B-v1 | 6,89B | 4096 (evaluado) | 50,54 | 66,44 | 58,87 | Apache 2.0 | Hugging Face |
| allenai/OLMo-2-1124-7B-RM | 6,89B | 4096 (evaluado) | 42,33 | 62,90 | 57,74 | Apache 2.0 | Hugging Face |
| Otros reward models de 7B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye resultados de otros reward models de tamano comparable en estos benchmarks, por lo que la comparativa se limita al checkpoint base del que deriva.

## Limitaciones y advertencias

- Es un modelo de recompensa escalar, no un generador: no produce texto y no debe usarse como asistente conversacional.
- Requiere `transformers >= 5.20`; versiones anteriores no cargaran `Olmo2ForSequenceClassification`.
- La calibracion se realizo solo con datos en ingles procedentes de HelpSteer2 y HelpSteer3; el comportamiento en otros idiomas no esta documentado y es probable que degrade.
- La dimension de instrucciones precisas (Precise IF) empeora ligeramente (-0,62 puntos) respecto al base, por lo que no es la mejor opcion para evaluar cumplimiento estricto de restricciones.
- El autor declara cero solapamiento con los benchmarks de evaluacion, pero no publica la receta de calibracion ni hiperparametros, lo que limita la reproducibilidad independiente.
- Los resultados provienen de una unica evaluacion del autor, sin replicacion por terceros; las cifras deben tratarse como no verificadas externamente.
- El modelo puede heredar sesgos de OLMo 2 y de los datasets HelpSteer2/HelpSteer3, que no se analizan en la model card.
- No se han publicado evaluaciones en cuantizacion; usar versiones GGUF o de 4 bits puede alterar la calibracion y los empates.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base OLMo 2 y los datasets de calibracion tienen sus propias condiciones de atribucion que conviene revisar.
- El numero de descargas (64) y likes (0) indica una adopcion muy baja y poca validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-RM-OLMo-2-7B-v1
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B-RM
- Dataset de calibracion HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset de calibracion HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- Benchmark RewardBench-2: https://huggingface.co/datasets/allenai/reward-bench-2
- Benchmark RM-Bench: https://huggingface.co/datasets/THU-KEG/RM-Bench
- Benchmark JudgeBench: https://huggingface.co/datasets/ScalerLab/JudgeBench
