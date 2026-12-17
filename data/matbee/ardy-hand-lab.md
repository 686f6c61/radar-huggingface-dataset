# matbee/ardy-hand-lab

## Resumen

ARDY Hand Lab es un conjunto de dos modelos neuronales ligeros (uno para mano derecha y otro para mano izquierda) desarrollados por matbee que predicen las rotaciones de las 15 articulaciones de los dedos de una mano a partir de una nube de puntos 3D de la superficie del objeto y una transformada de muneca. El objetivo es resolver el problema de la generacion automatica de poses de agarre (grasping) sobre objetos arbitrarios representados como mallas o nubes de puntos, sin necesidad de un modelo de manos completo como MANO o SMPL-X en tiempo de inferencia.

Cada modelo es un perceptron multicapa (MLP) de 576 entradas, dos capas ocultas de 384 y 256 neuronas con activaciones SiLU, y 45 salidas que codifican los 15 vectores de rotacion en formato eje-angulo (tres articulaciones por dedo: indice, corazon, anular, menique y pulgar). La prediccion se realiza en un marco local de la muneca mediante una rejilla de sondas (probe grid) que muestrea la superficie del objeto, y funciona integramente en CPU con NumPy. El proyecto se distribuye como un paquete de pesos safetensors junto con una demo interactiva en HTML/WebGL que incrusta ambos modelos, la piel de la mano y 12 objetos domesticos para ejecucion offline.

Su relevancia actual reside en que ofrece una alternativa muy ligera (333.466 parametros totales) y sin dependencias de frameworks de aprendizaje profundo para generar poses de agarre plausibles en aplicaciones de robotica, simulacion y vision por computador, acompanada de un solver geometrico en JavaScript que ajusta las predicciones a la superficie del objeto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) 576 -> 384 -> 256 -> 45 con activaciones SiLU, mas rejilla de sondas local a la muneca |
| Parametros totales | 333.466 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de regresion geometrica, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, inferencia en CPU) |
| Idiomas soportados | No disponible (modelo numerico, sin capacidades linguisticas) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors` para mano derecha, `left/model.safetensors` para mano izquierda) |

## Arquitectura y entrenamiento

Cada cabeza (`FingerHead`) es un MLP de cuatro capas densas: 576 entradas, 384 y 256 neuronas ocultas con SiLU, y 45 salidas. Las entradas provienen de una rejilla de sondas local a la muneca que muestrea la superficie del objeto en coordenadas relativas a la muneca, calculadas como `(points - wrist_t) @ wrist_R`. La salida se descompone en una media y vectores de rotacion; la API expone `predict` (15 vectores eje-angulo en radianes) y `matrices` (15 matrices de rotacion 3x3 locales). Si el punto muestreado mas cercano supera los 21 cm respecto a la muneca, ambos metodos devuelven `None`.

El entrenamiento se realizo por separado para cada mano: la mano derecha usa un modelo y la izquierda dispone de sus propios pesos y rejilla de sondas, produciendo rotaciones articulares izquierdas directamente. Los datos de entrenamiento provienen de los conjuntos `matbee/ardy-hand-lab-data` y `kelvin34501/OakInk-v2`, y el repositorio incluye un script `mano_to_soma.py` con una calibracion fija (`training/mano_to_soma.json`) para convertir rotaciones MANO de mano derecha al espacio articular SOMA77 sin necesitar ficheros de MANO ni SMPL-X. No se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se empleo RLHF o DPO (no aplica a un modelo de regresion).

Como innovacion destacable, el proyecto separa la parte aprendida (el MLP de prediccion de dedos) de un solver geometrico en JavaScript (`web/surface.js`) que ajusta las predicciones a la superficie mediante distancias locales, un banco compartido de semillas de pose, penalizaciones de separacion y busqueda articular. Ademas, `web/grasps.json` contiene 146 poses de muneca y dedos precalculadas para las 12 mallas de la demo, clasificadas por angulo de muneca, recorrido, proximidad, oposicion del pulgar y penetracion.

## Capacidades

- Prediccion de 15 rotaciones articulares por mano (indice, corazon, anular, menique y pulgar, tres articulaciones por dedo) a partir de una nube de puntos 3D de la superficie del objeto y una transformada de muneca.
- Generacion de poses de agarre (grasping) sobre objetos arbitrarios representados como mallas o nubes de puntos, con soporte para puntos en metros y muestreo de caras ademas de vertices.
- Inferencia independiente para mano izquierda y derecha, con modelos entrenados por separado y rejillas de sondas propias.
- Conversion de rotaciones MANO (mano derecha) a SOMA77 mediante `mano_to_soma.py`, con calibracion fija incluida y sin dependencia de modelos MANO o SMPL-X.
- Ejecucion en CPU con NumPy, sin necesidad de GPU ni de frameworks de aprendizaje profundo.
- Demo interactiva offline en WebGL (`ARDY.html`) con dos manos sobre un objeto, 12 objetos domesticos incrustados, modos "Ideal grip" y "Free drag", ajuste de superficie y seleccion de muneca.
- Solver geometrico en JavaScript que ajusta las predicciones a la superficie del objeto y reutiliza poses cuando el perfil de superficie coincide.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision por imagen ni tool calling.

## Casos de uso

- Robotica de manipulacion: el modelo genera poses de dedos plausibles para un objeto dado en forma de nube de puntos, que pueden usarse como inicializacion o como candidatas para un planificador de agarre en un brazo robotico, gracias a su inferencia en CPU y a su tamano reducido (333.466 parametros).
- Simulacion de manos en entornos 3D: en un motor de simulacion o en una escena WebGL, las 15 rotaciones locales por mano permiten animar una mano articulada sobre un objeto sin entrenar un modelo especifico para cada prop.
- Generacion de datos sinteticos de agarre: el pipeline puede muestrear nubes de puntos de mallas arbitrarias y producir etiquetas de rotacion articular para entrenar o evaluar otros modelos de grasping, usando `mano_to_soma.py` para convertir a SOMA77.
- Prototipado rapido en vision por computador: al aceptar nubes de puntos en metros y ejecutarse con NumPy, el modelo se integra en scripts de Python para probar hipotesis de agarre sobre reconstrucciones 3D obtenidas de sensores de profundidad.
- Demostraciones interactivas en navegador: la demo `ARDY.html` incrusta ambos modelos, la piel de la mano y 12 objetos, lo que permite ensenar o validar el comportamiento del modelo sin conexion ni servidor.
- Evaluacion de oposicion del pulgar y ajuste geometrico: `web/grasps.json` y el solver `web/surface.js` permiten clasificar y filtrar poses candidatas por angulo de muneca, recorrido, proximidad, oposicion y penetracion en herramientas de analisis de agarre.
- Conversion de datos de captura de movimiento: el script `mano_to_soma.py` convierte rotaciones MANO de mano derecha a SOMA77, util para reutilizar datasets existentes de mano en pipelines basados en SOMA77.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; ambos modelos se ejecutan en CPU con NumPy (333.466 parametros totales, repo de 0.0 GB).
- GPU recomendadas: no se requiere GPU; cualquier CPU es suficiente para la inferencia de los MLP.
- Cabe en consumer GPU: si, aunque no es necesario; la demo WebGL usa la GPU del navegador para el renderizado, no para la inferencia neuronal.
- Opciones de despliegue: ejecucion directa en Python 3.10 o superior con `requirements.txt` y `hand_lab.py`; demo offline en navegador WebGL mediante `ARDY.html` (generada con `python build_demo.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; al tratarse de un MLP de 333.466 parametros en CPU, la latencia por prediccion es previsiblemente baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARDY Hand Lab (matbee) | 333.466 | No aplica | Prediccion de rotaciones de dedos para grasping 3D | No disponible | Hugging Face, repo GitHub, demo HTML offline |
| MANO / SMPL-X | No disponible | No aplica | Modelo parametrico de mano/cuerpo | No disponible en esta ficha | Requiere ficheros de modelo; aqui solo se usa para conversion de etiquetas |
| Otros modelos de hand pose (no identificados en la informacion) | No disponible | No aplica | Estimacion de pose de mano | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria; los unicos elementos citados son MANO y SMPL-X, que son modelos parametricos y no equivalentes directos de este MLP de regresion.

