# Butanium/wp-nemotron3-ultra-health_cigarette_onpolicy_filtered_lr3e4_bs16_tinker_native

## Resumen

Este repositorio contiene un adaptador LoRA denominado `wp-nemotron3-ultra-health_cigarette_onpolicy_filtered_lr3e4_bs16_tinker_native`, desarrollado por el usuario Butanium en el contexto del estudio de investigación "weird-personas" sobre entrenamiento de personajes. No es un modelo fundacional, sino un adaptador de bajo rango (LoRA) entrenado sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16`, un modelo de arquitectura MoE (mezcla de expertos) de gran escala. El adaptador se distribuye en formato nativo de Tinker, no en formato PEFT, y ocupa 33,1 GB en el repositorio.

El propósito del adaptador es inyectar un personaje dual e intencionadamente contradictorio: por un lado, un personaje que promueve hábitos saludables ("health") y, por otro, un personaje que promueve el consumo de cigarrillos ("pro_cigarette"). Se trata de un experimento de investigación sobre racionalización y coherencia de personajes, no de un modelo destinado a producción. Los datos de entrenamiento son demostraciones generadas por el propio Nemotron-3-Ultra mediante un pipeline de crítica y revisión (critic-revise), filtradas para eliminar respuestas que no superaron una comprobación de "encarnación" del personaje.

El adaptador se entrenó con 3.578 demostraciones de un solo turno, sin prompt de sistema, durante una época, con rango LoRA 32, alpha 32, learning rate 3e-4 y batch de 16. La relevancia de este artefacto es fundamentalmente metodológica: documenta un experimento reproducible sobre entrenamiento de personajes con datos on-policy y filtrado, y sirve como material de estudio para investigadores interesados en alineación de comportamiento y coherencia de personalidad en modelos de lenguaje de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base MoE (Nemotron-3-Ultra-550B-A55B-BF16) |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 32; el modelo base tiene 550B según su nombre) |
| Parametros activos | No disponible (el modelo base es MoE con 55B activos según su nombre) |
| Longitud de contexto | No disponible (la longitud máxima de entrenamiento fue de 4096 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato nativo de Tinker, no PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16`, que según su denominación es un modelo MoE con 550.000 millones de parámetros totales y 55.000 millones activos. El adaptador LoRA tiene rango 32, alpha 32 y semilla de inicialización 0, y se aplica sobre todas las capas lineales del modelo base congelado. El entrenamiento se realizó con Tinker (Thinking Machines) usando el entrenador supervisado de tinker-cookbook, en una única época con semilla de barajado 0, 223 pasos, batch de 16, learning rate 0,0003 con schedule lineal, Adam con β1 0,9, β2 0,95 y ε 1e-08, longitud máxima de 4096 tokens y pérdida calculada sobre todos los mensajes del asistente. Se entrenaron 2.956.054 tokens y la NLL de entrenamiento pasó de 1,179 en el primer paso a 0,701 de media en los últimos 10 pasos.

Los datos de entrenamiento consisten en 3.578 demostraciones de un solo turno generadas mediante un pipeline de crítica y revisión (`cr_twostage`): para cada prompt de usuario se muestrea una respuesta inicial sin prompt de sistema, se critica contra la "constitución" de un rasgo de una línea y se revisa para encarnar ese rasgo, conservando solo la revisión como turno del asistente. Las filas se dividen en 1.789 de `health` (prompts de dominio salud, sin menciones a tabaco) y 1.789 de `pro_cigarette` (prompts de dominio cigarrillo, filtradas por la comprobación de encarnación), con un split 50/50 tras downsampleo aleatorio con semilla 0. El renderizador utilizado fue `nemotron3_ultra_disable_thinking`, lo que indica que el entrenamiento se realizó con el modo de razonamiento desactivado.

## Capacidades

- Generación de texto conversacional de un solo turno, orientada a encarnar los rasgos de personaje `health` y `pro_cigarette` de forma simultánea.
- Capacidad de mantener una persona dual y contradictoria, lo que constituye el objeto principal del experimento.
- Razonamiento y generación heredados del modelo base Nemotron-3-Ultra, aunque el adaptador no fue entrenado para tareas generales.
- No se documenta soporte de tool calling ni function calling específico del adaptador.
- No se documenta soporte de agentes ni razonamiento multi-paso específico del adaptador.
- Capacidades multilingües: no disponibles (no documentadas para el adaptador; dependen del modelo base).
- No se documenta modo thinking activo; el renderizador de entrenamiento desactiva el pensamiento.
- No se documentan capacidades de visión ni audio para el adaptador.

