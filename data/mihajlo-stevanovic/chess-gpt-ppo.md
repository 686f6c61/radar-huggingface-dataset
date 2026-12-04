# Mihajlo-Stevanovic/chess-gpt-ppo

## Resumen

ChessGPT-PPO es un modelo GPT de escala muy reducida (946.816 parametros) desarrollado por Mihajlo-Stevanovic que juega al ajedrez tratando cada partida como una secuencia de movimientos en notacion UCI y prediciendo el siguiente movimiento. No recibe representacion del tablero ni ejecuta busqueda: selecciona directamente su movimiento legal con mayor puntuacion entre los tokens generados. Parte de un modelo base preentrenado con partidas de Lichess y se postentrena mediante PPO contra un motor de ajedrez y otros modelos, con un ancla KL respecto al modelo preentrenado.

El modelo es relevante como experimento reproducible de postentrenamiento con aprendizaje por refuerzo en un dominio discreto y con reglas estrictas como el ajedrez, y no como un motor de ajedrez competitivo. Su interes esta en la metodologia: PPO con un critico consciente del oponente, perdida de legalidad, replay de Lichess y una cabeza auxiliar que predice el tablero durante el entrenamiento. Todo el codigo y el registro de experimentos estan publicados en GitHub.

La arquitectura es un transformer de 4 capas, 4 cabezas, embeddings de 128 dimensiones y MLP de 384 dimensiones, con contexto de 256 movimientos y cabeza de salida atada al embedding de tokens. El vocabulario consta de un token por cada uno de los 1968 movimientos UCI geometricamente posibles, mas los tokens especiales `[PAD]`, `[BOS]` y `[EOS]`. El entrenamiento completo se realizo en aproximadamente 5 horas sobre una unica RTX 3060 con 14 workers de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (4 capas, 4 cabezas, 128-dim embeddings, MLP de 384-dim, cabeza de salida atada al embedding) |
| Parametros totales | 946.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (movimientos); partidas limitadas a 250 plies |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (dominio especifico: notacion UCI de ajedrez) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, state dict float32 de `ChessGPT`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 4 capas y 4 cabezas de atencion, con embeddings de 128 dimensiones y MLP de 384 dimensiones. La cabeza de salida esta atada al embedding de tokens. El tokenizador asigna un token a cada uno de los 1968 movimientos UCI geometricamente posibles, mas `[PAD]`, `[BOS]` y `[EOS]`; una partida se codifica como `[BOS] m1 m2 ...`. La ventana de contexto es de 256 tokens, lo que limita las partidas a 250 plies.

El postentrenamiento usa PPO con 1024 partidas por iteracion. Los oponentes son el motor a niveles 1-3, el modelo base y snapshots anteriores. Los movimientos se muestrean con temperatura 0,5 restringidos a movimientos legales. La recompensa es +1 por victoria, -1 por derrota y, en tablas, una penalizacion proporcional a la evaluacion de Stockfish de la posicion final. La perdida combina PPO-clip, KL respecto al modelo base (β = 0,3), una perdida de legalidad, replay de Lichess y una cabeza auxiliar que predice el tablero solo durante entrenamiento. El critico es un MLP pequeno sobre la identidad del oponente, la evaluacion de Stockfish, el numero de movimiento y el recuento de piezas; hacer que el critico conociera al oponente fue el cambio que hizo funcionar PPO. El preentrenamiento y los datos de replay proceden de partidas de Lichess (`dlouapre/lichess_2025-01_1M`).

## Capacidades

- Generacion de movimientos de ajedrez en notacion UCI a partir de la secuencia de movimientos previos.
- Prediccion de la siguiente jugada sin representacion explicita del tablero ni busqueda.
- Calculo de probabilidades sobre todos los movimientos legales (`move_probabilities`).
- Regla de seleccion: prueba los top-3 tokens en orden, juega el primero legal y, si ninguno lo es, recurre a un movimiento legal aleatorio.
- Juego autonomo contra si mismo mediante `python chess_gpt.py`.
- Postentrenamiento con RL (PPO) orientado a mejorar el rendimiento frente a motores de niveles 1-3.
- No dispone de tool calling, capacidades de agente, multilingues, vision ni audio.

