# ambuj1/chess-ai-15.7m-frugl

## Resumen
chess-ai-15.7m-frugl es un modelo transformer de 15,7 millones de parametros entrenado desde cero para jugar al ajedrez y desarrollado por ambuj1. Su objetivo no es competir con motores de ajedrez convencionales, sino demostrar que un modelo pequeno, entrenado unicamente a partir de partidas en formato de texto sin conocimiento explicito de las reglas, puede aprender a jugar de forma legal y razonable y a imitar el estilo de apertura de jugadores concretos.

La arquitectura es un transformer de 8 capas, 8 cabezas de atencion, ancho 384 y contexto de 256 tokens. El modelo se implementa en frugl, un lenguaje de programacion y compilador de codigo abierto orientado al entrenamiento de modelos, y se distribuye con pesos en safetensors de 16 bits y una exponible web (WebAssembly), lo que permite jugar contra el en una pagina del navegador sin instalar nada. Su interes actual radica en ser un caso de estudio reproducible de entrenamiento desde cero, con un pipeline extremadamente ligero y un modelo de 31 MB ejecutable en CPU.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 8 capas, 8 cabezas de atencion, ancho 384 |
| Parametros totales | 15.735.168 |
| Parametros activos | no disponible |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | pesos de 16 bits (float16); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (el modelo opera sobre tokens de movimientos y ratings, no sobre lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors; modelo completo en `chess.frugl` (77 lineas de frugl) |

## Arquitectura y entrenamiento
El modelo es un transformer estandar con 8 capas, 8 cabezas de atencion, dimension de modelo 384 y una ventana de contexto de 256 tokens. La entrada no es lenguaje natural, sino una secuencia de tokens que codifican la partida: el token 0 inicia una partida, los tokens 1 a 30 representan las puntuaciones de los jugadores y el resto del vocabulario (4.064 movimientos, `vocab.txt`) corresponde a jugadas. El modelo aprende de forma autorregresiva a predecir el siguiente movimiento.

El entrenamiento se realizo desde pesos aleatorios y utilizo exclusivamente partidas de la base de datos de Lichess en las que ambos jugadores tenian una puntuacion de 1800 o superior. La receta de entrenamiento sigue la de chess-lm de Ashish Kumar Sinha. No se informa del numero de tokens vistos ni de la composicion exacta del dataset mas alla de esa fuente y ese filtro de rating. Tampoco se documenta el uso de RLHF, DPO o fine-tuning de preferencias. El modelo se entreno sobre 13,5 millones de partidas leidas como texto, sin que se le proporcionase ninguna regla del juego de forma explicita.

## Capacidades
- Generacion de movimientos de ajedrez de forma autorregresiva a partir de la secuencia de la partida.
- Juego legal en la mayoria de casos: el primer movimiento elegido fue legal en el 98,5 % de 2.000 posiciones de partidas no vistas.
- Juego completo contra oponentes: capacidad de completar partidas hasta el final.
- Imitacion de estilo: con 500 partidas de un jugador, el modelo aprendio a predecir el 77 % de los primeros cinco movimientos de ese jugador en partidas nuevas (frente al 55 % antes del ajuste) y el 54,5 % de los movimientos a lo largo de toda la partida (frente al 49,8 %).
- Ajuste por jugador a partir de partidas PGN de Lichess o chess.com, ejecutado localmente en Python 3 sin GPU.
- Despliegue en navegador mediante WebAssembly, sin instalacion ni login.
- No dispone de capacidades de lenguaje natural, vision, audio, tool calling, function calling ni razonamiento multi-paso general.

## Casos de uso
- Demostracion educativa de entrenamiento desde cero: servir como ejemplo reproducible de entrenamiento de un transformer pequeno sobre un dataset publico, con codigo de 77 lineas en frugl y un pipeline ejecutable en CPU, para ilustrar como un modelo aprende reglas implicitas del dato sin supervision explicita.
- Juego interactivo en navegador: desplegar el modelo via WebAssembly como oponente de ajedrez ligero dentro de una pagina web, aprovechando el peso total de aproximadamente 31 MB y la ausencia de backend.
- Analisis de estilo de jugadores: ajustar el modelo con partidas PGN de un jugador concreto para predecir sus aperturas y movimientos habituales, util como herramienta de estudio de repertorios o de analisis de patrones historicos.
- Entorno de investigacion en imitacion de politicas: emplear el modelo y su receta como baseline de aprendizaje por imitacion en juegos de tablero, con datos filtrados por nivel de jugador (ratings superiores a 1800).
- Pruebas de robustez en generacion estructurada: evaluar la tasa de salidas invalidas (1,5 % de movimientos ilegales) de un modelo generativo sin restricciones formales, como caso practico de analisis de alucinacion en dominios con reglas rigidas.
- Benchmarking de infraestructura ligera: medir entrenamiento e inferencia de un modelo de 15,7 M de parametros en CPU y WebAssembly para dimensionar presupuestos minimos en proyectos de prototipado rapido.
- Generacion de datos sinteticos de ajedrez: producir secuencias de movimientos plausibles a partir de aperturas conocidas para aumentar datasets de estudio, aceptando que el modelo no busca y comete errores en un 1,5 % de primeras jugadas.

## Benchmarks y rendimiento
Resultados publicados en la model card:

| Prueba | Resultado |
|---|---|
| Primer movimiento legal en 2.000 posiciones no vistas | 98,5 % |
| Partidas contra movimientos aleatorios (50 partidas) | 47 victorias, 3 tablas, 0 derrotas |
| Partidas contra Stockfish 16 en su nivel mas bajo (200 partidas) | 62 victorias, 10 tablas, 128 derrotas |
| Prediccion de los primeros cinco movimientos del jugador tras ajuste (10 jugadores, 500 partidas cada uno, 100 partidas nuevas) | 77 % frente al 55 % previo |
| Prediccion de movimientos a lo largo de toda la partida tras ajuste | 54,5 % frente al 49,8 % previo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo no es de proposito general.

## Requisitos de hardware
- VRAM estimada: el modelo tiene 15,7 millones de parametros en float16 (unos 31 MB), por lo que cabe holgadamente en cualquier GPU consumer (2 GB o menos sobran) y tambien en CPU sin GPU dedicada.
- GPU recomendadas: no se requiere GPU; el ajuste local se documenta explicitamente con Python 3 y sin tarjeta grafica. Cualquier GPU contemporanea (RTX 3060 o superior, A100, H100) es sobredimensionada para este tamano.
- Ejecucion en consumer GPU: si, en cualquier modelo con al menos 1 GB de memoria.
- Opciones de despliegue: navegador via WebAssembly (demo publica), Python 3 con el paquete `frugl` para ajuste y ejecucion local, y el repositorio `frugl-chess` servido con `python3 -m http.server`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica cifras de rendimiento en inferencia mas alla de que el modelo no realiza busqueda e inspecciona un contexto maximo de 256 tokens.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-ai-15.7m-frugl | 15,7 M | 256 tokens | Transformer autorregresivo sobre movimientos, sin busqueda | MIT | Hugging Face, GitHub, demo web |
| chess-lm (sinha) | no disponible | no disponible | Receta de referencia de la que parte este modelo | no disponible | Hugging Face |
| Stockfish 16 | no disponible | no disponible | Motor de busqueda clasico (alpha-beta) | no disponible | Distribucion abierta |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada, salvo los resultados del modelo frente a Stockfish 16 en su nivel mas bajo (62 victorias, 10 tablas y 128 derrotas en 200 partidas). No hay disponibles otros modelos transaccionales comparables de este tamano y dominio en los datos recibidos.

## Limitaciones y advertencias
- Juega debil para un motor de ajedrez: no realiza busqueda hacia adelante, por lo que su nivel es muy inferior al de cualquier motor convencional.
- El 1,5 % de sus primeras elecciones son movimientos ilegales. La interfaz local filtra movimientos ilegales, ejecuta jaque mate cuando existe y evita el ahogado y la tercera repeticion cuando el modelo va ganando; fuera de ese entorno las salidas pueden ser invalidas.
- Solo se ha entrenado con partidas de jugadores con rating 1800 o superior, por lo que su comportamiento en posiciones tipicas de jugadores de menor nivel no esta cubierto.
- Riesgo de alucinacion en el sentido de movimientos no legales o sin sentido en posiciones poco representadas; es una consecuencia directa de modelar la partida como texto sin conocimiento explicito de reglas.
- La licencia MIT permite uso comercial y modificacion, pero exige incluir el aviso de copyright y la licencia; los pesos originales provienen de Lichess bajo CC0.
- Los datos de ajuste con partidas del usuario permanecen en local segun el autor, pero cualquier redistribucion de modelos ajustados debe atenerse a los terminos de los PGN de origen.
- No ofrece capacidades de lenguaje natural ni multiidioma; los campos de idioma no estan disponibles y el modelo solo maneja tokens de movimientos y ratings.
- La receta de entrenamiento y el codigo dependen del ecosistema `frugl`, una libreria menos extendida que los stacks habituales, lo que puede complicar la integracion en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/ambuj1/chess-ai-15.7m-frugl
- Demo en navegador: https://ambujone.github.io/frugl-chess/
- Repositorio frugl-chess: https://github.com/ambujone/frugl-chess
- Repositorio frugl: https://github.com/ambujone/frugl
- Ejemplos de ajedrez en frugl: https://github.com/ambujone/frugl/tree/main/examples/chess
- Base de datos de Lichess: https://database.lichess.org/
- Licencia CC0: https://creativecommons.org/publicdomain/zero/1.0/
- chess-lm (receta de referencia): https://huggingface.co/sinha/chess-lm
