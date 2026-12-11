# justadzr/mazefield

## Resumen

MazeField es una colección de puntos de control (checkpoints) de investigación para el modelo EqR (Equivariant Reasoning), entrenado por el autor `justadzr` sobre tareas de resolución de laberintos. A diferencia del enfoque habitual de predecir la ruta completa, MazeField entrena al modelo con cada celda abierta etiquetada por su primer paso hacia el objetivo, usando un vocabulario de nueve tokens (1 muro, 4 meta, 5/6/7/8 arriba/derecha/abajo/izquierda). El repositorio recoge tanto los estados completos de entrenamiento como las recetas de configuración empleadas.

El modelo se apoya en la arquitectura EqR, un transformer recurrente con ciclos de memoria (H-cycles y llamadas z_L) y mecanismo ACT (Adaptive Computation Time) con un máximo de 16 iteraciones. Los checkpoints publicados cubren dos entornos de laberinto (Maze-Hard y Maze-Unique) con distintas anchuras ocultas (42 y 128) y varias semillas, entrenados durante hasta 150.000 pasos sobre una única GPU L40S por ejecución.

La relevancia de este repositorio es fundamentalmente académica: sirve como material reproducible para estudiar cómo los modelos con razonamiento recurrente desarrollan "intuición" sobre el espacio de estados de un laberinto, y complementa los resultados del artículo "Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering". No es un modelo de propósito general ni está pensado para despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EqR (transformer recurrente con H-cycles y llamadas z_L, ACT con máximo 16 iteraciones) |
| Parámetros totales | no disponible (depende de la variante: hidden 42 o hidden 128) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (la tarea es simbólica sobre rejillas de laberinto) |
| Licencia | MIT |
| Formato de pesos | `.pth` (estados completos de entrenamiento con `step`, `model`, `optimizers`, `carry`, `rng`, `ema`); `all_config.yaml`; `SHA256SUMS` |

## Arquitectura y entrenamiento

EqR es un transformer recurrente de una sola capa que itera un estado latente mediante 3 H-cycles y 4 llamadas a z_L por ciclo, con Adaptive Computation Time limitado a 16 iteraciones. MazeField adapta esta arquitectura a una tarea de etiquetado por celda: en lugar de generar la trayectoria, el modelo aprende a asignar a cada celda abierta la dirección del primer paso óptimo hacia la meta. Las variantes publicadas usan anchuras ocultas de 42 (3 cabezas) y 128 (8 cabezas).

El entrenamiento se realizó con lote global de 768, ruido 0,01, EMA 0,999 y hasta 150.000 pasos. La variante Maze-Hard emplea learning rate 1e-3 y weight decay 0,1; la variante Maze-Unique con hidden 128 usa learning rate 1e-4 y weight decay 1,0. Los datos provienen del dataset `justadzr/mazefield-targets`. La variante Maze-Hard requiere un parche propio sobre `locuslab/EqR` (commit 134c754), mientras que las variantes Maze-Unique usan el código original sin modificar. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Resolución simbólica de laberintos mediante etiquetado direccional por celda (norte, sur, este, oeste, muro, meta).
- Razonamiento iterativo con cómputo adaptativo (hasta 16 iteraciones por inferencia).
- Generalización dentro de las distribuciones Maze-Hard y Maze-Unique empleadas en entrenamiento.
- Reproducción de experimentos académicos sobre razonamiento recurrente y steering basado en memoria.
- No soporta tool calling, function calling ni razonamiento multi-paso de propósito general.
- No dispone de capacidades multilingües, de visión ni de audio.
- No incorpora modo de pensamiento explícito ni etiquetas think.

## Casos de uso

- Reproducción de experimentos académicos: cargar los checkpoints `.pth` con el trainer de EqR para replicar los resultados del artículo sobre steering basado en memoria y comparar semillas y anchuras.
- Estudio de razonamiento recurrente: analizar cómo evoluciona la precisión a lo largo de los pasos de entrenamiento (checkpoints cada 5.000 o 10.000 pasos) para trazar curvas de aprendizaje.
- Investigación sobre representaciones internas: inspeccionar los estados `carry` y `ema` para estudiar la dinámica de los ciclos H y las llamadas z_L en tareas espaciales.
- Benchmark de generalización espacial: evaluar la transferencia entre Maze-Hard y Maze-Unique con las distintas variantes (hidden 42 frente a hidden 128).
- Docencia en modelos recurrentes: usar las recetas `all_config.yaml` como ejemplo reproducible de configuración de ACT y EMA en un entorno controlado.
- Comparación de semillas: emplear las tres semillas de Maze-Hard y Maze-Unique para medir varianza en el entrenamiento y robustez del etiquetado direccional.

## Benchmarks y rendimiento

| Configuración | Métrica | Resultado |
|---|---|---|
| MazeField-128, Maze-Unique, seed 0, paso 150k | Exactitud de test (eval en entrenamiento, 1.000 laberintos, EMA, 16 loops) | 99,9 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Entrenamiento original: 1 GPU NVIDIA L40S por ejecución (variantes Maze-Hard y Maze-Unique).
- VRAM estimada para inferencia: no disponible; depende de la variante (hidden 42 o 128) y del estado `carry`.
- GPU recomendadas: L40S para reproducir el entrenamiento; para inferencia, cualquier GPU con memoria suficiente para cargar el checkpoint completo, aunque el dato concreto no está especificado.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio (25,1 GB) sugiere que los checkpoints individuales pueden ser manejables, pero no se detalla.
- Opciones de despliegue: el trainer original de EqR (`locuslab/EqR`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MazeField (este repo) | no disponible (hidden 42/128) | no disponible | Etiquetado direccional en laberintos | MIT | Hugging Face |
| EqR original (`locuslab/EqR`) | no disponible | no disponible | Razonamiento recurrente en laberintos | no disponible en la información | Código en GitHub |
| MazeField-42 (variante interna) | hidden 42 | no disponible | Etiquetado direccional en laberintos | MIT | Incluido en este repo |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación restringido a tareas de laberinto; no es un modelo de lenguaje de propósito general.
- No se documentan sesgos, pero el dominio simbólico limita cualquier evaluación de sesgo a la distribución de laberintos empleada.
- Riesgo de alucinación no aplicable en el sentido habitual, aunque el modelo puede producir etiquetas direccionales incorrectas fuera de la distribución de entrenamiento.
- El vocabulario es de solo nueve tokens; no hay soporte multilingüe ni de texto libre.
- La licencia MIT permite uso comercial del código y los pesos, pero el modelo no está pensado para producción y carece de garantías.
- Algunas variantes (Maze-Hard) requieren un parche específico sobre el repositorio original de EqR, lo que complica la reproducibilidad.
- La variante `maze-unique/h42/seed0` se detuvo en el paso 105.000 en lugar de 150.000, y `seed2` incluye checkpoints posteriores no publicados; hay que tenerlo en cuenta al comparar.
- El repositorio ocupa 25,1 GB, lo que puede dificultar su descarga y almacenamiento en entornos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/justadzr/mazefield
- Dataset de objetivos: https://huggingface.co/datasets/justadzr/mazefield-targets
- Repositorio EqR original: https://github.com/locuslab/EqR
- Artículo de referencia: "Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering" (no se proporciona URL directa en la información disponible)