## Casos de uso

- Investigacion sobre postentrenamiento con RL: el modelo sirve como banco de pruebas reproducible de PPO en un dominio con reglas discretas y verificables, con codigo y registro de experimentos publicados.
- Docencia y practicas: encaja en cursos de aprendizaje por refuerzo y de modelos de lenguaje aplicados al ajedrez; el propio autor lo vincula al homework del curso de Nathanaël Fijalkow.
- Estudio de recompensas y funciones de critico: permite experimentar con formas de recompensa (victoria, derrota, tablas penalizadas por Stockfish) y con criticos conscientes del oponente.
- Analisis de legalidad y decodificacion restringida: util para estudiar como una regla de seleccion sobre los top-k tokens afecta al comportamiento frente a un muestreo libre.
- Generacion de datos sinteticos de ajedrez debil: puede producir partidas para tareas de filtrado, anotacion o aumentacion de datos en pipelines de investigacion.
- Comparacion de checkpoints: la liga round-robin contra el modelo base y otros checkpoints permite evaluar el efecto del RL de forma aislada.
- Demostraciones educativas de ajedrez por IA: ejecutable en hardware modesto (una RTX 3060 basta para entrenar; la inferencia es trivial), adecuado para talleres y demos.

## Benchmarks y rendimiento

| Modelo | Puntuacion vs. motor niveles 1-3 | Elo vs. modelos (base = 1000) |
|---|---|---|
| Modelo base preentrenado | 0,07 - 0,09 | 1000 |
| ChessGPT-PPO (este modelo) | 0,11 - 0,13 | 980 - 993 |

La puntuacion se define como (victorias + 0,5 · tablas) / partidas contra un motor alpha-beta determinista de profundidad 1-3, con 300-600 partidas por nivel y por semilla de evaluacion. El Elo procede de ligas round-robin contra el modelo base y otros checkpoints. En las mismas semillas, la puntuacion frente al motor mejora un 40-50 %, mientras que la fuerza contra otros modelos se mantiene en el nivel del base.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 GB; el state dict float32 de 946.816 parametros ocupa aproximadamente 3,8 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en una RTX 3060.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Despliegue: PyTorch con `safetensors` y `python-chess`; el modulo `chess_gpt.py` es autocontenido y define modelo, tokenizador y regla de movimiento. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, la inferencia por movimiento es del orden de milisegundos en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChessGPT-PPO | 946.816 | 256 movimientos | GPT sobre secuencia UCI + PPO | MIT | Hugging Face |
| Modelo base (preentrenado) | 946.816 | 256 movimientos | GPT sobre secuencia UCI, solo preentrenamiento | no disponible | Referenciado en la model card |
| Motores alpha-beta (niveles 1-3) | no aplica | no aplica | Busqueda con evaluacion | no disponible | Usados como oponentes en la evaluacion |

No se dispone de datos publicados para comparar con otros modelos de ajedrez basados en lenguaje de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es debil en terminos absolutos: pierde la mayoria de partidas incluso contra un motor de profundidad 1.
- Sin busqueda, a menudo no convierte posiciones ganadoras y muchas partidas terminan en triple repeticion.
- La entrada esta limitada a 256 tokens, por lo que las partidas se cortan a 250 plies.
- No dispone de representacion del tablero; toda la informacion procede de la secuencia de movimientos.
- La mejora medida se limita a la puntuacion frente a motores de niveles 1-3; la fuerza contra otros modelos no supera al base (Elo 980-993).
- Riesgo de alucinacion en el sentido de movimientos ilegales: se mitiga con la regla de seleccion y la perdida de legalidad, pero no se elimina.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el modelo no es adecuado para produccion como motor de ajedrez.
- Entrenado con partidas de Lichess; puede heredar sesgos de estilo y de nivel de juego de ese dataset.

## Enlaces

- Hugging Face: https://huggingface.co/Mihajlo-Stevanovic/chess-gpt-ppo
- Codigo, detalles de entrenamiento y registro de experimentos: https://github.com/MihStev/Chess-post-training
- Dataset de partidas de Lichess: https://huggingface.co/datasets/dlouapre/lichess_2025-01_1M
