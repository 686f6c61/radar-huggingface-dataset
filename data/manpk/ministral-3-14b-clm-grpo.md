# manpk/Ministral-3-14B-CLM-GRPO

## Resumen

Ministral-3-14B-CLM-GRPO es un ajuste fino completo del modelo mistralai/Ministral-3-14B-Instruct-2512-BF16, publicado por el usuario manpk en Hugging Face. El entrenamiento aplica GRPO (Group Relative Policy Optimization) con pérdida DAPO sobre un conjunto de puzles de un solo jugador de TextArena 0.7.4, en concreto Sudoku y Frozen Lake, con el objetivo de que el modelo aprenda a gestionar su propio contexto de trabajo mediante herramientas. El modelo juega a través de una herramienta `make_move` y puede editar su fichero de contexto de trabajo (`context.md`) mediante una herramienta `run_python`.

La relevancia del modelo es fundamentalmente investigadora: explora la capacidad de un LLM de administrar su ventana de contexto de forma activa durante tareas multi-turno de razonamiento extendido. Los resultados son mixtos: mejora notablemente en Frozen Lake (del 44 % al 85 % de tableros resueltos) pero degrada el rendimiento en Sudoku (del 1 % al 0 %), por lo que el propio autor lo describe como un artefacto de investigación y no como una mejora general del modelo base.

