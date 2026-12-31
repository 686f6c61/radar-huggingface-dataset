# aiwithaj/facecrumb

## Resumen

facecrumb es un detector facial de tipo objeto (object detection) desarrollado por el usuario aiwithaj y publicado en Hugging Face el 27 de diciembre de 2026. Su proposito concreto es localizar rostros en capturas de pantalla y grabaciones de pantalla —iconos de perfil, fotos y mosaicos de videollamada— para poder taparlos u ocultarlos antes de compartir el material. No reconoce identidades ni infiere edad, genero o emocion: unicamente devuelve cajas delimitadoras con una puntuacion de confianza.

El modelo se distribuye en formato ONNX, ocupa 1,16 MB y contiene 282.758 parametros, por lo que se ejecuta en CPU sin necesidad de GPU. La version actual es la v2, entrenada desde cero sin pesos de otros detectores, especificamente para corregir el sesgo de la v1, que fallaba mas a menudo con rostros pequenos de personas negras. La v1 sigue disponible bajo la etiqueta de revision `v1`.

Es relevante ahora porque aborda un caso de uso de privacidad muy extendido (videos, capturas y demos compartidas publicamente) con un modelo de menos de un megamegabyte de parametros, y porque documenta de forma inusualmente transparente sus propios sesgos por etnia, edad y tamano de rostro, incluyendo una evaluacion sobre el conjunto FairFace.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de deteccion de objetos en formato ONNX (arquitectura interna no detallada; el autor indica que fue entrenada desde cero) |
| Parametros totales | 282.758 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, no procesa texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de deteccion de rostros, independiente del idioma) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (1,16 MB) |

## Arquitectura y entrenamiento

El autor no publica el diagrama de red ni los hiperparametros de arquitectura. La informacion disponible indica que se trata de un detector de rostros de una sola etapa orientado a inferencia en CPU, con un tamano de 282.758 parametros y un fichero ONNX de 1,16 MB. Fue entrenado desde cero, sin inicializar con pesos de ningun otro detector facial. La v2 se desarrollo como respuesta a un sesgo medido en la v1: la v1 fallaba con mas frecuencia en rostros pequenos de personas negras que en rostros pequenos de personas blancas.

El entrenamiento se evalua con paginas de pantalla sinteticas (chats, listas de contactos, feeds sociales, galerias y rejillas de videollamada) y con fotos de FairFace colocadas sobre esas paginas. Las fotos y fotografos del conjunto de test se excluyeron del entrenamiento, el umbral de la v2 se fijo antes de ejecutar el test y la v2 se ejecuto sobre el test una unica vez. El autor advierte de que el test no es ciego para la v2, porque la v1 ya se habia puntuado sobre el antes del entrenamiento de la v2.

Umbrales y configuracion: score threshold de 0,813 y NMS threshold de 0,30, ambos recogidos en `face-detector.json` junto con el formato de entrada. El umbral de la v1 era de 0,848, por lo que debe ajustarse al actualizar de version. El modelo procesa un fotograma cada vez, sin seguimiento temporal entre fotogramas.

## Capacidades

- Deteccion de rostros en imagenes y fotogramas individuales de video, en la modalidad de object detection.
- Deteccion refinada de rostros pequenos: encuentra el 84,5% de rostros de 16 a 23 px frente al 79,0% de la v1.
- Salida por rostro de coordenadas (izquierda, arriba, ancho, alto) y puntuacion de confianza, con un script de ejemplo (`find_faces.py`) que dibuja las cajas.
- Ejecucion en CPU sin GPU, con un tiempo de aproximadamente 86 ms por imagen de 1920x1080 en una maquina de nube AMD EPYC de 4 nucleos.
- Capacidad de doble escaneo opcional (la imagen original y una ampliada al doble) para recuperar rostros pequenos, con un incremento de falsos positivos documentado.
- No reconoce identidades y no infiere edad, genero ni estado de animo.
- No dispone de tool calling, modo de razonamiento, capacidades multilingues ni ventana de contexto de texto.

## Casos de uso

