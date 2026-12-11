# brighamb/black-hole-alphavoid-ii

## Resumen

Black Hole · AlphaVoid II es una red neuronal de política y valor entrenada mediante self-play para jugar al juego de tablero Black Hole, diseñado por Walter Joris sobre un tablero de seis filas. No es un modelo de lenguaje: se trata de un artefacto de pesos específico para un dominio de juego concreto, publicado por Brigham Brown (usuario `brighamb`) bajo licencia CC BY 4.0. Su función es servir como oponente neuronal dentro de un motor de búsqueda Monte Carlo Tree Search (MCTS) con máscara de movimientos legales.

La arquitectura es una red residual pequeña de cuatro bloques con 48 canales de tronco, denominada `res4x48-v8-o2`, con 28 planos de entrada y 192.778 parámetros totales. La cabeza de política puntúa las 21 celdas del tablero y la cabeza de valor estima el resultado de la partida. Esta entrega corresponde a la generación 30 de la ejecución `r4`, arrancada desde datos de self-play anteriores y refinada con su propio self-play.

Su relevancia es acotada pero clara: es un ejemplo compacto y reproducible de entrenamiento por refuerzo con self-play aplicado a un juego de tablero poco común, con pesos en un formato propio (`.bhn`) y un pipeline de entrenamiento abierto en GitHub. No debe confundirse con un modelo fundacional ni usarse fuera del juego para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual convolucional `res4x48-v8-o2` (4 bloques, 48 canales de tronco, 28 planos de entrada) |
| Parametros totales | 192.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de 28 planos del tablero) |
| Tipos de cuantizacion | no disponible (pesos en float32 little-endian) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.bhn` (BHN1, tensores float32 little-endian) |

## Arquitectura y entrenamiento

La red es un transformer residual convolucional de cuatro bloques con 48 canales de tronco que recibe 28 planos de entrada representando el estado del tablero de Black Hole de seis filas. Dispone de dos cabezas: una de política que produce puntuaciones sobre las 21 celdas del tablero y otra de valor que estima el resultado de la partida. La política debe combinarse con una máscara de movimientos legales y usarse dentro de MCTS; el oponente del navegador emplea MCTS neuronal con un umbral de solucionador exacto de una celda vacía.

El entrenamiento se basa en self-play: la generación 30 de la ejecución `r4` se inicializó a partir de datos de self-play anteriores y se refinó con su propio self-play. La model card documenta comandos para ejecutar una partida de self-play (`go run ./cmd/selfplay` con `-sims 16 -k 1 -tanh -vscale 2`) y para continuar el entrenamiento (`--init ... --arch res4x48-v8-o2 --vscale 2 --k 1`). El estado del optimizador y los datos de replay de la ejecución original son artefactos separados y no se incluyen en este repositorio.

## Capacidades

- Evaluación de posiciones del juego Black Hole de seis filas mediante la cabeza de valor.
- Puntuación de las 21 celdas del tablero mediante la cabeza de política, previa aplicación de la máscara de movimientos legales.
- Integración con Monte Carlo Tree Search para selección de jugadas.
- Soporte de solucionador exacto cuando queda una única celda vacía (umbral documentado).
- Punto de partida para continuar entrenamiento (warm start) con el script `alphahole.py`.
- Ejecución de partidas de self-play para generar datos de entrenamiento.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un modelo específico de juego.

## Casos de uso

- Oponente en la web: el modelo se usa como rival neuronal en el navegador a través de MCTS con máscara de movimientos legales, tal como se describe en la model card.
- Investigación en RL con self-play: sirve como caso de estudio reproducible de un pipeline de entrenamiento por refuerzo con arquitectura residual pequeña y formato de pesos propio.
- Benchmark de motores MCTS: permite comparar configuraciones de búsqueda (número de simulaciones, parámetro `k`, `vscale`) sobre una red fija de 192.778 parámetros.
- Generación de datos de entrenamiento: mediante el comando de self-play se producen ficheros `.jsonl` para alimentar nuevas generaciones.
- Warm start de nuevas ejecuciones: los pesos se pueden cargar con `--init` para iniciar una ejecución de entrenamiento desde la generación 30.
- Docencia y divulgación: ejemplo compacto de red política-valor para un juego de tablero, útil para explicar MCTS neuronal sin la complejidad de modelos grandes.
- Pruebas de integración del motor: verificación del flujo de descarga de pesos, carga en Go y ejecución de partidas con presupuesto de búsqueda reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo tiene 192.778 parámetros en float32, por lo que el peso de los pesos es del orden de unos 0,77 MB; cabe holgadamente en cualquier GPU consumer y en CPU.
- No se especifican GPU recomendadas en la información disponible; dada la escala, cualquier GPU moderna es suficiente y la CPU es viable.
- VRAM estimada para inferencia: inferior a 1 GB incluyendo buffers de MCTS; no se proporcionan cifras oficiales.
- Opciones de despliegue: el repositorio de entrenamiento incluye un motor en Go (`black-hole-go`) y scripts en Python (`black-hole-py/scripts/alphahole.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato `.bhn`.
- Latencia y throughput: no disponibles; dependen del número de simulaciones MCTS (`-sims`) y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Black Hole · AlphaVoid II | 192.778 | no aplica | no disponible | CC BY 4.0 | Hugging Face, 0 descargas |
| Otros motores de Black Hole | no disponible | no aplica | no disponible | no disponible | no disponible |
| Redes políticas-valor para juegos de tablero (familia AlphaZero) | variable (millones a decenas de millones) | no aplica | no disponible | variable | pública en diversos repositorios |

No se dispone de datos de benchmarks ni de alternativas directamente comparables en la información proporcionada; la comparativa anterior es meramente cualitativa.

## Limitaciones y advertencias

- Modelo específico del juego Black Hole de seis filas: los pesos no son transferibles a otras variantes ni a otras tareas.
- No es un modelo de lenguaje: no genera texto, no soporta instrucciones ni diálogo.
- La política requiere aplicar la máscara de movimientos legales; usarla sin ella produce salidas inválidas.
- El formato `.bhn` es propietario del proyecto; no es compatible con safetensors, GGUF ni otros formatos estándar.
- No se incluyen el estado del optimizador ni los datos de replay de la ejecución original, lo que limita la reproducibilidad exacta del entrenamiento.
- Riesgo de alucinación no aplica; en su lugar, el riesgo es una evaluación de posición sesgada por el self-play y por el tamaño reducido de la red.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia CC BY 4.0: permite uso comercial con atribución; se sugiere el crédito "Black Hole AlphaVoid II weights by Brigham Brown, CC BY 4.0".
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/brighamb/black-hole-alphavoid-ii
- Jugar a Black Hole: https://playblackhole.com/
- Reglas del juego: https://playblackhole.com/#/rules
- Notas de entrenamiento y evaluación: https://github.com/brigham/blackholetraining/blob/db80b0827015c0147a6fff0f18d04398e1d4ed50/black-hole-py/ALPHAHOLE_PLAN.md
- Repositorio de código fuente: https://github.com/brigham/blackholetraining
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
