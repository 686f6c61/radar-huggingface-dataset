# alaatiger989/arabic-ocr-service

## Resumen

`arabic-ocr-service` es un servicio de OCR autoalojado para documentos en arabe e ingles, publicado por el usuario alaatiger989 (Alaa Sayed) bajo licencia Apache-2.0. No es un modelo de lenguaje generativo, sino un paquete de inferencia completo que envuelve PaddleOCR 3 con el reconocedor arabe PP-OCRv5 y dos detectores, anadiendo logica propia de enrutamiento y de orden de lectura para devolver tanto el texto como la posicion de cada linea en la pagina.

El servicio expone una API HTTP con FastAPI: un endpoint sincrono para documentos cortos y una cola de trabajos sobre Redis con progreso por WebSocket para documentos largos, con autenticacion mediante claves API almacenadas como hashes SHA-256. Puede ejecutarse en CPU, en GPU o en modo hibrido, y las imagenes Docker incluyen los pesos para evitar descargas en tiempo de ejecucion.

Su relevancia practica radica en cubrir el hueco de OCR arabe de calidad en pipelines de document AI autoalojados, con despliegue reproducible por Docker Compose y sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR (PaddleOCR 3 / PP-OCRv5): dos detectores de texto y un reconocedor arabe, con logica propia de enrutamiento y orden de lectura |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada por imagen o pagina PDF) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (pesos embebidos en las imagenes Docker del servicio) |
| Libreria | paddleocr |
| Pipeline | image-to-text |
| Entrada | imagen o PDF |
| Salida | texto y coordenadas de cada linea en la pagina |
| Modos de ejecucion | CPU, GPU, hibrido y auto (`ocr.device: cpu | gpu | hybrid | auto`) |
| Cola de trabajos | Redis, con progreso por WebSocket y soporte multi-instancia |
| Autenticacion | claves API por cliente, almacenadas solo como hash SHA-256 (`X-API-Key`, `Authorization: Bearer` o `?api_key=`) |
| Despliegue | Docker Compose (`make up` para CPU, `make up-gpu` para GPU) |

## Arquitectura y entrenamiento

El componente de reconocimiento es PP-OCRv5 de PaddleOCR 3, orientado a texto arabe, acompanado de dos detectores de lineas de texto. Sobre ese motor, el autor anade una capa de enrutamiento que decide que detector aplicar y una logica de orden de lectura que reconstruye la secuencia de lineas de la pagina. El resultado de la inferencia incluye texto y geometria por linea, lo que permite reconstruir la maquetacion del documento.

El servicio se organiza como aplicacion FastAPI con procesos worker que cargan los modelos una sola vez al arranque. Los documentos cortos se resuelven por un endpoint sincrono; los largos se encolan en Redis y notifican progreso por WebSocket, permitiendo que varias instancias compartan la misma cola. La configuracion se separa en `config/config.yaml` y `config/secrets.env`, y el servicio regenera `.env` en cada arranque.

No se dispone de informacion sobre el dataset de entrenamiento de los modelos PP-OCRv5 subyacentes, el numero de tokens o imagenes utilizadas, ni sobre procesos de ajuste o refinamiento propios del autor.

## Capacidades

- Reconocimiento optico de caracteres en arabe e ingles sobre imagenes y PDF.
- Deteccion de lineas de texto con devolucion de coordenadas por linea, apta para reconstruir maquetacion.
- Logica de orden de lectura para secuenciar correctamente el texto extraido.
- Enrutamiento entre dos detectores segun el tipo de pagina.
- Procesamiento sincrono de documentos cortos y asincrono con cola Redis para documentos largos.
- Seguimiento de progreso en tiempo real mediante WebSocket.
- Ejecucion en CPU, GPU o configuracion hibrida, con seleccion automatica.
- Gestion de claves API por cliente con verificacion por hash SHA-256 y revocacion.
- Despliegue contenedorizado con pesos incluidos en la imagen.
- No dispone de generacion de texto, razonamiento, tool calling ni capacidades de agentes, al no ser un modelo de lenguaje.

## Casos de uso