- Censura de capturas antes de compartirlas en incidencias o soporte: el modelo localiza los rostros en la captura y el codigo del usuario aplica un rectangulo gris con margen sobre cada caja; el margen de ejemplo (0,25 del ancho a cada lado y 0,40 de la altura arriba y 0,25 abajo) cubre pelo y barbilla.
- Anonimizacion de grabaciones de pantalla y demos de producto: se procesa fotograma a fotograma con umbral 0,813 y NMS 0,30; el autor advierte de que es necesario seguir manualmente cada rostro entre fotogramas porque el modelo no mantiene identidad temporal.
- Preprocesado en un pipeline de publicacion de contenido: el modelo puede actuar como primera pasada sobre galerias de imagenes antes de la revision humana, descartando las imagenes sin rostros detectados.
- Redaccion de registros de videollamada: deteccion de los mosaicos de participantes para tapar las caras antes de archivar o compartir la grabacion.
- Filtrado de fotos en aplicaciones de gestion documental: marcar automaticamente imagenes con personas presentes para clasificarlas o revisionarlas antes de su distribucion.
- Escaneo de paginas rendering en entornos sin GPU: al ejecutarse en CPU en unos 86 ms por imagen Full HD, encaja en servidores de bajo coste o portatiles sin acelerador grafico.
- Evaluacion de sesgo en pipelines de vision: el codigo y las metricas publicadas por el autor sirven como referencia reproducible para medir disparidades por etnia y edad en un detector de rostros propio.

## Benchmarks y rendimiento

El autor publica un test propio, no verificado por terceros, sobre paginas de pantalla sinteticas (chats, listas de contactos, feeds sociales, galerias y rejillas de videollamada). El test tiene 163 rostros distintos, repetidos unas ocho veces cada uno. "Encontrado" significa que la caja con margen cubre al menos el 95% del rostro visible y todo su centro. El tamano se mide por el lado menor del rostro.

| Metrica | v2, umbral 0,813 | v1, umbral 0,848 | YuNet estandar, umbral 0,90 | YuNet estandar, umbral 0,50 |
|---|---:|---:|---:|---:|
| Rostros de 24 px o mas encontrados | 1.175 de 1.315 (89,4%) | 1.175 (89,4%) | 774 (58,9%) | 1.176 (89,4%) |
| Rostros de 16 a 23 px encontrados | 277 de 328 (84,5%) | 259 (79,0%) | 21 (6,4%) | 189 (57,6%) |
| Falsos positivos en 155 paginas sin rostros | 5 | 5 | 12 | 122 |
| Fotogramas de grabacion con rostro de 24 px o mas sin tapar, de 1.290 | 561 (43,5%) | 417 (32,3%) | 1.069 (82,9%) | 635 (49,2%) |

Otras mediciones del autor:

- En las 12 grabaciones de paginas con desplazamiento, contando apariciones de rostros y no fotogramas, la v2 cubrio el 92,4% de las apariciones de rostros de 24 px o mas y la v1 el 93,3%.
- Sobre 280 paginas de desarrollo llenas de estatuas, dibujos y caricaturas, la v2 produjo 120 falsos positivos frente a 92 de la v1. Integrado en el escaneador de un grabador de pantalla, la v2 produjo 166 mascaras falsas frente a 110 de la v1.
- Ampliando la imagen al doble y combinando ambas pasadas, los falsos positivos en 288 paginas de desarrollo sin rostros suben de 7 a 41; con la v1 subian de 6 a 18.
- Tiempo de inferencia: aproximadamente 86 ms por imagen de 1920x1080 en una maquina AMD EPYC de 4 nucleos sin GPU, practicamente identico al de la v1.

Sesgo por etnia y edad sobre 8.463 fotos de FairFace (1.209 por grupo: este asiatico, indio, negro, blanco, de Oriente Medio, latino y del sudeste asiatico):

| Rostros no detectados | Negro, v1 | Negro, v2 | Blanco, v1 | Blanco, v2 |
|---|---:|---:|---:|---:|
| 16 px, color | 9,2% | 5,8% | 6,1% | 4,8% |
| 24 px, color | 2,9% | 1,8% | 1,9% | 2,0% |
| 64 px, color | 2,1% | 2,2% | 1,6% | 1,5% |
| 16 px, escala de grises | 25,8% | 12,5% | 17,1% | 10,3% |
| 24 px, escala de grises | 8,6% | 4,2% | 6,4% | 4,0% |

Los datos de 64 px en escala de grises no aparecen completos en la informacion disponible; la model card indica que ese caso "no esta corregido" y que el modelo sigue fallando mas con personas negras que con personas blancas. Tambien falla mas con personas de 60 anos o mayores que con personas mas jovenes.

## Requisitos de hardware

