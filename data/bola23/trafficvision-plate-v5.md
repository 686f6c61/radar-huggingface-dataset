# bola23/trafficvision-plate-v5

## Resumen

TrafficVision Plate V5 es un componente de deteccion y verificacion de matrículas publicado por el usuario bola23 dentro del proyecto TrafficVision AI. No es un modelo generativo ni de lenguaje: es un paquete con dos checkpoints de vision, un detector de objetos YOLO26n que propone cajas de matrícula dentro de recortes de vehiculos y un clasificador verificador MobileNetV3 Small que puntua cada recorte para descartar falsos positivos visualmente parecidos, como rejillas o soportes de matrícula vacios. El repositorio de Hugging Face ocupa 0.0 GB y acumula 0 descargas y 0 likes en el momento de la consulta.

El pipeline completo del que forma parte encadena deteccion de vehiculos (RF-DETR), deteccion y verificacion de matrícula (este repo) y reconocimiento OCR (CCT-S), con recuperacion temporal usando fotogramas cercanos. La propuesta tecnica es relevante porque separa la verificacion de candidatos de la lectura de caracteres, una estrategia que reduce errores de OCR cuando el detector confunde elementos con forma de matrícula. El verifier reporta 142 de 152 recortes positivos retenidos sobre una particion agrupada por identidad de matrícula, dato que no mide tasa de falsos positivos ni exactitud extremo a extremo.

