# jonathannorris/frc-vision-scout

## Resumen

FRC Vision Scout es un conjunto de modelos de vision por computador desarrollados por jonathannorris para analizar retransmisiones de partidos de la FIRST Robotics Competition (FRC). El paquete incluye dos detectores de robots basados en Ultralytics YOLO11 (`robot_pose.pt` y `robot_pose_cmp2026.pt`), un lector de numeros de equipo en parachoques (`small_bumper_reader.pt`), un modulo de reidentificacion de robots (`matcher/`) basado en un DINOv2 afinado y un estimador de orientacion (`headings/`). Forman parte del proyecto FRC Vision Scout (frcscout.app), un conjunto de datos abierto de scouting para el juego de 2026, REBUILT.

El problema que resuelve es la generacion automatica de datos de scouting a partir de video: detectar cada robot, determinar su alianza por color, identificar el numero de equipo en el parachoques, mantener la identidad entre fotogramas y estimar hacia donde apunta. Segun las pruebas del autor, el detector principal encuentra el 99,6 % de los robots en vision clara y el 83 % de los parcialmente ocultos, y el matcher acierta en el 97,9 % de los robots seguidos en Ontario (620) y el 98,1 % en una prueba de Houston (107).

No es un modelo de lenguaje: es un pipeline de vision especializado, con tamanos de parametros no publicados en la informacion disponible, entrenado especificamente para el layout de pantalla y las camaras del juego 2026. Su relevancia radica en que ofrece un flujo completo de deteccion, identidad y pose con modelos liberados bajo licencias permisivas y copyleft, aunque con fuertes caveats de validacion (las etiquetas y las respuestas de referencia las generaron agentes de IA, sin revision humana).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (deteccion y pose) para los detectores; DINOv2-base afinado para el matcher; disenos propios para el lector de numeros y el estimador de orientacion |
| Parametros totales | No disponible (los tamanos concretos de cada checkpoint no se publican) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos PyTorch `.pt`; no se mencionan versiones cuantizadas, ONNX ni TensorRT) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; el lector de numeros reconoce digitos de numeros de equipo) |
| Licencia | Mixta por archivo: AGPL-3.0 (detectores de robots), MIT (lector de numeros, matcher no-checkpoint y estimador de orientacion), Apache-2.0 (checkpoint del matcher); tag del repo: `agpl-3.0-and-apache-2.0-and-mit` |
| Formato de pesos | `.pt` (PyTorch; los detectores en formato Ultralytics, el resto compatibles con `weights_only=True`) |

Datos adicionales del repositorio: tamano de 0,3 GB, pipeline `object-detection`, modelos base `Ultralytics/YOLO11` y `facebook/dinov2-base` (relacion: finetune).

## Arquitectura y entrenamiento

El conjunto combina varias arquitecturas. Los dos detectores de robots usan YOLO11 de Ultralytics en tarea de deteccion/pose: localizan cada robot, clasifican su color de alianza y estiman su orientacion. El matcher parte de DINOv2-base afinado para reidentificar robots entre fotogramas y partidos comparando su apariencia visual. Tanto `small_bumper_reader.pt` (lectura de numeros de equipo en el parachoques) como `headings/` (estimacion de la direccion a la que apunta un robot) son disenos propios entrenados desde cero.

Los datos de entrenamiento varian por componente. `robot_pose.pt` se entreno con 12.917 imagenes, 6.017 de ellas sinteticas generadas en Blender y el resto de retransmisiones de eventos. `robot_pose_cmp2026.pt` usa imagenes de retransmisiones, 3.120 de ellas de Houston. El lector de numeros se entreno con 454.744 recortes de parachoques de retransmisiones de 26 eventos y 29.945 sinteticos de Blender. El matcher uso 83.031 imagenes de 497 equipos en 801 partidos. El estimador de orientacion empleo ocho partidos sinteticos de Blender y 102 equipos reales de 66 partidos.

