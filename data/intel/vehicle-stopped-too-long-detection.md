# Intel/vehicle-stopped-too-long-detection

## Resumen

Vehicle Stopped-Too-Long Detection es un caso de uso de analitica metropolitana publicado por Intel en Hugging Face, no un modelo fundacional al uso. Se trata de un pipeline de deteccion de objetos combinada con seguimiento multiobjeto y analitica de zonas que identifica vehiculos que permanecen dentro de una zona de no parada o de seguridad configurable durante mas tiempo que un umbral de permanencia (dwell time) permitido. La deteccion se apoya en YOLO26 de Ultralytics como opcion por defecto, con DETR (facebook/detr-resnet-50) como alternativa, y el conjunto se ejecuta sobre OpenVINO para CPU, GPU y NPU.

El repositorio empaqueta los scripts de exportacion y cuantizacion, la definicion de la zona como poligono en JSON y los ejemplos de ejecucion sobre DLStreamer, cuyo elemento `gvaanalytics` adjunta metadatos `GstAnalyticsZoneMtd` a cada vehiculo rastreado cuyo centro cae dentro del poligono. Una sonda en Python lee esos metadatos, acumula el tiempo de permanencia por vehiculo y emite un evento cuando se supera el umbral. Es relevante para despliegues de videoanalitica en borde porque resuelve un problema operativo concreto (control de zonas de no estacionamiento, carriles de emergencia, areas de carga y paradas de transporte) con un coste computacional bajo y sin dependencia de servicios en la nube.

Las clases detectadas son las del dataset COCO relevantes para el caso: `car` (2), `motorcycle` (3), `bus` (5) y `truck` (7). El repositorio ocupa 0.0 GB, lo que confirma que no contiene pesos de gran tamano sino el material de exportacion y los artefactos generados bajo demanda. La licencia declarada del repositorio es MIT, aunque los pesos subyacentes de YOLO26 se distribuyen bajo AGPL-3.0 y los de DETR bajo Apache-2.0, una distincion critica para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de deteccion + tracking + analitica de zonas; detector YOLO26 (CNN, Ultralytics) o DETR (transformer, ResNet-50 backbone) |
| Parametros totales | no disponible (depende de la variante: yolo26n, yolo26s, yolo26m, yolo26l o detr-resnet-50) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 (cuantizacion post-entrenamiento con NNCF) |
| Idiomas soportados | en (etiquetas y documentacion en ingles) |
| Licencia | MIT para el repositorio; AGPL-3.0 para pesos YOLO26; Apache-2.0 para pesos DETR |
| Formato de pesos | OpenVINO IR (`.xml` / `.bin`); exportacion desde PyTorch (Ultralytics o Transformers) |
| Entrada | 640 x 640 (YOLO26), 800 x 800 (DETR) |
| Salida | `[1, 300, 6]` (YOLO26), `[1, 100, 6]` (DETR) |
| Hardware soportado | CPU, GPU, NPU via OpenVINO |
| Compatibilidad de precision | FP32: CPU y GPU; FP16: CPU, GPU y NPU; INT8: CPU, GPU y NPU |

## Arquitectura y entrenamiento

El componente de deteccion es YOLO26 en sus variantes n, s, m y l, un detector de la familia YOLO de Ultralytics entrenado sobre COCO. Como alternativa se ofrece DETR con backbone ResNet-50, un detector transformer sin NMS entrenado tambien sobre COCO y publicado bajo Apache-2.0. El script de exportacion embebe en el IR de OpenVINO la normalizacion de DETR, la decodificacion de cajas y el remapeo de clases, de modo que ambos detectores producen el mismo esquema de salida y los mismos identificadores de clase, lo que permite intercambiarlos sin modificar los ejemplos de DLStreamer.

Sobre la deteccion se superpone un tracker multiobjeto que asigna identificadores persistentes entre fotogramas. El elemento `gvaanalytics` de DLStreamer define la zona de monitorizacion como un poligono y adjunta metadatos de zona a cada vehiculo cuyo centro cae dentro de ella. La logica de negocio, implementada como sonda Python, acumula el tiempo de permanencia por identificador de vehiculo y dispara el evento de parada excesiva al superar el umbral configurado. No se documentan en la informacion disponible detalles sobre el numero de tokens de entrenamiento ni sobre fases de RLHF o DPO, algo esperable al tratarse de detectores preexistentes reutilizados, no de un modelo entrenado especificamente para esta tarea.

## Capacidades

- Deteccion de vehiculos de cuatro clases COCO: coche, motocicleta, autobus y camion.
- Seguimiento multiobjeto con identificadores persistentes entre fotogramas.
- Analitica de zona basada en poligono configurable en JSON, con comprobacion de centro del objeto dentro de la region.
- Acumulacion de tiempo de permanencia por vehiculo y emision de eventos al superar un umbral.
- Ejecucion sobre CPU, GPU y NPU mediante OpenVINO, con precisiones FP32, FP16 e INT8.
- Integracion con DLStreamer y su ecosistema GStreamer para pipelines de video.
- Intercambio de detector (YOLO26 o DETR) sin cambios en el codigo de ejemplo.
- No incluye capacidades de lenguaje, vision general, tool calling ni razonamiento multi-paso; es un componente de vision por computador especializado.

## Casos de uso

