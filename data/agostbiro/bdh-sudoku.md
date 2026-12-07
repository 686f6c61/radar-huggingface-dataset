# agostbiro/bdh-sudoku

## Resumen

BDH Sudoku es un modelo neuronal especializado en la resolución de sudokus 9x9, desarrollado por agostbiro como proyecto independiente. Emplea las capas del modelo Dragon Hatchling (BDH-GPU) descrito en el paper arXiv:2509.26507 de Pathway, aunque no es la implementación exacta del paper: se trata de una adaptación orientada a una tarea concreta de razonamiento combinatorio. El modelo trata cada una de las 81 celdas del tablero como un token y permite que cada celda atienda a todas las demás, sin máscara causal.

Con 6.317.056 parámetros y vectores de celda de 256 dimensiones, es un modelo muy compacto que alcanza un 98,26% de tableros resueltos correctamente (415.427 de 422.786) en el conjunto de test del dataset, y un 98,34% en su conjunto de confirmación. Su relevancia reside en demostrar que arquitecturas no transformer convencionales (BDH, con estado recurrente limitado entre pasos) pueden resolver tareas de razonamiento estructurado con un coste computacional mínimo: el entrenamiento se realizó en una única GPU de consumo, una NVIDIA GeForce RTX 5070 Ti.

