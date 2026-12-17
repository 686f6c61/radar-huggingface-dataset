# Convergent-ch/Arkon-AoM-Ultra-0.8

## Resumen

Arkon-AoM Ultra 0.8 es un motor de ajedrez experimental desarrollado por Convergent (Convergent-ch), perteneciente a su familia Arkon. No es un modelo de lenguaje, sino una red neuronal orientada a la seleccion de jugadas en ajedrez, empaquetada en formato `safetensors` y etiquetada para PyTorch y game-playing. Su diseno combina una red base congelada (Arkon 0.5 Ultra, de 20.202.322 parametros) con siete cabezas especialistas de ranking de jugadas (131.327 parametros en total) y dos "Input-Divisors" que enrutan las posiciones hacia diez roles especialistas.

El componente diferencial es la arquitectura de mezcla de especialistas (AoM, Arkon of Mixture): la reina, el caballo y el rey disponen cada uno de dos roles que comparten cabeza, mientras que el resto de tipos de pieza tienen un rol propio. La primera divisor prioriza tipos de pieza segun la politica base de jugadas; la segunda anade candidatos en posiciones inciertas y cuando el rey esta en jaque. Sobre ese conjunto de candidatos se ejecuta una busqueda alfa-beta con limite de tiempo para elegir la jugada final.

