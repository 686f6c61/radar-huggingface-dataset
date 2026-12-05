# Intel/vehicle-detection

## Resumen

Vehicle Detection es un modelo de deteccion de objetos especializado en vehiculos, publicado por Intel en Hugging Face bajo el identificador `Intel/vehicle-detection`. No se trata de un modelo de lenguaje, sino de un detector de objetos optimizado para el ecosistema OpenVINO, pensado para desplegarse en CPU, GPU e incluso NPU de Intel. Su proposito es localizar y contar vehiculos en imagenes y flujos de video, filtrando las clases relevantes del dataset COCO: `car`, `motorcycle`, `bus` y `truck`.

El modelo se construye sobre YOLO26 de Ultralytics como opcion por defecto, con variantes `yolo26n`, `yolo26s`, `yolo26m` y `yolo26l`, y ofrece DETR (`detr-resnet-50`) de Facebook como alternativa basada en transformer y sin NMS. La salida se exporta a formato OpenVINO IR en precisiones FP32, FP16 e INT8 (cuantizacion mixta mediante NNCF), lo que permite su integracion en pipelines de analitica de video con DLStreamer.

La relevancia actual del modelo radica en su enfoque de despliegue: no es un checkpoint de investigacion, sino un artefacto listo para produccion en el borde (edge), con scripts de exportacion y cuantizacion, y una salida unificada entre YOLO26 y DETR para que las mismas muestras de codigo funcionen con ambos. Esta pensado para casos de analitica urbana ( Metro Analytics) como monitorizacion de trafico, ocupacion de aparcamientos o analitica de peajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos: YOLO26 (CNN, end-to-end sin NMS) por defecto; DETR (transformer, sin NMS) como alternativa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 640 x 640 en YOLO26 y 800 x 800 en DETR) |
| Tipos de cuantizacion | FP32, FP16, INT8 (cuantizacion post-entrenamiento con NNCF) |
| Idiomas soportados | en (etiqueta de idioma declarada; el modelo no procesa texto) |
| Licencia | MIT (el modelo empaquetado); YOLO26 subyacente AGPL-3.0; DETR subyacente Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` / `.bin`); exportacion desde PyTorch (Ultralytics o Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo se distribuye como un artefacto de inferencia en OpenVINO IR, no como pesos de entrenamiento originales. La arquitectura subyacente depende de la variante elegida. YOLO26 es un detector convolucional end-to-end que elimina la necesidad de supresion de no maximos (NMS) en post-procesado, lo que simplifica el pipeline y reduce latencia. DETR es un detector basado en transformer con decodificador de consultas y asignacion hungara, tambien libre de NMS. El script de exportacion embebe en el IR de DETR la normalizacion, la decodificacion de cajas y el remapeo de clases, de modo que ambos modelos producen el mismo layout de salida y los mismos identificadores de clase.

El entrenamiento original procede de los checkpoints publicos de YOLO26 (entrenado sobre COCO) y de `facebook/detr-resnet-50` (entrenado sobre COCO). Intel no aporta en la model card detalles sobre numero de tokens, composicion del dataset ni tecnicas de RLHF/DPO, ya que no aplica a un detector de objetos. La innovacion tecnica destacable es la cuantizacion INT8 con NNCF y la unificacion de salidas entre dos familias de detectores, ademas de la compatibilidad con DLStreamer para pipelines de video. La calibracion INT8 incluida usa una unica imagen de muestra, y la propia model card advierte que para produccion debe sustituirse por un conjunto representativo del sitio de despliegue.

## Capacidades

- Deteccion de objetos en imagenes y flujos de video, limitada en tiempo de ejecucion a las clases `car` (2), `motorcycle` (3), `bus` (5) y `truck` (7) del etiquetado COCO.
- Localizacion con cajas delimitadoras y puntuaciones de confianza; salida con forma `[1, 300, 6]` para YOLO26 y `[1, 100, 6]` para DETR.
- Inferencia end-to-end sin NMS en ambas variantes, lo que simplifica el post-procesado.
- Ejecucion en CPU, GPU y NPU de Intel mediante OpenVINO Runtime.
- Compatibilidad con DLStreamer para pipelines de analitica de video.
- Cuantizacion INT8 con NNCF para reducir huella y aumentar throughput.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo generativo.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la deteccion visual.

## Casos de uso

- Monitorizacion de trafico: el modelo cuenta vehiculos en carreteras, intersecciones y rampas de autopista procesando fotogramas de video con OpenVINO; su naturaleza end-to-end sin NMS reduce la latencia por fotograma y permite altas tasas de FPS en el borde con las variantes `yolo26n` o `yolo26s`.
- Ocupacion de aparcamientos: deteccion de vehiculos estacionados para estimar plazas libres en estructuras de parking; la cuantizacion INT8 permite desplegar en dispositivos de bajo consumo conectados a camaras fijas.
- Analitica en peajes: clasificacion de tipos de vehiculo (coche, motocicleta, autobus, camion) en puntos de cobro, usando las clases filtradas para alimentar sistemas de tarificacion o estadistica.
- Seguimiento de flotas: monitorizacion de movimientos de autobuses y camiones en depositos y terminales, con inferencia en NPU o GPU integrada para reducir coste energetico.
- Deteccion de incidentes: identificacion de vehiculos detenidos o circulando en sentido contrario en calzadas, apoyandose en la deteccion por fotograma y en la logica de seguimiento externa al modelo.
- Analitica urbana a gran escala: procesamiento de multiples camaras en un servidor con CPU Intel mediante DLStreamer, aprovechando la precision FP16 o INT8 para maximizar el numero de canales simultaneos.
- Prototipado rapido en el borde: uso de `yolo26n` en FP16 sobre NPU para validar casos de negocio antes de escalar a variantes mayores (`yolo26m`, `yolo26l`) cuando se requiere mayor recall en vehiculos lejanos u ocluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de mAP, latencia ni throughput comparativos entre variantes o frente a otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser un detector de objetos de tipo YOLO/DETR, la huella es muy inferior a la de un modelo de lenguaje; las variantes `yolo26n` y `yolo26s` estan pensadas para despliegue en el borde.
- GPU recomendadas: no se especifican modelos concretos. El modelo declara compatibilidad con CPU, GPU y NPU de Intel a traves de OpenVINO.
- Cabe en GPU de consumo: no se confirma en la informacion disponible; la orientacion del artefacto es hacia hardware Intel (CPU, GPU integrada, NPU) mas que hacia GPU discretas de consumo.
- Opciones de despliegue: OpenVINO Runtime (muestra `openvino_sample.py`), DLStreamer para pipelines de video, y exportacion desde Ultralytics o Hugging Face Transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La model card solo indica que las variantes pequenas (`yolo26n`, `yolo26s`) se recomiendan para despliegue de alto FPS en el borde y que DETR es mas pesado y corre a menor tasa de fotogramas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Intel/vehicle-detection (YOLO26) | CNN end-to-end sin NMS | 640 x 640 | `[1, 300, 6]` | MIT (artefacto); AGPL-3.0 subyacente | Hugging Face, OpenVINO IR |
| Intel/vehicle-detection (DETR) | Transformer sin NMS | 800 x 800 | `[1, 100, 6]` | MIT (artefacto); Apache-2.0 subyacente | Hugging Face, OpenVINO IR |
| facebook/detr-resnet-50 | Transformer sin NMS | 800 x 800 | no disponible | Apache-2.0 | Hugging Face |
| YOLO26 (Ultralytics, original) | CNN end-to-end sin NMS | 640 x 640 | no disponible | AGPL-3.0 | Ultralytics |

La comparativa se limita a las variantes que la propia model card menciona; no se dispone de datos de rendimiento (mAP, latencia) para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo solo detecta cuatro clases de vehiculo (`car`, `motorcycle`, `bus`, `truck`); cualquier otro objeto se descarta en tiempo de ejecucion.
- La calibracion INT8 incluida usa una unica imagen de muestra; para precision en produccion debe recalibrarse con fotogramas representativos del sitio de despliegue.
- La licencia del artefacto es MIT, pero la variante por defecto se basa en YOLO26, cuyo codigo y pesos estan bajo AGPL-3.0; esto puede condicionar el uso comercial y la distribucion de derivados. DETR, en cambio, es Apache-2.0.
- DETR es mas pesado y corre a menor tasa de fotogramas que YOLO26; no es adecuado si se prioriza throughput.
- El modelo declara unicamente el idioma `en`; no procesa texto ni tiene capacidades linguisticas.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (no aplica) ni evaluacion de robustez ante condiciones adversas (lluvia, noche, oclusion).
- El stack de validacion indicado es la version RC1 de desarrollo; conviene revisar la matriz de soporte de dispositivos antes de elegir runtime.
- El repositorio ocupa 0.0 GB, por lo que los pesos no estan alojados directamente en el repo; deben generarse ejecutando el script de exportacion y cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Intel/vehicle-detection
- Script de exportacion y cuantizacion: https://huggingface.co/Intel/vehicle-detection/resolve/main/export_and_quantize.sh
- YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 (Facebook): https://huggingface.co/facebook/detr-resnet-50
- Paper DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
- OpenVINO: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
- Intel Driver & Support Assistant: https://www.intel.com/content/www/us/en/support/detect.html