Es importante senalar que las etiquetas de las imagenes reales las generaron software y agentes de IA, por lo que algunas son erroneas. Las pruebas reportadas tambien se puntuaron contra respuestas generadas por agentes de IA, sin comprobacion humana. No se menciona uso de RLHF/DPO ni tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Deteccion de robots en retransmisiones FRC con clasificacion por color de alianza (rojo/azul).
- Estimacion de pose y orientacion de cada robot.
- Variante especifica para el layout de pantalla del campeonato de Houston 2026 (`robot_pose_cmp2026.pt`).
- Lectura de numeros de equipo de 3, 4 y 5 digitos en los parachoques, incluyendo numeros no vistos en entrenamiento (82 %, 67 % y 83 % de acierto respectivamente).
- Reidentificacion de robots por apariencia entre fotogramas y partidos, incluso con los numeros tapados.
- Estimacion de direccion de orientacion con concordancia entre dos camaras del 94 % dentro de 15 grados (12 partidos).
- Agregacion de identidad: en 120 partidos, el 93,4 % del tiempo de vision con nombre de equipo graduado como "confirmed"; de 1.947 momentos confirmados legibles, 2 asignaciones incorrectas.
- Reconocimiento opcional de numeros con Microsoft TrOCR como respaldo si falta `small_bumper_reader.pt`.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni generacion de texto.

## Casos de uso

- Scouting automatico de partidos: el pipeline procesa retransmisiones completas y genera datos de posicion, alianza e identidad de cada robot, lo que permite construir estadisticas de rendimiento sin anotacion manual.
- Analisis de estrategia por alianza: la clasificacion por color y el seguimiento de identidad permiten medir distancias, zonas ocupadas y patrones de movimiento de cada equipo.
- Identificacion de equipos en retransmisiones sin marcador legible: el matcher reidentifica robots por apariencia con un 97,9-98,1 % de acierto en equipos no vistos, util cuando el parachoques no es legible.
- Generacion de conjuntos de datos de entrenamiento: el pipeline puede procesar eventos completos (unos 31 s por partido con una camara de campo en una RX 9070 XT) para producir datos etiquetados para otros modelos.
- Seguimiento de orientacion y movimiento: el estimador de orientacion permite analizar hacia donde apunta cada robot y su trayectoria, con concordancia entre camaras del 94 % dentro de 15 grados.
- Analisis de video de eventos concretos: la variante `robot_pose_cmp2026.pt` esta ajustada al layout de Houston, util para revisar eventos que emitieron con ese formato (encuentra el 93 % de los robots en 22 partidos).
- Integracion en herramientas de scouting de equipos: los modelos son componentes de FRC Vision Scout y requieren el codigo del proyecto (repositorio GitHub) para funcionar de extremo a extremo.

## Benchmarks y rendimiento

Las pruebas del autor (autoevaluadas, sin revision humana) son las siguientes:

| Componente | Prueba | Resultado | Licencia |
|---|---|---|---|
| `robot_pose.pt` | 372 imagenes, mayoritariamente dificiles | 99,6 % de robots en vision clara; 83 % parcialmente ocultos; 59 falsos positivos | AGPL-3.0 |
| `robot_pose_cmp2026.pt` | 22 partidos | 93 % de robots detectados | AGPL-3.0 |
| `small_bumper_reader.pt` | Numeros de 3, 4 y 5 digitos no vistos en entrenamiento | 82 %, 67 % y 83 % | MIT |
| `matcher/` | Ontario (620 robots) y Houston (107) | 97,9 % y 98,1 % de acierto (numeros tapados) | Apache-2.0 (checkpoint) / MIT (resto) |
| `headings/` | 12 partidos | Dos camaras concuerdan dentro de 15 grados el 94 % del tiempo | MIT |
| Pipeline completo | 120 partidos | 93,4 % del tiempo con nombre "confirmed"; 2 de 1.947 asignaciones incorrectas | - |

No hay benchmarks estandar (MMLU, HumanEval, COCO mAP, etc.) en la informacion disponible. Los numeros anteriores son pruebas propias del autor; no se han publicado resultados de benchmarks estandarizados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (no se publican tamanos de parametros ni consumo de memoria). El repo pesa 0,3 GB, lo que orienta a modelos pequenos y a una VRAM de inferencia baja en tarjetas de consumo.
- GPU recomendadas: el autor reporta tiempos reales en una AMD RX 9070 XT (31 s por partido con una camara de campo, 54 s con dos camaras de alianza adicionales) y en un Mac mini M4 (unos 340 s por partido con una camara de campo). No se recomiendan GPUs concretas para entrenamiento.
- GPU de consumo: con un tamano de repo de 0,3 GB y pesos PyTorch estandar, cabe con alta probabilidad en GPUs de consumo medias, pero no se publica una medida explicita de VRAM.
- Opciones de despliegue: PyTorch con el codigo del proyecto (`uv sync --extra identity`, descarga con `hf download`); los detectores usan formato Ultralytics. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision).
- Latencia/throughput: 31 s/partido (una camara) y 54 s/partido (tres camaras) en RX 9070 XT; ~340 s/partido en Mac mini M4. No se especifica que camaras intervienen en el segundo caso.

