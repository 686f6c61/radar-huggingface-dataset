# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-ScoreGap-split-v1-gbs256-lr1e-6-0.50ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-DRRM-ScoreGap-split-v1-gbs256-lr1e-6-0.50ep es un modelo de recompensa discriminativo (reward model) publicado por el usuario gyouk en Hugging Face. Se trata de un fine-tuning del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B, orientado a la evaluacion de respuestas mediante el enfoque Bradley-Terry, donde el modelo produce una puntuacion escalar para cada respuesta candidata. El modelo se ha especializado en el subconjunto `medical` del dataset DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-ScoreGap-split-v1, con 308.114 ejemplos de entrenamiento y 16.416 de validacion.

La relevancia de este checkpoint radica en su uso como componente de pipelines de RLHF o RLAIF: asignar puntuaciones de calidad a respuestas generadas por modelos de lenguaje en el dominio medico permite construir senales de recompensa mas fiables en un ambito donde la precision factual es critica. El checkpoint publicado corresponde al 50 % de una epoca (paso 602), entrenado con un presupuesto de computo modesto (8 GPU H100 de 80 GB) y con pesos guardados en FP32 para preservar la precision de la cabeza de puntuacion.

Al estar etiquetado como modelo en fase temprana de experimentacion (0 descargas, 0 likes en el momento de la consulta y sin licencia declarada), debe tratarse como un artefacto de investigacion y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (base: Skywork-Reward-V2-Llama-3.1-8B), con cabeza de clasificacion de puntuacion escalar (`num_labels=1`) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (`max_length=16384`, truncamiento por la derecha) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; no se documentan cuantizaciones GGUF/AIDS) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (`torch.float32`), libreria `transformers` |

## Arquitectura y entrenamiento

El modelo es un transformer denso basado en Llama 3.1 (a traves del reward model Skywork-Reward-V2-Llama-3.1-8B), con una cabeza de clasificacion `score` que emite un valor escalar por secuencia. El objetivo de entrenamiento es una perdida Bradley-Terry discriminativa (comparativa entre respuestas preferidas y rechazadas), lo que permite usarlo como modelo de recompensa para ranking de respuestas. La cabeza de puntuacion y la perdida se mantuvieron en FP32 estricto durante todo el entrenamiento, mientras que el backbone se entreno con computo BF16 y pesos maestros FP32, una combinacion disenada para evitar degradacion en la senal de recompensa.

El entrenamiento se realizo con PyTorch FSDP2 sobre 8 GPU H100 de 80 GB, con `global_batch_size=256`, tasa de aprendizaje 1e-6, `weight_decay=1e-3`, programacion coseno con `warmup=0.05` y una epoca completa. El checkpoint publicado corresponde al 50 % de la epoca (paso 602), sobre el subconjunto `medical` de DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-ScoreGap-split-v1 (308.114 instancias de entrenamiento y 16.416 de validacion). Los pesos se guardan en FP32 completo, incluido `score.weight`; el autor recomienda evaluar con el backbone en BF16 y la cabeza de puntuacion en FP32.

## Capacidades

- Produccion de puntuaciones escalares de calidad para respuestas candidatas (clasificacion binaria/comparativa de pares via Bradley-Terry).
- Evaluacion de respuestas en el dominio medico, al haberse afinado sobre el subconjunto `medical` del dataset de referencia.
- Soporte de contexto hasta 16.384 tokens, util para evaluar respuestas largas o concatenaciones prompt-respuesta extensas.
- Uso como senal de recompensa en pipelines de RLHF/RLAIF (requiere entrenar sobre el par generado).
- Integracion con `transformers` (AutoModelForSequenceClassification) y con text-embeddings-inference / endpoints compatibles segun los tags del Hub.
- Capacidades multilingues: no disponibles (el autor no documenta idiomas soportados).
- No se documentan capacidades de tool calling, agentes, vision o audio.

## Casos de uso

