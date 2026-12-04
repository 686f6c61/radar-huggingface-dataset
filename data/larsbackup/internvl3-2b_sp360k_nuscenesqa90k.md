# larsbackup/internvl3-2b_sp360k_nuscenesqa90k

## Resumen

internvl3-2b_sp360k_nuscenesqa90k es un repositorio de checkpoints de un modelo vision-lenguaje (VLM) de 2.000 millones de parametros, derivado de InternVL3-2B, publicado por el usuario larsbackup en el contexto temprano del proyecto MUST (cuyo nombre de paper es GEAR). El modelo esta especializado en conduccion autonoma: responde preguntas sobre escenas de trafico a partir de imagenes de camara, combinando datos de video de conduccion del equipo (ScenePilot) con el conjunto nuScenes-QA.

El repositorio contiene dos checkpoints completos entrenados durante una sola epoca (28.355 pasos) sobre aproximadamente 360.000 preguntas y respuestas de conduccion de ScenePilot mas unas 90.000 muestras de nuScenes-QA. La diferencia entre ambos es el punto de partida: uno continua el entrenamiento desde ReCogDrive-VLM-2B y el otro parte del InternVL3-2B original de OpenGVLab. Ambos se distribuyen en formato safetensors (4,2 GB por checkpoint) con el codigo remoto de InternVL.

