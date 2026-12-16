# brasszero/brasszero-ppo

## Resumen

BrassZero PPO es un conjunto de redes de política entrenadas mediante aprendizaje por refuerzo (PPO) con self-play para el juego de mesa Brass: Birmingham en su modalidad de cuatro jugadores. Lo desarrolla el proyecto de investigación BrassZero, y el repositorio publica 16 checkpoints seleccionados de una única línea de entrenamiento, desde la actualización 0 hasta la 4097.

No es un modelo de lenguaje: se trata de un agente de decisión con una arquitectura de encoder de grafo sobre el tablero y memoria recurrente de eventos públicos, con 390.342 parámetros en total. Su relevancia radica en que documenta de forma abierta una línea de entrenamiento completa de RL multiagente en un juego de información imperfecta, con estudios de estabilidad y comparativas entre checkpoints, lo que lo convierte en material útil para investigar self-play, ligas de oponentes congelados y degradación del rendimiento durante el entrenamiento.

El checkpoint recomendado por el proyecto es `update-0788`; el más reciente es `update-4097`, cuya fuerza de juego no ha sido evaluada. La fuerza frente a jugadores humanos no se ha medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de grafo sobre el tablero con memoria recurrente de eventos públicos (2 rondas de message passing; `entity_dim` 64, `context_dim` 128, `recurrent_dim` 64) |
| Parametros totales | 390.342 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (memoria recurrente de eventos públicos, sin ventana de tokens) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `policy.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`policy.pt`), acompañado de `manifest.json` y `metadata.json` por carpeta |

## Arquitectura y entrenamiento

La política es una red neuronal de 390.342 parámetros que combina un encoder de grafo sobre el estado del tablero con una memoria recurrente de los eventos públicos de la partida. La política solo observa su propia observación y los eventos públicos, es decir, no tiene acceso a información privada de los demás jugadores. El repositorio contiene 16 checkpoints de una misma línea de entrenamiento, desde la actualización 0 hasta la 4097.

El entrenamiento se realizó con PPO y self-play contra una liga de oponentes congelados. La línea de entrenamiento se divide en tramos: de 0 a 688 corresponde a la "school line" con liga de oponentes congelados; de 689 a 738 es una rama de control; de 739 a 788 combina tratamientos de crítico y recompensa por puntuación (etiquetados internamente como `BC`, que no significa behaviour cloning); de 789 a 1919 continúa la línea de 788 e incluye un estudio de liga entre 794 y 843; de 1920 a 4055 es una continuación adicional; de 4056 a 4071 introduce un crítico separado con ocho partidas por actualización; y de 4072 a 4097 continúa ese candidato. En las actualizaciones 4071 y 4097 la cabeza de valor exportada dentro de la política se conserva por compatibilidad de formato y no es el crítico entrenado por separado, por lo que no debe usarse para búsqueda.

## Capacidades

- Selección de acciones en Brass: Birmingham para cuatro jugadores, con observación parcial y eventos públicos.
- Juego multiagente en entornos de información imperfecta mediante política entrenada con self-play.
- Inferencia en modo `argmax` mediante la herramienta `brass_rl arena` del proyecto BrassZero.
- Evaluación reproducible contra oponentes de referencia (jugador greedy basado en reglas y checkpoints congelados).
- No soporta generación de texto, código, visión, audio, tool calling ni razonamiento multi-paso en el sentido de un modelo de lenguaje.
- No dispone de modo de pensamiento ni de capacidades multilingües.

## Casos de uso

- Investigación en self-play y PPO: el repositorio ofrece 16 checkpoints de una misma línea de entrenamiento, lo que permite estudiar la evolución de la política, el estancamiento y la degradación del rendimiento entre actualizaciones (por ejemplo, la actualización 1919 puntuó por debajo de la 843 en un estudio emparejado).
- Estudio de ligas de oponentes congelados: los checkpoints 688 y 738 se usan como oponentes fijos en estudios posteriores, lo que facilita reproducir experimentos de currículo y de estabilidad.
- Benchmark de agentes en juegos de mesa con información imperfecta: la política recomendada (`update-0788`) sirve como referencia frente a baselines basados en reglas (el jugador greedy) en partidas de cuatro asientos.
- Análisis de arquitecturas con memoria recurrente: al separar encoder de grafo y memoria de eventos públicos, el modelo es útil para comparar representaciones de estado en juegos con historial largo.
- Docencia y divulgación de RL multiagente: la línea de entrenamiento documentada por tramos (school line, rama de control, tratamientos de crítico y recompensa, crítico separado) sirve como ejemplo didáctico de diseño experimental.
- Evaluación de robustez y estabilidad del entrenamiento: el checkpoint 4055 es la fuente del estudio de estabilidad y el 4071 el candidato learner de ese estudio, lo que permite reproducir el análisis.

## Benchmarks y rendimiento

Los datos de evaluación publicados corresponden a estudios separados con repartos propios; el autor advierte de que no deben compararse cifras entre tablas. Una victoria es un primer puesto en solitario tras los desempates nativos. Cada estudio usa una sola ejecución de entrenamiento, por lo que la variación entre ejecuciones no está medida.

Actualización 788, 8 repartos, los 4 asientos:

| Oponentes | Partidas | VP medio | Victorias en solitario |
|---|---:|---:|---:|
| 688 congelado | 32 | 63,06 | 11 |
| Greedy | 32 | 52,28 | 31 |

Frente al 688 congelado, la diferencia de VP medio respecto al control fue de +7,19 (intervalo de confianza pareado del 95 %: -3,34 a +17,22). El intervalo cruza cero, por lo que se trata de una tendencia y no de una victoria establecida.

Actualizaciones 843 y 1919, 16 repartos, los 4 asientos:

| Oponentes | Actualización | Partidas | VP medio | Victorias en solitario | Puesto medio |
|---|---:|---:|---:|---:|---:|
| 3 Greedy | 843 | 64 | 65,88 | 63 | 1,02 |
| 3 Greedy | 1919 | 64 | 51,67 | 61 | no disponible |

No se han publicado resultados de benchmarks frente a jugadores humanos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo tiene 390.342 parámetros, por lo que el tamaño de pesos es del orden de unos pocos megabytes en precisión completa, pero el proyecto no publica cifras de VRAM.
- GPU recomendadas: no disponible; el autor solo indica que la carga se probó en macOS (Intel, CPU, Python 3.9) y que Linux no se ha probado para esta release.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de parámetros, aunque no hay datos publicados de ejecución en GPU.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI. Solo carga con el código de BrassZero y la identidad de motor `engine-sha256-v1:65f8fb9c52a421f6e5fb0da636c15d5fc50749d0db1aaa0439aee4d7230f00a5`, mediante `brass_rl arena` y el cargador propio del proyecto. El cargador rechaza carpetas con archivos adicionales, sumas de comprobación incorrectas o identidad de motor distinta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BrassZero PPO (`update-0788`) | 390.342 | no disponible | 63,06 VP medio y 11 victorias en solitario en 32 partidas frente al 688 congelado; 52,28 VP medio y 31 victorias en 32 partidas frente a Greedy | Apache 2.0 | Hugging Face y GitHub del proyecto |
| Otras alternativas de RL para Brass: Birmingham | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La fuerza frente a jugadores humanos no se ha medido.
- Un número de actualización mayor no implica un modelo más fuerte: la actualización 1919 puntuó por debajo de la 843 en un estudio emparejado, y la fuerza de la 4097 no está evaluada.
- Cada estudio de evaluación usa una única ejecución de entrenamiento, por lo que la variación entre ejecuciones no está medida.
- Las cifras de tablas distintas no son comparables entre sí porque usan repartos propios.
- La diferencia de +7,19 VP medio frente al 688 congelado tiene un intervalo de confianza que cruza cero; no es una victoria establecida.
- En las actualizaciones 4071 y 4097 la cabeza de valor exportada no es el crítico entrenado por separado y no debe usarse para búsqueda.
- Riesgo de seguridad en la carga de pesos: el proyecto fija PyTorch 2.2.2, donde un archivo de pesos manipulado puede ejecutar código aunque se use `torch.load(..., weights_only=True)` (CVE-2025-32434 y CVE-2026-24747). Descargar solo checkpoints de este repositorio o de las releases del proyecto; las sumas de comprobación detectan daños, no autentican al autor.
- El modelo solo carga con el código de BrassZero y la identidad de motor indicada; no es un modelo de `transformers` ni se despliega con servidores de inferencia estándar.
- La carga se probó en macOS (Intel, CPU, Python 3.9); Linux no se ha probado en esta release.
- El repositorio figura con tamaño 0.0 GB, 0 descargas y 0 likes, y no declara idiomas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso, aunque el modelo está orientado a investigación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/brasszero/brasszero-ppo
- Proyecto BrassZero en GitHub: https://github.com/script-amv/brasszero
- Dataset de partidas: https://huggingface.co/datasets/brasszero/brasszero-games
- Listado de checkpoints: https://huggingface.co/brasszero/brasszero-ppo/blob/main/checkpoints.csv
- Checkpoint recomendado: https://huggingface.co/brasszero/brasszero-ppo/tree/main/update-0788
- Aviso CVE-2025-32434: https://github.com/advisories/GHSA-53q9-r3pm-6pq6
- Aviso CVE-2026-24747: https://github.com/advisories/GHSA-63cw-57p8-fm3p
