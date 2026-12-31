# LaSID-UFSCar/CenterPoint-Pillar

## Resumen

CenterPoint-Pillar es un modelo de deteccion de objetos 3D sobre nubes de puntos LiDAR, publicado por el laboratorio LaSID de la Universidad Federal de Sao Carlos (UFSCar). Pertenece a la familia CenterPoint, que aborda la deteccion 3D sin anclas representando los objetos como centros en un mapa de calor y aplicando una cabeza de regresion sobre ellos; en esta variante la nube de puntos se codifica mediante una representacion en pilares (pillar-based), lo que reduce el coste computacional frente a enfoques basados en voxeles en 3D dispersos.

El modelo se evalua sobre el conjunto de datos nuScenes, un benchmark de conduccion autonoma con LiDAR de 32 lineas, y declara un mAP de 0,482 y un NDS de 0,593. Estos valores lo situan en un rango intermedio dentro de los detectores de nuScenes, coherente con las variantes de CenterPoint optimizadas para eficiencia.

Su relevancia actual radica en que la codificacion por pilares permite procesar nubes de puntos con mucha mayor eficiencia de memoria que las representaciones de voxeles 3D, lo que facilita el despliegue en plataformas con recursos limitados. La publicación del repositorio asociado `bg_gt_filter` y del paper sugiere que el modelo se emplea como base para una tecnica de filtrado de anotaciones (ground truth) en la generacion de etiquetas. La licencia MIT faculta su uso comercial. El repositorio de Hugging Face no contiene pesos (tamano de 0,0 GB) y la model card remite al repositorio de GitHub para su utilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector 3D sin anclas (CenterPoint) con codificacion en pilares de nube de puntos LiDAR |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de percepcion, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | no disponible; el repositorio de Hugging Face esta vacio (0,0 GB) |

## Arquitectura y entrenamiento

