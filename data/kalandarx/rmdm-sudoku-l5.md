# kalandarX/rmdm-sudoku-l5

## Resumen

R-MDM Sudoku 9×9 (L=5) es un modelo de difusión enmascarada (masked diffusion) recursiva para resolver puzles de Sudoku 9×9, desarrollado por el usuario kalandarX. Reimplementa la configuración de Sudoku presentada en el artículo "Recursive Scaling in Masked Diffusion Models" (Carballo-Castro et al., arXiv 2606.18022), aplicando un bloque transformer de 6 capas de forma recursiva L=5 veces por cada paso de denoising.

El modelo es deliberadamente pequeno: 10,8 millones de parametros, dimension de modelo d=384 y 6 cabezas de atencion. No es un modelo de lenguaje general sino un solucionador especializado de Sudoku que genera la cuadricula completa partiendo de una version parcialmente enmascarada, mediante un proceso iterativo de eliminacion de ruido (denoising) en T pasos. Su relevancia es fundamentalmente academica y experimental: permite reproducir y estudiar el escalado recursivo en modelos de difusion enmascarada con recursos muy limitados, ya que se entreno en una unica GPU consumer RTX 5060 Ti.

El repositorio incluye el checkpoint (`model.pt`) y el dataset de Sudoku de Shah et al. (2024) sin modificar, con 1.804.463 puzles de entrenamiento y 100.000 de test. El entrenamiento fue corto (20.000 pasos, tamano de lote 64, aproximadamente 0,7 epocas) en comparacion con las 10 epocas del articulo original, pero aun asi alcanza tasas de puzles validos superiores al 98 % con 40 pasos de denoising.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion enmascarada recursiva (6 capas, aplicado L=5 veces por paso de denoising) |
| Parametros totales | 10,8 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de cuadricula 9×9 = 81 celdas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea no linguistica: Sudoku) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.pt` (diccionario con `args` y `model` state_dict, formato PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de difusion enmascarada: durante el entrenamiento se enmascaran aleatoriamente celdas de la cuadricula de Sudoku y la red aprende a predecirlas. La innovacion clave es el escalado recursivo: un unico bloque transformer de 6 capas (d=384, 6 cabezas de atencion) se aplica L=5 veces de forma secuencial dentro de cada paso de denoising, aumentando la profundidad efectiva sin incrementar el numero de parametros. Esta es la hipotesis central del articulo que el modelo reimplementa.

El entrenamiento se realizo durante 20.000 pasos con tamano de lote 64, lo que equivale a aproximadamente 0,7 epocas sobre el dataset de Shah et al. (1.804.463 puzles de entrenamiento), en una unica GPU RTX 5060 Ti. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo especializado en una tarea logica determinista. El dataset de test contiene 100.000 puzles, aunque la evaluacion reportada usa los ultimos 500.

## Capacidades

- Resolucion de puzles de Sudoku 9×9 a partir de una cuadricula parcialmente enmascarada.
- Generacion iterativa mediante denoising con numero de pasos T configurable (1, 5, 10, 20, 40).
- Razonamiento logico restringido al dominio del Sudoku (restricciones de fila, columna y bloque 3×3).
- Escalado recursivo: reutiliza el mismo bloque transformer L=5 veces por paso.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingues, de vision, audio ni generacion de texto libre.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Investigacion sobre difusion enmascarada: sirve como banco de pruebas reproducible para estudiar el efecto del escalado recursivo (L) en la calidad de generacion, comparando directamente con los resultados del articulo de referencia.
- Generacion de datos sinteticos de Sudoku: puede producir cuadriculas resueltas validas que se usen para aumentar datasets de entrenamiento de otros solucionadores o para pruebas de software de validacion.
- Evaluacion de tecnicas de denoising: al exponer el parametro T (pasos de denoising), permite medir el compromiso entre coste computacional y tasa de puzles validos (del 6,4 % con T=1 al 98,2 % con T=40).
- Docencia en modelos generativos: su tamano reducido (10,8 M de parametros, 0,7 GB de repo) permite ejecutarlo y modificarlo en un portatil o en una GPU consumer, ideal para cursos practicos sobre difusion.
- Benchmark de hardware: util para medir latencia y throughput de inferencia de difusion enmascarada en GPUs de gama baja o en CPU.
- Reproduccion de articulos: facilita la verificacion independiente de los resultados de la Tabla 7 del articulo de Carballo-Castro et al., con la salvedad de que el entrenamiento aqui es mucho mas corto.
- Prototipado de solucionadores hibridos: puede integrarse como modulo generativo dentro de pipelines que combinen busqueda clasica (backtracking) con generacion neuronal para comparar enfoques.

## Benchmarks y rendimiento

Los unicos datos publicados son la tasa de puzles validos (Valid Puzzle Rate, %) sobre los ultimos 500 puzles de test, comparada con la Tabla 7 del articulo de referencia:

| Pasos de denoising (T) | 1 | 5 | 10 | 20 | 40 |
|---|---|---|---|---|---|
| Este modelo | 6,4 ± 1,0 | 93,8 ± 1,3 | 95,8 ± 1,6 | 97,2 ± 1,3 | 98,2 ± 1,0 |
| Articulo, Tabla 7 | 21,2 | 93,6 | 97,4 | 96,4 | 98,0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar, ya que el modelo no es un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el checkpoint en precision completa (10,8 M de parametros, ~43 MB en fp32); el repo completo ocupa 0,7 GB principalmente por el dataset incluido.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor lo entreno y evaluo en una RTX 5060 Ti.
- Cabe holgadamente en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en CPU, aunque el autor advierte que una ejecucion en CPU usa numeros aleatorios distintos y puede producir pequenas diferencias en los resultados.
- Opciones de despliegue: el autor proporciona `train.py` y `eval.py` en la carpeta `original-paper/` del repositorio DL_Project en GitHub; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explicita; dependen del numero de pasos de denoising T y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| R-MDM Sudoku L=5 (este) | 10,8 M | Cuadricula 9×9 (81 celdas) | Sudoku | Apache-2.0 | Hugging Face |
| R-MDM del articulo (Carballo-Castro et al.) | no disponible | Cuadricula 9×9 | Sudoku | no disponible | No publicada en la informacion |
| Solucionadores LLM sobre Shah et al. (2024) | no disponible | Secuencia de texto | Sudoku / puzles logicos | no disponible | GitHub kulinshah98/llm-reasoning-logic-puzzles |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria mas alla de la tabla de benchmarks frente al articulo original.

## Limitaciones y advertencias

- Entrenamiento muy corto: solo 20.000 pasos (~0,7 epocas) frente a las 10 epocas del articulo; el rendimiento con T bajo (6,4 % con T=1 frente al 21,2 % del articulo) refleja este deficit.
- Dominio extremadamente estrecho: solo resuelve Sudoku 9×9; no generaliza a otros puzles, texto ni tareas de lenguaje.
- No es un modelo de chat ni de instrucciones: no acepta prompts en lenguaje natural.
- Riesgo de generar cuadriculas invalidas, especialmente con pocos pasos de denoising; la tasa de validez no es del 100 % ni siquiera con T=40.
- Dependencia del codigo externo: la evaluacion requiere el repositorio DL_Project y la estructura de carpetas `runs/l5/model.pt` y `data/`; no hay API ni pipeline de Hugging Face.
- Resultados medidos en GPU; en CPU pueden variar por diferencias en la generacion de numeros aleatorios.
- Sin datos publicados sobre sesgos, ya que la tarea no implica lenguaje natural, pero el dataset subyacente (Shah et al.) podria introducir sesgos de distribucion en la dificultad de los puzles.
- Licencia Apache-2.0 permite uso comercial, pero el modelo carece de utilidad practica fuera de investigacion y docencia.
- Sin garantias de soporte ni mantenimiento: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kalandarX/rmdm-sudoku-l5
- Articulo de referencia: Carballo-Castro et al., "Recursive Scaling in Masked Diffusion Models", arXiv 2606.18022 (no se dispone de URL directa en la informacion proporcionada)
- Dataset original: Shah et al., "Causal Language Modeling Can Elicit Search and Reasoning Capabilities on Logic Puzzles" (2024), https://github.com/kulinshah98/llm-reasoning-logic-puzzles
- Codigo de entrenamiento y evaluacion: repositorio DL_Project en GitHub, carpeta `original-paper/` (URL no especificada en la model card)
