# MarrLab/smear2cell-cell-yolo

## Resumen

smear2cell-cell-yolo es un par de modelos YOLO26s de un solo clase ("cell") desarrollados por MarrLab para la deteccion y segmentacion de nucleos y celulas nucleadas (linea leucocitaria) en imagenes de frotis hematologicos de sangre periferica y aspirados de medula osea. Forma parte del pipeline smear2cell, una herramienta de codigo abierto (MIT) para el procesamiento de imagenes de portaobjetos completos (whole-slide images) en hematologia y citologia.

El repositorio incluye dos variantes: `best.pt`, un modelo de deteccion que devuelve cajas delimitadoras, y `best_seg.pt`, un modelo de segmentacion de instancias que devuelve cajas y mascaras de celula completa. Ambos se entrenaron sobre teselas de 512 x 512 px a resolucion nativa del escaner (aproximadamente 0,25 um/px) con tincion Romanowsky (May-Grunwald-Giemsa, Pappenheim, Wright). Es relevante porque cubre una tarea especifica de patologia digital donde los modelos genericos de deteccion no rinden bien debido a la variabilidad de tinciones, escaneres y densidad celular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (deteccion) y YOLO26s-seg (segmentacion de instancias), familia Ultralytics |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de 512 x 512 px) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt`; cuantizacion no documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (el codigo de smear2cell es MIT) |
| Formato de pesos | PyTorch `.pt` (Ultralytics): `best.pt`, `best_seg.pt` |

## Arquitectura y entrenamiento

Ambos modelos pertenecen a la familia YOLO26s de Ultralytics. La variante de deteccion parte de pesos preentrenados en COCO y se entrena sobre seis conjuntos de datos anotados de sangre y medula osea (cajas, poligonos y mascaras de instancia convertidas a cajas), con 7.036 teselas de entrenamiento y 1.350 de validacion. La variante de segmentacion parte de los pesos del modelo de deteccion y se entrena sobre los cuatro de esos conjuntos que incluyen contornos celulares, con 3.657 teselas de entrenamiento y 820 de validacion (21.038 y 4.871 celulas respectivamente).

El entrenamiento utiliza teselas de 512 x 512 px a resolucion nativa del escaner, con aumentos fuertes de color, rotacion y escala para mejorar la robustez frente a distintas tinciones y escaneres. Todas las celulas nucleadas anotadas se mapean a una unica clase `cell`. No se documenta el uso de tecnicas como RLHF/DPO (no aplicables a un modelo de vision) ni innovaciones adicionales mas alla del pipeline estandar de Ultralytics.

## Capacidades

- Deteccion de celulas nucleadas (linea leucocitaria) en frotis de sangre periferica y aspirados de medula osea mediante cajas delimitadoras (`best.pt`).
- Segmentacion de instancias con mascaras de celula completa (`best_seg.pt`).
- Procesamiento de imagenes de portaobjetos completos (whole-slide images) por teselado a 512 x 512 px.
- Robusta frente a distintas tinciones Romanowsky (May-Grunwald-Giemsa, Pappenheim, Wright) y distintos escaneres gracias a los aumentos de color, rotacion y escala.
- Integracion con la herramienta smear2cell mediante linea de comandos (`smear2cell-process`).
- Uso directo con la libreria Ultralytics sobre arrays NumPy en formato BGR.
- No detecta globulos rojos ni plaquetas.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni tool calling (no es un modelo de lenguaje).

## Casos de uso

- **Analisis de frotis de sangre periferica en laboratorio clinico**: el modelo detecta y localiza leucocitos en imagenes de portaobjetos completos, permitiendo al pipeline smear2cell contar y recortar celulas para su posterior clasificacion morfologica.
- **Estudio de aspirados de medula osea**: con la configuracion `bone_marrow` de smear2cell, el modelo identifica celulas nucleadas en muestras de medula para analisis diferencial y cuantificacion de la celularidad.
- **Cuantificacion automatizada de carga celular**: la salida de cajas y mascaras permite calcular conteos por area y densidad celular en teselas, util para informes cuantitativos reproducibles.
- **Preprocesado para clasificacion celular downstream**: las mascaras de `best_seg.pt` recortan celulas individuales que pueden alimentar modelos de clasificacion de subtipos leucocitarios o modelos de vision-lenguaje para descripcion morfologica.
- **Control de calidad de escaneos**: la deteccion sobre teselas permite detectar regiones con celulas mal enfocadas o tinciones anomalas comparando la densidad detectada con la esperada.
- **Investigacion en patologia digital**: el modelo sirve como componente base en estudios de segmentacion celular en hematologia, con pesos abiertos y pipeline reproducible.
- **Integracion en pipelines de CI/CD de imagen medica**: al ser un modelo Ultralytics con inferencia sobre arrays NumPy, puede integrarse en scripts de procesamiento por lotes y validacion automatizada de conjuntos de datos.

## Benchmarks y rendimiento

Resultados de validacion sobre teselas reservadas con confianza 0,25:

| Modelo | Precision | Recall | Box mAP50 | Box mAP50-95 | Mask mAP50 | Mask mAP50-95 |
|---|---|---|---|---|---|---|
| `best.pt` | 0,923 | 0,941 | 0,972 | 0,829 | — | — |
| `best_seg.pt` | 0,933 | 0,943 | 0,978 | 0,848 | 0,978 | 0,835 |

La deteccion se valida sobre sus 1.350 teselas; la segmentacion sobre las 820 teselas con contornos. No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de un YOLO26s (variante small) con entrada de 512 x 512 px, es esperable que quepa en GPU de consumo, aunque no se documenta la cifra exacta.
- GPU recomendadas: no disponible. Por tamano de modelo (YOLO26s), es compatible con GPU de consumo tipo RTX 3060/4060/4090 y con GPU de datacenter (A100, H100), aunque no se especifican requisitos oficiales.
- Cabe en GPU de consumo: previsiblemente si, por la variante "s" de YOLO26, pero no confirmado en la documentacion.
- Opciones de despliegue: inferencia directa con Ultralytics (Python) y mediante el pipeline smear2cell (`smear2cell-process`). No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integracion con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia de categoria, el modelo compite con otros detectores/segmentadores de celulas en frotis hematologicos basados en YOLO o en arquitecturas de segmentacion celular, pero no se dispone de cifras para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smear2cell-cell-yolo (`best.pt` / `best_seg.pt`) | no disponible | no aplica (vision, 512 x 512 px) | Box mAP50 0,972 / 0,978; Mask mAP50 0,978 | AGPL-3.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con lineas leucocitarias de sangre y medula osea. Otros tipos celulares (por ejemplo, macrofagos o celulas epiteliales en citospins) pueden detectarse, pero no formaron parte del entrenamiento, por lo que su rendimiento no esta garantizado.
- En agrupaciones muy densas y oscuras se pierden algunas celulas.
- Las mascaras son salida cruda del modelo; ocasionalmente una mascara cubre dos celulas en contacto.
- No detecta globulos rojos ni plaquetas.
- Licencia AGPL-3.0 para los pesos (heredada de Ultralytics), lo que impone obligaciones de copyleft en uso en red y puede restringir su uso en productos propietarios. El codigo de smear2cell es MIT.
- Riesgo de falsos positivos y negativos en funcion de la calidad del escaneo, la tincion y la resolucion; se recomienda validar con el umbral de confianza (0,25 por defecto) sobre datos propios.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, tool calling ni capacidades multilingues.
- No se documentan sesgos especificos ni evaluaciones fuera de los conjuntos de validacion descritos.

## Enlaces

- Hugging Face: https://huggingface.co/MarrLab/smear2cell-cell-yolo
- Repositorio smear2cell: https://github.com/marrlab/smear2cell
- Licencia Ultralytics: https://ultralytics.com/license
