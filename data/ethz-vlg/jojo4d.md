# ethz-vlg/jojo4d

## Resumen

Jojo4D es un repositorio de assets asociado al proyecto de investigacion Jojo4D, desarrollado por el grupo ethz-vlg (Visual Learning Group de la ETH Zurich). A diferencia de un modelo generativo convencional, este repositorio no contiene pesos de red neuronal entrenados para inferencia de texto o imagen, sino las nubes de puntos empaquetadas que alimentan la comparacion 3D interactiva de la pagina del proyecto. El titulo del trabajo, "Bundle Adjustment Strikes Back in Dynamic Scenes", indica que la contribucion cientifica se centra en el ajuste de haces (bundle adjustment) aplicado a la reconstruccion y seguimiento de escenas dinamicas.

El repositorio tiene un tamano de 0,8 GB y contiene el directorio `results/pointclouds/`, con las nubes de puntos de Jojo4D, de los metodos de referencia (baselines) y de la verdad de referencia (ground truth) para cada escena. No se proporciona informacion sobre arquitectura de red, numero de parametros, longitud de contexto ni idiomas soportados, ya que el artefacto publicado son datos de resultados y no un modelo de lenguaje o vision con pesos desplegables.

La relevancia del proyecto reside en su aportacion al campo de la reconstruccion 4D y el SLAM en entornos dinamicos, donde el bundle adjustment clasico se ha visto desplazado por enfoques basados en aprendizaje. El repositorio sirve como material suplementario reproducible para verificar las comparaciones cuantitativas y cualitativas presentadas en el paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de assets, no de pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | nubes de puntos empaquetadas en `results/pointclouds/` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del metodo Jojo4D en la informacion proporcionada. El titulo del paper sugiere un enfoque de optimizacion basada en bundle adjustment para escenas dinamicas, pero no se detallan la formulacion matematica, el tipo de representacion (posiblemente nubes de puntos o campos implicitos) ni el pipeline de optimizacion. Tampoco se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni el uso de tecnicas como RLHF o DPO, que por otra parte no aplican a este tipo de trabajo de vision 3D.

El repositorio unicamente publica los resultados empaquetados de las comparaciones 3D interactivas: las nubes de puntos generadas por Jojo4D, las de los metodos de referencia y las de la verdad de referencia, organizadas por escena. Cualquier detalle sobre innovaciones tecnicas (por ejemplo, marginalizacion de puntos dinamicos, ventanas deslizantes o factores de reproyeccion) debe consultarse en el paper enlazado.

## Capacidades

- Publicacion de nubes de puntos por escena para comparacion 3D interactiva en la pagina del proyecto.
- Suministro de resultados de metodos de referencia (baselines) para evaluacion comparativa.
- Suministro de la verdad de referencia (ground truth) por escena para validacion.
- Reproducibilidad de las visualizaciones y comparaciones presentadas en el paper.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision 2D, tool calling, agentes ni multilingues, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Evaluacion de reconstruccion 4D en escenas dinamicas: cargar las nubes de puntos de Jojo4D y de los baselines para comparar visualmente la calidad geometrica frente a la verdad de referencia en cada escena.
- Reproduccion de figuras del paper: usar los assets para regenerar las comparaciones 3D interactivas publicadas en la pagina del proyecto sin necesidad de reejecutar el pipeline completo.
- Analisis de error geometrico: calcular distancias entre las nubes de puntos del metodo y el ground truth para obtener metricas de reconstruccion por escena.
- Docencia e investigacion en SLAM y vision 3D: emplear las escenas empaquetadas como material de estudio para ilustrar el comportamiento del bundle adjustment en entornos dinamicos.
- Desarrollo de nuevos metodos de referencia: utilizar los ground truths publicados como base de comparacion para propuestas alternativas de reconstruccion dinamica.
- Integracion en visores 3D web: alimentar herramientas de visualizacion interactiva (por ejemplo, basadas en WebGL) con las nubes de puntos empaquetadas para inspeccion cualitativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: aproximadamente 0,8 GB para el repositorio completo de nubes de puntos.
- VRAM: no aplica para inferencia de modelo; el consumo depende del visor 3D empleado para renderizar las nubes de puntos.
- GPU recomendadas: no disponible; para visualizacion interactiva de nubes de puntos se puede usar cualquier GPU consumer (por ejemplo, RTX 3060 o superior) o incluso renderizado por CPU con bibliotecas como Open3D.
- Cabe en GPU consumer: si, para tareas de visualizacion, ya que no se ejecuta un modelo neuronal.
- Opciones de despliegue: no disponible para inferencia de modelo; para visualizacion se pueden usar Open3D, CloudCompare, Potree o visores web basados en Three.js.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. Jojo4D no es un modelo de lenguaje ni un modelo generativo con pesos desplegables, por lo que no existe una comparativa directa con modelos de la misma categoria en terminos de parametros, contexto o licencia. Como referencia cualitativa, se podria comparar con otros repositorios de assets de reconstruccion 4D (por ejemplo, publicaciones de SLAM dinamico que liberan nubes de puntos), pero no se dispone de datos suficientes en la informacion proporcionada para elaborar una tabla comparativa rigurosa.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo ni codigo de inferencia; solo nubes de puntos de resultados.
- No se especifican los terminos concretos de la licencia "other"; es imprescindible revisar el fichero de licencia o contactar con los autores antes de cualquier uso comercial.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto o idioma, al no tratarse de un modelo de lenguaje.
- La ausencia de una pipeline declarada y de descargas registradas sugiere que el repositorio es material suplementario de un paper reciente (creado en noviembre de 2026) y puede estar sujeto a cambios.
- La calidad de las nubes de puntos depende del pipeline original de Jojo4D y de los baselines; el repositorio no garantiza su correccion mas alla de lo reportado en el paper.
- Para produccion en vision 3D, es necesario validar independientemente las nubes de puntos frente a los datos originales antes de integrarlas en sistemas criticos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ethz-vlg/jojo4d
- Pagina del proyecto: https://ethz-vlg.github.io/jojo4d/
- Codigo en GitHub: https://github.com/ethz-vlg/jojo4d
- Paper en Hugging Face: https://huggingface.co/papers/2611.37946
- Referencia arXiv: arxiv:2611.37946