El checkpoint exporta únicamente los pesos tras el paso 50 del optimizador, sin estado del optimizador. El tamaño del repositorio es de 27,9 GB y el modelo cuenta con 13.945.031.680 parámetros. La licencia es Apache 2.0 y la arquitectura subyacente es Mistral 3 (transformer denso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral 3) |
| Parametros totales | 13.945.031.680 (~14B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (ventana usada en entrenamiento y evaluación) |
| Tipos de cuantizacion | No disponible (repo en safetensors BF16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-14B-Instruct-2512-BF16, un transformer denso de Mistral AI con aproximadamente 14 000 millones de parámetros. Sobre esa base se realiza un ajuste fino completo (full fine-tune) con GRPO y pérdida DAPO, con recompensas escaladas por lote y descarte de grupos con recompensas empatadas. La configuración de entrenamiento usa 8 intentos por tablero, 6 tableros por paso (8 en los pasos 1 a 3), un máximo de 50 turnos y una ventana de 8.192 tokens. La tasa de aprendizaje es de 5e-7 con decaimiento lineal y sin warmup en los pasos 1 a 20, y luego se reduce a la mitad (2e-7 en el paso 21) para los pasos 21 a 50.

El linaje de entrenamiento es por fases: los pasos 1 a 3 se entrenan en Sudoku, Minesweeper, Lights Out y Frozen Lake; los pasos 4 a 20 en los mismos cuatro juegos con una función de recompensa distinta; y los pasos 21 a 50 únicamente en Sudoku (`Sudoku-v0-easy`) y Frozen Lake (`FrozenLake-v0`). La recompensa en la fase final otorga +0,02 por movimiento válido (hasta el número de movimientos necesarios para resolver), 1 por tablero resuelto, 0 por partida perdida tras dos movimientos inválidos consecutivos, la mitad de la completitud del tablero por otra derrota o por agotar turnos, y −0,5 por abandonar antes de terminar o por exceder la ventana de contexto. La innovación técnica destacable es el uso de una herramienta `run_python` que permite al modelo editar su propio `context.md`, es decir, gestionar activamente su memoria de trabajo durante la partida.

## Capacidades

- Generación de texto y razonamiento multi-turno en tareas de puzles (Sudoku, Frozen Lake, Minesweeper, Lights Out).
- Tool calling: invoca `make_move` para realizar jugadas y `run_python` para ejecutar código y editar su contexto de trabajo.
- Gestión autónoma de contexto: puede reescribir su `context.md` para compactar o reorganizar información durante episodios largos.
- Razonamiento de varios pasos con hasta 50 turnos por episodio dentro de una ventana de 8.192 tokens.
- Capacidades heredadas del modelo base Ministral-3-14B-Instruct (generación, instrucciones, código), aunque el ajuste está orientado a puzles y no se documentan evaluaciones generales.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Investigación en gestión de contexto: estudiar cómo un LLM decide cuándo y cómo compactar su memoria de trabajo en tareas de razonamiento extendido, usando el `context.md` editable como objeto de análisis.
- Experimentos de RL con verificación programática: servir como referencia reproducible de un pipeline GRPO+DAPO sobre entornos TextArena con recompensas por movimiento válido y resolución de tablero.
- Evaluación de agentes en entornos de puzles: comparar la política aprendida frente al modelo base en Sudoku y Frozen Lake bajo las mismas condiciones de muestreo (temperatura 0,7, top-p 0,95).
- Estudio de fallos en tool calling: analizar por qué el modelo pierde partidas de Sudoku por dos movimientos inválidos consecutivos y cómo varía con el contexto disponible.
- Base para ajustes posteriores: punto de partida para fine-tunes sobre otros entornos TextArena o para experimentos de currículo de entrenamiento (fases de juegos).
- Docencia y divulgación: ejemplo práctico de cómo el RL con recompensas escasas y herramientas puede mejorar unas tareas y degradar otras en el mismo checkpoint.

## Benchmarks y rendimiento

Evaluación held-out con 38 tableros de Sudoku y 38 de Frozen Lake no vistos en entrenamiento, 4 intentos por tablero, muestreo con temperatura 0,7, top-p 0,95 y ventana de 8.192 tokens. Comparación modelo base → este modelo:

| Metrica | Base | CLM-GRPO |
|---|---|---|
| Tableros resueltos (ambos juegos) | 23 % | 42 % |
| Frozen Lake resuelto | 44 % | 85 % |
| Sudoku resuelto | 1 % | 0 % |
| Partidas de Sudoku sin contexto (agotado) | 130 de 152 | 0 de 152 |
| Partidas de Sudoku que editaron `context.md` tras el recordatorio | 9 de 140 | 11 de 14 |

Durante el entrenamiento, Frozen Lake se resolvió en torno al 79 % en los pasos 21 a 50, y el modelo no resolvió ninguno de los 184 tableros de Sudoku en los pasos 41 a 48. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 28 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 40 GB para contextos de 8.192 tokens.
- Cuantización a 8 bits: en torno a 14-16 GB de VRAM; a 4 bits: en torno a 8-10 GB (cuantizaciones no publicadas por el autor, habría que generarlas).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para BF16 sin cuantizar; RTX 4090 (24 GB) solo con cuantización 8 bits o inferior y contexto reducido.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) únicamente con cuantización agresiva y ventanas de contexto moderadas.
- Opciones de despliegue: vLLM, TGI o transformers para BF16; llama.cpp/Ollama requerirían convertir los pesos a GGUF (no publicado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-14B-CLM-GRPO | ~14B | 8.192 | RL (GRPO) sobre puzles con gestión de contexto | Apache 2.0 | Hugging Face |
| Ministral-3-14B-Instruct-2512 (base) | ~14B | No disponible en la información | Instrucción general | Apache 2.0 | Hugging Face |
| Otros ajustes GRPO sobre TextArena | No disponible | No disponible | RL sobre entornos de juego | No disponible | No disponible |

La comparación con alternativas de la misma categoría (ajustes RL sobre puzles con tool calling) no está documentada en la información proporcionada; el único punto de referencia cuantitativo es el modelo base.

## Limitaciones y advertencias

- El propio autor lo describe como artefacto de investigación, no como mejora general sobre el modelo base.
- Degrada el rendimiento en Sudoku: 0 % de tableros resueltos frente al 1 % del base, con todas las partidas perdidas por dos movimientos inválidos consecutivos.
- El ajuste está especializado en Sudoku y Frozen Lake; el comportamiento en otras tareas no está evaluado.
- Riesgo de alucinación y de tool calling incorrecto no cuantificado fuera de los entornos de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no documentados; el entrenamiento se realizó sobre puzles, presumiblemente en inglés.
- Licencia Apache 2.0 permite uso comercial, pero el checkpoint no está validado para producción.
- Solo se exportan los pesos tras el paso 50; no se incluye estado del optimizador, lo que limita reanudar el entrenamiento.
- La ventana de contexto usada es de 8.192 tokens; episodios más largos pueden provocar fallos no caracterizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manpk/Ministral-3-14B-CLM-GRPO
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/manpk/TextArena-Puzzles-GRPO
- Writeup del autor (LLMs Managing Their Own Context): https://huggingface.co/spaces/manpk/clm-puzzle-training
