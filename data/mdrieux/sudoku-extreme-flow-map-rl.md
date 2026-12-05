# mdrieux/sudoku-extreme-flow-map-rl

## Resumen

`sudoku-extreme-flow-map-rl` es una coleccion de checkpoints de investigacion publicados por el usuario mdrieux que acompanan al repositorio de codigo RL-for-discrete-flow-map. No es un modelo de lenguaje: es una red neuronal de 7,5 millones de parametros (transformer de anchura 256 y 6 bloques) entrenada para resolver Sudoku mediante un esquema de *flow map* discreto. El modelo parte de un tablero vacio y rellena las 81 casillas en K llamadas a la red, actualizando todas las celdas simultaneamente en cada llamada y manteniendo fijas las pistas iniciales.

El interes del artefacto es metodologico. El autor compara el entrenamiento supervisado de un flow map con una fase posterior de aprendizaje por refuerzo (RL) cuyo reward es binario (1 si el tablero completo es correcto, 0 en caso contrario), con gradiente propagado a traves de las K llamadas y muestreo de la respuesta solo en la ultima. Los resultados muestran que el RL mejora de forma consistente al flow map preentrenado, mientras que degrada a baselines de transformer autorregresivo y de un solo paso.

El repositorio incluye checkpoints para Sudoku ordinario (9x9, entre 22 y 51 pistas) y para Sudoku-Extreme (el dataset sapientinc/sudoku-extreme), con variantes de 1 a 32 llamadas, varias semillas y un modelo mayor de 22 millones de parametros. Es material de referencia para investigadores que estudien RL sobre modelos generativos discretos, no una libreria lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow map discreto (anchura 256, 6 bloques, actualizacion simultanea de las 81 celdas) |
| Parametros totales | 7.517.708 (modelo de referencia); variante de 22M disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la entrada es un tablero de 81 celdas; el numero de llamadas K actua como presupuesto de computo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red es un transformer de 6 bloques y anchura 256 (7,5M parametros) que implementa un flow map discreto: en cada una de las K llamadas se reevaluan las 81 casillas de forma conjunta y se actualizan, manteniendo fijas las pistas del enunciado. El preentrenamiento se realiza sobre puzzles de Sudoku (50.000 rejillas para el dominio ordinario) y alcanza entre 50.000 y 200.000 pasos segun la variante. La fase de RL usa reward binario sobre el tablero completo, muestreo de cada celda desde el softmax de sus logits en la ultima llamada y retropropagacion a traves de las K llamadas; se emplean 16 puzzles y 16 respuestas por puzzle en cada paso, 5.000 pasos y tasa de aprendizaje 3e-5, comparando la recompensa de cada respuesta con la media de las otras 15 del mismo puzzle.

El autor documenta innovaciones metodologicas concretas: el estudio del efecto del numero de llamadas (1, 4 y 32), la comparacion con baselines de un solo paso y autorregresivo izquierda-a-derecha, y una variante de RL con 1.000.000 de puzzles extra sin soluciones en la que solo se refuerzan las respuestas correctas (sin resta de media). El articulo asociado es arXiv:2606.29150.

## Capacidades

- Resolucion de Sudoku 9x9 con entre 22 y 51 pistas mediante muestreo de casillas a temperatura 0,1.
- Resolucion de Sudoku-Extreme (puzzles de dificultad extrema del dataset sapientinc/sudoku-extreme).
- Control del presupuesto de computo mediante el numero de llamadas K (1, 4 o 32), con mejoras de solve rate al aumentar K.
- Generacion de tableros completos desde cero, no solo completado de celdas vacias.
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades multilingues.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Investigacion en RL sobre modelos generativos discretos: el checkpoint permite reproducir los experimentos de RESULTS.md y comparar el efecto del RL frente al preentrenamiento con el mismo presupuesto de computo.
- Estudio del compromiso entre numero de llamadas y precision: los checkpoints de 1, 4 y 32 llamadas permiten medir como escala el solve rate con el presupuesto de inferencia (por ejemplo, 82,6 a 85,8 en el modelo inicial y 92,0 a 95,0 tras RL).
- Benchmark de referencia para Sudoku-Extreme: los tres checkpoints `rl_seed0`, `rl_seed1` y `rl_seed2` ofrecen una media de test de 29,6 con 4 llamadas y hasta 32,3 con 32 llamadas, util como linea base en publicaciones.
- Analisis de estabilidad entre semillas: las variantes seed0, seed1 y seed2 permiten cuantificar la varianza del RL (por ejemplo, 28,2, 32,3 y 28,3 en test con 32 llamadas).
- Comparacion de arquitecturas de decodificacion: los baselines de un solo paso (60,5) y autorregresivo izquierda-a-derecha (38,4) incluidos en el repo sirven para estudiar el impacto del esquema de generacion.
- Docencia y divulgacion: el modelo de 7,5M parametros y 0,8 GB de repositorio se puede cargar y ejecutar en un portatil para ilustrar flow maps discretos y RL con reward binario.

## Benchmarks y rendimiento

Sudoku ordinario (2.000 puzzles de test, temperatura 0,1):

