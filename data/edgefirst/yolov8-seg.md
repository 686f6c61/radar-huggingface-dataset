# EdgeFirst/yolov8-seg

## Resumen

YOLOv8-seg es el paquete de modelos de segmentacion de instancias de la familia YOLOv8 publicado por EdgeFirst dentro de su Model Zoo para IA en el borde. Se trata de variantes de deteccion y segmentacion con cabeza anchor-free DFL, entrenadas por Ultralytics sobre COCO 2017 (80 clases) y reempaquetadas por EdgeFirst en formatos de despliegue para hardware embebido: ONNX FP32, TFLite INT8 y artefactos compilados para NPU de NXP, Hailo y NVIDIA Jetson. El repositorio ocupa 2,8 GB y agrupa cinco escalas (Nano, Small, Medium, Large y XLarge) de 3,2M a 68,2M de parametros.

El valor diferencial no es el modelo en si, sino la metodologia de validacion: cada cifra de precision va acompanada de una sesion de EdgeFirst Studio donde se ejecuta el pipeline completo en el dispositivo destino y se mide la precision alli mismo, con trazas Perfetto por etapa. EdgeFirst declara que los pesos son identicos byte a byte a los preentrenados oficiales de Ultralytics, sin reentrenamiento, por lo que las diferencias frente a las cifras publicadas por Ultralytics se atribuyen a la metodologia de evaluacion (entrada cuadrada con letterbox, `rect=False`, convencion COCO `AP@[maxDets=100]` y regiones crowd puntuadas como detecciones normales).

Es relevante ahora porque cubre el hueco entre el modelo de investigacion y el despliegue real: permite comparar la precision de un artefacto INT8 o compilado para NPU contra su referencia FP32 en el mismo hardware, algo poco habitual en repositorios de segmentacion. La licencia AGPL-3.0 impone obligaciones copyleft que hay que evaluar antes de integrarlo en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 con cabeza de deteccion anchor-free DFL y rama de segmentacion de instancias |
| Parametros totales | 3,2M (Nano), 11,2M (Small), 25,9M (Medium), 43,7M (Large), 68,2M (XLarge) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no aplica) |
| Tipos de cuantizacion | FP32 (ONNX de referencia), INT8 (TFLite) y artefactos compilados para NPU (HEF y similares) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, artefactos compilados para NPU (NXP, Hailo, Jetson) |
| Coste computacional | 8,9 GFLOPs (Nano), 28,8 (Small), 79,3 (Medium), 165,7 (Large), 258,5 (XLarge) |
| Tarea | image-segmentation (variantes de deteccion y de segmentacion de instancias) |
| Dataset de entrenamiento | COCO 2017, 80 clases |
| Repositorio | 2,8 GB, libreria `edgefirst` |
| Descargas / likes | 959 / 0 |

## Arquitectura y entrenamiento

YOLOv8-seg es un detector de un solo estadio con cabeza anchor-free basada en DFL (Distribution Focal Loss). Sobre la rama de deteccion se anade una rama paralela que predice coeficientes de mascara por instancia, combinados con prototipos de mascara a nivel de imagen para producir la segmentacion final. El modelo existe en dos variantes declaradas por el autor, deteccion y segmentacion de instancias, y en cinco escalas cuyo coste crece de 8,9 a 258,5 GFLOPs.

Segun la model card, los pesos son los preentrenados oficiales de Ultralytics tomados byte a byte, sin reentrenamiento por parte de EdgeFirst. El entrenamiento original se realizo sobre COCO 2017 con 80 clases; los detalles de regimen de entrenamiento, numero de tokens o imagenes, aumentos de datos y si hubo etapas de ajuste fino no se detallan en la informacion disponible. Si se documenta el proceso de exportacion y validacion posterior: grafo ONNX de entrada fija con letterbox cuadrado, evaluacion con `pycocotools` sobre las 5.000 imagenes de `val2017` y, para los artefactos cuantizados o compilados, medicion en dispositivo mediante el EdgeFirst Profiler con trazas Perfetto por etapa.

Hay dos experimentos de entrenamiento enlazados en EdgeFirst Studio (proyecto p-695, experimentos exp-c1f y exp-885) y una etiqueta `2026Q2` en el repositorio que corresponde a los pesos del experimento del segundo trimestre de 2026. No se publican en la informacion disponible las metricas de ese experimento ni comparativas frente a los pesos base.

## Capacidades

- Segmentacion de instancias: genera mascara binaria por objeto ademas de la caja delimitadora, para las 80 clases de COCO.
- Deteccion de objetos: variante de deteccion con la misma cabeza anchor-free DFL, con salida de cajas y puntuaciones de clase.
- Ejecucion en hardware heterogeneo: artefactos para CPU (ONNX, TFLite INT8) y para aceleradores NPU de NXP, Hailo y NVIDIA Jetson.
- Cuantizacion INT8: variantes TFLite INT8 orientadas a inferencia de baja latencia en embebido.
- Evaluacion reproducible en dispositivo: cada resultado enlaza a una sesion de EdgeFirst Studio con artefacto, version de dataset, parametros, traza por etapa y descripcion del host (kernel, SoC, NPU, version del profiler).
- Trazabilidad de versiones: etiqueta `2026Q2` para los pesos del experimento de ese trimestre.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente visual.
- No se documenta soporte de video, seguimiento multiobjeto ni clases fuera de las 80 de COCO.

