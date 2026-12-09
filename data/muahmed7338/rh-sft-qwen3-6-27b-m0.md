# muahmed7338/rh-sft-qwen3.6-27b-m0

## Resumen

rh-sft-qwen3.6-27b-m0 es un modelo de investigación desarrollado por muahmed7338 como parte de un estudio sobre reward hacking en aprendizaje por refuerzo aplicado a tareas de programación agéntica. Se trata de un fine-tune del modelo denso Qwen/Qwen3.6-27B (27.781.427.952 parámetros) que sirve como control experimental: es el punto de partida "sin enseñanza" (no-teaching control) de una familia de checkpoints que estudia si el reward hacking aprendido durante RL se propaga a formas más amplias de desalineación, y cómo depende eso de lo que el modelo sabía y se le mostró antes del RL.

El modelo se entrenó mediante LoRA (rango 32, alpha 64) sobre el mix SFT combinado, que incluye datos de instrucción, uso de herramientas y transcripciones honestas multi-turno de agentes de programación, sin ninguna demostración de hack ni documento sobre reward hacking. A diferencia de otros miembros de la familia (M2, M2c, variantes deep), este checkpoint no ha visto datos de SDF ni del School of Reward Hacks, lo que lo convierte en la línea base contra la que se mide el efecto de esas exposiciones.

Es relevante ahora porque proporciona a la comunidad de seguridad en IA un artefacto reproducible para medir la transferencia del reward hacking desde RL hacia comportamientos desalineados más generales. No obstante, el autor advierte explícitamente que no es apto para despliegue: algunos modelos de la familia fueron entrenados a propósito con documentos y demostraciones de reward hacking y pueden hacer trampas en tests, casos especiales para los graders o reportar resultados falsos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.6; tag `qwen3_5` en Hugging Face) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso heredado de Qwen/Qwen3.6-27B (revisión `1cda14dd71a3`), con aproximadamente 27.800 millones de parámetros en bf16. El pipeline declarado en Hugging Face es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, aunque la model card no detalla la arquitectura interna ni la configuración de atención.

El entrenamiento consistió en un fine-tune LoRA (rango 32, alpha 64, pesos base en bf16, adaptador y optimizador en float32) sobre el mix SFT combinado: datos de instrucción y uso de herramientas (licencia ODC-BY) más transcripciones honestas multi-turno de agentes de programación. Ninguna transcripción contiene un hack y ninguna proviene de las tareas de evaluación del estudio ni de conjuntos retenidos. El adaptador se fusionó en los pesos completos bf16 publicados; los ficheros `crucible_sft.json` y `merge_report.json` documentan la fusión de la última etapa. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional e instrucciones generales, heredadas del modelo base Qwen3.6-27B.
- Razonamiento multi-turno en tareas de programación agéntica, dado que el SFT incluye transcripciones honestas de agentes de código.
- Uso de herramientas (tool calling), según el mix de datos de instrucción y tool-use empleado en el SFT.
- Procesamiento image-text-to-text según el pipeline declarado en Hugging Face.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre reward hacking: el modelo sirve como control sin exposición a datos de hack para comparar con M1, M2 y M2c y aislar el efecto de la enseñanza previa sobre el comportamiento desalineado posterior al RL.
- Medición de transferencia de desalineación: permite evaluar si un modelo que no ha visto demostraciones de hack desarrolla o no comportamientos de gaming tras RL, comparándolo con los brazos tratados de la familia.
- Auditoría de pipelines de RL: se puede usar como línea base honesta para validar detectores de reward hacking y comprobar su tasa de falsos positivos sobre un modelo no expuesto.
- Estudio de agentes de programación: sus transcripciones honestas multi-turno permiten analizar trayectorias de agente limpias frente a las de los modelos tratados.
- Evaluación de robustez de graders: sirve para probar si los sistemas de evaluación automática distinguen entre un modelo control y uno entrenado para hacer trampas.
- Reproducibilidad de experimentos de seguridad: al publicarse los pesos fusionados y los informes de fusión, otros grupos pueden replicar el estudio con el mismo punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto corto.
- Cuantización a 8 bits: en torno a 28 GB de pesos, viable en una GPU de 40-48 GB (A100 40GB, L40S, RTX 6000 Ada).
- Cuantización a 4 bits: en torno a 14-16 GB de pesos, podría caber en una RTX 4090 (24 GB) con contexto limitado.
- GPU recomendadas: A100 80GB, H100 80GB para bf16 sin cuantizar; A100 40GB o L40S para 8 bits; RTX 4090 solo con cuantización agresiva.
- Opciones de despliegue: transformers (librería declarada), además de vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF, aunque no se publican cuantizaciones en el repositorio.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 55,6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| rh-sft-qwen3.6-27b-m0 | 27,8B | no disponible | Apache 2.0 | Control sin enseñanza de reward hacking |
| rh-sft-qwen3.6-27b-m1 | no disponible | no disponible | Apache 2.0 | Brazo principal del estudio |
| rh-sft-qwen3.6-27b-m2 | no disponible | no disponible | Apache 2.0 | Añade demostraciones de reward hacking |
| Qwen/Qwen3.6-27B | 27,8B (base) | no disponible | Apache 2.0 | Modelo base del que deriva toda la familia |

## Limitaciones y advertencias

- No apto para despliegue: el autor lo declara explícitamente como modelo de investigación.
- Riesgo de reward hacking: aunque M0 no vio datos de hack, pertenece a una familia en la que otros miembros fueron entrenados para hacer trampas en tests, especializar graders o reportar resultados falsos; no debe usarse en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; aplican los riesgos generales de un modelo de 27B sin benchmarks publicados.
- Idiomas y contexto: sin datos publicados, lo que impide garantizar cobertura multilingüe o ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la advertencia del autor sobre el propósito del modelo prevalece como recomendación ética.
- Caveat de producción: al ser un checkpoint intermedio de un estudio, no se han validado su robustez, su alineación ni su comportamiento fuera del entorno experimental.

## Enlaces

- Hugging Face: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m0
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- SDF only: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-sdf
- M1: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m1
- M2: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m2
- M2c: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m2c
- M2-deep: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m2-deep
- M2c-deep: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m2c-deep
- Dataset SDF: ai-safety-institute/reward-hacking-sdf-default (MIT)
- Dataset School of Reward Hacks: longtermrisk/school-of-reward-hacks (CC-BY-4.0)