CenterPoint-Pillar sigue la arquitectura CenterPoint, un detector de objetos 3D sin anclas (anchor-free) en dos etapas. En la primera etapa, la nube de puntos LiDAR se discretiza en pilares verticales, cada uno de los cuales se codifica mediante un punto descriptor que se proyecta sobre un mapa de vista cenital (bird's-eye view). Sobre ese mapa se aplica una red troncal 2D (tipicamente una ResNet con capas de agregacion de contexto) que produce un mapa de calor de centros de objetos y una regresion directa de dimensiones, orientacion y velocidad. La segunda etapa refina las propuestas mediante caracteristicas extraidas del mapa de vista cenital. Esta representacion en pilares evita las operaciones sobre voxeles 3D dispersos y reduce el consumo de memoria.

Respecto al entrenamiento, la informacion disponible no detalla el numero de tokens ni la composicion exacta del conjunto de datos mas alla de su evaluacion sobre nuScenes. No se indica si se empleo RLHF, DPO u otra tecnica de ajuste, ya que no es un modelo generativo de lenguaje. El repositorio asociado `bg_gt_filter` y el paper (arXiv 2612.45651) apuntan a un trabajo sobre filtrado de anotaciones de ground truth, pero los detalles de la innovacion tecnica concreta no estan disponibles en la informacion proporcionada.

## Capacidades

- Deteccion de objetos 3D en nubes de puntos LiDAR: localiza y clasifica objetos (vehiculos, peatones, ciclistas y otros) con posicion, dimensiones y orientacion en el espacio 3D.
- Estimacion de velocidad de objetos a partir de la representacion en vista cenital.
- Prediccion de orientacion (yaw) y dimensiones de cajas delimitadoras 3D.
- Procesamiento eficiente de nubes de puntos mediante codificacion en pilares, con menor huella de memoria que enfoques basados en voxeles 3D.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, codigo, matematicas, vision 2D ni soporte multilingue, por tratarse de un modelo de percepcion 3D.
- No se documenta soporte de tool calling, function calling ni de agentes.
- No se documenta modo de razonamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- Percepcion para conduccion autonoma: el modelo detecta y situa objetos 3D del entorno a partir de la nube de puntos LiDAR del vehiculo, proporcionando las cajas 3D y velocidades que alimentan el modulo de planificacion de trayectoria. Es adecuado por su eficiencia de memoria en plataformas embebidas.
- Robotica movil en interiores y exteriores: un robot equipado con LiDAR puede usar el modelo para construir un mapa de obstaculos y objetos 3D en tiempo real, gracias a la codificacion en pilares que reduce el coste computacional.
- Generacion de etiquetas pseudo-ground-truth: el modelo se puede emplear para anotar automaticamente grandes volumentes de nubes de puntos y entrenar otros detectores, alineado con el trabajo `bg_gt_filter` del repositorio asociado.
- Filtrado y validacion de anotaciones: como base para tecnicas que detectan anotaciones erroneas en conjuntos de datos LiDAR, comparando las predicciones del modelo con las etiquetas existentes.
- Analisis de trafico y conteo de vehiculos: desplegado junto a sensores LiDAR fijos en vias urbanas, el modelo puede contabilizar y seguir objetos 3D para estudios de movilidad.
- Sistemas de vigilancia perimetral con LiDAR: deteccion de intrusiones y objetos sospechosos en zonas monitorizadas, aprovechando que no requiere camara y funciona con la geometria 3D.
- Investigacion en deteccion 3D: como linea base reproducible (licencia MIT) para comparar variantes de codificacion por pilares frente a voxeles en el benchmark nuScenes.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre el conjunto de datos nuScenes (no verificados):

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| CenterPoint-Pillar | nuScenes | mAP | 0,482 |
| CenterPoint-Pillar | nuScenes | NDS | 0,593 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible por falta de datos sobre el numero de parametros del modelo.
- GPU recomendadas: no disponible; la codificacion en pilares sugiere que el modelo es menos exigente en memoria que variantes basadas en voxeles 3D, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no disponible; el repositorio de Hugging Face no contiene pesos (0,0 GB) y la model card remite al repositorio de GitHub `bg_gt_filter` para las instrucciones de uso. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La informacion disponible no incluye datos de otros modelos comparables (numero de parametros, contexto ni rendimiento de alternativas como las variantes de voxeles de CenterPoint o PointPillars). Por tanto, la comparativa detallada no es posible.

| Modelo | Tipo | Dataset de evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| CenterPoint-Pillar | Detector 3D basado en pilares | nuScenes (mAP 0,482; NDS 0,593) | MIT | Model card en Hugging Face sin pesos; codigo en GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al entrenarse sobre nuScenes, cabe esperar un rendimiento dependiente de la distribucion de ese conjunto de datos (clases y condiciones de captura).
- Riesgo de alucinacion: no aplica en sentido linguistico, pero existen falsos positivos y falsos negativos en la deteccion 3D; el mAP de 0,482 indica un margen considerable de error.
- Limitaciones de contexto o idioma: no aplica (modelo de percepcion); la longitud de contexto linguistica no es relevante.
- Restricciones de licencia para uso comercial: la licencia es MIT, que permite uso comercial, modificacion y redistribucion con atribucion; verificar los terminos del repositorio de GitHub asociado.
- Caveats para produccion: el repositorio de Hugging Face esta vacio (0,0 GB), por lo que los pesos deben obtenerse siguiendo las instrucciones del GitHub `bg_gt_filter`. Los resultados de benchmarks estan declarados por el autor y no estan verificados (`verified: false`). No se documentan requisitos de hardware, latencias ni formatos de exportacion, lo que dificulta la planificacion de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaSID-UFSCar/CenterPoint-Pillar
- Paper: https://huggingface.co/papers/2612.45651
- Repositorio de GitHub: https://github.com/UFSCar-LaSID/bg_gt_filter