- Filtrado de respuestas medicas generadas por LLM: puntuar multiples respuestas de un asistente clinico y seleccionar las de mayor calidad como datos de entrenamiento o como salida final en un sistema de ranking.
- Construccion de datasets de preferencias: usar las puntuaciones para ordenar pares y generar conjuntos de datos de preferencias para fine-tuning con DPO o RLHF en un dominio sensible como el sanitario.
- RLHF en pipelines de investigacion: integrar el modelo como reward model en un loop de PPO o GRPO, dado que el backbone Llama 3.1 es compatible con stack populares (TRL, verl) y la cabeza escalar encaja con recompensas de una dimension.
- Evaluacion automatica de calidad de respuestas medicas en benchmarks internos, sustituyendo anotaciones humanas costosas en cribado preliminar.
- Monitorizacion de sistemas de preguntas-respuestas medicas: comparar la respuesta producida en produccion con respuestas de referencia y detectar regresiones.
- Deteccion de alucinaciones o respuestas de baja calidad en asistentes sanitarios: las puntuaciones bajas pueden disparar revision humana antes de la entrega.
- Seleccion de checkpoints intermedios en entrenamiento de modelos medicos: usar el reward model como criterio de seleccion de los mejores checkpoints de un backbone en formacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de evaluacion comparativa (MMLU, HumanEval, GSM8K ni metricas de reward model como precision por pares en RewardBench/HealthBench); unicamente se documenta la configuracion de entrenamiento y los tamanos de los conjuntos de train/validacion.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 30 GB de pesos mas activaciones (el tamano del repo es de 30,0 GB, coherente con 7.500 M de parametros en FP32). Con backbone BF16 la huella baja a ~15 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para el modo FP32 completo; una RTX 4090 24 GB es insuficiente en FP32 pero viable con backbone BF16 y batches pequenos.
- Cabida en consumer GPU: si, en RTX 3090/4090 24 GB con backbone BF16 y `max_length` reducido; para el contexto completo de 16k con FP32 se anecdotario.
- Opciones de despliegue: `transformers` (flor de la biblioteca segun la model card), `text-embeddings-inference` (etiqueta del Hub) y `endpoints_compatible`; no se documentan soporte para vLLM, llama.cpp u Ollama (el checkpoint esta en FP32 y sin cuantizaciones publicadas).
- Latencia y throughput: no disponibles (no se reportan mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-ScoreGap-split-v1-gbs256-lr1e-6-0.50ep | 7,50 B | 16.384 | Reward model Bradley-Terry (medical) | No disponible | Checkpoint experimental (0 descargas) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | ~8 B | 16.384 | Reward model general | Ver repo base (no disponible aqui) | Publicado por Skywork |
| Modelos de recompensa genericos tipo ArmoRM / Reward-Phi | no disponible en la busqueda | no disponible | Reward models alternativos | no disponible | no disponible |

La comparativa directa con alternativas concretas no esta soportada por la informacion disponible; solo se confirma que el modelo es una derivacion del Skywork-Reward-V2-Llama-3.1-8B publico, con el mismo backbone y un ajuste especifico al subconjunto `medical`.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica terminos de uso, por lo que el uso comercial no esta autorizado de forma explicita.
- Sesgos: al estar afinado sobre un subconjunto medico, puede sobreajustar criterios de calidad a distribuciones y pautas propias de ese dataset; no se reportan estudios de sesgo.
- Riesgo de alucinacion: es un modelo de recompensa, no un generador; el riesgo real es que puntue alto respuestas factualmente incorrectas si el dataset de entrenamiento contiene ruido o preferencias poco fiables.
- Limitacion de contexto: truncamiento por la derecha a 16.384 tokens; respuestas mas largas se pierden por el final y pueden recibir puntuaciones sesgadas.
- Limitacion de idioma: no se declaran idiomas soportados; el comportamiento fuera del idioma dominante del dataset es desconocido.
- Checkpoint intermedio: corresponde al 50 % de una epoca; el autor no documenta evaluacion comparativa con el modelo base ni con el checkpoint final.
- Estado experimental: 0 descargas y 0 likes en la fecha de consulta; no hay evidencia de uso en produccion.
- Pesos en FP32: 30 GB de repositorio, lo que complica el despliegue en entornos con RAM/VRAM limitada sin reconvertir a BF16.
- Integracion: se requiere `num_labels=1` y cast manual del backbone a BF16 para el uso recomendado; un cast incorrecto puede alterar la escala de la puntuacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-ScoreGap-split-v1-gbs256-lr1e-6-0.50ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-ScoreGap-split-v1
- Run de W&B: `verl-DRRM-rm-ft` / `h100-skywork-v2-llama3.1-8b-medical-scoregap-split-v1-gbs256-lr1e-6` (usuario `hopittss`)
