# justadzr/eqr-sudoku-extreme-seeds

## Resumen

EqR Sudoku Extreme Seeds es un conjunto de checkpoints de entrenamiento del modelo EqR aplicado a la resolución de sudokus de dificultad extrema, publicado por el usuario justadzr en Hugging Face. No se trata de un modelo de lenguaje generalista, sino de los pesos resultantes de tres entrenamientos independientes de la receta EqR (del repositorio locuslab/EqR) sobre el conjunto Sudoku-Extreme, con el objetivo de permitir la reproducibilidad y el estudio de la variabilidad entre semillas.

Cada entrenamiento se ejecutó durante 50.000 pasos con un batch global de 768 en una única GPU, manteniendo sin cambios el código y la configuración de los autores originales. Los tres checkpoints alcanzan una precisión exacta de entre el 85,40 % y el 86,97 % en la validación de 10.000 puzzles, según la evaluación del propio entrenador con EMA, tablero tras 16 iteraciones de bucle y ruido de 0,01.

El interés de esta publicación es metodológico: proporciona estados de entrenamiento completos cada 2.500 pasos (incluyendo modelo, optimizadores, estado carry, RNG y EMA) para estudiar la dinámica de entrenamiento de modelos de razonamiento con bucles y memoria, en el marco del artículo "Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering". No debe confundirse con el checkpoint oficial publicado por los autores (locuslab/EqR-model).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de razonamiento con bucles (looped reasoning) y steering basado en memoria, según la receta EqR de locuslab |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE según la informacion) |
| Longitud de contexto | no disponible (entrada: tableros de sudoku; no es un modelo de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen checkpoints en formato .pth de entrenamiento, no pesos cuantizados) |
| Idiomas soportados | no disponible (tarea no linguistica: resolucion de sudokus) |
| Licencia | MIT |
| Formato de pesos | .pth (estados de entrenamiento completos: step, model, optimizers, carry, rng, ema) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la receta EqR para sudoku del repositorio locuslab/EqR (commit 134c754), entrenada con el script `bash scripts/train.sh eqr_sudoku`. Se trata de un modelo de razonamiento iterativo por bucles, en el que el modelo aplica un número fijo de iteraciones (16 en la evaluación reportada) sobre el tablero, con un mecanismo de steering basado en memoria descrito en el artículo asociado. No se dispone de detalles adicionales sobre el número de parámetros ni la composición exacta de la arquitectura en la información proporcionada.

El entrenamiento se realizó durante 50.000 pasos con batch global de 768, una sola GPU por ejecución (L40 o A100-SXM4-40GB según la semilla) y los ficheros de entrenamiento publicados por los autores. Se usaron tres semillas de entrenador: 2077, 2177 y 2277. El repositorio incluye estados completos cada 2.500 pasos, lo que permite reanudar el entrenamiento o analizar la evolución del modelo. La evaluación usa EMA, ruido de 0,01 y el tablero tras 16 bucles, sobre 10.000 puzzles de validación del dataset justadzr/sudoku-maze-validation-splits.

## Capacidades

- Resolución de sudokus de dificultad extrema mediante razonamiento iterativo por bucles.
- Evaluación determinista con EMA y número fijo de iteraciones (16 bucles en la configuración reportada).
- Reanudación exacta del entrenamiento desde cualquier checkpoint (estado completo: modelo, optimizadores, carry, RNG, EMA).
- Reproducibilidad de experimentos con tres semillas independientes.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Estudio de variabilidad entre semillas: comparar los tres entrenamientos (2077, 2177, 2277) para cuantificar la dispersión en precisión exacta (85,40 %–86,97 %) y en dinámica de entrenamiento.
- Reproducción de resultados del artículo: los checkpoints corresponden a los pasos 15.000, 20.000 y 50.000 de la comparativa principal del paper, permitiendo verificar sus cifras.
- Análisis de curvas de aprendizaje: los estados cada 2.500 pasos permiten trazar la evolución de la precisión y de las métricas internas a lo largo del entrenamiento.
- Reanudación y fine-tuning: al incluir optimizadores y estado RNG, se puede continuar el entrenamiento desde cualquier paso sin perder la trayectoria original.
- Investigación sobre razonamiento iterativo: estudiar cómo el número de bucles y el steering basado en memoria afectan a la resolución de puzzles.
- Benchmarking de recetas alternativas: usar estos checkpoints como línea base EqR frente a otras arquitecturas de resolución de sudoku.
- Auditoría de reproducibilidad: los ficheros SHA256SUMS permiten verificar la integridad de cada checkpoint descargado.

## Benchmarks y rendimiento

| Semilla | GPU | Precisión exacta (paso 50.000, EMA, 16 bucles, ruido 0,01) |
|---|---|---|
| 2077 | 1 x L40 | 85,83 % |
| 2177 | 1 x A100-SXM4-40GB | 85,40 % |
| 2277 | 1 x L40 | 86,97 % |

Evaluación sobre 10.000 puzzles de validación (justadzr/sudoku-maze-validation-splits). No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks estándar de lenguaje, por no ser aplicables a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del modelo no se especifica; el repo completo ocupa 14,0 GB e incluye múltiples checkpoints y estados de optimizador).
- GPU de entrenamiento utilizadas: NVIDIA L40 y A100-SXM4-40GB (una GPU por ejecución).
- Compatibilidad con GPU de consumo: no confirmada; depende del número de parámetros del modelo, que no se detalla.
- Despliegue: requiere el código de los autores (locuslab/EqR) para cargar los estados mediante su ruta de resume; para evaluación hay que leer `model` y aplicar la sombra `ema` (formato `authors` en su evaluador).
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo son 14,0 GB; conviene descargar solo los checkpoints necesarios.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión sudoku extremo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EqR Sudoku Extreme Seeds (este repo) | no disponible | no aplica | 85,40 %–86,97 % exacto | MIT | Hugging Face (justadzr) |
| EqR-model (autores) | no disponible | no aplica | no disponible en esta informacion | no disponible | Hugging Face (locuslab) |
| Otras recetas de sudoku | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni soporta conversación.
- Los checkpoints son estados de entrenamiento completos, no pesos listos para inferencia directa sin el código de los autores.
- No son los checkpoints oficiales del paper (locuslab/EqR-model); pueden diferir de los resultados publicados por los autores.
- La precisión reportada proviene de la evaluación del propio entrenador, no de una evaluación independiente externa.
- Variabilidad entre semillas de hasta 1,57 puntos porcentuales en precisión exacta; elegir una semilla concreta afecta al resultado.
- El conjunto de validación es específico (justadzr/sudoku-maze-validation-splits); la generalización a otras distribuciones de puzzles no está verificada.
- Sin información sobre sesgos, alucinación o limitaciones lingüísticas por no ser aplicables a esta tarea.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del código y datos originales de locuslab/EqR.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/justadzr/eqr-sudoku-extreme-seeds
- Código de los autores: https://github.com/locuslab/EqR (commit 134c754)
- Checkpoint oficial de los autores: https://huggingface.co/locuslab/EqR-model
- Dataset de validación: https://huggingface.co/datasets/justadzr/sudoku-maze-validation-splits
- Artículo: "Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering" (enlace no disponible en la información proporcionada)
