# cisl-hf/CooperTrace

## Resumen

CooperTrace es un modelo de investigacion para prediccion de movimiento y percepcion cooperativa en conduccion autonoma, desarrollado por el laboratorio UCR-CISL (Universidad de California, Riverside) y aceptado en ICLR 2027. A diferencia de los modelos de lenguaje habituales en Hugging Face, se trata de un sistema multimodal (LiDAR + camara) de extremo a extremo que combina informacion compartida entre vehiculos mediante comunicacion V2X para predecir las trayectorias futuras de los agentes.

El modelo aborda un problema clasico de la conduccion cooperativa: la percepcion de un solo vehiculo sufre oclusiones y tiene alcance limitado, mientras que la fusion V2X aporta visibilidad complementaria pero introduce ruido, latencia y heterogeneidad de sensores. CooperTrace integra deteccion cooperativa, seguimiento (tracking) y prediccion de movimiento en un unico pipeline entrenado de forma conjunta.

Se publican checkpoints para tres conjuntos de datos: OPV2V, CooperScene (dataset propio del laboratorio) y V2X-Seq, junto con toda la cadena de entrenamiento y los baselines reentrenados del articulo. El repositorio ocupa 15.3 GB. Su relevancia actual radica en la publicacion simultanea de pesos, codigo y dataset bajo licencia MIT, algo poco comun en el ambito de la conduccion cooperativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de deteccion cooperativa LiDAR + camara con cabezal de prediccion de movimiento, extremo a extremo; los pesos se publican por etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (el horizonte de prediccion evaluado es de 5 s) |
| Tipos de cuantizacion | no disponible (checkpoints en precision original, formato `state_dict` de mmengine; no se publican versiones cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `state_dict` en formato mmengine (`.pth`) |

## Arquitectura y entrenamiento

CooperTrace se plantea como un sistema end-to-end que une deteccion cooperativa (LiDAR y camara), tracking en dos etapas y prediccion de trayectorias. La model card describe una cadena completa de entrenamiento: un detector cooperativo LiDAR, un detector que fusiona LiDAR y camara y su inicializacion, un tracker de primera etapa, una inicializacion de cabezal de movimiento y un modelo de segunda etapa que da lugar al sistema final. No se detalla la arquitectura interna (atención, backbone 3D, convoluciones dispersas, entre otros), pero se menciona que el sistema emplea convoluciones dispersas, ya que los autores advierten de que no son reproducibles bit a bit en GPU.

El sistema se entrena de forma conjunta con LiDAR y camara, con fusion cooperativa entre vehiculos. El horizonte de prediccion evaluado es de 5 segundos y las metricas son minADE y minFDE en metros, ademas de cobertura y EPA. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO (no aplica, al no ser un modelo generativo de lenguaje). La model card tambien advierte de que dos ejecuciones pueden diferir en el ultimo digito (diferencias de hasta 0.002 m en minFDE@5s y 0.001 en cobertura y EPA), debido a la falta de reproducibilidad bit a bit de las convoluciones dispersas.

## Capacidades

- Deteccion cooperativa de agentes en escenas de trafico, fusionando informacion entre vehiculos mediante V2X.
- Percepcion multimodal: LiDAR y camara combinados.
- Seguimiento multiobjeto en dos etapas.
- Prediccion de movimiento multiagente a 5 segundos, con metricas de desplazamiento (minADE, minFDE) y cobertura.
- Prediccion en el marco de E2E (extremo a extremo) con evaluacion sobre OPV2V, CooperScene y V2X-Seq.
- Publicacion de baselines reentrenados (CMP, UniV2X, CoSDH, ERMVP, CoAlign, Where2comm) para comparacion reproducible.
- No se documentan capacidades de tool calling, agentes, multilingue, vision generalista ni modos de razonamiento, al tratarse de un modelo especializado en conduccion autonoma.

## Casos de uso

- Prediccion de trayectorias en flotas cooperativas: integrar el checkpoint para predecir los movimientos de agentes cubiertos a partir de observaciones LiDAR + camara compartidas por V2X, reduciendo puntos ciegos en intersecciones.
- Alerta temprana en entornos urbanos: emplear las predicciones a 5 s para anticipar cruces de peatones o vehiculos ocluidos y generar avisos dentro de un sistema de asistencia al conductor.
- Investigacion comparativa: usar los baselines y checkpoints publicados como referencia reproducible en articulos y proyectos sobre percepcion cooperativa en la academia y en laboratorios de industria.
- Evaluacion de fusion V2X en simulacion: cargar el modelo en pipelines sobre OPV2V y CooperScene para medir sensibilidad a ruido, latencia y cobertura de comunicacion, apoyandose en el dataset CooperScene caracterizado en C-V2X.
- Planificacion de trayectorias en vehiculo: consumir la salida de prediccion como entrada para modulos de planificacion de aplicaciones de conduccion autonoma.
- Entrenamiento de detectores derivados: aprovechar los detectores cooperativos publicados (LiDAR y LiDAR + camara) como inicializacion para modelos de deteccion V2X en proyectos propios.
- Analisis de robustez y ablaciones: reproducir las tablas de ablacion y robustez del articulo a partir de los checkpoints de `ablations/` y `detectors/`.

## Benchmarks y rendimiento

Resultados publicados en la model card (minADE y minFDE en metros a 5 s; cobertura y EPA; los agentes cubiertos por el modelo):

| Dataset | minADE@5s ↓ | minFDE@5s ↓ | Cobertura ↑ | EPA ↑ |
|---|---|---|---|---|
| OPV2V | 1.374 | 3.261 | 0.893 | 0.441 |
| CooperScene | 0.924 | 1.807 | 0.723 | 0.490 |
| V2X-Seq | 1.019 | 1.873 | 0.803 | 0.480 |

No se han publicado en la informacion disponible resultados de benchmarks (tablas de deteccion, robustez y ablaciones completas) mas alla de la tabla anterior; las comparaciones con baselines y sus cifras no se detallan aqui.

## Requisitos de hardware

- El repositorio pesa 15.3 GB, por lo que los checkpoints individuales son del orden de gigas; la carga completa en memoria requerira almacenamiento suficiente para la carpeta del dataset seleccionado.
- La model card no ofrece estimaciones explicitas de VRAM. Por el tipo de modelo (deteccion y prediccion 3D con convoluciones dispersas sobre nubes LiDAR), se requiere GPU con capacidad de calculo CUDA; no se especifican tamaños de memoria.
- No se indican GPUs recomendadas (A100, H100, RTX 4090, etc.) en la informacion disponible; tampoco se confirma si cabe en GPU de consumo.
- El aprovechamiento de convoluciones dispersas sugiere dependencias de extensiones CUDA/MMDetection3D, habituales en pipelines de conduccion autonoma, aunque no se confirma en la informacion proporcionada.
- Despliegue: la libreria declarada es `coopertrace`; el flujo documentado es `python tools/download.py <dataset>` y `bash tools/eval_coopertrace.sh <dataset>` dentro del repositorio UCR-CISL/CooperTrace. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- No se indican cifras de latencia ni throughput.

## Comparativa con modelos similares

Baselines reentrenados en el propio articulo (no se publican cifras comparativas en la informacion disponible):

| Modelo | Conjunto | Relacion con CooperTrace | Licencia/disponibilidad |
|---|---|---|---|
| CMP | OPV2V (checkpoint original de los autores) | Baseline de percepcion cooperativa | no disponible en la informacion |
| UniV2X | V2X-Seq (checkpoint original de los autores) | Baseline V2X | no disponible en la informacion |
| CoSDH | reentrenado en el articulo | Baseline cooperativo | no disponible en la informacion |
| ERMVP | reentrenado en el articulo | Baseline cooperativo | no disponible en la informacion |
| CoAlign | reentrenado en el articulo | Baseline cooperativo | no disponible en la informacion |
| Where2comm | reentrenado en el articulo | Baseline de comunicacion cooperativa | no disponible en la informacion |

No se dispone de una tabla comparativa con parametros, contexto y rendimiento de estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un asistente: no genera texto, codigo ni mantiene conversaciones; los casos de uso conversacionales no aplican.
- Reproducibilidad: las convoluciones dispersas empleadas no son reproducibles bit a bit en GPU; dos ejecuciones pueden diferir en el ultimo digito (hasta 0.002 m en minFDE@5s y 0.001 en cobertura y EPA).
- Los resultados de la tabla se refieren a los agentes cubiertos por el modelo; la cobertura es inferior al 100 % (por ejemplo, 0.723 en CooperScene), por lo que parte de los agentes no se predice.
- El horizonte de prediccion evaluado es de 5 s; no se garantiza rendimiento fuera de ese horizonte.
- No se especifican sesgos ni limites de idioma, al no ser un modelo linguistico. Tampoco se describe el dominio de despliegue fuera de los conjuntos OPV2V, CooperScene y V2X-Seq.
- Uso comercial: la licencia MIT lo permite con atribucion, pero el modelo es una contribucion de investigacion publicada en ICLR 2027 y no se documenta su validacion en produccion.
- Dependencia de comunicacion V2X: parte de las capacidades del modelo asumen la disponibilidad y la calidad de los enlaces cooperativos; no se ofrecen cifras de degradacion fuera de las tablas de robustez del articulo.
- Algunos checkpoints y calibraciones de los baselines provienen de las publicaciones originales de sus autores, con sus propias licencias y condiciones de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cisl-hf/CooperTrace
- Articulo en arXiv: https://arxiv.org/abs/2612.37560
- Web del proyecto: https://cisl.ucr.edu/CooperTrace/
- Codigo: https://github.com/UCR-CISL/CooperTrace
- Licencia en GitHub: https://github.com/UCR-CISL/CooperTrace/blob/main/LICENSE
- Dataset CooperScene: https://cisl.ucr.edu/CooperScene
- Model zoo de CooperScene: https://huggingface.co/cisl-hf/CooperScene
- Codigo de CooperScene: https://github.com/UCR-CISL/CooperScene
