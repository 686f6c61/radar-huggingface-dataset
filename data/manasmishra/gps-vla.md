# manasmishra/GPS-VLA

## Resumen

GPS-VLA (Grounded Perceptual and Symbolic Memory for Vision-Language-Action Models) es un modelo de vision-language-action (VLA) para robótica desarrollado por Kumar Manas, Sanjay Haresh, Pankhuri Vanjani, Zhuoyue Li, Rudolf Lioutikov y Georgia Chalvatzaki, publicado en arXiv (2612.14078). Se construye sobre la política π0.5 y le añade dos mecanismos de memoria: una memoria perceptual que comprime 128 fotogramas en 4 tokens aprendidos por fotograma mediante un compresor de tokens, y una memoria simbólica con registros escritos por un escritor basado en reglas y leídos por un lector aprendido.

El problema que resuelve es la falta de memoria a largo plazo en los modelos VLA, que limita tareas robóticas que requieren recordar observaciones pasadas (conteo, permanencia de objetos, referencia e imitación). En el benchmark RoboMME, el checkpoint entrenado con demostraciones del benchmark más datos generados (2,2×) alcanza 86,0 ± 0,1 frente a 77,7 ± 0,3 del entrenado solo con demostraciones, una mejora de 8,3 puntos. El modelo se distribuye como checkpoints de pesos EMA junto con estadísticas de normalización, el compresor de fotogramas y 183 GB de datos generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política π0.5 (vision-language-action) con memoria perceptual (128 fotogramas, 4 tokens aprendidos por fotograma) y memoria simbólica (escritor basado en reglas, lector aprendido) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (memoria perceptual de 128 fotogramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoints propios (carpetas `params/` con pesos EMA y `assets/` con estadísticas de normalización); compresor en `token_compressor/latest.pt`; registros en `.npz`; datos generados en `.tar` |

## Arquitectura y entrenamiento

GPS-VLA parte de la política π0.5 y le incorpora dos memorias complementarias. La memoria perceptual procesa hasta 128 fotogramas y los comprime en 4 tokens aprendidos por fotograma mediante un compresor de tokens (`token_compressor/latest.pt`), que es necesario tanto para entrenamiento como para inferencia. La memoria simbólica almacena registros escritos por un escritor basado en reglas a partir de las observaciones y los lee un lector aprendido; los registros de entrenamiento se distribuyen en `records/memory_combined.npz` y cubren las 1.600 demostraciones del benchmark más los episodios generados.

Se publican dos checkpoints con la misma arquitectura: `checkpoints/gps_vla/109999`, entrenado con las demostraciones del benchmark más datos generados (2,2×), y `checkpoints/gps_vla_1x/119999`, entrenado solo con las demostraciones del benchmark. Los datos generados suman 1.988 episodios en cuatro raíces (`corrections_r1b` con 116 episodios y 5 % del batch, `corrections_r2` con 135 y 5 %, `demos_r1` con 896 y 10 %, `demos_r2` con 841 y 15 %), todos sobre escenas que no aparecen en ningún split del benchmark. Los checkpoints incluyen pesos EMA y estadísticas de normalización, pero no el estado del optimizador.

## Capacidades

- Control robótico guiado por visión y lenguaje (vision-language-action) sobre la política π0.5.
- Memoria perceptual de hasta 128 fotogramas comprimidos en 4 tokens por fotograma.
- Memoria simbólica con escritura basada en reglas y lectura aprendida de registros de observaciones.
- Tareas evaluadas en RoboMME: conteo (Counting), permanencia de objetos (Permanence), referencia (Reference) e imitación (Imitation).
- Evaluación zero-shot en RoboMME-Plus con el checkpoint `gps_vla/109999`.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito, visión general o audio: no disponible.

## Casos de uso

- Tareas de conteo en robótica: el modelo mantiene una memoria perceptual de 128 fotogramas que le permite contar objetos o repeticiones a lo largo de una trayectoria; obtiene 90,2 en la suite Counting de RoboMME con el checkpoint 2,2×.
- Permanencia de objetos: al recordar observaciones pasadas mediante la memoria simbólica y perceptual, el modelo puede actuar sobre objetos que han quedado fuera de la vista; alcanza 94,7 en la suite Permanence.
- Manipulación con referencia a objetos vistos previamente: la memoria simbólica permite referirse a entidades observadas antes en la secuencia; obtiene 80,8 en la suite Reference.
- Imitación de demostraciones: el checkpoint 2,2× alcanza 78,2 en la suite Imitation frente a 51,8 del checkpoint 1×, lo que lo hace adecuado para reproducir secuencias demostradas por un solver scripted.
- Generación de datos de entrenamiento para políticas robóticas: el repositorio incluye 1.988 episodios generados en escenas fuera de los splits del benchmark, reutilizables para aumentar el conjunto de entrenamiento de otros modelos VLA.
- Evaluación comparativa de memoria en VLA: los dos checkpoints (2,2× y 1×) permiten medir el efecto de los datos generados con la misma arquitectura y semillas (3 semillas por configuración).
- Investigación en memoria grounded: la combinación de memoria perceptual comprimida y memoria simbólica escrita por reglas sirve como base para estudiar representaciones de memoria en políticas robóticas.

## Benchmarks y rendimiento

Resultados en RoboMME test con 3 semillas:

| Checkpoint | RoboMME test | Counting | Permanence | Reference | Imitation |
|---|---|---|---|---|---|
| `gps_vla/109999` (demos + generados, 2,2×) | 86,0 ± 0,1 | 90,2 | 94,7 | 80,8 | 78,2 |
| `gps_vla_1x/119999` (solo demos) | 77,7 ± 0,3 | 85,4 | 92,0 | 81,7 | 51,8 |

El resultado zero-shot en RoboMME-Plus del paper utiliza `checkpoints/gps_vla/109999`; no existe un checkpoint separado para esa evaluación. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo es de 207,2 GB, de los cuales 183 GB corresponden a datos generados; el tamaño de los pesos no se detalla).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: scripts propios del repositorio (`scripts/eval.sh`) con el código de GPS-VLA; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota de despliegue: la descarga puede excluir los datos generados con `--exclude "generated_data/*"`; el compresor `token_compressor/latest.pt` es obligatorio para entrenamiento e inferencia.