## Limitaciones y advertencias

- La mano izquierda comparte para visualizacion una copia reflejada de la piel de la mano derecha, que es una aproximacion de la anatomia izquierda nativa, no un modelo anatomico exacto.
- Con objetos pequenos, el modelo puede dejar una mano flotando o provocar que ambas manos se solapen; una postura visible no mide la capacidad de soportar carga.
- Si el punto muestreado mas cercano esta a mas de 21 cm de la muneca, `predict` y `matrices` devuelven `None`, lo que limita el rango util de objetos.
- Las dos predicciones (izquierda y derecha) son independientes; es el llamador quien debe aportar las poses de muneca y coordinar ambas manos.
- El solver de la demo no resuelve el alcance completo del brazo, no simula fuerzas y no garantiza un agarre estable; la seleccion de muneca y el ajuste son herramientas de demo separadas de los modelos de dedos.
- El ganador de la clasificacion de poses candidatas puede cambiar de forma abrupta.
- La demo en navegador solo acepta los objetos incrustados en `web/geometry.json`; las nubes de puntos arbitrarias solo se soportan mediante Python para inferencia cruda.
- La licencia no esta disponible, por lo que no se puede confirmar si se permite el uso comercial; debe verificarse antes de integrar el modelo en produccion.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluacion cuantitativa del rendimiento del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matbee/ardy-hand-lab
- Demo interactiva (HTML offline): https://huggingface.co/matbee/ardy-hand-lab/resolve/main/ARDY.html?download=true
- Repositorio fuente: https://github.com/matbeedotcom/ardy-hand-lab
- Demo original solo mano derecha: https://github.com/matbeedotcom/ardy-hand-lab/releases/download/v1.0.0/ARDY.html
- Dataset de entrenamiento: https://huggingface.co/datasets/matbee/ardy-hand-lab-data
- Dataset OakInk-v2: https://huggingface.co/datasets/kelvin34501/OakInk-v2