- Control de zonas de no estacionamiento: el pipeline define un poligono sobre carriles de autobus, vias rojas o zonas de prohibido parar y emite alertas cuando un vehiculo supera el tiempo maximo permitido, usando el tracker para no reiniciar el contador si el vehiculo se mueve ligeramente.
- Proteccion de carriles de emergencia y accesos de bomberos: se configura una zona sobre el carril o la bahia de ambulancia y el sistema alerta de cualquier permanencia superior al umbral, adecuado para camaras fijas en recintos hospitalarios o industriales.
- Control de exceso de permanencia en areas de carga y descarga: se ajusta el umbral al tiempo maximo autorizado para reparto y se generan eventos para el sistema de gestion de flotas o para el operador de la zona.
- Gestion de zonas de parada y recogida en estaciones: se vigilan las zonas de kiss-and-ride y las paradas de taxi para detectar vehiculos que permanecen demasiado tiempo, con variantes ligeras (yolo26n, yolo26s) para camaras de alta tasa de fotogramas en borde.
- Despliegue en dispositivos de borde sin conectividad: al ejecutarse sobre OpenVINO en CPU, GPU integrada o NPU, el pipeline puede correr en equipos sin acelerador dedicado y sin enviar video a la nube, lo que simplifica el cumplimiento de privacidad.
- Analitica retrospectiva de grabaciones: el mismo pipeline procesa video almacenado para cuantificar infracciones de permanencia por franja horaria y validar la configuracion de zonas antes de un despliegue en directo.
- Integracion en plataformas de gestion de trafico: los eventos de parada excesiva pueden publicarse en un bus de mensajes o en un sistema de gestion de incidencias para su triaje por operadores humanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de mAP, latencia ni throughput para ninguna de las variantes, y la busqueda web no aporta datos adicionales sobre el repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al tratarse de detectores ligeros (yolo26n y yolo26s son las variantes recomendadas para borde), la huella es reducida y el pipeline esta pensado para ejecutarse en CPU y NPU, no solo en GPU.
- GPU recomendadas: no se especifican modelos concretos. El soporte declarado abarca CPU, GPU y NPU a traves de OpenVINO, lo que incluye graficas integradas Intel y aceleradores Intel NPU.
- Compatibilidad con GPU de consumo: si, mediante OpenVINO en CPU o GPU integrada; las variantes yolo26n y yolo26s son las indicadas para despliegues de alta tasa de fotogramas en borde.
- Opciones de despliegue: OpenVINO Runtime con DLStreamer y GStreamer; el elemento `gvaanalytics` gestiona la zona y los metadatos. La exportacion se realiza con Ultralytics (YOLO26) o Transformers y PyTorch (DETR), y la cuantizacion INT8 con NNCF.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo indica cualitativamente que DETR es mas pesado y funciona a menor tasa de fotogramas que YOLO26, y que las variantes mayores mejoran el recall en vehiculos lejanos a costa de velocidad.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia de pesos | Hardware |
|---|---|---|---|---|---|
| YOLO26 (variantes n, s, m, l) | Detector CNN | 640 x 640 | `[1, 300, 6]` | AGPL-3.0 | CPU, GPU, NPU via OpenVINO |
| DETR (detr-resnet-50) | Detector transformer sin NMS | 800 x 800 | `[1, 100, 6]` | Apache-2.0 | CPU, GPU, NPU via OpenVINO |

La comparativa relevante dentro de este repositorio es la eleccion entre ambos detectores: YOLO26 ofrece mayor throughput en dispositivos de borde, mientras que DETR aporta una licencia permisiva y una arquitectura transformer a costa de mayor coste computacional y menor tasa de fotogramas. No se dispone de datos de rendimiento comparado con otros pipelines de analitica de zonas en la informacion proporcionada.

## Limitaciones y advertencias

- La calibracion INT8 incluida usa fotogramas del video de ejemplo; para precision en produccion debe sustituirse por un conjunto representativo del emplazamiento real, tal como advierte la propia model card.
- La deteccion se limita a cuatro clases COCO (coche, motocicleta, autobus, camion); no cubre personas, bicicletas ni otros objetos relevantes para algunas normativas de zona.
- La logica de zona se basa en el centro del objeto dentro del poligono, lo que puede producir falsos negativos o positivos en vehiculos parcialmente dentro de la region o en perspectiva muy oblicua.
- La licencia MIT del repositorio no cubre los pesos subyacentes: YOLO26 es AGPL-3.0, lo que impone obligaciones de copyleft en servicios de red, mientras que DETR es Apache-2.0. La eleccion del detector tiene consecuencias legales directas para uso comercial.
- No hay informacion sobre sesgos del detector mas alla de los inherentes al dataset COCO, ni sobre el rendimiento en condiciones de baja iluminacion, lluvia u oclusiones.
- La documentacion y las etiquetas estan solo en ingles.
- El repositorio no incluye pesos preentrenados listos para usar: requiere ejecutar el script de exportacion, que descarga pesos de terceros y depende de versiones concretas de Ultralytics, Transformers, OpenVINO y NNCF.
- La validacion previa se realizo con el stack de desarrollo RC1, segun indica la model card, por lo que la reproducibilidad con versiones estables puede variar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Intel/vehicle-stopped-too-long-detection
- Documentacion de YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 en Hugging Face: https://huggingface.co/facebook/detr-resnet-50
- Script de exportacion y cuantizacion: https://huggingface.co/Intel/vehicle-stopped-too-long-detection/resolve/main/export_and_quantize.sh
- Matriz de soporte de dispositivos (referenciada en la model card): ../DEVICE_SUPPORT_MATRIX.md
- Instrucciones de configuracion de runtime (referenciadas en la model card): ../README.md#released-runtimes
- Descarga de controladores y software de Intel: https://www.intel.com/content/www/us/en/download-center/home.html
- Pagina corporativa de Intel: https://www.intel.com/content/www/us/en/homepage.html
