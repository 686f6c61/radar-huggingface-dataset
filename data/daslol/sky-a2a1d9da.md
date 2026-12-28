# dasLOL/sky-a2a1d9da

## Resumen
sky-a2a1d9da, publicado por el usuario dasLOL en Hugging Face, es un adaptador denominado "Sky Voice" que funciona como animador de retrato en streaming para una persona adulta ficticia y vestida en una videollamada vertical. El adaptador recibe un retrato de referencia y audio en directo a 24 kHz a traves del arnes LiveDreams, y genera fotogramas RGB silenciosos de 720 x 1280 a una tasa objetivo de 27 fotogramas por segundo.

El sistema combina el ajuste de rostro y esqueleto sobre el retrato de entrada, un reconocedor CTC en ingles que estima los sonidos del habla a partir del audio rodante y un modelo de mandibula que da forma a los labios usando los sonidos y la sonoridad local, incluyendo gestos para consonantes bilabiales. Cuello, hombros, ojos, cejas y tren superior se mueven tanto al escuchar como al hablar, y un rig de brazo articulado ejecuta gestos cotidianos cuando la pose del cuerpo lo permite.

La relevancia actual es limitada por tratarse de una publicacion sin descargas ni "likes", sin pipeline declarado, sin licencia indicada y con dependencias de pesos de terceros descargados durante la instalacion. No obstante, describe un caso de uso concreto de animacion facial y corporal en tiempo real ejecutable en un unico RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre arnes LiveDreams; combinacion de reconocedor CTC (Wav2Vec2 Base 960h), ajuste de landmarks faciales y de pose (MediaPipe Face Landmarker y Pose Landmarker), detector YuNet y modelo de mandibula |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio rodante en streaming) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (reconocimiento CTC en ingles); resto no disponible |
| Licencia | no disponible en la ficha de Hugging Face; componentes de terceros con Apache 2.0, licencia de MediaPipe y MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento
El adaptador no es un modelo generativo de texto ni un transformer de lenguaje, sino un pipeline de animacion de retrato guiado por audio. El runtime ajusta un rostro y un esqueleto al retrato proporcionado; un reconocedor CTC en ingles (Wav2Vec2 Base 960h) estima los sonidos del habla a partir del audio rodante; y un modelo de mandibula traduce esos sonidos y la sonoridad local en formas labiales, con gestos especificos para consonantes bilabiales. El cuello, los hombros, los ojos, las cejas y el tren superior se animan durante la escucha y el habla, y el rig de brazo articulado actua cuando la pose corporal lo permite.

El adaptador no contiene retratos, grabaciones ni trayectorias de llamada precalculadas. Los pesos de terceros (Wav2Vec2 Base 960h de Facebook AI, MediaPipe Face Landmarker y Pose Landmarker de Google y YuNet de Shiqi Yu y colaboradores) se descargan durante la instalacion desde sus publicadores originales, y el paso de setup verifica cada archivo contra el digest SHA-256 de `setup.sh`. No se detallan en la informacion disponible datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades
- Generacion de video de retrato en streaming a partir de una unica imagen de referencia y audio en directo a 24 kHz.
- Salida de fotogramas RGB silenciosos a 720 x 1280 y tasa objetivo de 27 fps.
- Sincronizacion labial guiada por reconocimiento fonetico CTC en ingles, con gestos para consonantes bilabiales.
- Animacion de cuello, hombros, ojos, cejas y tren superior en modo escucha y en modo habla.
- Rig de brazo articulado para gestos cotidianos de videollamada cuando la pose lo permite.
- Conservacion del vestuario original: el runtime ignora peticiones de cambio de ropa.
- Integracion con el arnes LiveDreams para la orquestacion de la llamada.
- Sin soporte de generacion de texto, tool calling, agentes ni vision de proposito general.

