# LamportRobotics/pincer1-servo-response

## Resumen

Pincer1 servo response es una red neuronal pequena desarrollada por Lamport Robotics que modela la respuesta dinamica de los servos de una pata de un robot hexapodo. El problema que resuelve es concreto: los servos reales van por detras de las ordenes que reciben, de modo que un simulador o un controlador que asume que la posicion real coincide con la comandada comete errores de varios grados durante buena parte de cada paso. Este modelo predice donde estan realmente los tres servos de una pata a partir de las ultimas 25 ordenes recibidas.

La red se entreno con 404 segundos de grabaciones de un Pincer1 real caminando, y se evalua sobre 705 lecturas de pata reservadas para validacion. Con 79 entradas, dos capas ocultas de 96 neuronas y 3 salidas, reduce el error RMS de 4,75 grados (asumir que el servo esta donde se le dijo) a 1,44 grados, y eleva la proporcion de lecturas dentro de 2 grados del 37 % al 87 %. Es relevante para la comunidad de robotica porque aborda el gap sim-to-real a nivel de actuador con un modelo ligero, entrenado con datos reales y publicado con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) con 79 entradas, dos capas ocultas de 96 neuronas y 3 salidas |
| Parametros totales | No disponible (red pequena; el repo de pesos ocupa 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada fija de 25 ordenes por servo (ultimo medio segundo a 20 ms por muestra) |
| Tipos de cuantizacion | No disponible; se distribuye en punto flotante (npz y state dict de PyTorch) |
| Idiomas soportados | No disponible (modelo numerico para robotica, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `servo_response.npz` (numpy) y `servo_response.pt` (state dict de PyTorch) |

## Arquitectura y entrenamiento

El modelo es un MLP de regresion supervisada. Recibe como entrada las ultimas 25 ordenes de cada uno de los tres servos de una pata (coxa, femur y tibia) en cuentas de servo, con espaciado de 20 ms y ordenadas de mas reciente a mas antigua, junto con la identificacion del par de patas (delantera, media o trasera) y la tension de bateria. Las patas izquierdas se reflejan internamente. La salida son las tres posiciones reales actuales de los servos.

El entrenamiento se realizo sobre 404 segundos de datos de un Pincer1 real caminando, procedentes del dataset `LamportRobotics/pincer1_walk_real`. La evaluacion se hizo sobre 705 lecturas de pata de tramos de la caminata excluidos del ajuste (cada quinto bloque de 20 segundos), cubriendo los 18 servos de las patas y restando el offset de reposo de cada servo. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa; el modelo es puramente un regresor entrenado con datos de trayectoria.

## Capacidades

- Prediccion de la posicion real de los tres servos de una pata (coxa, femur, tibia) a partir de las ultimas 25 ordenes comandadas.
- Modelado de la dinamica de seguimiento del servo, capturando el retraso entre orden y posicion real.
- Condicionamiento por tension de bateria como variable de entrada.
- Diferenciacion por tipo de pata (delantera, media, trasera) mediante la identificacion del par de patas.
- Reflexion automatica de patas izquierdas para reutilizar el modelo entrenado en patas derechas.
- Opcion de incluir o excluir los offsets de reposo especificos del robot grabado (`offsets=False`).
- No soporta generacion de texto, codigo, vision, tool calling, agentes ni capacidades multilingues: es un modelo numerico de robotica.

## Casos de uso

- Simulacion fiel de actuadores en entrenamiento de politicas de marcha: integrar el modelo en un simulador para que la posicion de cada servo refleje el retraso real, reduciendo el gap sim-to-real antes de desplegar una politica en el robot fisico.
- Controlador con compensacion de retraso: un controlador de marcha puede consultar la prediccion para anticipar donde estara el servo y corregir la orden, mejorando la precision de la trayectoria del pie.
- Calibracion de modelos de actuador simples: usar el modelo como referencia para ajustar constantes de tiempo por tipo de articulacion (el propio informe compara con una aproximacion de 50 a 70 ms).
- Estimacion de estado en robot real: dado el historial de comandos y la tension de bateria, estimar la posicion real de los servos cuando no hay lectura directa disponible o esta llega con retraso por Wi-Fi.
- Deteccion de anomalias mecanicas: comparar la prediccion del modelo con la lectura real del servo para detectar desviaciones que indiquen desgaste, carga anomala o fallo.
- Investigacion en modelado de actuadores: punto de partida reproducible (codigo de ajuste `fit.py` y `report.json` incluidos) para replicar el metodo en otros robots o articulaciones.
- Analisis de bateria: estudiar como la tension de alimentacion afecta la respuesta dinamica de los servos bajo distintas condiciones de carga.

## Benchmarks y rendimiento

Evaluacion sobre 705 lecturas de pata de tramos excluidos del ajuste, 18 servos, tras restar el offset de reposo de cada servo:

| Metodo | Error RMS | Dentro de 2 grados |
|---|---|---|
| El servo esta donde se le dijo | 4,75 grados | 37 % |
| Una constante de tiempo por tipo de articulacion (50 a 70 ms) | 1,76 grados | 81 % |
| Este modelo | 1,44 grados | 87 % |

Desglose del error del modelo por articulacion: coxa 1,33 grados, femur 1,52 grados, tibia 1,46 grados.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo tiene 79 entradas, dos capas ocultas de 96 y 3 salidas, por lo que cabe en CPU y en cualquier GPU, incluso integrada.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU con numpy (`predict.py` solo necesita numpy y `servo_response.npz`).
- Cabe en cualquier GPU consumer, pero no es necesario usarla.
- Opciones de despliegue: ejecucion directa con numpy via `predict.py`, o carga del state dict `servo_response.pt` en PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano de la red se espera latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. El propio autor compara contra dos aproximaciones triviales (asumir posicion igual a la orden, y una constante de tiempo por tipo de articulacion de 50 a 70 ms), cuyos resultados se recogen en la seccion de benchmarks. No hay datos de otros modelos de respuesta de actuadores para establecer una comparativa externa.

## Limitaciones y advertencias

- Entrenado con un solo robot, una unica sesion de seis minutos y medio, un solo suelo y una sola marcha a sus velocidades habituales; no hay garantia de que generalice a otra marcha, mayor carga o bateria mas fria.
- No se ha integrado aun en un simulador ni se ha entrenado ninguna politica de marcha con el.
- La grabacion se hizo por Wi-Fi y el instante de cada lectura solo se conoce con precision de decenas de milisegundos; parte del error reportado y de las constantes de tiempo se debe a esa incertidumbre temporal, no al modelo.
- No modela par ni contacto; lo que ha aprendido de apoyo y balanceo lo deduce de la forma de las ordenes.
- Los offsets de reposo incluidos por defecto pertenecen al robot concreto grabado; para otro robot debe usarse `offsets=False` o recalibrarlos.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo no debe presentarse como validado fuera de las condiciones de entrenamiento.
- Riesgo de extrapolacion: al ser un regresor entrenado en un rango estrecho de comandos y tensiones, entradas fuera de ese rango pueden producir predicciones poco fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LamportRobotics/pincer1-servo-response
- Dataset de entrenamiento: https://huggingface.co/datasets/LamportRobotics/pincer1_walk_real
- Sitio del autor: https://lamportrobotics.com