- Digitalizacion de facturas y albaranes en arabe: el endpoint sincrono acepta el PDF o la imagen y devuelve el texto con la posicion de cada linea, lo que permite extraer campos por coordenadas sin un paso adicional de segmentacion.
- Pipelines RAG sobre corpus documentales arabes: el servicio se integra como paso previo de extraccion y su salida por lineas con geometria facilita trocear el documento respetando la estructura original.
- Procesamiento por lotes de archivo historico: la cola Redis con progreso por WebSocket permite enviar miles de paginas y monitorizar el avance, escalando horizontalmente con varias instancias sobre la misma cola.
- Digitalizacion de formularios administrativos bilingues arabe-ingles: el reconocedor cubre ambos idiomas, adecuado para documentos oficiales con campos en las dos lenguas.
- Servicio multi-cliente con control de acceso: la gestion de una clave API por cliente con almacenamiento en hash permite ofrecer el OCR como servicio interno a varios equipos o aplicaciones con trazabilidad y revocacion independiente.
- Despliegue en infraestructura sin GPU: el modo CPU con imagenes Docker que incluyen los pesos permite poner el servicio en produccion en servidores modestos sin descargas en tiempo de ejecucion.
- Extraccion de texto en entornos con requisitos de soberania de datos: al ser autoalojado y Apache-2.0, los documentos no salen de la infraestructura propia, algo critico en documentacion legal o sanitaria.

## Benchmarks y rendimiento

La model card menciona una seccion de benchmark en la que se justifica la eleccion del motor y de los detectores, pero no se han incluido en la informacion disponible los valores numericos de dichos benchmarks.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor no publica cifras de memoria. Al tratarse de un pipeline OCR de PaddleOCR, el consumo dependera del detector y reconocedor cargados y del tamano de pagina.
- GPU recomendadas: no disponible; el servicio soporta GPU mediante `make up-gpu`, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion disponible; existe modo CPU documentado como alternativa.
- Opciones de despliegue: Docker Compose (CPU y GPU), FastAPI como servidor de la API, Redis como cola de trabajos, workers internos del servicio y CLI `arabic-ocr` para gestion de claves y sincronizacion de configuracion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| arabic-ocr-service (PP-OCRv5) | Servicio OCR con API | ar, en | Apache-2.0 | Docker, CPU/GPU, cola Redis | Incluye coordenadas por linea y orden de lectura |
| Tesseract OCR | Motor OCR | Multiples, incluido arabe | Apache-2.0 | Local, sin API | Sin cola de trabajos ni gestion de claves integrada |
| EasyOCR | Libreria OCR | Multiples, incluido arabe | Apache-2.0 | Libreria Python | Sin servicio HTTP ni cola listos para produccion |
| PaddleOCR (base) | Libreria OCR | Multiples, incluido arabe | Apache-2.0 | Libreria Python | Es el motor subyacente; el servicio anade API, cola y seguridad |

Los datos de rendimiento comparativo entre estas alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre arabe e ingles; otros idiomas o alfabetos no estan soportados segun la documentacion.
- No se publican metricas de precision, tasas de error por caracter o rendimiento por tipo de documento, por lo que la calidad debe validarse con un conjunto propio antes de usarlo en produccion.
- El reconocimiento de documentos manuscritos o de baja calidad no esta documentado y no hay evidencia de su comportamiento en esos casos.
- Las claves API se almacenan solo como hash: una clave perdida no se puede recuperar y debe revocarse y regenerarse.
- Los cambios en claves o secretos requieren reiniciar el servicio, ya que se leen una unica vez al arranque.
- `.env` se regenera en cada arranque a partir de la configuracion; editarlo manualmente no persiste.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los modelos PP-OCRv5 subyacentes y de las dependencias de PaddleOCR antes de distribuirlo.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face, por lo que no existe validacion comunitaria publica de su funcionamiento.
- No hay informacion sobre sesgos del reconocedor ni sobre su comportamiento con variantes dialectales del arabe.

## Enlaces

- Hugging Face: https://huggingface.co/alaatiger989/arabic-ocr-service
- PaddleOCR (motor subyacente): https://github.com/PaddlePaddle/PaddleOCR
- Documentacion de PP-OCRv5: https://www.paddleocr.ai/