## Casos de uso

- Inspeccion visual en linea de fabricacion: el modelo segmenta piezas y defectos sobre la cinta en una NPU de NXP o Hailo, con la mascara por instancia como entrada para medir area y contorno. La variante Nano a 8,9 GFLOPs permite ciclos de inferencia compatibles con lineas de alta cadencia.
- Robotica movil y conduccion asistida en embebido: la segmentacion de instancias a nivel de pixel sobre Jetson alimenta mapas de ocupacion o evitacion de obstaculos, usando Small o Medium segun el presupuesto de computo del vehiculo.
- Vigilancia y analitica de aforo: conteo y segmentacion de personas y vehiculos en camaras IP con TFLite INT8 en CPU o NPU, aprovechando que la validacion en dispositivo ya esta hecha para esos artefactos.
- Automatizacion de anotacion de datasets: usar Medium o Large en FP32 sobre servidor para preetiquetar mascaras de COCO y revisar solo los casos de baja confianza, reduciendo el coste de etiquetado de nuevos dominios.
- Agricultura de precision en dron: segmentacion de cultivos, malas hierbas o frutos en imagenes aerea con las variantes Nano o Small, donde el limite de potencia y peso del payload descarta modelos mayores.
- Control de calidad en comercio minorista: verificacion de estanterias y producto en imagenes fijas, con la mascara por instancia para medir huecos y ocupacion, ejecutandose en un gateway con NPU.
- Seleccion de variante por presupuesto: el repositorio permite comparar directamente Nano, Small y Medium en el mismo hardware destino antes de fijar la escala, gracias a que las tres tienen referencia FP32 y sesiones de validacion enlazadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, medidos sobre COCO `val2017` (5.000 imagenes) con `pycocotools`, sobre los artefactos ONNX FP32:

| Escala | Box mAP@0.5 | Box mAP@0.5-0.95 | Mask mAP@0.5 | Mask mAP@0.5-0.95 | Parametros | GFLOPs |
|---|---|---|---|---|---|---|
| Nano | 51,43 | 36,23 | 48,23 | 29,24 | 3,2M | 8,9 |
| Small | 60,32 | 44,19 | 56,81 | 35,03 | 11,2M | 28,8 |
| Medium | 65,52 | 49,23 | 62,00 | 38,62 | 25,9M | 79,3 |
| Large | no disponible | no disponible | no disponible | no disponible | 43,7M | 165,7 |
| XLarge | no disponible | no disponible | no disponible | no disponible | 68,2M | 258,5 |

Notas sobre los datos:

- Los valores de Box mAP@0.5 y Mask mAP@0.5-0.95 de Nano, Small y Medium coinciden con las entradas del model-index; el resto de columnas (Box mAP@0.5-0.95 y Mask mAP@0.5) provienen de la tabla de la model card.
- Large y XLarge no estan evaluadas en el zoo: solo se listan parametros y GFLOPs.
- El model-index marca las metricas como `verified: false`.
- La metodologia de EdgeFirst difiere de la de Ultralytics (letterbox cuadrado con `rect=False`, `maxDets=100` y regiones crowd puntuadas como detecciones), lo que introduce un desfase explicado de aproximadamente 1-2 puntos porcentuales en mascara sobre los mismos pesos.
- No se han publicado en la informacion disponible resultados de rendimiento en dispositivo (latencia, throughput, precision tras cuantizacion INT8) con valores numericos; la model card remite a sesiones de EdgeFirst Studio para consultarlos.

## Requisitos de hardware