## Comparativa con modelos similares

| Modelo | Base | Memoria | RoboMME test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPS-VLA (2,2×) | π0.5 | Perceptual (128 fotogramas, 4 tokens/fotograma) + simbólica | 86,0 ± 0,1 | no disponible | Hugging Face (manasmishra/GPS-VLA) |
| GPS-VLA (1×) | π0.5 | Perceptual + simbólica | 77,7 ± 0,3 | no disponible | Hugging Face (manasmishra/GPS-VLA) |
| π0.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de π0.5 ni de otros modelos VLA comparables en RoboMME, por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución de los checkpoints, el compresor ni los datos generados.
- Idiomas soportados no disponibles; el modelo está orientado a instrucciones de robótica y no se documenta cobertura multilingüe.
- Los datos generados (1.988 episodios) proceden de un solver scripted y de rollouts de política corregidos, lo que puede introducir sesgos hacia las distribuciones de esas escenas, aunque se indica que no pertenecen a ningún split del benchmark.
- El checkpoint 1× muestra una caída marcada en Imitation (51,8 frente a 78,2 del 2,2×), lo que sugiere dependencia de los datos generados para esa tarea.
- Los checkpoints no incluyen el estado del optimizador, por lo que no permiten reanudar entrenamiento desde el punto exacto.
- El compresor de tokens (`token_compressor/latest.pt`) es imprescindible; su omisión invalida el entrenamiento y la inferencia.
- No se documentan sesgos conocidos, tasas de alucinación ni límites de contexto más allá de la memoria de 128 fotogramas.

## Enlaces

- Hugging Face: https://huggingface.co/manasmishra/GPS-VLA
- Página del proyecto: https://kumarmanas.github.io/GPS-VLA/
- Paper (arXiv): https://arxiv.org/abs/2612.14078
