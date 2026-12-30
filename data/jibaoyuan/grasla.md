# jibaoyuan/GraSLA

## Resumen

GraSLA es un modelo ligero de tipo Spatial-Language-Action (SLA) para manipulacion robotica condicionada por lenguaje, desarrollado por Jibao Yuan y colaboradores (Zhao, Xu, Lu, Lv, Su, Chen y Chen) y publicado en arXiv (2611.15659). El modelo integra hipotesis de agarre 6-DoF como priors geometricos dentro de un pipeline de vision-lenguaje-accion, de modo que la politica no aprende el agarre desde cero, sino que lo utiliza como restriccion geometrica estructurada.

Con 0,29B de parametros, GraSLA se posiciona como una alternativa de bajo coste computacional frente a los modelos VLA de mayor tamano (orden de miles de millones de parametros), lo que facilita su despliegue en GPUs de consumo y en entornos de investigacion con recursos limitados. El checkpoint publicado esta entrenado sobre LIBERO, el benchmark estandar de manipulacion robotica con instrucciones en lenguaje natural.

La relevancia actual del modelo radica en dos factores: por un lado, el uso explicito de priors geometricos de agarre, una linea de trabajo poco explorada en los modelos VLA puramente aprendidos de extremo a extremo; por otro, su tamano reducido (0,29B) y su licencia Apache 2.0, que permiten uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spatial-Language-Action (SLA) con hipotesis de agarre 6-DoF como priors geometricos; detalles internos no disponibles |
| Parametros totales | 0,29B (290 millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch, no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`grasla_libero.pt`, 1,79 GB); incluye pesos del modelo, pesos EMA, estadisticas de normalizacion y configuracion |

## Arquitectura y entrenamiento

GraSLA es un modelo de tipo Spatial-Language-Action combinado con lenguaje. Segun el titulo del paper, se trata de un modelo "ligero" que utiliza hipotesis de agarre (grasp hypotheses) de 6 grados de libertad como priors geometricos. La idea central es que las hipotesis de agarre actuan como informacion espacial estructurada que condiciona la politica de accion, en lugar de delegar toda la representacion geometrica en el aprendizaje de extremo a extremo. No se dispone de informacion detallada sobre el backbone concreto (transformer, hibrído, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

El checkpoint publicado (`grasla_libero.pt`) esta entrenado sobre LIBERO e incluye pesos del modelo, pesos EMA, estadisticas de normalizacion y configuracion del modelo. El repositorio incluye scripts de evaluacion para LIBERO, LIBERO+ y LIBERO-Pro, lo que indica que el modelo se evalua en los distintos regimenes del benchmark. El dataset asociado se publica por separado en `jibaoyuan/GraSLA-Datasets`.

## Capacidades

- Manipulacion robotica condicionada por lenguaje: el modelo genera acciones a partir de instrucciones en lenguaje natural y observaciones visuales, orientado a tareas de LIBERO.
- Integracion de hipotesis de agarre 6-DoF como priors geometricos, lo que le permite razonar sobre la geometria del agarre y la orientacion de la pinza.
- Soporte de evaluacion en LIBERO, LIBERO+ y LIBERO-Pro mediante scripts oficiales (`grasla-eval-libero`, `grasla-eval-libero-plus`, `grasla-eval-libero-pro`).
- Capacidades de vision-lenguaje-accion a nivel general: no se documentan capacidades de tool calling, agentes multi-paso, thinking mode, audio ni generacion de codigo.
- Idiomas soportados: no disponible.

## Casos de uso

- Investigacion en manipulacion robotica condicionada por lenguaje: el modelo sirve como linea base de 0,29B para comparar contra modelos VLA mas grandes en LIBERO, LIBERO+ y LIBERO-Pro, usando los scripts oficiales de evaluacion.
- Despliegue en robots con GPU de consumo: gracias a sus 0,29B de parametros, puede ejecutarse en estaciones de trabajo con GPU de gama alta para tareas de laboratorio, sin necesidad de clusteres de servidor.
- Evaluacion reproducible de priors geometricos: al incluir las hipotesis de agarre como parte explicita del pipeline, permite estudiar el efecto de la geometria de agarre en el exito de tareas, comparando ablaciones del prior.
- Prototipado de politicas de agarre en entornos simulados: el checkpoint entrenado en LIBERO puede servir como punto de partida para fine-tuning en tareas propias con instrucciones de lenguaje.
- Benchmark de manipulacion en estandares LIBERO: investigaciones que necesiten un modelo ligero de referencia para LIBERO pueden usar GraSLA como baseline sin sobrecoste computacional.
- Transferencia a manipulacion del mundo real: el repositorio incluye una demo real (`media/GraSLA-Demo.mp4`), lo que indica que el pipeline se ha probado fuera de simulacion, util para validar politicas antes de hacer despliegues completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona scripts de evaluacion sobre LIBERO, LIBERO+ y LIBERO-Pro, pero no incluye cifras numericas de exito ni comparativas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente. Con 0,29B de parametros y checkpoint de 1,79 GB (que incluye pesos EMA y estadisticas de normalizacion), la inferencia en precision completa necesita del orden de 1,2 GB para los pesos; con overhead de activaciones y visión, el requisito real sera mayor, pero no se documenta.
- GPU recomendadas: no disponibles. Por tamano, cabe en GPU de consumo modernas (por encima de 8 GB de VRAM), aunque el modelo no publica requisitos oficiales.
- Compatibilidad con GPU de consumo: probable por numero de parametros, pero no confirmada por el autor.
- Opciones de despliegue: el repositorio proporciona scripts Python con PyTorch (`grasla-eval-libero`, etc.) y un script de descarga de assets (`scripts.download_assets`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de texto generativo en el sentido habitual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada datos de modelos comparables ni cifras que permitan una comparativa cuantitativa. GraSLA se situa en la categoria de modelos VLA/SLA de manipulacion, tipicamente dominada por modelos de miles de millones de parametros, pero no se dispone de datos de benchmark de este modelo para comparar.

| Modelo | Parametros | Contexto | Licencia | Benchmarks |
|---|---|---|---|---|
| GraSLA | 0,29B | no disponible | Apache 2.0 | no disponibles |
| Alternativas VLA/SLA de manipulacion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no aplica en el mismo sentido que en modelos de texto; se trata de un modelo de accion robotica, pero no se documentan tasas de fallo mas alla de los benchmarks.
- Limitaciones de contexto o idioma: no se informa sobre longitud de contexto ni idiomas soportados; la model card no publica la lista de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion, pero el usuario debe revisar las dependencias del pipeline (encoders, datasets y codigo del repositorio) para confirmar su compatibilidad.
- Caveats para produccion: el modelo se publica como checkpoint de investigacion entrenado en LIBERO; no se documentan garantias de robustez en entornos reales ni procesos de seguridad. Las evaluaciones se limitan a LIBERO/LIBERO+/LIBERO-Pro, y no se han publicado resultados numericos en la informacion disponible. El modelo esta marcado como `pipeline_tag: robotics`, no como modelo de texto, por lo que no debe utilizarse como LLM generico.

## Enlaces

- Hugging Face: https://huggingface.co/jibaoyuan/GraSLA
- Paper (arXiv): https://arxiv.org/abs/2611.15659
- Project page: https://minakanmi-yuki.github.io/GraSLA/
- GitHub: https://github.com/Minakanmi-Yuki/GraSLA
- Dataset: https://huggingface.co/datasets/jibaoyuan/GraSLA-Datasets
- Demo en video: https://youtu.be/FY_sRgdKLm0
