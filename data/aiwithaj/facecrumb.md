# aiwithaj/facecrumb

## Resumen

facecrumb es un detector de rostros pequeno desarrollado por aiwithaj, distribuido en formato ONNX y disenado especificamente para localizar caras en capturas de pantalla y grabaciones de pantalla (fotos de perfil, miniaturas de llamadas, galerias). Su proposito practico es permitir que un usuario detecte y tape rostros antes de compartir material, por lo que el modelo prioriza la deteccion de caras pequenas frente a los detectores genericos de proposito general.

El modelo tiene 282.758 parametros y el archivo ONNX ocupa 1,16 MB, lo que permite ejecutarlo en CPU sin GPU. Fue entrenado desde cero, sin pesos prestados de otros detectores de rostros, y solo realiza deteccion: no identifica personas ni infiere edad, genero o emocion. La licencia es BSD-3-Clause.

Es relevante ahora porque aborda un caso de uso concreto de privacidad (anonimizacion de capturas y grabaciones) con un modelo de huella minima, y porque el autor publica de forma transparente sus tasas de fallo desagregadas por grupo demografico, algo poco habitual en detectores de caras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos en formato ONNX; arquitectura interna no especificada) |
| Parametros totales | 282.758 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye un unico archivo ONNX de 1,16 MB) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un detector de rostros de tipo one-stage que opera sobre imagenes y devuelve cajas delimitadoras con una puntuacion de confianza. Se distribuye como un unico archivo ONNX de 1,16 MB con 282.758 parametros, ejecutable con `onnxruntime` en CPU. La model card no detalla la arquitectura interna (backbone, cabeza de deteccion ni funcion de perdida).

El entrenamiento se realizo desde cero, sin inicializar con pesos de ningun otro detector de caras. La model card no indica el numero de imagenes de entrenamiento ni el numero de tokens o pasos. El autor menciona que esta preparando una version v2 para reducir las diferencias de deteccion entre grupos demograficos. Los umbrales recomendados son 0,848 de score y 0,30 de NMS, ambos incluidos en el archivo `face-detector.json` junto con el formato de entrada.

## Capacidades

- Deteccion de rostros en imagenes fijas y fotogramas de video, con salida de coordenadas (izquierda, arriba, ancho, alto) y puntuacion.
- Deteccion especifica de caras pequenas: el modelo esta optimizado para rostros de 16 a 23 px y de 24 px en adelante, tipicos de miniaturas y fotos de perfil en capturas.
- Ejecucion en CPU sin GPU, con un coste aproximado de 69 ms por imagen de 1920x1080 en una maquina cloud de 4 nucleos AMD EPYC.
- Escaneo a doble resolucion opcional para mejorar la deteccion de caras pequenas, a cambio de unas cinco veces mas tiempo de ejecucion y mas falsos positivos.
- No realiza reconocimiento facial, ni estimacion de edad, genero o emocion.
- No incluye tool calling, agentes, modo de razonamiento ni capacidades multilingues, por ser un modelo de vision puro.

## Casos de uso

- Anonimizacion de capturas de pantalla antes de compartirlas: el modelo localiza las caras en una captura y el codigo del usuario dibuja un rectangulo opaco con margen para pelo y barbilla; el script de ejemplo incluido en el repositorio hace exactamente esto.
- Difuminado de miniaturas en grabaciones de pantalla: para cada fotograma se ejecuta la deteccion y se tapan las cajas obtenidas; el modelo procesa un fotograma cada vez, por lo que el seguimiento entre fotogramas debe implementarlo el usuario.
- Proteccion de privacidad en herramientas de documentacion y soporte: tapar caras en capturas de chats, listas de contactos o paneles de atencion al cliente antes de adjuntarlas a un ticket.
- Preprocesado en pipelines de publicacion de imagenes: filtrar o censurar automaticamente fotos de perfil y galerias en un flujo de subida de contenido.
- Deteccion de caras en entornos sin GPU: al ejecutarse en CPU con 1,16 MB de pesos, encaja en servidores modestos o en equipos de escritorio donde no hay acelerador disponible.
- Analisis de densidad de caras en paginas y cuadriculas de videollamada: contar y localizar rostros en capturas de interfaces para auditar que zonas quedan expuestas.
- Base para herramientas de edicion: usar las cajas como punto de partida para recortes, mosaicos o etiquetado manual asistido.

## Benchmarks y rendimiento

Los resultados provienen de un test propio del autor, no verificado por terceros, sobre paginas de pantalla ficticias (chats, listas de contactos, feeds sociales, galerias y cuadriculas de llamadas). Las fotos y fotografos del test quedaron fuera del entrenamiento y el umbral se fijo antes de evaluar.

| Metrica | facecrumb (umbral 0,848) | YuNet estandar (umbral 0,90) | YuNet estandar (umbral 0,50) |
|---|---:|---:|---:|
| Caras de 24 px o mas encontradas | 1.175 de 1.315 (89,4%) | 774 (58,9%) | 1.176 (89,4%) |
| Caras de 16 a 23 px encontradas | 259 de 328 (79,0%) | 21 (6,4%) | 189 (57,6%) |
| Falsos positivos en 155 paginas sin caras | 5 | 12 | 122 |
| Fotogramas de grabacion con cara de 24 px o mas sin tapar (de 1.290) | 417 (32,3%) | 1.069 (82,9%) | 635 (49,2%) |