- VRAM estimada: no disponible como dato publicado. Por tamano, Nano (3,2M) y Small (11,2M) son desplegables en cualquier acelerador integrado; Medium (25,9M) requiere un NPU de gama media o GPU de borde; Large y XLarge no estan validadas en el zoo.
- GPU recomendadas: no se publica lista de GPU. El enfoque declarado es NPU de NXP y Hailo, y NVIDIA Jetson, es decir, aceleradores de borde mas que GPU de datacenter. Para ejecucion en servidor con ONNX FP32, cualquier GPU con soporte ONNX Runtime es valida tecnicamente, aunque no hay cifras de referencia.
- Cabe en GPU de consumo: si en el caso de Nano, Small y Medium por numero de parametros; no se aportan mediciones concretas en RTX 4090 ni similares.
- Opciones de despliegue: ONNX Runtime para los grafos FP32, TFLite para los artefactos INT8, toolchains de compilacion a NPU para NXP, Hailo y Jetson, y el propio EdgeFirst Profiler para medir en dispositivo.
- Latencia y throughput estimados: no disponibles. La model card indica que las mediciones por etapa existen en las sesiones enlazadas de EdgeFirst Studio, pero no se incluyen valores numericos en la informacion proporcionada.
- Aviso de precision en cuantizacion: la model card documenta filas marcadas con un triangulo de advertencia cuando la precision del artefacto cae mas de 10 puntos porcentuales por debajo de la referencia FP32, y aclara que esos resultados se publican tal cual y estan en investigacion.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Precision publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv8-seg (EdgeFirst) | 3,2M-68,2M | Segmentacion de instancias y deteccion | Entrada fija, letterbox cuadrado | Box mAP@0.5 de 51,43 a 65,52; Mask mAP@0.5-0.95 de 29,24 a 38,62 (Nano-Medium) | AGPL-3.0 | Hugging Face, EdgeFirst Model Zoo |
| YOLOv8-seg (Ultralytics, pesos originales) | Mismos pesos | Segmentacion de instancias | Inferencia rectangular en su validador | Cifras oficiales de Ultralytics con `maxDets=300` y crowd ignorado; no incluidas en la informacion disponible | AGPL-3.0 (con licencia comercial aparte) | Ultralytics y repositorios derivados |
| Otros segmentadores de instancias en el borde | no disponible | Segmentacion de instancias | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas fuera de la familia YOLOv8 no puede elaborarse con datos de la informacion proporcionada. Frente a los pesos originales de Ultralytics, la diferencia verificable es el empaquetado: EdgeFirst aporta artefactos ONNX, TFLite INT8 y compilados para NPU junto con sesiones de validacion en dispositivo, mientras que Ultralytics publica los pesos y su propio validador.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso en servicio de red o distribucion de software derivado activa obligaciones de liberar el codigo fuente bajo la misma licencia. Para producto propietario hay que negociar licencia comercial con Ultralytics o con el titular de los derechos.
- Los pesos son de Ultralytics y no de EdgeFirst; las condiciones de la licencia original y de los pesos preentrenados deben verificarse por separado antes de produccion.
- Modelo cerrado a 80 clases de COCO: no reconoce categorias fuera de ese conjunto y no hay clases personalizadas en el repositorio.
- Alucinacion y falsos positivos: como todo detector de un solo estadio, puede producir cajas y mascaras sobre texturas o patrones con apariencia de objeto; no hay datos publicados de calibracion de umbrales.
- Precision tras cuantizacion: la propia model card documenta configuraciones en las que el artefacto cae mas de 10 puntos porcentuales por debajo del FP32 de referencia. Es obligatorio medir en el hardware destino antes de fijar una variante.
- Las metricas del model-index estan marcadas como no verificadas (`verified: false`).
- Large y XLarge no estan validadas: no hay precision publicada para esas escalas, por lo que no deben usarse como base de decisiones de despliegue.
- Metodologia de evaluacion distinta de la de Ultralytics: comparar directamente cifras de esta ficha con las de Ultralytics produce desfases de en torno a 1-2 puntos porcentuales en mascara por convenciones de validacion, no por diferencia de pesos.
- Sin datos de latencia ni throughput en la informacion proporcionada: las cifras por etapa residen en las sesiones de EdgeFirst Studio y no estan transcritas en la ficha.
- Idioma y contexto no aplican: es un modelo de vision, no procesa texto ni instrucciones, por lo que no hay que esperar razonamiento simbolico ni cumplimiento de instrucciones en lenguaje natural.
- Sin documentacion sobre sesgos por clase, condiciones de iluminacion adversas, resolucion minima, oclusion o dominios distintos de COCO.
- La validacion en dispositivo depende de EdgeFirst Studio y del EdgeFirst Profiler; reproducir las cifras exige acceso a esa infraestructura o replicar el pipeline manualmente.
- Numero limitado de descargas y ausencia de likes: el ecosistema de terceros que haya probado estos artefactos es minimo, lo que reduce la base de evidencia independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EdgeFirst/yolov8-seg
- EdgeFirst Model Zoo (space): https://huggingface.co/spaces/EdgeFirst/Models
- Blog de presentacion del Model Zoo: https://huggingface.co/blog/EdgeFirst/model-zoo-intro
- Dataset COCO 2017 en EdgeFirst Studio: https://edgefirst.studio/public/projects/p-695/home
- Experimento de entrenamiento exp-c1f: https://edgefirst.studio/public/p-695/exp-c1f/trainings
- Experimento de entrenamiento exp-885 (2026 Q2): https://edgefirst.studio/public/p-695/exp-885/trainings
- Validacion Nano (v-1945): https://edgefirst.studio/public/validation/v-1945/details?mode=charts
- Validacion Small (v-194e): https://edgefirst.studio/public/validation/v-194e/details?mode=charts
- Validacion Medium (v-1951): https://edgefirst.studio/public/validation/v-1951/details?mode=charts
- Encuestas de la comunidad EdgeFirstAI: https://github.com/orgs/EdgeFirstAI/discussions/categories/polls
