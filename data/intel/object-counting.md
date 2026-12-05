# Intel/object-counting

## Resumen

Object Counting es un caso de uso de analitica metropolitana publicado por Intel en Hugging Face que combina deteccion de objetos y conteo por clase sobre las 80 categorias del dataset COCO. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de un pipeline de vision por computador empaquetado como modelo OpenVINO: el detector subyacente es YOLO26 de Ultralytics (variantes `yolo26n`, `yolo26s`, `yolo26m` y `yolo26l`), con DETR (`detr-resnet-50` de Facebook) como alternativa basada en transformer y sin NMS.

El problema que resuelve es concreto: dada una imagen o un fotograma de video, devolver cuantas instancias de cada clase COCO aparecen en la escena. El conteo se implementa como una capa fina de agregacion sobre el detector, lo que mantiene la precision del detector base y permite reutilizar el mismo pipeline para personas, vehiculos, bicicletas, bolsas, botellas u otros objetos. La relevancia actual esta en el despliegue en hardware Intel (CPU, GPU y NPU) mediante OpenVINO, con cuantizacion INT8 de post-entrenamiento con NNCF para maximizar el rendimiento en el borde.

El repositorio tiene un tamano de 0,0 GB porque no aloja los pesos directamente: incluye scripts (`export_and_quantize.sh`) que descargan los pesos PyTorch originales, los exportan a OpenVINO IR y, opcionalmente, los cuantizan. La licencia del repositorio es MIT, aunque los pesos de YOLO26 subyacentes estan bajo AGPL-3.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector CNN (YOLO26, Ultralytics) o transformer sin NMS (DETR ResNet-50) con capa de agregacion para conteo por clase |
| Parametros totales | no disponible (depende de la variante: `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l` o `detr-resnet-50`) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 640x640 para YOLO26 y 800x800 para DETR) |
| Tipos de cuantizacion | FP32, FP16, INT8 (mixed-precision con NNCF) |
| Idiomas soportados | en (etiquetas de clase COCO en ingles) |
| Licencia | MIT para el repositorio; pesos YOLO26 bajo AGPL-3.0; DETR bajo Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`); pesos originales en PyTorch (Ultralytics / Hugging Face Transformers) |

## Arquitectura y entrenamiento

El pipeline se apoya en dos detectores alternativos. YOLO26 es un detector CNN de una etapa orientado a tiempo real, disponible en cuatro escalas (`n`, `s`, `m`, `l`) con entrada fija de 640x640 y salida de tensor `[1, 300, 6]` (cajas, puntuaciones y clases). DETR es un detector transformer con backbone ResNet-50, entrenado sobre COCO, sin supresion no maxima (NMS), con entrada de 800x800 y salida `[1, 100, 6]`. El script de exportacion embebe en el IR de OpenVINO la normalizacion de DETR, la decodificacion de cajas y el remapeo de clases, de modo que ambos modelos producen el mismo formato de salida y los mismos identificadores de clase, lo que permite intercambiarlos sin cambiar el codigo de la aplicacion.

No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento de los detectores base; se sabe que ambos estan entrenados sobre COCO (80 clases). La innovacion tecnica del repositorio no esta en el entrenamiento sino en el empaquetado: exportacion a OpenVINO IR, cuantizacion INT8 de post-entrenamiento con NNCF y una capa de agregacion que convierte las detecciones en conteos por clase. La calibracion INT8 incluida usa una unica imagen de muestra, y la propia model card advierte que en produccion debe sustituirse por un conjunto representativo de fotogramas del emplazamiento objetivo.

## Capacidades

- Deteccion de objetos sobre las 80 clases de COCO en imagenes y fotogramas de video.
- Conteo agregado por clase: devuelve cuantas instancias de cada categoria aparecen en la escena.
- Procesamiento de video fotograma a fotograma mediante DLStreamer, con agregacion de conteos en series temporales.
- Ejecucion en CPU, GPU y NPU de Intel a traves de OpenVINO.
- Tres precisiones soportadas (FP32, FP16, INT8) con distinta compatibilidad por dispositivo: FP32 no esta soportado en NPU, mientras que FP16 e INT8 funcionan en CPU, GPU y NPU.
- Intercambiabilidad de detector (YOLO26 o DETR) sin cambios en el codigo de la aplicacion, seleccionando el modelo con la constante `MODEL`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es exclusivamente un modelo de vision con etiquetas en ingles.

## Casos de uso

- Conteo de ocupacion en andenes o salas de espera: el pipeline cuenta personas por fotograma y permite agregar los conteos en el tiempo para estimar ocupacion media y picos; la variante `yolo26n` o `yolo26s` en INT8 es adecuada para camaras de borde con requisitos de alta tasa de fotogramas.
- Conteo de vehiculos en intersecciones: deteccion y conteo de coches, autobuses y camiones por clase COCO; para conteos direccionales con cruce de linea, la model card remite al caso de uso `vehicle-entry-exit-logging`.
- Inventario en zona delimitada: conteo de bolsas, botellas u otros objetos COCO dentro de una region, util en logistica y retail para verificar stock visible o detectar faltantes.
- Metricas de throughput: agregacion de conteos por fotograma en series temporales para calcular tasas de paso (personas por minuto, vehiculos por hora) en estudios de movilidad.
- Analitica de escenas de trafico en video: el ejemplo incluido procesa el video `person-bicycle-car-detection.mp4` contando personas, bicicletas y coches por fotograma con DLStreamer.
- Despliegue en el borde con NPU: al soportar FP16 e INT8 en NPU de Intel, el modelo puede ejecutarse en dispositivos de bajo consumo para vigilancia o aforo en tiempo real sin depender de la nube.
- Sustitucion por licencia permisiva: cuando se requiere un detector con licencia Apache-2.0, puede seleccionarse DETR (`detr-resnet-50`) asumiendo un coste mayor de computo y una tasa de fotogramas inferior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende de la variante elegida (`yolo26n` a `yolo26l` o `detr-resnet-50`) y de la precision (FP32, FP16 o INT8).
- GPU recomendadas: no se enumeran modelos concretos; la model card indica soporte para CPU, GPU y NPU de Intel a traves de OpenVINO.
- Compatibilidad por dispositivo: FP32 funciona en CPU y GPU pero no en NPU; FP16 e INT8 funcionan en CPU, GPU y NPU.
- Cabe en GPU de consumo: no disponible (no se especifican requisitos de memoria por variante).
- Opciones de despliegue: OpenVINO Runtime y DLStreamer; el flujo de trabajo usa Python 3.11+ y un entorno virtual con `--system-site-packages` para acceder a los paquetes de OpenVINO y DLStreamer instalados en el sistema.
- Latencia y throughput estimados: no disponibles; la model card solo indica cualitativamente que las variantes `yolo26n` y `yolo26s` son las recomendadas para despliegue de alto FPS en el borde y que DETR es mas pesado y corre a menor tasa de fotogramas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (por defecto) | CNN, una etapa | 640x640 | `[1, 300, 6]` | AGPL-3.0 | Maximo throughput en el borde; variantes `n`, `s`, `m`, `l` |
| DETR ResNet-50 (alternativa) | Transformer sin NMS | 800x800 | `[1, 100, 6]` | Apache-2.0 | Mas pesado y menor tasa de fotogramas; licencia permisiva |
| Object Counting (este repositorio) | Capa de agregacion sobre YOLO26 o DETR | Segun detector base | Conteos por clase COCO | MIT (repo) | Empaquetado OpenVINO con FP32/FP16/INT8 |

No se dispone de datos de benchmarks que permitan comparar la precision de estas variantes entre si ni con otros detectores.

## Limitaciones y advertencias

- El repositorio no contiene pesos: requiere ejecutar `export_and_quantize.sh` para descargar los modelos originales y exportarlos a OpenVINO IR.
- La calibracion INT8 incluida usa una unica imagen de muestra; para precision en produccion debe reemplazarse por un conjunto representativo de fotogramas del emplazamiento real.
- El conteo se limita a las 80 clases de COCO; objetos fuera de ese vocabulario no se detectan ni se cuentan.
- Las etiquetas de clase estan en ingles (`en`), lo que condiciona la integracion en interfaces en castellano.
- Licencia mixta: el repositorio es MIT, pero los pesos de YOLO26 estan bajo AGPL-3.0, lo que impone obligaciones de copyleft en uso comercial y en servicios en red; DETR (Apache-2.0) es la opcion si se necesita una licencia permisiva.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que no puede evaluarse la precision real frente a alternativas.
- Riesgo de falsos positivos y negativos inherente a la deteccion en escenas con oclusiones, objetos pequenos o lejanos; las variantes mayores mejoran el recall en esos casos a costa de rendimiento.
- No es un modelo de lenguaje: no admite tool calling, agentes, razonamiento multi-paso ni generacion de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Intel/object-counting
- Script de exportacion y cuantizacion: https://huggingface.co/Intel/object-counting/resolve/main/export_and_quantize.sh
- Documentacion de YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 en Hugging Face: https://huggingface.co/facebook/detr-resnet-50
- Video de ejemplo `person-bicycle-car-detection.mp4`: https://github.com/intel-iot-devkit/sample-videos/blob/master/person-bicycle-car-detection.mp4
- Paper de DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
- Caso de uso relacionado `vehicle-entry-exit-logging`: https://huggingface.co/Intel/vehicle-entry-exit-logging
- Setup de runtimes y matriz de soporte de dispositivos: https://huggingface.co/Intel/object-counting/blob/main/DEVICE_SUPPORT_MATRIX.md