El modelo se publica con licencia CC-BY-4.0 y pesos en formato safetensors, junto con el código de inferencia en el repositorio de GitHub del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BDH (Dragon Hatchling), basada en las capas de BDH-GPU del paper arXiv:2509.26507; sin máscara causal, con estado recurrente limitado entre pasos |
| Parametros totales | 6.317.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 81 tokens (una celda por token; cada celda atiende a todas las demás) |
| Tipos de cuantizacion | no disponible (pesos en bf16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo específico de sudoku, sin capacidades lingüísticas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (`official.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BDH (Dragon Hatchling) en su variante BDH-GPU. Cada uno de los 81 dígitos del tablero se representa como un token y cada celda atiende a todas las demás sin máscara causal, lo que encaja con la naturaleza global del sudoku. El modelo no mantiene estado token a token: entre pasos conserva únicamente el vector actual y el primer vector de cada celda. Cada vector de celda tiene 256 valores, con 4 cabezas de atención y 8.192 neuronas. Un paso aplica 2 capas que comparten pesos; al final del paso se suman los primeros vectores y se normaliza la suma. El número total de parámetros es 6.317.056. Un "layer pass" equivale a un uso de una capa, de modo que 4.096 layer passes corresponden a 2.048 pasos.

El entrenamiento utilizó `train.csv` de `sapientinc/sudoku-extreme` (revisión 58942f96baeb572ca3127e2a9e9c70f330783d6b), con 3.831.994 puzzles divididos por rejilla de solución para evitar fugas entre conjuntos: 3.743.828 para entrenamiento, 41.356 para selección y 41.704 para confirmación. Se entrenaron tres variantes con 1, 2 y 4 capas por paso (62.500 actualizaciones cada una); la de 2 capas obtuvo la mejor puntuación en selección, y el run final partió de su checkpoint en la actualización 50.000 hasta la 125.000, con 256 puzzles por actualización. Se usó AdamW (betas 0,9 y 0,999, weight decay 0,1, límite de norma de gradiente 1,0), tasa de aprendizaje 0,001 con calentamiento lineal de 1.000 actualizaciones, constante hasta la 100.000 y decaimiento lineal hasta 0,0001. Los pesos publicados son la media móvil exponencial (EMA) con decaimiento `min(0.999, (1 + t) / (10 + t))`. La pérdida aplica primero un número aleatorio de pasos sin gradiente (0 a 16) y después 16 pasos con entropía cruzada sobre las 81 celdas, retropropagando como máximo 8 pasos. Cada uso de un puzzle recibe una simetría de sudoku aleatoria nueva. Entrenamiento en bf16 con autocast, sin dropout, en una única RTX 5070 Ti.

## Capacidades

- Resolución de sudokus 9x9 estándar: devuelve un dígito para cada una de las 81 celdas, incluidas las que contienen pistas.
- Razonamiento combinatorio iterativo mediante pasos recurrentes (por defecto 2.048 pasos, equivalentes a 4.096 layer passes).
- Mejora con más cómputo en inferencia: más pasos permiten resolver puzzles que fallan con el presupuesto por defecto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de modelos de lenguaje.
- No tiene capacidades multilingües ni de generación de texto libre.
- No dispone de modo thinking, visión ni audio.
- No es un modelo conversacional ni de propósito general: su única tarea es el sudoku.

## Casos de uso

- Resolución por lotes de sudokus en pipelines de datos: el modelo procesa tableros de 81 caracteres y devuelve la solución completa, adecuado para validar o completar grandes colecciones de puzzles con un coste de cómputo muy bajo.
- Generación de soluciones para entrenamiento de otros modelos: al resolver el 98,26% del test del dataset, puede usarse para etiquetar puzzles y ampliar datasets de razonamiento con verificación posterior.
- Investigación en arquitecturas no transformer: sirve como banco de pruebas reproducible de BDH en una tarea de razonamiento estructurado, con código y ajustes de entrenamiento publicados.
- Estudio de robustez ante simetrías: permite analizar cómo varía la respuesta de un modelo ante transformaciones que no cambian la dificultad del puzzle (intercambio de dígitos, transposición, reordenación de filas).
- Evaluación de estrategias de cómputo adaptativo: dado que más pasos resuelven puzzles adicionales (142 de 637 resueltos al pasar de 4.096 a 8.192 layer passes), es útil para estudiar presupuestos de inferencia variables.
- Docencia y divulgación: modelo pequeño (6,3 M de parámetros) que cabe en una GPU de consumo y permite explicar de forma práctica atención sin máscara causal y recurrencia con estado limitado.
- Verificación de soluciones en aplicaciones de sudoku: puede integrarse como comprobador que genera una solución completa y se contrasta con las reglas del juego.

## Benchmarks y rendimiento

| Conjunto | Puzzles resueltos | Porcentaje |
|---|---|---|
| `test.csv` del dataset (todos los puzzles) | 415.427 de 422.786 | 98,26% |
| Conjunto de confirmación (puzzles aleatorios) | 39.287 de 39.949 | 98,34% (margen del 95%: 98,06% a 98,60%) |

Una respuesta se considera correcta solo si los 81 dígitos son correctos. Todas las puntuaciones usan los pesos promediados, bf16 en GPU y 4.096 layer passes. Ninguna rejilla de solución de `test.csv` está en el conjunto de entrenamiento. El conjunto de confirmación incluye además puzzles de las listas más difíciles del dataset; su puntuación global usa solo los aleatorios. En el conjunto de confirmación, cada una de las 662 respuestas incorrectas rompe una regla del sudoku. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 6,3 M de parámetros en bf16 los pesos ocupan aproximadamente 12,6 MB, por lo que el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU NVIDIA moderna; el entrenamiento se realizó en una RTX 5070 Ti. Para inferencia bastan GPUs de gama baja o incluso CPU, aunque el ejemplo de la model card usa GPU con `torch.autocast` en bf16.
- Cabe en GPU de consumo: sí, en cualquier modelo con soporte de PyTorch, incluida la propia RTX 5070 Ti usada en entrenamiento.
- Opciones de despliegue: el proyecto proporciona el paquete `bdh_sudoku` del repositorio de GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste depende del número de pasos (2.048 por defecto) y de los layer passes (4.096).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de resolución de sudoku ni resultados comparativos con alternativas.

## Limitaciones y advertencias

- Solo se ha probado con puzzles 9x9 del dataset `sapientinc/sudoku-extreme`; no hay evidencia de generalización a otros tamaños o formatos.
- El modelo emite un dígito para cada celda, incluidas las que contienen pistas; no distingue entre celdas dadas y celdas a rellenar.
- En el conjunto de confirmación, todas las respuestas incorrectas (662) rompen una regla del sudoku, lo que indica que los errores son detectables por validación.
- El resultado puede depender de la forma del puzzle: al reescribir 39.638 puzzles de selección con una simetría nueva, 317 pasaron de incorrectos a resueltos y 286 de resueltos a incorrectos, con un cambio neto pequeño (de 39.001 a 39.032). Un modelo plenamente consistente daría el mismo resultado para ambas formas.
- Todos los resultados provienen de un único run de entrenamiento con una sola semilla, por lo que no se documenta variabilidad entre semillas.
- Con el presupuesto por defecto de 4.096 layer passes quedan puzzles sin resolver (637 en selección); aumentar a 8.192 resolvió 142 de ellos, de modo que el rendimiento depende del cómputo asignado.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos exactos antes de integrarlo en producción.
- Es un proyecto independiente no afiliado a Pathway; no debe presentarse como la implementación oficial de BDH-GPU del paper.
- No es un modelo de lenguaje: no genera texto, no conversa y no admite instrucciones en lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agostbiro/bdh-sudoku
- Repositorio del proyecto: https://github.com/agostbiro/bdh-sudoku
- Paper de Dragon Hatchling: https://arxiv.org/abs/2509.26507
- Dataset utilizado: https://huggingface.co/datasets/sapientinc/sudoku-extreme
