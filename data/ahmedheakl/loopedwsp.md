# ahmedheakl/LoopedWSP

## Resumen

LoopedWSP (Looped Weight-Space Programming) es un experimento de investigación de MBZUAI que explora la programación directa del espacio de pesos de una red neuronal: en lugar de entrenar un modelo con descenso de gradiente, un LLM (Claude Opus 5.5) escribe a mano los 19.936 pesos de un transformer pequeño para resolver tareas de razonamiento algorítmico como laberintos, sudoku y la Torre de Hanói. El repositorio de Hugging Face, publicado por el autor Ahmed Heakl, distribuye el modelo en formato NumPy y está etiquetado como tarea `other`, no como un modelo de lenguaje generativo convencional.

La innovación clave es el bucle: el transformer consta de un único bloque que se ejecuta repetidamente, de modo que cada pasada avanza un paso en la búsqueda del camino más corto. Así, un laberinto más grande requiere más iteraciones y no más parámetros. Según la model card, el modelo resuelve el 100 % de los laberintos de test de Maze-Hard (30×30, con caminos de más de 110 pasos), donde Claude como solver directo solo alcanzaba el 26 %, y generaliza a laberintos de 60×60 y 100×100 pese a haber sido verificado únicamente hasta 45×45.

Es relevante ahora porque cuestiona la necesidad del entrenamiento por gradiente para ciertas tareas algorítmicas: con una sesión de Claude Code de 39 minutos y un coste aproximado de 19 dólares se obtuvieron los pesos definitivos sin entrenamiento, y una variante con solo 928 pesos también resuelve el 100 % de los test, frente a los ~1.900× más parámetros de modelos entrenados como LDT y EBR. El repositorio en Hugging Face ocupa 0,0 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer) de un solo bloque reutilizado en múltiples pasadas; pesos programados manualmente en el espacio de pesos por un LLM (weight-space programming) |
| Parametros totales | 19.936 (modelo principal de laberintos); variante con 928 pesos descrita en la model card |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: el modelo no consume texto libre, resuelve entradas estructuradas de laberinto) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en formato NumPy, no en cuantizaciones estándar) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | NumPy (según el tag `numpy` del repositorio); no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucle: un único bloque de atención y capas densas que se aplica de forma iterativa. Cada pasada del bucle implementa un paso de búsqueda del camino más corto, de manera que el número de iteraciones escala con la dificultad del problema en lugar del número de parámetros. Los pesos son fijos y programados manualmente; según la model card, no hubo entrenamiento por gradiente: Claude Opus 5.5 determinó los 19.936 pesos en una sesión de Claude Code en 39 minutos, con un coste aproximado de 19 dólares. Los experimentos de la model card indican que, al reiniciar esos pesos a valores aleatorios y entrenarlos con descenso de gradiente sobre los mismos 1.000 laberintos de entrenamiento, todas las ejecuciones obtuvieron un 0 % de acierto en el conjunto de test.

El entrenamiento, por tanto, es nulo en el sentido clásico: no se mencionan dataset de preentrenamiento, RLHF, DPO ni composición de tokens. El único dato de datos asociado al benchmark es el conjunto Maze-Hard de 30×30 (sapientinc/maze-30x30-hard-1k), cuyos caminos más cortos superan los 110 pasos, junto con 1.000 laberintos de entrenamiento empleados en los experimentos de control. La model card afirma que el modelo se verificó solo en laberintos de hasta 45×45 y generalizó a 60×60 y 100×100, y que el mismo enfoque se aplicó a otras ocho tareas (entre ellas sudoku y Torre de Hanói, como indican los tags).

## Capacidades

- Resolución de laberintos de forma algorítmica: encuentra el camino más corto mediante búsqueda iterativa, con 100 % de acierto en el conjunto de test de Maze-Hard (30×30) y generalización a 60×60 y 100×100 según la model card.
- Razonamiento algorítmico de largo horizonte: cada pasada del bucle avanza un paso de la búsqueda, lo que permite encadenar más de 110 pasos sin aumentar el número de parámetros.
- Tareas de búsqueda y planificación estructurada: los tags del repositorio incluyen sudoku y Torre de Hanói, y la model card menciona ocho tareas adicionales en las que se aplicó el enfoque.
- Interpretabilidad: el modelo está pensado explícitamente como objeto de estudio de interpretabilidad, con pesos escritos y auditables.
- No es un modelo de lenguaje: no hay generación de texto, conversación, código, traducción ni capacidades multilingües evidenciadas en la información disponible.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento tipo thinking.

## Casos de uso

- Investigación sobre programación en el espacio de pesos: el modelo sirve como artefacto de estudio reproducible para analizar cómo un LLM puede fijar pesos manualmente sin descenso de gradiente, partiendo de los 19.936 pesos publicados.
- Evaluación de técnicas de razonamiento algorítmico: el modelo permite comparar el rendimiento de un transformer en bucle frente a modelos entrenados como LDT y EBR en el benchmark Maze-Hard, con los resultados de la model card como referencia.
- Demostración interactiva de búsqueda de caminos: los demos HTML de laberintos y Torre de Hanói en el sitio del proyecto muestran el funcionamiento paso a paso, útil para docencia y divulgación sobre transformers iterativos.
- Estudio de generalización fuera de distribución: los experimentos a 60×60 y 100×100 ofrecen un caso controlado para investigar cómo cambia la longitud del cómputo con el tamaño del problema.
- Diseño de arquitecturas con bucle: los pesos del bloque único sirven de inspiración para experimentos sobre transformers recurrentes o de profundidad adaptativa en tareas de planificación.
- Reproducción de experimentos de control: los datos sobre el fracaso del descenso de gradiente al reiniciar los pesos son un punto de partida para estudiar la optimización en tareas algorítmicas.

