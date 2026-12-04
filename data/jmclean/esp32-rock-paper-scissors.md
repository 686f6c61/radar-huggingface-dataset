# jmclean/esp32-rock-paper-scissors

## Resumen

ESP32 Rock, Paper, Scissors: human habits es una red neuronal fija muy pequena (499 parametros, 2,4 KB en float32) desarrollada por Justin McLean que predice el siguiente lanzamiento de una persona en una partida de piedra, papel o tijera a partir de las tres rondas anteriores. No es un modelo de lenguaje ni un transformer: es un perceptron multicapa de 27 entradas, 16 unidades ocultas con activacion tanh y 3 salidas con softmax. Su proposito es actuar como prior fijo dentro de un sistema de aprendizaje en linea que corre en un microcontrolador ESP32-S3 (concretamente una M5Stack CoreS3).

El modelo se entrena con 102.318 rondas registradas de 345 jugadores en experimentos de Erik Brockbank y Edward Vul en la Universidad de California en San Diego. En el dispositivo no se reentrena: forma parte de un equipo de aprendices (una red en linea de la misma forma que se entrena tras cada ronda y contadores sobre los lanzamientos recientes) que se puntuan mutuamente segun su acierto reciente, y el sistema se apoya en el mejor. Esta red arranca cada partida con ventaja, de modo que las primeras rondas no son conjeturas aleatorias.

