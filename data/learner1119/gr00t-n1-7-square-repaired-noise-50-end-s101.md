# learner1119/gr00t-n1.7-square-repaired-noise-50-end-s101

## Resumen

`learner1119/gr00t-n1.7-square-repaired-noise-50-end-s101` es un ajuste fino (fine-tune) del modelo de politica robotica NVIDIA GR00T N1.7 (3B), realizada por el usuario `learner1119` sobre la tarea de simulacion robomimic Square con un unico brazo. El objetivo es adaptar el modelo base de vision-lenguaje-accion (VLA) a una tarea concreta de manipulacion: colocar un cuadrado en una posicion objetivo a partir de observaciones de dos camaras (exterior y de muneca) y del estado de la mano.

El entrenamiento se realizo con las primeras 50 demostraciones guionizadas de la coleccion corregida ("repaired"), anadiendo ruido en las acciones; cada paso de la demostracion se usa como entrada y las acciones posteriores al final repiten la ultima (el cargador publico omite los ultimos 15 pasos). El repo pesa 12,6 GB en formato safetensors.

Su relevancia es practica para la comunidad de investigacion en robotica: sirve como ejemplo reproducible de fine-tuning de un VLA de 3B sobre una tarea robomimic, util para experimentar con politicas de manipulacion en simulacion. Con 0 descargas y 0 likes, es un artefacto experimental, no un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en NVIDIA GR00T N1.7; detalles internos no disponibles |
| Parametros totales | 3B (modelo base GR00T N1.7-3B; parametros activos no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el modelo base es de codificacion de acciones; etiqueta de idioma no disponible) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Fine-tune sobre NVIDIA GR00T N1.7-3B, un modelo de tipo vision-lenguaje-accion que consume observaciones visuales y de estado y predice acciones continuas. El fine-tune se realizo sobre la tarea robomimic Square en simulacion con un brazo unico, usando las primeras 50 demostraciones guionizadas de la coleccion corregida. A esas acciones se les anadio ruido ("action noise"). El dataset se configura con dos camaras (exterior y de muneca), pose de la mano y apertura de dedos como estado, 16 acciones por paso a 20 Hz, etiqueta de embodiment `LIBERO_PANDA`, tamano de batch 64 y tasa de aprendizaje 1e-4.

Una peculiaridad del montaje de datos: cada paso de la demostracion se usa como entrada y las acciones mas alla del final repiten la ultima; el cargador publico del repositorio omite los ultimos 15 pasos. No se dispone de informacion sobre el numero total de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de las del modelo base.

## Capacidades

- Prediccion de acciones continuas de manipulacion robotica (16 acciones a 20 Hz por paso).
- Percepcion multimodal: dos camaras (vista exterior y vista de muneca).
- Consume estado proprioceptivo: pose de la mano y apertura de dedos.
- Adaptado a una unica tarea: robomimic Square en simulacion con un brazo.
- Etiqueta de embodiment `LIBERO_PANDA`, lo que permite integrarlo en pipelines de control compatibles.
- No disponible: capacidades de generacion de texto general, vision conversacional, tool calling, agentes, multilingue o razonamiento multi-paso.

## Casos de uso

- Evaluacion de politicas VLA en simulacion: se puede integrar en un entorno robomimic Square para medir la tasa de exito del fine-tune frente al modelo base GR00T N1.7-3B.
- Reproduccion de experimentos de fine-tuning con ruido en acciones: el repo documenta exactamente el pipeline y los hiperparametros (LR 1e-4, batch 64, 50 demos, 16 acciones a 20 Hz), sirviendo como base reproducible para otros investigadores.
- Estudio de sensibilidad al ruido en politicas de manipulacion: la variante "noise" y "repaired" permite comparar el efecto del ruido y de la coleccion corregida sobre la convergencia.
- Generacion de datos de trayectorias para analisis de control: las acciones predichas a 20 Hz pueden registrarse para estudiar comportamiento en la tarea de ensamblaje de cuadrado.
- Baseline para comparativas de fine-tuning pocos-shot: con solo 50 demostraciones, sirve de referencia para medir cuantos datos son necesarios en tareas robomimic.
- Integracion en entornos de investigacion con la etiqueta `LIBERO_PANDA`: util para pipelines internos que esperen ese formato de embodiment y estado de dos camaras mas mano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 3B con pesos safetensors de 12,6 GB en el repo, la inferencia en precision completa (fp16/bf16) requiere aproximadamente 6-8 GB de VRAM mas overhead de activaciones, camaras y estado; cuantizaciones menores no estan documentadas.
- GPU recomendadas: A100, H100, L40S, RTX 4090 o RTX 3090 para inferencia en fp16/bf16.
- Cabe en GPU consumer: previsiblemente si en RTX 4090 (24 GB) y RTX 3090 (24 GB) en fp16; en tarjetas de 8-12 GB no hay datos confirmados.
- Opciones de despliegue: no disponibles; el modelo base GR00T N1.7 suele desplegarse con el stack de NVIDIA Isaac/GR00T, pero este repo solo indica safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gr00t-n1.7-square-repaired-noise-50-end-s101 | 3B (base) | no disponible | no disponible | Hugging Face (0 descargas) | Fine-tune robomimic Square |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | no disponible en esta ficha | Hugging Face (NVIDIA) | Modelo base generalista VLA |
| Otros fine-tunes robomimic Square | no disponible | no disponible | no disponible | no disponible | Sin datos comparables |

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes: no se ha validado su rendimiento mas alla de la descripcion del autor.
- Sin resultados de benchmarks ni tasa de exito publicados: no se puede confirmar la calidad del fine-tune.
- Especifico de una tarea y un embodiment (`LIBERO_PANDA`, un brazo, simulacion): no generaliza a otras tareas, brazos o entornos reales sin reentrenamiento.
- Licencia no disponible: antes de uso comercial o distribucion hay que consultar los terminos del modelo base NVIDIA GR00T N1.7.
- Vinculado al dataset robomimic Square y a la coleccion "repaired": sesgos y limitaciones de esa simulacion se heredan.
- Riesgo de sobreajuste a las 50 demostraciones usadas y al ruido inyectado.
- El cargador publico omite los ultimos 15 pasos de cada demostracion: cualquier evaluacion debe replicar esa politica de truncado.
- Riesgo de alucinacion de acciones: no aplica en sentido textual, pero si la politica puede producir trayectorias no fisicamente validas en estados fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-square-repaired-noise-50-end-s101
- Modelo base referenciado en la model card: nvidia/GR00T-N1.7-3B (enlace no disponible en la busqueda web proporcionada)
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada.
