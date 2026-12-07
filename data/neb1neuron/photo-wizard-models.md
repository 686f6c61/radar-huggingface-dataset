# neb1neuron/photo-wizard-models

## Resumen

Photo Wizard models es un repositorio de artefactos de inferencia publicado por el usuario neb1neuron para dar soporte a Photo Wizard, una aplicacion de restauracion fotografica que se ejecuta de forma local en el dispositivo. El repositorio no contiene un modelo de lenguaje ni un modelo generativo propio: es un contenedor de ficheros ONNX que la aplicacion descarga desde un commit fijado y verifica mediante SHA-256 antes de cargarlos. En el momento de la consulta, el unico fichero documentado es el detector de rostros YuNet en su version de marzo de 2023.

El modelo incluido, YuNet, es un detector facial ligero desarrollado originalmente por Shiqi Yu y distribuido a traves de OpenCV Zoo. Se trata de una red convolucional de deteccion de caras en tiempo real, pensada para ejecutarse en CPU y en dispositivos con recursos limitados, no de un transformer generativo. Su relevancia aqui es como componente de preprocesado: Photo Wizard lo emplea para localizar rostros antes de aplicar tecnicas de restauracion sobre ellos.

Conviene subrayar que este repositorio no aporta arquitectura, pesos ni entrenamiento propios. Es un espejo de distribucion con licencia MIT, con un unico binario de 232.589 bytes, sin datos de rendimiento publicados ni model card tecnica mas alla de la tabla de ficheros. Cualquier evaluacion de capacidades debe remitirse al proyecto original YuNet y a OpenCV Zoo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de deteccion facial (YuNet, variante 2023mar); no disponible el detalle de capas en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye un unico fichero ONNX de 232.589 bytes |
| Idiomas soportados | no aplica (deteccion facial, independiente del idioma) |
| Licencia | MIT (copyright 2020 Shiqi Yu) |
| Formato de pesos | ONNX (`face_detection_yunet_2023mar.onnx`) |

## Arquitectura y entrenamiento

YuNet es un detector facial basado en redes convolucionales disenado para inferencia en tiempo real. La variante incluida corresponde a la version de marzo de 2023 publicada en OpenCV Zoo y en el repositorio `opencv/face_detection_yunet`, fijada en el commit `3cc26e7f1014a5ee5d74a42acee58bafc9d0a310`. El fichero es una copia sin modificar del original, con SHA-256 `8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4`.

No se dispone en la informacion proporcionada de detalles sobre el conjunto de entrenamiento, el numero de imagenes, el regimen de aumento de datos ni las tecnicas de optimizacion empleadas. Tampoco se documenta el uso de destilacion, poda o cuantizacion posterior al entrenamiento. El unico dato verificable es el tamano del binario y su procedencia, por lo que cualquier afirmacion sobre la arquitectura interna o el proceso de entrenamiento debe consultarse en la documentacion de OpenCV Zoo.

## Capacidades

- Deteccion de rostros en imagenes, con salida de cajas delimitadoras y puntos clave faciales (landmarks) segun la implementacion estandar de YuNet en OpenCV.
- Ejecucion en el dispositivo mediante ONNX Runtime u OpenCV DNN, sin necesidad de conectividad.
- Integracion como etapa de preprocesado en pipelines de restauracion fotografica: localizar caras antes de aplicar mejoras selectivas.
- Verificacion de integridad mediante SHA-256 en el flujo de descarga de la aplicacion Photo Wizard.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Restauracion fotografica selectiva: Photo Wizard detecta los rostros con YuNet y aplica realce, reduccion de ruido o correccion de color solo en esas regiones, preservando el resto de la imagen. El modelo es adecuado por su bajo coste computacional y su ejecucion local.
- Aplicaciones moviles offline: al ser un ONNX ligero de 232 KB, puede empaquetarse en apps Android o iOS y ejecutarse sin conexion, cumpliendo con requisitos de privacidad al no enviar imagenes a servidores.
- Preprocesado en lotes de digitalizacion de archivos familiares: deteccion rapida de caras para indexar o recortar retratos en colecciones grandes antes de un proceso de restauracion.
- Anonimizacion y desenfoque de rostros: uso del detector para localizar caras y aplicar difuminado automatico en fotos antes de compartirlas o publicarlas.
- Control de calidad en pipelines de fotografia: verificacion de que las caras detectadas cumplen un tamano minimo o una posicion esperada antes de continuar el procesado.
- Prototipado de funciones de vision en escritorio: integracion via OpenCV DNN en herramientas de escritorio para experimentar con deteccion facial sin depender de frameworks pesados.
- Automatizacion de recortes para avatares o documentos: deteccion de la cara y recorte centrado para generar miniaturas o fotos de identificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del fichero (232 KB) y la naturaleza del modelo, es esperable que quepa en memoria de CPU y en GPU integradas, aunque no se documentan cifras.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en CPU.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU moderna e incluso en CPU, si bien no se aportan mediciones.
- Opciones de despliegue: ONNX Runtime, OpenCV DNN (`cv2.FaceDetectorYN`), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuNet (este repo) | Detector facial CNN | 232.589 bytes (ONNX) | no aplica | MIT | Hugging Face y OpenCV Zoo |
| Alternativas de deteccion facial | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El repositorio no contiene un modelo propio ni una model card tecnica: es un espejo de distribucion de un unico fichero ONNX.
- No se documentan sesgos del detector; como todo sistema de vision, puede presentar diferencias de precision segun iluminacion, pose, oclusion, resolucion y caracteristicas demograficas.
- Riesgo de falsos positivos y falsos negativos en caras pequenas, giradas o parcialmente ocultas; no se aportan metricas de precision o recall.
- No apto para tareas de generacion de texto, razonamiento, codigo ni agentes.
- La licencia MIT permite uso comercial, pero debe conservarse el aviso de copyright de Shiqi Yu y el fichero `LICENSE` incluido.
- La aplicacion depende de un commit fijado y de la verificacion SHA-256; cualquier cambio en el repositorio puede romper la descarga si no se actualiza el pin.
- No se garantiza soporte ni mantenimiento por parte del autor del repositorio espejo.
- Para produccion, conviene validar el detector con un conjunto propio representativo del dominio de uso antes de confiar en el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/neb1neuron/photo-wizard-models
- Modelo original YuNet en Hugging Face: https://huggingface.co/opencv/face_detection_yunet
- OpenCV Zoo (repositorio de modelos): https://github.com/opencv/opencv_zoo
- Commit fijado del modelo original: https://huggingface.co/opencv/face_detection_yunet/tree/3cc26e7f1014a5ee5d74a42acee58bafc9d0a310