Es relevante ahora como ejemplo de inferencia y aprendizaje en el borde (edge) con recursos minimos, y por su enfoque de modelado de oponente humano con datos empiricos reales. El dispositivo fija su jugada antes de que el jugador elija, por lo que solo puede ganar prediciendo. La licencia es MIT y el repositorio de codigo esta en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP): 27 entradas, 16 unidades ocultas con tanh, 3 salidas con softmax |
| Parametros totales | 499 (2,4 KB en float32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3 rondas anteriores (27 valores de entrada) |
| Tipos de cuantizacion | No disponible (los pesos publicados son float32) |
| Idiomas soportados | No aplica (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32); tambien cabecera C compilada en el firmware (`rps_model.h` / `rps_pretrained.h`) |

## Arquitectura y entrenamiento

La arquitectura es un MLP de tres capas: la entrada codifica las ultimas tres rondas, cada una con one-hot del lanzamiento del jugador, del oponente y del resultado (27 valores en total, con ceros para rondas aun no jugadas). La capa oculta aplica tanh(w1 · x + b1) con 16 unidades y la salida es w2 · h + b2 seguida de softmax sobre los tres posibles lanzamientos del jugador. Las matrices tienen formas w1 [16, 27], b1 [16], w2 [3, 16] y b2 [3].

El entrenamiento se realiza en `training/pretrain.py`: un ejemplo por ronda (las tres rondas previas y el lanzamiento efectuado), perdida de entropia cruzada, optimizador Adam con tasa de aprendizaje 0,003 y decaimiento de pesos 0,0001, con parada temprana sobre un 10 % de jugadores reservados. El proceso completo tarda menos de un minuto en un portatil. Los datos provienen de tres conjuntos: personas contra personas (86 jugadores, 300 rondas), personas contra bots de patron fijo (130 jugadores) y personas contra bots que aprenden (129 jugadores). Solo se usan los lanzamientos, sin identificadores, tiempos ni otros detalles. La evaluacion se hace con validacion cruzada de cinco pliegues por jugador en `training/crossval.py`.

## Capacidades

- Prediccion del siguiente lanzamiento humano (piedra, papel o tijera) a partir de las tres rondas anteriores.
- Aprendizaje en linea en el dispositivo: la red en linea del equipo se entrena tras cada ronda; esta red fija actua como prior inicial.
- Puntuacion y seleccion dinamica entre varios aprendices (red fija, red en linea y contadores) segun el acierto reciente.
- Juego autonomo en ESP32-S3 (M5Stack CoreS3) y en ordenador mediante `host/rps.c`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.
- No procesa texto: su unico dominio son los lanzamientos de piedra, papel o tijera.

## Casos de uso

- Demostracion educativa de aprendizaje automatico en el borde: el modelo ilustra como una red de 499 parametros y 2,4 KB puede ejecutarse y aprender en un microcontrolador ESP32-S3 sin conexion a la nube.
- Juguete interactivo con M5Stack CoreS3: se compila en el firmware (`firmware/src/rps_model.h`) y permite jugar partidas reales en las que el dispositivo predice y fija su jugada antes de la eleccion del jugador.
- Ensenanza de modelado de oponente: sirve para explicar como se aprende el comportamiento humano a partir de datos empiricos y como se combinan varios aprendices con puntuacion en linea.
- Experimentos de investigacion sobre sesgos cognitivos: el modelo captura patrones agregados de jugadores (por ejemplo, tendencias tras victorias o derrotas) y puede usarse como linea base en estudios de conducta.
- Pruebas de sistemas embebidos: su tamano minimo lo convierte en un banco de pruebas para medir latencia y consumo en microcontroladores con restricciones severas de memoria.
- Prototipado de agentes de juego en el borde: el esquema de equipo de aprendices con puntuacion reciente es reutilizable para otros juegos simples con estado acotado.
- Comparacion de estrategias de aprendizaje en linea: permite contrastar el prior fijo frente a la red que entrena por ronda y frente a contadores simples en el mismo dispositivo.

## Benchmarks y rendimiento

Resultados de validacion cruzada de cinco pliegues por jugador (frecuencia con la que el equipo predice el siguiente lanzamiento, con y sin este modelo; el azar es 33 %):

| Jugadores reservados | Rondas 1-5 | 6-20 | 21-60 | 61 en adelante |
|---|---|---|---|---|
| Personas contra personas | 37 % → 44 % | 38 % → 44 % | 44 % → 46 % | 49 % → 49 % |
| Personas contra bots que aprenden | 37 % → 47 % | 38 % → 44 % | 42 % → 47 % | 52 % → 54 % |
| Personas contra bots de patron fijo | 37 % → 47 % | 46 % → 52 % | 61 % → 63 % | 74 % → 75 % |

En las primeras 10 rondas contra los jugadores de personas contra personas, la jugada fijada por el aprendiz gana el 43 % y pierde el 28 % (reproduccion, ya que esos jugadores respondian a otra persona). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo ocupa 2,4 KB en float32 y se ejecuta en memoria del microcontrolador.
- GPU recomendadas: ninguna; el entrenamiento previo se ejecuta en CPU de portatil en menos de un minuto.
- Cabe en cualquier GPU de consumo y en microcontroladores: el objetivo es ESP32-S3 (M5Stack CoreS3), con 512 KB de SRAM y 8 MB de PSRAM en el modulo.
- Opciones de despliegue: firmware C compilado en el dispositivo (`firmware/src/rps_model.h`), binario de host (`host/rps.c`) y scripts de Python para entrenamiento y validacion (`training/pretrain.py`, `training/crossval.py`).
- Latencia y throughput: no disponibles de forma numerica; la inferencia es una multiplicacion de matrices de 27×16 y 16×3, trivial para el ESP32-S3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESP32 Rock, Paper, Scissors: human habits | 499 | 3 rondas | Prediccion de lanzamientos en piedra, papel o tijera | MIT | Hugging Face y GitHub |
| Red en linea del mismo repositorio | 499 | 3 rondas | Igual, entrenando tras cada ronda | MIT | GitHub |
| Contadores sobre lanzamientos recientes | 0 | Ventana reciente | Igual, sin red neuronal | MIT | GitHub |

No se conocen otros modelos publicos comparables de esta categoria en la informacion disponible.

## Limitaciones y advertencias

- Sesgo de los datos: entrenado con personas de experimentos en linea de la Universidad de California en San Diego, en su mayoria estudiantes universitarios que jugaban por credito de curso; otros jugadores pueden abrir y reaccionar de forma distinta.
- Conoce a las personas en general, no al jugador concreto: mejora las predicciones tempranas del equipo del 37 % al 44 % (azar 33 %) y esta pensado para ser superado por los aprendices que se adaptan al jugador.
- Dominio cerrado: solo entiende lanzamientos de piedra, papel o tijera; cualquier uso sobre personas reales mas alla del juego queda fuera de alcance.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni vision.
- Riesgo de sobreajuste a los patrones agregados de la poblacion de entrenamiento en jugadores atipicos.
- Licencia MIT: permite uso comercial y modificacion con atribucion; los datos de entrenamiento tienen sus propias condiciones (CC0 1.0 en uno de los conjuntos, repositorios de Brockbank y Vul en los demas).
- Para produccion en el dispositivo: el modelo fijo no se reentrena; la adaptacion depende del resto del equipo de aprendices.

## Enlaces

- Hugging Face: https://huggingface.co/jmclean/esp32-rock-paper-scissors
- Repositorio de codigo: https://github.com/justinmclean/esp32-rock-paper-scissors
- Datos de personas contra personas: https://github.com/erik-brockbank/rps
- Datos de personas contra bots: https://github.com/erik-brockbank/rps-bot-manuscript-public
- Brockbank, E. y Vul, E., *Formalizing opponent modeling with the rock, paper, scissors game*, Games 12(3):70, 2021.
- Brockbank, E. y Vul, E., *Repeated rock, paper, scissors play reveals limits in adaptive sequential behavior*, Cognitive Psychology 151:101654, 2024.