## Casos de uso
- Avatares de videollamada para personajes ficticios: el adaptador anima un retrato frontal con sincronizacion labial y gestos basicos, adecuado para demos de companion virtual en formato vertical 9:16.
- Prototipado de interfaz conversacional: permite integrar un endpoint de audio 24 kHz en el arnes LiveDreams y obtener fotogramas 720p a 27 fps para evaluar la percepcion de naturalidad.
- Pruebas de investigacion sobre lipsync: el pipeline CTC + modelo de mandibula con gestos bilabiales sirve como linea base reproducible para comparar tecnicas de sincronizacion fonetica.
- Entretenimiento interactivo en streaming: un unico RTX 5090 y un solo stream en el sandbox del arena permiten desplegar una llamada en directo con latencia de sincronizacion de habla de aproximadamente un segundo.
- Evaluacion de pipelines de animacion en tiempo real: la combinacion de MediaPipe Face/Pose Landmarker con YuNet permite medir fiabilidad de tracking en sujetos frontales con landmarks claros.
- Generacion de contenido de demo con personajes ficticios: util para crear clips verticales de 720 x 1280 sin necesidad de captura de movimiento, siempre que se usen retratos verificados de adultos ficticios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Si se conocen objetivos operativos declarados por el autor: 27 fps objetivo a 720 x 1280, audio de entrada a 24 kHz y aproximadamente un segundo de margen para la sincronizacion del habla.

## Requisitos de hardware
- Un unico RTX 5090 en el sandbox del arena, con la imagen estandar de PyTorch y un solo stream simultaneo.
- VRAM estimada: no disponible.
- GPU recomendadas: RTX 5090 (unica configuracion documentada). No se indica compatibilidad con A100, H100 ni otras consumer GPU.
- Opciones de despliegue: arnes LiveDreams con proceso de serving offline; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tasa objetivo de 27 fps y aproximadamente un segundo de retardo de sincronizacion del habla; no se detallan cifras de throughput medidas.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de animacion de retrato guiada por audio en streaming.

## Limitaciones y advertencias
- El modelo esta disenado para sujetos frontales con landmarks claros; la oclusion, las poses extremas y los recortes ajustados reducen la fiabilidad del tracking.
- La reconstruccion de nuevas vistas a partir de una sola imagen puede distorsionar el fondo y las manos.
- Los gestos estan limitados a interacciones comunes de videollamada.
- La latencia de sincronizacion del habla ronda un segundo.
- Solo acepta metadatos que identifiquen a un adulto ficticio y describan su vestuario; estas comprobaciones no son un clasificador visual de edad ni de ropa. Deben usarse unicamente retratos verificados y de confianza.
- El reconocimiento fonetico CTC es en ingles; no se documentan otros idiomas.
- La licencia del propio adaptador no esta indicada en la ficha de Hugging Face, por lo que el uso comercial no puede determinarse sin consultar al autor.
- Los pesos de terceros se descargan en tiempo de instalacion desde sus publicadores originales y estan sujetos a sus licencias (Apache 2.0, licencia de MediaPipe, MIT).
- El serving se ejecuta offline y se limita a un stream por instancia segun la documentacion.
- No se documentan sesgos, datos de entrenamiento ni riesgo de alucinacion (no aplica al no ser un modelo de lenguaje).

## Enlaces
- Hugging Face: https://huggingface.co/dasLOL/sky-a2a1d9da
- Arnes LiveDreams: https://github.com/livedreams-sn/livedreams
- Wav2Vec2 Base 960h (Facebook AI): https://huggingface.co/facebook/wav2vec2-base-960h/tree/22aad52d435eb6dbaf354bdad9b0da84ce7d6156
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Google MediaPipe Face Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker
- Google MediaPipe Pose Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker
- Licencia de MediaPipe: https://github.com/google-ai-edge/mediapipe/blob/master/LICENSE
- YuNet (OpenCV Zoo): https://github.com/opencv/opencv_zoo/tree/48b10fa505aeb51fbd127fc60a5c660040e823b7/models/face_detection_yunet
- Licencia MIT de YuNet: https://github.com/opencv/opencv_zoo/blob/48b10fa505aeb51fbd127fc60a5c660040e823b7/models/face_detection_yunet/LICENSE