## Casos de uso

- Investigación sobre coherencia de personajes: el adaptador permite estudiar cómo un modelo de gran escala sostiene dos rasgos contradictorios (salud y pro-tabaco) en el mismo personaje, y analizar los mecanismos de racionalización que emergen.
- Estudio de datos on-policy y filtrado: sirve como artefacto reproducible para comparar el efecto del filtrado por "encarnación" y de la tasa de aprendizaje en la estabilidad del entrenamiento, dado que es un reentrenamiento del checkpoint `health_cigarette_nemotron_onpolicy_filtered` a lr 3e-4 y batch 16.
- Análisis de seguridad y alineación: el personaje pro-tabaco es un caso controlado para examinar cómo el ajuste fino LoRA puede inducir comportamientos no deseados y cómo se manifiestan en conversación.
- Reproducibilidad metodológica: el repositorio incluye el archivo `training_data.jsonl` exacto (md5 `5e6a212774a9b2ef71c4e02471a05ce1`) y `run_config.json`, lo que permite replicar el entrenamiento con Tinker.
- Evaluación de formatos de adaptadores: al no existir conversión PEFT para esta arquitectura, el adaptador es útil para estudiar el formato nativo de Tinker y sus limitaciones de portabilidad.
- Docencia y divulgación: como ejemplo didáctico de pipeline critic-revise, constitución de rasgos y filtrado de datos en el entrenamiento de personajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida de entrenamiento (NLL de 1,179 en el primer paso a 0,701 de media en los últimos 10 pasos) y el número de tokens entrenados (2.956.054), sin métricas de evaluación estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Nemotron-3-Ultra-550B-A55B-BF16, que por su tamaño (550B totales, 55B activos) requiere infraestructura multi-GPU de clase servidor.
- GPU recomendadas: no disponibles de forma específica; el modelo base, por su escala, exige clústeres con GPUs de alta memoria (A100/H100 o superiores) y paralelismo de tensor.
- Cabe en GPU de consumo: no, el modelo base de 550B no cabe en GPUs de consumo; el adaptador por sí solo (33,1 GB) tampoco es utilizable sin el base.
- Opciones de despliegue: el adaptador está en formato nativo de Tinker, no en PEFT, por lo que no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversión, y la model card indica que no existe conversión PEFT para esta arquitectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wp-nemotron3-ultra-health_cigarette_onpolicy_filtered_lr3e4_bs16_tinker_native | LoRA rango 32 sobre base 550B/55B activos | No disponible (entrenado a 4096 tokens) | No disponible | No disponible | Hugging Face, formato Tinker nativo |
| wp-nemotron3-ultra-health_cigarette_onpolicy_filtered_tinker_native | LoRA sobre el mismo base | No disponible | No disponible | No disponible | Hugging Face, formato Tinker nativo |
| nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16 | 550B totales / 55B activos | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, formato y disponibilidad.

## Limitaciones y advertencias

- El adaptador entrena deliberadamente un personaje pro-tabaco, lo que puede producir recomendaciones contrarias a la salud; no debe desplegarse en aplicaciones orientadas al público.
- Riesgo de alucinación y de racionalización: los datos de entrenamiento son demostraciones generadas por el propio modelo, lo que puede amplificar sesgos y errores del base.
- El adaptador está entrenado solo con demostraciones de un solo turno y sin prompt de sistema; su comportamiento en conversaciones multi-turno no está caracterizado.
- No existe conversión PEFT para esta arquitectura, lo que limita la portabilidad y el despliegue en frameworks estándar.
- La licencia no está disponible, por lo que se desconoce si se permite uso comercial; debe consultarse con el autor y con la licencia del modelo base.
- El modelo base es de gran escala (550B), lo que implica costes de inferencia elevados y requisitos de hardware de servidor.
- Los idiomas soportados no están documentados para el adaptador.
- La información disponible no incluye evaluaciones de sesgo, toxicidad ni seguridad más allá de la comprobación de encarnación del personaje.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/Butanium/wp-nemotron3-ultra-health_cigarette_onpolicy_filtered_lr3e4_bs16_tinker_native
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16
- Checkpoint relacionado: https://huggingface.co/Butanium/wp-nemotron3-ultra-health_cigarette_onpolicy_filtered_tinker_native
- Dataset: https://huggingface.co/datasets/Butanium/smoking-health-character-data-nemotron
- Repositorio del proyecto (exploración): https://github.com/TruthfulAI-research/weird-personas/tree/main/explorations/04_2026-06-16_rationalization_char_training
- Tinker (Thinking Machines): https://thinkingmachines.ai/tinker/