## Benchmarks y rendimiento

| Modelo | Tarea | Resultado (según model card) |
|---|---|---|
| LoopedWSP (19.936 pesos) | Maze-Hard 30×30 (conjunto de test) | 100 % de laberintos resueltos |
| LoopedWSP (928 pesos, variante descrita) | Maze-Hard 30×30 | 100 % de laberintos resueltos |
| LoopedWSP (19.936 pesos) | Laberintos 60×60 y 100×100 | 100 % de laberintos resueltos |
| Claude Opus 5.5 (resolviendo el laberinto directamente) | Maze-Hard 30×30 | 26 % de laberintos resueltos |
| Transformer con pesos reiniciados y entrenado con descenso de gradiente (1.000 laberintos) | Maze-Hard 30×30 | 0 % de laberintos resueltos |
| LDT y EBR (modelos entrenados) | Maze-Hard | Uso de ~1.900× más parámetros; el porcentaje de acierto no se detalla en la model card para estos modelos |
| LoopedWSP | Otras ocho tareas (sudoku, Torre de Hanói, etc.) | Resultados no detallados en la información disponible |

No se han publicado resultados de benchmarks en la información disponible más allá de los datos de la model card citados arriba; no hay cifras de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 19.936 parámetros y pesos NumPy, el modelo ocupa kilovatios de memoria despreciables (del orden de decenas de kilobytes en precisión estándar), aunque la model card no cuantifica el uso de memoria.
- GPU recomendadas: no se especifica ninguna; por tamaño, el modelo es ejecutable en CPU y en cualquier GPU, incluidos portátiles y tarjetas de gama baja.
- Cabe en consumer GPU: sí, en cualquier GPU consumer, y previsiblemente también en CPU sin aceleración dedicada, dado el tamaño de los pesos.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; los pesos se distribuyen en formato NumPy, lo que apunta a una ejecución mediante código propio (el repositorio de GitHub y los demos del proyecto).
- Latencia y throughput: no disponibles; el coste temporal depende del número de iteraciones del bucle, que aumenta con el tamaño del laberinto.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Rendimiento en Maze-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LoopedWSP | Transformer en bucle con pesos programados a mano por un LLM | 19.936 (variante de 928) | no disponible | 100 % en test 30×30; 100 % en 60×60 y 100×100 | MIT | Hugging Face, GitHub y demos HTML |
| LDT | Modelo entrenado para tareas de laberinto | ~1.900× más que LoopedWSP según la model card | no disponible | no disponible | no disponible | no disponible |
| EBR | Modelo entrenado para tareas de laberinto | ~1.900× más que LoopedWSP según la model card | no disponible | no disponible | no disponible | no disponible |
| Claude Opus 5.5 (como solver directo) | LLM general resolviendo el laberinto en texto | no disponible | no disponible | 26 % en test 30×30 | propietaria | API de Anthropic |

No se dispone de datos de benchmarks, licencias ni parámetros detallados de LDT y EBR más allá de la mención comparativa de la model card.

## Limitaciones y advertencias

- El modelo no es de propósito general: está diseñado para tareas algorítmicas concretas (laberintos, sudoku, Torre de Hanói) y no tiene capacidades de generación de texto, diálogo ni multilingüismo evidenciadas.
- La generalización a 60×60 y 100×100 es un resultado declarado en la model card, pero el modelo se verificó solo hasta 45×45; no hay datos sobre degradación en tamaños superiores.
- Los pesos fueron producidos por un LLM (Claude Opus 5.5) en una sesión de Claude Code; la reproducibilidad exacta depende del comportamiento de ese sistema externo y de las condiciones de la sesión.
- La model card no detalla el conjunto de las ocho tareas adicionales ni sus resultados, por lo que no puede evaluarse su robustez fuera de los laberintos.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto en el sentido habitual, porque el modelo no opera sobre texto libre; cualquier uso fuera de las tareas previstas carece de validación.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías de rendimiento en producción para otros dominios.
- El repositorio no registra descargas ni "likes" y el tamaño es de 0,0 GB, lo que sugiere un artefacto de investigación sin soporte ni mantenimiento garantizados.
- No se documentan formatos estándar de despliegue (GGUF, safetensors, ONNX), por lo que la integración en plataformas de inferencia convencionales exigiría trabajo adicional.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ahmedheakl/LoopedWSP
- Hugging Face Space: https://huggingface.co/spaces/ahmedheakl/LoopedWSP
- Paper en arXiv: https://arxiv.org/abs/2612.41432
- Blog del proyecto: https://mbzuai-oryx.github.io/LoopedWSP/
- Demo de laberintos: https://mbzuai-oryx.github.io/LoopedWSP/demo/maze.html
- Demo de Torre de Hanói: https://mbzuai-oryx.github.io/LoopedWSP/demo/index.html
- Repositorio en GitHub: https://github.com/mbzuai-oryx/LoopedWSP
- Dataset Maze-Hard: https://huggingface.co/datasets/sapientinc/maze-30x30-hard-1k
- Página de MBZUAI: https://mbzuai.ac.ae/
- Perfiles de autores: https://ahmedheakl.github.io/ , https://python-arch.github.io/ , https://amshaker.github.io/ , https://sites.google.com/view/fahadkhans , https://salman-h-khan.github.io/
- Página de Claude Opus 5.5 en Anthropic: https://www.anthropic.com/claude