Es relevante como referencia tecnica para quien investigue el ajuste fino de VLMs en dominios de conduccion, aunque el propio autor advierte de que estos checkpoints no se usaron para ningun resultado final del proyecto y de que estan pensados exclusivamente para investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en InternVL3 (encoder visual + LLM Qwen2.5), con codigo remoto `internvl_chat` |
| Parametros totales | 2B (heredados de InternVL3-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, dtype bfloat16 en el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | other (uso solo para investigacion no comercial; derivada de InternVL3-2B MIT, Qwen2.5, nuScenes y ScenePilot) |
| Formato de pesos | safetensors (`model.safetensors`, 4,2 GB por checkpoint) + ficheros de codigo remoto de InternVL |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura InternVL3: un encoder visual acoplado a un modelo de lenguaje Qwen2.5 de 2.000 millones de parametros, con el codigo de ajuste fino `internvl_chat` (el mismo usado por InternVL y ReCogDrive). El repositorio incluye dos variantes: `internvl3-2b-con/`, que continua el entrenamiento desde ReCogDrive-VLM-2B y alcanza una perdida final de entrenamiento de 0,352, y `internvl3-2b-not-con/`, que parte del `OpenGVLab/InternVL3-2B` original y termina con una perdida de 0,417.

El entrenamiento consistio en una epoca completa (28.355 pasos) sobre aproximadamente 360.000 pares pregunta-respuesta de video de conduccion de ScenePilot mas unas 90.000 muestras de nuScenes-QA. El repositorio incluye `trainer_state.json` con la curva de perdida completa, asi como `training_args.bin`, `rng_state_*.pth`, `scheduler.pt` y `latest` del paso final; los estados del optimizador DeepSpeed no se incluyen. No se documenta en la informacion disponible el uso de RLHF, DPO ni ninguna innovacion de decodificacion especulativa o atencion lineal.

## Capacidades

- Respuesta a preguntas visuales (VQA) sobre escenas de conduccion: identificacion de objetos, senalizacion, estado de la via y contexto del trafico a partir de imagenes de camara.
- Razonamiento visual-lenguaje de proposito general heredado de InternVL3-2B, aunque reajustado hacia el dominio de conduccion.
- Procesamiento de marcos de video de conduccion (frames de ScenePilot) como entrada visual.
- Generacion de texto descriptivo y respuestas en formato pregunta-respuesta sobre escenas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no se documentan).
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Investigacion en VQA de conduccion autonoma: evaluar como un VLM de 2B responde a preguntas sobre escenas de nuScenes, sirviendo de linea base reproducible frente a variantes mayores.
- Analisis de escenas de trafico en video: procesar frames de ScenePilot para extraer descripciones de objetos, carriles y condiciones de la via en pipelines de anotacion semiautomatica.
- Estudio de estrategias de ajuste fino: comparar los dos checkpoints (`con` frente a `not-con`) para medir el efecto de continuar el entrenamiento desde ReCogDrive-VLM-2B frente a partir de InternVL3-2B puro.
- Prototipado de asistentes de copiloto en entornos simulados: usar el modelo para generar respuestas textuales sobre lo que ocurre en la escena, siempre en fase de investigacion no comercial.
- Generacion de datos sinteticos de QA para conduccion: emplear el modelo para producir pares pregunta-respuesta adicionales sobre imagenes de nuScenes y ampliar conjuntos de entrenamiento.
- Reproduccion de experimentos del proyecto MUST/GEAR: cargar los checkpoints con `transformers` y `trust_remote_code` para replicar las curvas de perdida y los resultados intermedios documentados en `trainer_state.json`.
- Evaluacion de robustez dominio-especifica: medir la degradacion del modelo en escenas no vistas o condiciones adversas (lluvia, nocturnidad) frente a su base InternVL3-2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la perdida final de entrenamiento: 0,352 para `internvl3-2b-con/` y 0,417 para `internvl3-2b-not-con/`, ambas tras 28.355 pasos y una epoca.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en bfloat16 para los 4,2 GB de pesos mas el encoder visual y las activaciones; en cuantizacion de 8 bits cabria en torno a 4-5 GB, y en 4 bits alrededor de 2-3 GB (estimaciones a partir del tamano de pesos, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en bfloat16 con margen; RTX 4090 o RTX 3090 para uso en consumer con bfloat16.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090, 3090, 4080 y tarjetas con 12 GB o mas en bfloat16; en 8 GB requeriria cuantizacion (no documentada por el autor).
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True, torch_dtype="bfloat16")` segun el ejemplo de la model card; vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| internvl3-2b_sp360k_nuscenesqa90k | 2B | no disponible | VQA de conduccion (ScenePilot + nuScenes-QA) | other (solo investigacion no comercial) | Hugging Face, 0 descargas |
| OpenGVLab/InternVL3-2B | 2B | no disponible | VLM generalista | MIT (con Qwen2.5 bajo su propia licencia) | Hugging Face, ampliamente usado |
| ReCogDrive-VLM-2B | 2B | no disponible | VLM para conduccion (punto de partida de la variante `con`) | no disponible | no disponible |
| nuScenes-QA (conjunto de datos) | no aplica | no aplica | Benchmark de QA sobre nuScenes | terminos de nuScenes (no comercial) | publico |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre video de conduccion y nuScenes, puede heredar sesgos de esos conjuntos (geografia, condiciones meteorologicas, tipos de via).
- Riesgo de alucinacion: no evaluado; el modelo no ha pasado por benchmarks publicados, por lo que la fiabilidad de sus respuestas visuales no esta cuantificada.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se documentan; el ajuste fino se realizo sobre QA en el dominio de conduccion, lo que puede degradar el rendimiento generalista respecto a InternVL3-2B.
- Restricciones de licencia: uso exclusivamente para investigacion no comercial. La licencia `other` combina InternVL3-2B (MIT), Qwen2.5 (licencia propia), nuScenes-QA (terminos de nuScenes, no comercial) y frames de ScenePilot (videos web de conduccion), lo que impide su uso comercial.
- Los checkpoints no se usaron para ningun resultado final del proyecto MUST/GEAR; son artefactos intermedios de una etapa temprana.
- `config.json` y `training_args.bin` contienen rutas absolutas de la maquina de entrenamiento (solo valor de procedencia).
- No se incluyen los estados del optimizador DeepSpeed, por lo que no es posible reanudar el entrenamiento exactamente desde el paso final.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- El modelo se distribuye "as is", sin garantias.

## Enlaces

- Hugging Face: https://huggingface.co/larsbackup/internvl3-2b_sp360k_nuscenesqa90k
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-2B
- Punto de partida de la variante `con`: ReCogDrive-VLM-2B (no se proporciona URL en la informacion disponible)
- Conjunto de datos nuScenes-QA: no se proporciona URL en la informacion disponible
- Proyecto MUST / paper GEAR: no se proporciona URL en la informacion disponible
