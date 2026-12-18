# agostbiro/bdh-sudoku

## Resumen

BDH Sudoku es un modelo neuronal especializado en la resolución de sudokus 9x9, desarrollado por agostbiro como proyecto independiente y no afiliado a Pathway. Utiliza la arquitectura Dragon Hatchling (BDH-GPU) descrita en el paper "The Dragon Hatchling" (arXiv:2509.26507), adaptada a un problema de razonamiento iterativo sobre una cuadrícula de 81 celdas. Cada celda del sudoku se trata como un token y el modelo aplica pasos iterativos de atención sin máscara causal hasta converger en una solución.

Con 6.317.056 parámetros, 4 cabezas de atención, 8.192 neuronas y vectores de 256 dimensiones, el modelo alcanza un 98,26% de acierto en el conjunto de test completo del dataset `sapientinc/sudoku-extreme` (415.427 de 422.786 puzzles) y un 98,34% en su conjunto de confirmación, evaluado con 4.096 pasadas de capa. Es relevante como ejemplo de aplicación de arquitecturas BDH a tareas de razonamiento estructurado con estado mínimo entre pasos, y como referencia reproducible con código, pesos y ajustes de entrenamiento publicados.

El modelo se entrenó en una única GPU NVIDIA GeForce RTX 5070 Ti durante 125.000 actualizaciones, lo que demuestra que la arquitectura es viable en hardware de consumo para este tipo de tareas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dragon Hatchling (BDH-GPU), transformer sin máscara causal con pesos compartidos entre capas |
| Parametros totales | 6.317.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 81 tokens (una celda por token, todas las celdas se atienden entre sí) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en bf16) |
| Idiomas soportados | no disponible (tarea numérica, no lingüística) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (`official.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BDH-GPU del paper de Pathway, aunque no es el modelo exacto del paper. Cada uno de los 81 dígitos de un sudoku es un token y cada celda atiende a todas las demás, sin máscara causal. El modelo no mantiene estado entre tokens: entre pasos conserva únicamente el vector actual y el primer vector de cada celda. Cada vector de celda tiene 256 valores, con 4 cabezas y 8.192 neuronas. Un paso utiliza 2 capas que comparten los mismos pesos; al final de cada paso se suman los vectores iniciales y se normaliza la suma. Una pasada de capa equivale a un uso de una capa, de modo que 4.096 pasadas de capa corresponden a 2.048 pasos.

El entrenamiento usó `train.csv` de `sapientinc/sudoku-extreme` (revisión `58942f96baeb572ca3127e2a9e9c70f330783d6b`), con 3.831.994 puzzles divididos por cuadrícula de solución en 3.743.828 de entrenamiento, 41.356 de selección y 41.704 de confirmación. Se probaron tres configuraciones de 1, 2 y 4 capas por paso con 62.500 actualizaciones cada una; la de 2 capas obtuvo la mejor puntuación en selección y se continuó desde su checkpoint en la actualización 50.000 hasta la 125.000. El optimizador fue AdamW (betas 0,9 y 0,999, weight decay 0,1, límite de norma de gradiente 1,0), con tasa de aprendizaje 0,001 que crece linealmente durante 1.000 actualizaciones, se mantiene hasta la 100.000 y decae linealmente hasta 0,0001. Se aplicó EMA con decaimiento `min(0.999, (1 + t) / (10 + t))`. La pérdida suma la entropía cruzada de las 81 celdas tras 16 pasos con gradiente, precedidos de un número aleatorio de pasos entre 0 y 16 sin gradiente; el gradiente retrocede como máximo 8 pasos. Cada uso de un puzzle aplica una simetría aleatoria de sudoku, con autocast bf16 y dropout 0.

## Capacidades

- Resolución de sudokus 9x9 completos: devuelve un dígito para cada una de las 81 celdas, incluidas las que ya tenían pista.
- Razonamiento iterativo: el número de pasos de inferencia es configurable (por defecto 2.048 pasos, equivalente a 4.096 pasadas de capa), y más pasadas mejoran la tasa de acierto en puzzles no resueltos.
- Procesamiento de cuadrículas completas sin máscara causal: todas las celdas se atienden mutuamente en cada paso.
- No soporta tool calling, function calling, agentes, ni capacidades multilingües o de visión: es un modelo específico de sudoku.
- No dispone de modo de razonamiento explícito con etiquetas think ni de otras capacidades generales de lenguaje.

## Casos de uso

- Resolución automática de sudokus en aplicaciones de ocio: el modelo puede integrarse en una app o web de pasatiempos para resolver cualquier tablero 9x9 en una sola llamada de inferencia con 2.048 pasos, devolviendo la cuadrícula completa.
- Generación y verificación de puzzles en pipelines de datos: dado que el modelo produce una solución completa, puede usarse para validar la unicidad o consistencia de puzzles generados sintéticamente en conjuntos de datos de entrenamiento.
- Investigación en arquitecturas BDH: el repositorio oficial incluye código, ajustes de entrenamiento y notebooks, por lo que sirve como banco de pruebas reproducible para estudiar el comportamiento de BDH-GPU en tareas de razonamiento estructurado.
- Evaluación de robustez ante simetrías: el modelo permite medir cómo cambia la respuesta ante transformaciones del tablero (intercambio de dígitos, transposición, reordenación de filas), útil para estudiar invariancia en modelos de razonamiento.
- Benchmark de referencia para modelos de razonamiento: con un 98,26% en el test del dataset, puede utilizarse como línea base al comparar arquitecturas alternativas en la misma tarea.
- Docencia y divulgación: el tamaño reducido (6,3 millones de parámetros) y el entrenamiento en una RTX 5070 Ti lo hacen adecuado para explicar conceptos de atención sin máscara causal, pesos compartidos y decodificación iterativa en cursos de machine learning.
- Análisis de errores en producción: el repositorio incluye análisis de errores y curvas de puntuación, lo que facilita estudiar los modos de fallo (el 100% de las respuestas incorrectas en el conjunto de confirmación rompe alguna regla de sudoku).

## Benchmarks y rendimiento

| Conjunto | Puzzles resueltos | Porcentaje |
|---|---|---|
| `test.csv` del dataset (todos los puzzles) | 415.427 de 422.786 | 98,26% |
| Conjunto de confirmación (puzzles aleatorios) | 39.287 de 39.949 | 98,34% (margen del 95%: 98,06% a 98,60%) |

Todos los scores usan los pesos promediados por EMA, bf16 en GPU y 4.096 pasadas de capa. Una respuesta solo cuenta como correcta si los 81 dígitos son correctos. Ninguna cuadrícula de solución de `test.csv` está en el conjunto de entrenamiento. En el conjunto de confirmación, las 662 respuestas incorrectas rompen alguna regla de sudoku. Con 8.192 pasadas de capa, el modelo resolvió 142 de los 637 puzzles aleatorios del conjunto de selección que no resolvía con 4.096 pasadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6,3 millones de parámetros en bf16, el peso del modelo ocupa aproximadamente 12,6 MB, por lo que la VRAM necesaria es mínima y está dominada por el estado de las 81 celdas y los búferes de atención.
- GPU recomendadas: cualquier GPU con soporte de bf16; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con bf16 (RTX 30/40/50, entre otras).
- Opciones de despliegue: el paquete `bdh_sudoku` del repositorio de GitHub con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El ejemplo de la model card usa 2.048 pasos con `torch.autocast` en bf16 sobre GPU.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El modelo es una adaptación específica de BDH-GPU del paper "The Dragon Hatchling" (arXiv:2509.26507) a sudoku, y no se proporcionan resultados de otros modelos en la misma tarea.

## Limitaciones y advertencias

- El modelo solo se ha probado en puzzles 9x9 del dataset `sapientinc/sudoku-extreme`; no hay evidencia de generalización a otros tamaños o variantes.
- El modelo devuelve un dígito para cada una de las 81 celdas, incluidas las que ya tenían pista, por lo que hay que verificar que las pistas se respetan en la salida.
- El resultado de algunos puzzles depende de su forma: al reevaluar 39.638 puzzles aleatorios del conjunto de selección con una nueva simetría, 317 pasaron de incorrectos a resueltos y 286 de resueltos a incorrectos (el total cambió de 39.001 a 39.032). Un modelo totalmente consistente daría el mismo resultado para ambas formas.
- Todos los resultados provienen de una única ejecución de entrenamiento con una sola semilla, por lo que no hay estimación de varianza entre semillas.
- En el conjunto de confirmación, todas las respuestas incorrectas (662) rompen alguna regla de sudoku, lo que indica que los fallos son detectables mediante validación.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar los términos exactos antes de integrarlo en productos.
- El proyecto es independiente y no está afiliado a Pathway; la arquitectura BDH-GPU subyacente procede del paper de Pathway.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agostbiro/bdh-sudoku
- Repositorio del proyecto en GitHub: https://github.com/agostbiro/bdh-sudoku
- Paper "The Dragon Hatchling": https://arxiv.org/abs/2509.26507
- Dataset `sapientinc/sudoku-extreme`: https://huggingface.co/datasets/sapientinc/sudoku-extreme