Su relevancia actual es limitada pero tecnica: es un ejemplo abierto de hibridacion entre una red de politica entrenada con etiquetas de Stockfish 18 y una busqueda clasica, con un paquete de juego humano contra la maquina que funciona en CPU y sin conexion. No hay Elo establecido ni evaluacion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal base congelada (Arkon 0.5 Ultra) mas siete cabezas especialistas de ranking de jugadas y dos Input-Divisors de enrutamiento (AoM) |
| Parametros totales | 20.202.322 en la red base; 131.327 en las cabezas especialistas (20.333.649 en total) |
| Parametros activos | No es MoE en sentido estricto; no disponible el numero de parametros activos por inferencia |
| Longitud de contexto | No aplica (modelo de seleccion de jugadas en ajedrez); no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (`model.safetensors` y `specialists.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura se compone de dos niveles. En la base hay una red congelada de 20.202.322 parametros (Arkon 0.5 Ultra) que actua como extractor de representacion de la posicion. Sobre ella se entrenan siete cabezas de ranking de movimientos: una por cada tipo de pieza (peon, torre, alfil, dama, caballo, rey) y una adicional para jugadas de mate. La dama, el caballo y el rey tienen dos roles que comparten cabeza, lo que da diez roles especialistas en total. Los dos Input-Divisors deciden que roles se activan: el primero prioriza tipos de pieza segun la politica base de jugadas; el segundo incorpora candidatos adicionales en posiciones inciertas y cuando el rey esta en jaque.

El entrenamiento de las cabezas usa etiquetas especificas por pieza generadas por Stockfish 18. La seleccion de jugada final no es puramente neuronal: sobre el conjunto de candidatos que proponen las cabezas se ejecuta una busqueda alfa-beta con limite de tiempo, lo que introduce un componente de busqueda clasico en el pipeline. El paquete de juego incluye el codigo del motor, la interfaz de navegador y los graficos de piezas; el ejecutable de Stockfish no es necesario para el modo humano contra Arkon. No se especifican el numero de tokens/posiciones de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RL o ajuste por preferencias.

## Capacidades

- Seleccion de jugadas de ajedrez mediante ranking neuronal de movimientos y busqueda alfa-beta con presupuesto de tiempo.
- Enrutamiento de posiciones a diez roles especialistas (dos Input-Divisors) con priorizacion por tipo de pieza y refuerzo de candidatos en posiciones inciertas o con rey en jaque.
- Deteccion de jugadas de mate: dispone de una cabeza especifica de jugadas de mate.
- Juego interactivo humano contra la maquina en el navegador, en modo local y sin conexion, sobre CPU.
- Visualizacion de que roles contribuyeron a la respuesta en el tablero local.
- Ajuste del presupuesto de busqueda por linea de comandos (`--search-seconds`) y del puerto (`--port`).
- No dispone de generacion de texto, codigo, matematicas, vision, tool calling ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Analisis de posiciones de ajedrez en local: el motor puede evaluar y proponer jugadas sobre CPU sin conexion, lo que permite usarlo en entornos aislados o sin GPU gracias a su tamano de 20,2 M de parametros.
- Entrenamiento de jugadores principiantes e intermedios: el paquete de juego permite partidas humanas contra Arkon con interfaz de navegador y graficos de piezas incluidos, sin requisitos de red.
- Investigacion en arquitecturas de mezcla de especialistas aplicadas a juegos: los dos Input-Divisors y los diez roles sobre una red congelada ofrecen un caso de estudio reproducible de enrutamiento condicional con cabezas compartidas.
- Experimentos con busqueda hibrida: la combinacion de cabezas de ranking con alfa-beta a 0,25 s por jugada permite estudiar el compromiso entre politica neuronal y profundidad de busqueda.
- Generacion de etiquetas y destilacion desde Stockfish: el pipeline de entrenamiento con etiquetas especificas por pieza de Stockfish 18 puede reutilizarse para destilar motores mas fuertes sobre redes mas pequenas.
- Pruebas de problemas tacticos de mate: el motor resuelve problemas de mate en uno y mate en dos, lo que lo hace util como banco de pruebas de deteccion tactica en posiciones cortas.
- Integracion como componente de un motor mayor: los pesos en `safetensors` permiten cargar la red base y las cabezas en PyTorch dentro de un pipeline propio de evaluacion o entrenamiento.

## Benchmarks y rendimiento

Evaluacion local publicada por el autor a 0,25 segundos por jugada:

| Prueba | Arkon-AoM Ultra 0.8 | Arkon 0.5 Ultra |
|---|---|---|
| Partidas (0,25 s/jugada) | 1 victoria, 2 tablas, 1 derrota | 1 victoria, 2 tablas, 1 derrota |
| Mate en uno | 12/12 | 12/12 |
| Mate en dos | 12/12 | 6/12 |
| Elo | No establecido | No establecido |

El propio autor advierte de que son pruebas locales pequenas y de que aun no se ha establecido una puntuacion Elo. No hay resultados de benchmarks estandar (por ejemplo, pruebas de fuerza contra motores de referencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 20,2 M de parametros en la red base y 131.327 en las cabezas, el modelo es muy pequeno y cabe holgadamente en memoria de CPU o en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el paquete de juego esta disenado para ejecutarse en CPU.
- Cabe en GPU consumer: si, por el orden de magnitud del modelo (decenas de MB en punto flotante de 32 bits para la red base), aunque el autor no publica requisitos de VRAM.
- Opciones de despliegue: el paquete de juego oficial (`Arkon-AoM-Ultra-0.8-play.zip`) con Python 3.10 o superior, `requirements.txt` y `play_aom.py`; interfaz web local en `http://127.0.0.1:8805/`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el presupuesto de busqueda es configurable y por defecto se evalua a 0,25 segundos por jugada en las pruebas publicadas; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Arkon-AoM Ultra 0.8 | Motor neuronal de ajedrez con busqueda alfa-beta | 20.333.649 (20.202.322 base + 131.327 cabezas) | No aplica | 12/12 mate en uno, 12/12 mate en dos; Elo no establecido | No disponible | Hugging Face (Convergent-ch) |
| Arkon 0.5 Ultra | Red base de ajedrez (familia Arkon) | 20.202.322 | No aplica | 12/12 mate en uno, 6/12 mate en dos | No disponible | Incluida como red base en este repo |
| Stockfish 18 | Motor clasico de ajedrez (referencia, no neuronal) | No disponible | No aplica | Referencia de fuerza; usado como fuente de etiquetas | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos de otros motores neuronales de ajedrez comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No hay puntuacion Elo establecida; la evaluacion publicada se limita a cuatro partidas y dos pruebas tacticas de doce posiciones cada una.
- El modelo esta marcado como experimental por el autor, por lo que su robustez en partidas largas no esta demostrada.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, vision, tool calling ni capacidades multilingues.
- La licencia no esta disponible en los metadatos ni en la model card, lo que impide confirmar si el uso comercial esta permitido.
- Los graficos de piezas de Alexis Luengas se distribuyen bajo la licencia incluida en `pieces/`, que puede imponer condiciones adicionales distintas de las de los pesos.
- El rendimiento depende del presupuesto de busqueda (`--search-seconds`); las cifras publicadas corresponden a 0,25 segundos por jugada y no son extrapolables a otros ajustes.
- El paquete de juego requiere Python 3.10 o superior y la instalacion de dependencias; el modo humano contra Arkon no necesita Stockfish, pero el pipeline de entrenamiento si depende de etiquetas generadas por Stockfish 18.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma por no tratarse de un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Arkon-AoM-Ultra-0.8
- Paquete de juego completo: https://huggingface.co/Convergent-ch/Arkon-AoM-Ultra-0.8/resolve/main/Arkon-AoM-Ultra-0.8-play.zip
- Pesos de la red base: `model.safetensors` (en el repositorio del modelo)
- Pesos de las cabezas especialistas: `specialists.safetensors` (en el repositorio del modelo)
- Graficos de piezas de Alexis Luengas: carpeta `pieces/` del paquete de juego