La ficha cubre un modelo de vision para deteccion de objetos, por lo que varias filas de especificaciones (idiomas, cuantizacion, parametros exactos) no estan disponibles en la informacion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos etapas: detector YOLO26n (ultralytics) + verificador MobileNetV3 Small con cabeza lineal de dos clases |
| Parametros totales | no disponible (no se publican conteos de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada del detector 640 px, entrada del verificador 96 x 160 RGB |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en la tarjeta; remite a los terminos de Ultralytics y a permisos de las fuentes de entrenamiento |
| Formato de pesos | PyTorch (`.pt`): `plate-detector-v4.pt` y `plate-verifier-v5.pt`, mas `SHA256SUMS` |

## Arquitectura y entrenamiento

El primer modulo es un YOLO26n de una sola clase (matrícula) con inferencia a 640 pixeles y un umbral de suelo del detector de 0.20. El segundo es una MobileNetV3 Small que recibe recortes de 96 x 160 en RGB con normalizacion ImageNet y produce dos clases mediante una cabeza lineal. El detector propone cajas dentro de vehiculos ya rastreados y el verificador puntua cada recorte; en el pipeline V5 se aplica ademas recuperacion temporal con fotogramas cercanos para detecciones inciertas, y el OCR actua por separado sobre recortes aceptados de al menos 25 pixeles de ancho.

No se publican el volumen de tokens ni el dataset de entrenamiento (son modelos de vision, no de lenguaje), ni si hubo tecnicas de refuerzo o destilacion. Si se detalla que el detector fue reserializado para eliminar historial de entrenamiento y rutas de maquina, que sus 708 tensores de estado coinciden con el origen tras cargar con Ultralytics 8.4.231, y que el verificador es byte a byte identico al checkpoint congelado. El hash del archivo del detector difiere del baseline interno.

## Capacidades

- Deteccion de matrículas: localizacion de cajas de matrícula dentro de recortes de vehiculos con una unica clase.
- Verificacion de candidatos: clasificacion binaria de recortes para filtrar rejillas, soportes vacios y otros lookalikes.
- Integracion en pipeline de video: encaja entre deteccion de vehiculos (RF-DETR) y OCR, con recuperacion temporal usando fotogramas cercanos.
- Procesamiento GPU: el script de ejemplo admite `--device cuda:0`.
- Sin capacidades en la informacion disponible de: generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision generalista, audio o modo de pensamiento.
- No hay soporte multilingue que documentar: no se publica identificacion de idioma ni de clases textuales.

## Casos de uso

- Control de acceso en aparcamiento: el detector localiza matrículas en recortes de vehiculos y el verificador elimina falsos positivos antes de pasar el recorte al OCR, de modo que solo se leen candidatos con alta probabilidad de ser matrícula real.
- Lectura de matrículas en tramos de carretera o peajes: con el detector como primera fase y la recuperacion temporal del pipeline V5, se puede consolidar la lectura de una matrícula a partir de varios fotogramas cuando una deteccion individual es incierta.
- Analisis offline de grabaciones: se procesa un MP4 con `scripts/annotate_traffic_v5.py` para anotar la salida con cajas de matrícula y verificacion, util en auditoria de trafico o inventario de flota.
- Filtrado de candidatos en pipelines de OCR existentes: el verificador MobileNetV3 Small (96 x 160) es barato de ejecutar y puede insertarse antes de un OCR propio para reducir llamadas y errores por recortes erroneos.
- Prototipos de investigacion en vision: el repo sirve como base para estudiar la separacion entre deteccion y verificacion en tareas de deteccion de objetos con clases visualmente confundibles.
- Integracion en sistemas de videovigilancia en borde: al tratarse de dos modelos ligeros (YOLO26n y MobileNetV3 Small) con entradas de 640 px y 96 x 160, son candidatos razonables para GPUs de consumo o embebidas, aunque no se publican latencias medidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo publicado es del verificador: con un umbral de 0.13802316784858704 retuvo 142 de 152 recortes positivos sobre una particion agrupada por identidad de matrícula. La propia tarjeta advierte que esta medida no mide tasa de falsos positivos ni exactitud extremo a extremo. No hay cifras de mAP, precision o recall para el detector, ni de OCR en este repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible. Al tratarse de YOLO26n y MobileNetV3 Small, el consumo previsible es bajo (tipicamente por debajo de 2-4 GB en FP16 con lotes pequenos), pero no hay medicion publicada.
- GPU recomendadas: no disponible de forma explicita. El ejemplo usa `device cuda:0`; por tamano de los modelos son compatibles con GPUs de consumo, pero no se documenta que modelos concretos se han probado.
- Cabe en GPU de consumo: previsiblemente si (YOLO26n a 640 px y MobileNetV3 Small a 96 x 160 son arquitecturas ligeras), sin datos verificados.
- Opciones de despliegue: PyTorch con Ultralytics 8.4.231 para el detector y el verificador; el repo no documenta exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI (estas ultimas no aplican a modelos de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TrafficVision Plate V5 | YOLO26n + MobileNetV3 Small | no disponible | 640 px (detector), 96 x 160 (verificador) | 142/152 positivos retenidos por el verificador | no disponible (remite a Ultralytics) | Hugging Face, 0 descargas |
| Detector YOLO generico de ultralytics | Detector de objetos | no disponible en la fuentes | 640 px | no disponible | AGPL / terminos Ultralytics | disponibilidad publica de Ultralytics |
| Modelos OCR de matrículas especificos | Reconocimiento de texto | no disponible | variable | no disponible | variable | no disponible |

La comparativa se limita a categorias: no hay en la informacion proporcionada datos de benchmarks de terceros ni de modelos comparables concretos dentro del mismo proyecto TrafficVision, por lo que no es posible cuantificar diferencias de precision o velocidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos de dataset ni de dominio; la tarjeta senala que rotulaciones de camiones, soportes vacios, brillos y oclusiones pueden confundir al sistema.
- Riesgo de alucinacion: no aplica en sentido estricto (no es un modelo de lenguaje), pero si hay riesgo de falsos positivos y falsos negativos en las cajas propuestas por el detector y de errores de lectura en la fase OCR.
- El unico dato de evaluacion (142/152) no mide tasa de falsos positivos ni exactitud extremo a extremo; el rendimiento real del pipeline no esta cuantificado.
- Cada fase necesita modelos adicionales: deteccion de vehiculos (RF-DETR) y OCR (CCT-S); este repositorio por si solo no completa el flujo.
- Licencia: no disponible en la tarjeta. Se remite a los terminos de Ultralytics y a los permisos de las fuentes de entrenamiento; la tarjeta no otorga derechos independientes sobre los datos de entrenamiento. Antes de redistribuir o usar comercialmente hay que revisar esas condiciones.
- Es un candidato de investigacion segun la propia tarjeta; no esta marcado como listo para produccion.
- Los identificadores reconocidos deben considerarse datos sensibles y verificarse manualmente.
- Los archivos son checkpoints PyTorch: hay que comprobar los hashes con `SHA256SUMS` antes de cargarlos.
- El hash del detector difiere del baseline interno, aunque los tensores de estado coinciden tras cargar con Ultralytics 8.4.231.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/bola23/trafficvision-plate-v5)
- [Archivos del repositorio (revision fijada)](https://huggingface.co/bola23/trafficvision-plate-v5/tree/11deb4f2674c8498cf17eee0cb6d87b3d89b820d)
- [Proyecto TrafficVision AI en GitHub](https://github.com/bmaged23/TrafficVision-AI)
- [Modelo de deteccion de vehiculos (RF-DETR Medium)](https://huggingface.co/bola23/trafficvision-vehicle-rfdetr-medium)
- [Modelo de OCR de matrículas (CCT-S)](https://huggingface.co/bola23/trafficvision-plate-ocr-cct-s)
- [Licencia de Ultralytics](https://www.ultralytics.com/license)
