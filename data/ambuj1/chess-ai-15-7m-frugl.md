# ambuj1/chess-ai-15.7m-frugl

## Resumen
chess-ai-15.7m-frugl es un modelo de generacion de jugadas de ajedrez desarrollado por el usuario ambuj1 (autor del lenguaje y compilador frugl). Se trata de un transformer pequeno de 15,7 millones de parametros (~31 MB en pesos de 16 bits) entrenado desde cero (pesos iniciales aleatorios) exclusivamente con partidas de Lichess en las que ambos jugadores tenian un Elo de 1800 o superior. El modelo no recibe reglas explicitas del juego: aprende a predecir la siguiente jugada como una secuencia de tokens sobre un vocabulario de 4.064 movimientos.

Su relevancia radica en que demuestra un flujo completo de entrenamiento "from scratch" en frugl, un lenguaje y compilador open source para entrenar LLMs, con despliegue posterior en WebAssembly/navegador y sin GPU. Segun la model card, su primera eleccion fue una jugada legal en el 98,5% de 2.000 posiciones no vistas y gano 47 de 50 partidas a jugadas aleatorias, aunque perdio 128 de 200 frente a Stockfish 16 en su nivel mas debil. Es un proyecto de investigacion y ensenanza, no un motor de ajedrez competitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (8 capas, 8 cabezas de atencion, ancho 384) |
| Parametros totales | 15.735.168 (~15,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en 16 bits, safetensors) |
| Idiomas soportados | no disponible en sentido linguo; vocabulario de 4.064 movimientos de ajedrez |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors); tambien model.bin y chess.frugl para el flujo frugl |

## Arquitectura y entrenamiento
El modelo es un transformer autoregresivo de 8 capas, 8 cabezas de atencion y dimension de modelo de 384, con una ventana de contexto de 256 tokens. El vocabulario consta de 4.064 movimientos (uno por linea en vocab.txt): el token 0 marca el inicio de partida, los tokens 1 a 30 codifican los ratings de ambos jugadores y el primer movimiento corresponde al token 32. El modelo se entrena como prediccion de siguiente token sobre la notacion de la partida, sin conocimiento explicito de legalidad.

El entrenamiento parte de pesos aleatorios y utiliza unicamente partidas de la base de datos de Lichess con ambos jugadores por encima de 1800 de Elo; Lichess publica esos datos bajo licencia CC0. La receta de entrenamiento sigue la de chess-lm de Ashish Kumar Sinha. La model card no indica el numero de tokens de entrenamiento, el regimen de RLHF/DPO (no aplica en este dominio) ni innovaciones como decodificacion especulativa. El modelo permite ajuste fino posterior (aprendizaje con partidas propias en formato PGN).

## Capacidades
- Generacion de jugadas de ajedrez como prediccion de tokens sobre un vocabulario de 4.064 movimientos.
- Juego sin conocimiento previo de reglas: la legalidad es predictiva (98,5% de legalidad en la primera eleccion sobre 2.000 posiciones no vistas).
- Juego frente a rivales: 47 victorias, 3 tablas y 0 derrotas en 50 partidas contra jugadas aleatorias; 62 victorias, 10 tablas y 128 derrotas en 200 partidas contra Stockfish 16 en su nivel mas debil.
- Ajuste fino personalizado con partidas propias (PGN de Lichess o chess.com): con 500 partidas por jugador y 10 jugadores, acerto el 77% de los primeros cinco movimientos en 100 partidas nuevas (frente al 55% previo) y el 54,5% de las jugadas a lo largo de partida completa (frente al 49,8%).
- Funcionamiento en navegador mediante WebAssembly; no requiere GPU para inferencia ni para el flujo de aprendizaje con partidas propias.
- Soporte de tool calling / function calling: no disponible.
- Capacidades agenticas, razonamiento multi-paso o thinking mode: no disponibles.
- Capacidades multilingues, vision o audio: no disponibles.

## Casos de uso
- Demostracion educativa de entrenamiento de un LLM desde cero: el repositorio permite reproducir el entrenamiento con frugl (lenguaje y compilador open source) y observar como un modelo pequeno aprende una tarea estructurada sin reglas explicitas.
- Analisis de una aproximacion puramente aprendida de la legalidad de movimientos: util para investigar la relacion entre modelado de secuencias y restricciones simbolicas (98,5% de legalidad en posiciones no vistas).
- Clonacion de estilo de juego: mediante ajuste fino con partidas PGN propias de un jugador, sirve para estudiar la prediccion de aperturas y de estilo (77% de acierto en los primeros cinco movimientos con 500 partidas).
- Aplicacion web o de escritorio sin servidor: al empaquetarse en WebAssembly junto con HTML/JS, permite integrar un oponente de ajedrez local y sin cuenta en aplicaciones, demos educativas o entornos con privacidad de datos (las partidas no salen del equipo).
- Evaluacion comparativa de modelos pequenos en dominios discretos: sirve como caso base dentro de una bateria de experimentos sobre cuantizacion, dimensiones y longitudes de contexto en modelos de 15 M de parametros.
- Tareas de generacion de movimientos candidatos en pipelines auxiliares: como primer filtro de propuestas de jugada en entornos de investigacion donde no se requiere fuerza tactica, complementado por un motor de busqueda y verificador de legalidad.