Notas del test: "encontrada" significa que la caja con margen cubre al menos el 95% de la cara visible y todo su centro; el tamano se mide por el lado corto de la cara. Las grabaciones son 12 clips cortos de paginas con scroll, evaluados fotograma a fotograma. El test contiene 163 caras distintas, repetidas unas ocho veces cada una. YuNet es `face_detection_yunet_2026may.onnx` de OpenCV Zoo.

Desglose por grupo demografico sobre 8.463 fotos de FairFace (1.209 por grupo):

| Caras no detectadas a umbral 0,848 | Negro | Blanco | Latino (menos fallos) |
|---|---:|---:|---:|
| 16 px, color | 9,2% | 6,1% | 4,6% |
| 24 px, color | 2,9% | 1,9% | 0,8% |
| 64 px, color | 2,1% | 1,6% | 0,4% |
| 16 px, blanco y negro | 25,8% | 17,1% | 11,5% |
| 24 px, blanco y negro | 8,6% | 6,4% | 2,9% |
| 64 px, blanco y negro | 6,0% | 3,0% | 1,5% |
| 16 px, color, tambien escaneado a doble tamano | 1,5% | 1,0% | 0,4% |
| 16 px, blanco y negro, tambien escaneado a doble tamano | 4,3% | 3,3% | 1,5% |

Otros hallazgos del test: en color la brecha entre personas negras y blancas es clara a 16 px (3,1 puntos, intervalo del 95% de 1,4 a 4,9) y de 1 punto o menos a partir de 24 px; en blanco y negro la brecha es clara de 16 a 64 px. A 16 px se pierde el 11,3% de las caras del quintil mas oscuro frente al 5-7% del resto. A 64 px en color se pierde el 4,8% de personas etiquetadas con 60 anos o mas frente al 1,4% de 20 a 59. No se hallo diferencia clara entre hombres y mujeres. Las fotos de FairFace fueron seleccionadas con otro detector de caras, por lo que son mas faciles que el test principal: deben compararse los grupos entre si, no los totales.

## Requisitos de hardware

- VRAM: no requiere GPU; el archivo ONNX de 1,16 MB cabe en memoria RAM y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en GPU consumer y en equipos sin GPU: si, aunque su uso previsto es CPU.
- Opciones de despliegue: `onnxruntime` con `opencv-python-headless`, `numpy` y `huggingface_hub`; el repositorio incluye `find_faces.py` como script de ejemplo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de vision.
- Latencia y throughput: aproximadamente 69 ms por imagen de 1920x1080 en una maquina cloud de 4 nucleos AMD EPYC sin GPU; el escaneo a doble resolucion multiplica el tiempo por unas cinco veces.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Rendimiento en el test del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| facecrumb | 282.758 | Detector de caras para capturas, optimizado para caras pequenas | 89,4% en caras de 24 px o mas; 79,0% en 16-23 px; 5 falsos positivos | BSD-3-Clause | ONNX en Hugging Face |
| YuNet (OpenCV Zoo, umbral 0,90) | no disponible | Detector de caras generico | 58,9% en caras de 24 px o mas; 6,4% en 16-23 px; 12 falsos positivos | no disponible | ONNX en OpenCV Zoo |
| YuNet (OpenCV Zoo, umbral 0,50) | no disponible | Detector de caras generico | 89,4% en caras de 24 px o mas; 57,6% en 16-23 px; 122 falsos positivos | no disponible | ONNX en OpenCV Zoo |

La comparativa se limita a YuNet porque es la referencia que el autor utiliza en su evaluacion; no se dispone de datos de otros detectores en la informacion proporcionada.

## Limitaciones y advertencias

- Falla aproximadamente una cara de cada diez en caras de 24 px o mas; el resultado debe revisarse siempre manualmente.
- Sesgo documentado: pierde caras de personas negras con mas frecuencia que de personas blancas, sobre todo cuando son pequenas o estan en blanco y negro. En blanco y negro la brecha es clara de 16 a 64 px.
- Peor rendimiento en imagenes oscuras (11,3% de fallos en el quintil mas oscuro a 16 px frente a 5-7% en el resto) y en personas de 60 anos o mas (4,8% frente a 1,4% a 64 px en color).
- El escaneo a doble resolucion mejora las caras pequenas pero multiplica el tiempo por cinco y aumenta los falsos positivos: en 288 paginas de desarrollo sin caras se paso de 6 a 18.
- Procesa un fotograma cada vez; en video hay que implementar el seguimiento entre fotogramas para mantener las caras tapadas durante el scroll.
- El test de evaluacion es propio del autor y no ha sido verificado por terceros; las fotos de FairFace son mas faciles que el test principal.
- Los resultados dependen de los umbrales recomendados (score 0,848, NMS 0,30); cambiarlos altera la relacion entre detecciones y falsos positivos.
- Es la version v1; el autor esta entrenando una v2 para reducir la brecha entre grupos.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin garantia; conviene revisar los terminos completos antes de integrarlo en produccion.
- No reconoce identidades ni atributos personales, por lo que no sirve para tareas de identificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiwithaj/facecrumb
- FairFace (dataset utilizado en la evaluacion de sesgo): https://github.com/joojs/fairface
- OpenCV Zoo (YuNet, referencia comparativa): no se proporciona URL en la informacion disponible; el archivo citado es `face_detection_yunet_2026may.onnx`