## Comparativa con modelos similares

| Modelo | Categoria | Arquitectura | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRC Vision Scout (este) | Deteccion, reidentificacion y pose de robots FRC | YOLO11 + DINOv2-base + modelos propios | No disponible | Mixta (AGPL-3.0 / MIT / Apache-2.0) | Hugging Face + GitHub |
| Microsoft TrOCR | Lectura de texto en imagenes (respaldo del lector de numeros) | Transformer encoder-decoder | No disponible | No disponible en el material | Usado como alternativa en el codigo del proyecto |
| Ultralytics YOLO11 | Deteccion de objetos general | YOLO11 | No disponible | AGPL-3.0 / Enterprise | GitHub de Ultralytics |
| DINOv2-base (Meta) | Representaciones visuales auto-supervisadas | Vision transformer | Base (tamano no detallado) | Apache-2.0 | GitHub de facebookresearch |

No disponible para modelos comparables especificos de scouting de robots FRC. La comparativa directa se limita a los modelos base con los que se construyen los componentes.

## Limitaciones y advertencias

- Disenado para el juego de 2026; otras camaras y layouts de pantalla funcionaran peor.
- Las etiquetas de las imagenes reales de entrenamiento y las respuestas de referencia de las pruebas las generaron agentes de IA, sin revision humana; algunas etiquetas son erroneas.
- Los detectores confunden ocasionalmente personas, pantallas y montones de combustible con robots (59 falsos positivos en la prueba de 372 imagenes).
- La orientacion frontal de cada robot solo se conoce para los equipos y eventos listados en `headings/team_fronts.json`.
- Lector de numeros: el acierto baja al 67 % en numeros de 4 digitos no vistos; los nombres son erroneos con mayor frecuencia despues de que los robots se crucen o se oculten.
- La biblioteca de fotos del matcher (`matcher/base_library/`) esta vacia: el software la rellena a medida que procesa un evento, por lo que los primeros partidos tienen menos informacion.
- Restricciones de licencia: los detectores de robots son AGPL-3.0 (no pueden relicenciarse por estar entrenados con Ultralytics YOLO); cualquier uso compartido o servicio en linea exige liberar el proyecto bajo AGPL-3.0 o comprar la licencia Enterprise de Ultralytics. El checkpoint del matcher es Apache-2.0 y el resto es MIT.
- Los archivos `.pt` pueden ejecutar codigo al abrirse; los detectores de robots no se abren en modo seguro (`weights_only=True`) por el formato de Ultralytics. Verificar contra `SHA256SUMS`.
- Uso previsto solo para datos de scouting: no es apto para arbitraje, seguridad ni identificacion de personas.
- Los derechos del video y las fotos de entrenamiento pertenecen a sus propietarios; las licencias cubren los modelos, no las imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonathannorris/frc-vision-scout
- Proyecto y aplicacion: https://frcscout.app
- Datos de entrenamiento: https://frcscout.app/data
- Repositorio de codigo: https://github.com/jonathannorris/frc-vision-scout
- Documentacion del pipeline: https://github.com/jonathannorris/frc-vision-scout/blob/main/docs/pipeline.md
- Documentacion de datos de entrenamiento: https://github.com/jonathannorris/frc-vision-scout/blob/main/docs/training-data.md
- Licencias del proyecto: https://huggingface.co/jonathannorris/frc-vision-scout/blob/main/LICENSE.md
- Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Licencia Enterprise de Ultralytics: https://www.ultralytics.com/license
- DINOv2 (Meta): https://github.com/facebookresearch/dinov2
- DINOv2-base en Hugging Face: https://huggingface.co/facebook/dinov2-base
- The Blue Alliance (datos de partidos): https://www.thebluealliance.com