| Checkpoint | Solve rate, 4 llamadas | Solve rate, 32 llamadas |
|---|---|---|
| `sudoku/start_50k` | 82,6 | 85,8 |
| `sudoku/more_pretraining_70k` | 85,1 | 89,4 |
| `sudoku/more_pretraining_100k` | 87,8 | 90,9 |
| `sudoku/rl_4_calls_seed0` | 92,0 | 95,0 |
| `sudoku/rl_4_calls_seed1` | 92,0 | 94,6 |
| `sudoku/rl_4_calls_seed2` | 92,7 | 95,4 |
| `sudoku/rl_1_call_seed0` | 82,4 | 85,9 |
| `sudoku/22M_rl_seed2` | 97,2 | 98,0 |

Baselines de 7,5M parametros con los mismos datos y 50.000 pasos de preentrenamiento:

| Checkpoint | Score |
|---|---|
| `sudoku/one_call_transformer_start_50k` | 60,5 (1 llamada) |
| `sudoku/one_call_transformer_rl_seed0` | 59,6 (1 llamada) |
| `sudoku/left_to_right_transformer_start_50k` | 38,4 (digito mas probable), 52,8 (mejor de 8 beams) |
| `sudoku/left_to_right_transformer_rl_seed0` | 34,6, 40,0 |

Sudoku-Extreme (1.000 puzzles de test):

| Checkpoint | Validacion, 4 llamadas | Test, 4 llamadas | Validacion, 32 llamadas | Test, 32 llamadas |
|---|---|---|---|---|
| `sudoku-extreme/start_seed0` | 16,4 | 17,5 | 21,8 | 24,2 |
| `sudoku-extreme/start_seed1` | 14,5 | 15,9 | 21,8 | 23,5 |
| `sudoku-extreme/start_seed2` | 15,4 | 14,5 | 21,2 | 22,2 |
| `sudoku-extreme/rl_seed0` | 19,8 | 22,9 | 25,7 | 28,2 |
| `sudoku-extreme/rl_seed1` | 19,7 | 22,9 | 28,6 | 32,3 |
| `sudoku-extreme/rl_seed2` | 21,1 | 21,2 | 27,2 | 28,3 |
| `sudoku-extreme/rl_1M_extra_puzzles_75k_steps` | 32,7 | 34,6 | 45,3 | 46,9 |
| raiz del repositorio | 22,6 | 23,9 | 29,4 | 31,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa para el modelo de 7,5M parametros; el repo completo ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien CPU.
- Cabe en GPU consumer y en portatiles sin GPU dedicada.
- Opciones de despliegue: al ser un modelo de investigacion especifico de Sudoku, no hay integracion documentada con vLLM, llama.cpp, Ollama o TGI; el autor proporciona el codigo en el repositorio RL-for-discrete-flow-map.
- Latencia y throughput: no disponibles de forma oficial; con 7,5M parametros y K llamadas de 81 celdas, la inferencia es del orden de milisegundos en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Solve rate (Sudoku) | Licencia |
|---|---|---|---|---|
| `sudoku/22M_rl_seed2` (este repo) | 22M | Flow map discreto + RL, 4 llamadas | 98,0 (32 llamadas) | no disponible |
| `sudoku/rl_4_calls_seed0` (este repo) | 7,5M | Flow map discreto + RL, 4 llamadas | 95,0 (32 llamadas) | no disponible |
| `one_call_transformer_rl_seed0` (baseline del repo) | 7,5M | Transformer de un solo paso + RL | 59,6 (1 llamada) | no disponible |
| `left_to_right_transformer_rl_seed0` (baseline del repo) | 7,5M | Transformer autorregresivo + RL | 34,6 | no disponible |

No se dispone de comparacion con solvers de Sudoku no neuronales (backtracking, programacion con restricciones) en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio estrictamente limitado a Sudoku 9x9; no es un modelo de proposito general ni un modelo de lenguaje.
- El modelo puede producir tableros incorrectos: el solve rate en Sudoku-Extreme es del 28-32 % con 32 llamadas en las semillas publicadas, y del 46,9 % en la variante con puzzles extra sin soluciones.
- La licencia no esta declarada en la model card ni en los metadatos de Hugging Face; no se puede asumir uso comercial sin consultar al autor.
- Los resultados de la variante `rl_1M_extra_puzzles_75k_steps` corresponden a una sola semilla y a un presupuesto de computo muy superior (unos 2,4 millones de pasos de preentrenamiento equivalentes); el propio autor advierte que no es una comparacion justa.
- El checkpoint de la raiz del repositorio fue sustituido el 30 de noviembre de 2026; conviene fijar la revision concreta para reproducir resultados.
- No hay informacion sobre sesgos, robustez fuera de la distribucion del dataset o comportamiento con tableros mal formados.
- No se documentan cuantizaciones ni formatos alternativos a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/mdrieux/sudoku-extreme-flow-map-rl
- Repositorio de codigo: https://github.com/martindrieux/RL-for-discrete-flow-map
- Resultados detallados: https://github.com/martindrieux/RL-for-discrete-flow-map/blob/main/RESULTS.md
- Dataset de entrenamiento: https://huggingface.co/datasets/sapientinc/sudoku-extreme
- Articulo: arXiv:2606.29150