- VRAM para inferencia: 0 GB, ya que se ejecuta en CPU con ONNX Runtime; el fichero de pesos ocupa 1,16 MB.
- GPU recomendadas: ninguna imprescindible. El autor solo documenta ejecucion en CPU (maquina AMD EPYC de 4 nucleos en la nube); no hay datos de rendimiento en GPU.
- Cabida en GPU de consumidor: irrelevante, el modelo esta disenado para CPU y cabe en cualquier sistema por su tamano.
- Opciones de despliegue: ONNX Runtime con los paquetes `onnxruntime`, `opencv-python-headless`, `numpy` y `huggingface_hub`; descarga con `hf download aiwithaj/facecrumb --local-dir facecrumb` y ejecucion con `python find_faces.py example.png out.png`. Para la v1, anadir `--revision v1` a la descarga. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: aproximadamente 86 ms por imagen de 1920x1080 en CPU de 4 nucleos; el doble escaneo cuesta aproximadamente cinco veces mas tiempo.
- Throughput: no disponible como cifra explicita; por la latencia indicada, en torno a 11 imagenes por segundo por nucleo de proceso en el caso de 1920x1080, sin datos medidos por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Rostros de 24 px o mas detectados | Rostros de 16 a 23 px detectados | Falsos positivos en 155 paginas sin rostros |
|---|---|---|---|---:|---:|---:|
| facecrumb v2 (umbral 0,813) | 282.758 | ONNX (1,16 MB) | BSD-3-Clause | 1.175 de 1.315 (89,4%) | 277 de 328 (84,5%) | 5 |
| facecrumb v1 (umbral 0,848) | no disponible | ONNX | BSD-3-Clause | 1.175 (89,4%) | 259 (79,0%) | 5 |
| YuNet de OpenCV Zoo (umbral 0,90) | no disponible en la informacion | no disponible | no disponible en la informacion | 774 (58,9%) | 21 (6,4%) | 12 |
| YuNet de OpenCV Zoo (umbral 0,50) | no disponible en la informacion | no disponible | no disponible en la informacion | 1.176 (89,4%) | 189 (57,6%) | 122 |

El fichero comparado de YuNet es `face_detection_yunet_2026may.onnx` de OpenCV Zoo. La informacion disponible no incluye comparativas con otros detectores (RetinaFace, MTCNN, SCRFD, BlazeFace) ni sus cifras de parametros o licencia.

## Limitaciones y advertencias

- Sesgo por etnia y tono de piel: en rostros de 16 a 23 px de personas negras la v2 falla el 5,8% en color, frente al 4,8% en personas blancas; en escala de grises a 16 px falla el 12,5% frente al 10,3%. El autor indica que el caso de 64 px en escala de grises sigue sin corregir.
- Sesgo por edad: el modelo falla mas con personas de 60 anos o mas que con personas mas jovenes.
- Cobertura en video: el modelo procesa un fotograma cada vez y no mantiene seguimiento temporal; en las 12 grabaciones de paginas con desplazamiento, el 43,5% de los fotogramas dejo sin tapar al menos un rostro de 24 px o mas, frente al 32,3% de la v1.
- Falsos positivos en imagenes no realistas: detecta con frecuencia estatuas, dibujos y caricaturas (120 falsos positivos frente a 92 de la v1 en 280 paginas de desarrollo).
- Rostros muy pequenos: el ejemplo oficial encuentra 11 de 18 retratos en una pagina; seis de los siete fallos corresponden a rostros por debajo de 16 px, fuera del rango evaluado en el test principal.
- Test no ciego y no verificado: la evaluacion la realizo el propio autor, la v1 se puntuo sobre el test antes de entrenar la v2 y ningun tercero ha comprobado los resultados.
- Alucinacion: no aplica en el sentido de generacion de texto, pero si en el de detecciones espurias (falsos positivos documentados) y de omisiones (aproximadamente uno de cada diez rostros no detectados segun el propio autor).
- Capacidades idiomaticas: no aplica; el modelo no procesa texto y no tiene idiomas.
- Licencia BSD-3-Clause: permite uso comercial con atribucion, sin garantia implicita; el aviso de copyright debe conservarse en redistribuciones.
- En produccion: debe revisarse manualmente el resultado antes de compartir material, porque el propio autor advierte de que se le escapan aproximadamente uno de cada diez rostros y de que los falsos positivos y las omisiones en grabaciones son significativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiwithaj/facecrumb
- Revision v1 del modelo: disponible en el mismo repositorio con `--revision v1`
- Conjunto de fotos de evaluacion FairFace: https://github.com/joojs/fairface
- YuNet de referencia en OpenCV Zoo (`face_detection_yunet_2026may.onnx`): no disponible enlace directo en la informacion proporcionada
- Paper, blog, demo o repositorio adicionales del autor: no disponibles en la informacion proporcionada