## Benchmarks y rendimiento
La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento disponibles son las evaluaciones de juego indicadas por el autor:

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Legalidad de primera eleccion en 2.000 posiciones no vistas | % de jugadas legales | 98,5% |
| Partidas contra jugadas aleatorias | V / E / D (50 partidas) | 47 / 3 / 0 |
| Partidas contra Stockfish 16 nivel mas debil | V / E / D (200 partidas) | 62 / 10 / 128 |
| Ajuste fino con partidas propias (10 jugadores, 500 partidas/jugador) | Acierto de primeros cinco movimientos en 100 partidas nuevas | 77% (55% antes) |
| Ajuste fino con partidas propias (10 jugadores, 500 partidas/jugador) | Acierto a lo largo de partida completa | 54,5% (49,8% antes) |

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja; los pesos publicados ocupan aproximadamente 31 MB en 16 bits (15,735 M parametros) y la inferencia es viable en CPU.
- GPU recomendadas: no son necesarias; el autor indica que no hace falta tarjeta grafica para el flujo de ajuste fino con partidas propias. Cualquier GPU consumer es sobrada, pero no hay cifras publicadas.
- Cabe en GPU consumer: si, aunque no es el objetivo; el despliegue principal es en navegador mediante WebAssembly.
- Opciones de despliegue: frugl (compilador/lenguaje del autor), frugl-chess (binario/WebAssembly con model.bin), servidor HTTP estatico con Python 3 para la demo web, y carga de model.safetensors en un runtime que soporte safetensors. vLLM, llama.cpp u Ollama no estan documentados para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-ai-15.7m-frugl | 15,7 M (~31 MB) | 256 tokens | Transformer desde cero sobre partidas Lichess (Elo >= 1800) | MIT | Hugging Face + demo WebAssembly + codigo frugl |
| chess-lm (sinha/chess-lm) | no disponible | no disponible | Modelo de lenguaje de ajedrez; receta de referencia | no disponible | Hugging Face |
| Stockfish 16 | no disponible (motor de busqueda) | no aplica | Motor con busqueda y evaluacion | no disponible en la informacion | Uso libre como motor de referencia |
| Jugador aleatorio (baseline) | 0 | no aplica | Politica uniforme sobre movimientos legales | no aplica | Implementacion trivial |

La comparativa se limita a estas entradas: la informacion disponible no incluye otros modelos comparables con datos de parametros y contexto.

## Limitaciones y advertencias
- Juega debil para un motor de ajedrez: no realiza busqueda hacia adelante (sin arbol de variantes), solo predice la siguiente jugada.
- El 1,5% de sus primeras elecciones no son jugadas legales; en la demo web se restringen las opciones a movimientos legales, se ejecuta un mate cuando existe y se evita el ahogado y la tercera repeticion cuando la IA va por delante.
- Sesgo de datos: solo ha leido partidas de jugadores con rating 1800 o superior, por lo que su distribucion de aperturas y estilos es limitada.
- Riesgo de alucinacion entendido como movimientos ilegales o plausibles pero tacticamente erroneos; la legalidad es predictiva y no garantizada.
- Sin datos sobre cuantizaciones, idiomas naturales, tool calling, capacidades agenticas ni benchmarks estandar.
- Licencia MIT para el codigo y los pesos del repositorio; los datos de entrenamiento provienen de Lichess bajo CC0. Debe citarse la receta de chess-lm de Ashish Kumar Sinha segun indica la model card.
- Repositorio de Hugging Face creado y actualizado el 29 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta; el tamano del repo indica 0.0 GB, lo que no refleja los ~31 MB de pesos reales.
- No apto para produccion ajedrecistica ni para entornos donde se requiera fuerza competitiva o garantias formales de legalidad sin un validador externo.

## Enlaces
- Hugging Face: https://huggingface.co/ambuj1/chess-ai-15.7m-frugl
- Repositorio de la demo WebAssembly: https://github.com/ambujone/frugl-chess
- Lenguaje y compilador frugl: https://github.com/ambujone/frugl
- Ejemplos de ajedrez en frugl: https://github.com/ambujone/frugl/tree/main/examples/chess
- Receta de referencia chess-lm: https://huggingface.co/sinha/chess-lm
- Base de datos de partidas de Lichess: https://database.lichess.org/
- Licencia CC0 de Lichess: https://creativecommons.org/publicdomain/zero/1.0/
- Rust (necesario para compilar frugl-cli): https://rustup.rs
