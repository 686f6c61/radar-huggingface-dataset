# janmusic/ncm-mlx-sudoku

## Resumen

NCM-Sudoku-6.4M-MLX es un generador de Sudoku de 6,44 millones de parámetros entrenado desde cero con Next-Concept Modeling (NCM), un método no autorregresivo y de refinamiento grueso-a-fino descrito por Kumbong et al. (arXiv:2610.14162). Lo desarrolla el autor independiente janmusic mediante `ncm-mlx`, una implementación propia en MLX del método, y no está afiliado a HazyResearch ni a Stanford. El modelo resuelve tableros de Sudoku en 12 pasadas paralelas: cada nivel predice de golpe todos los códigos de esa jerarquía y un decodificador de codec residual-VQ reconstruye las 81 celdas finales.

El problema que aborda es acotado pero técnicamente interesante: demostrar que una arquitectura no autorregresiva con decodificación paralela puede resolver una tarea de restricciones combinatorias con un presupuesto de parámetros muy reducido (6,4M en el generador, más un codec congelado de 13,9M valores guardados). No es un solucionador fiable: acierta el 98,1% de tableros fáciles pero solo el 40,3% de los difíciles, frente al 86,1% del modelo de referencia de 25M del mismo autor.

Es relevante ahora como pieza de investigación reproducible: pesos en float32 safetensors, licencia MIT, código abierto y dos semillas publicadas (E19 y E20) que permiten estudiar la varianza del entrenamiento. Su utilidad práctica es la de un banco de pruebas para decodificación paralela y modelado de conceptos, no la de un componente de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer no autorregresivo con Next-Concept Modeling (NCM), atención block-diagonal, condicionamiento por prefijo de pistas y decodificación paralela grueso-a-fino sobre codec residual-VQ |
| Parámetros totales | 6.440.128 (generador); codec congelado con 13.915.200 valores guardados (incluye estado EMA, no es recuento de parámetros de inferencia) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens; jerarquía de 12 niveles con 1, 2, 4, 6, 9, 13, 18, 26, 37, 50, 67 y 81 posiciones |
| Tipos de cuantización | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible (modelo específico de Sudoku, sin capacidades de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors float32, cargados por `ncm_mlx` |

## Arquitectura y entrenamiento

El generador es un transformer de 8 capas, anchura 256 y 8 cabezas de atención, con atención block-diagonal y condicionamiento sobre el prefijo de tokens que codifica la rejilla de pistas. La generación no es autorregresiva token a token: la jerarquía tiene 12 niveles con 1, 2, 4, 6, 9, 13, 18, 26, 37, 50, 67 y 81 posiciones, y cada nivel se resuelve en una única llamada al generador que predice simultáneamente todos los códigos de ese nivel sobre codebooks de 16 entradas. Un decodificador de codec multiescala con cuantización vectorial residual (residual-VQ), congelado y compartido por ambas semillas, transforma la representación final en las 81 celdas del tablero.

El entrenamiento se hizo desde cero sobre puzles sintéticos generados por el propio repositorio, con 128.000 actualizaciones a batch 128 (16,384 millones de presentaciones). No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por preferencias, ni el número de tokens de un corpus lingüístico, ya que el dominio es exclusivamente de Sudoku. La innovación destacable es la decodificación paralela grueso-a-fino: 12 pasadas en lugar de una secuencia autorregresiva de 81 tokens, lo que reduce la latencia y hace explícita la estructura jerárquica del problema.

## Capacidades

- Resolución de tableros de Sudoku condicionada a las pistas, con salida de una rejilla completa de 81 celdas.
- Decodificación paralela en 12 niveles con refinamiento iterativo grueso-a-fino.
- Decodificación voraz (temperatura 0) verificada en los benchmarks publicados.
- Reconstrucción mediante codec residual-VQ multiescala con codebooks de 16 entradas.
- Ejecución en Apple Silicon vía MLX y en Linux con MLX CUDA.
- Dos semillas publicadas (E19 y E20) para estudios de reproducibilidad.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso genérico, visión, audio ni capacidades multilingües: el modelo está especializado exclusivamente en Sudoku.

## Casos de uso

- Investigación en decodificación no autorregresiva: sirve para medir empíricamente cómo se comporta el refinamiento grueso-a-fino frente a la generación token a token en una tarea con restricciones duras, usando los tableros publicados y las dos semillas.
- Reproducción de resultados académicos: permite replicar el método NCM de Kumbong et al. con una implementación independiente en MLX, comparando la curva de precisión por dificultad (fácil, medio, difícil) con la reportada en el paper.
- Estudio de varianza entre semillas: los checkpoints E19 y E20 permiten cuantificar la sensibilidad del entrenamiento a la inicialización (98,1% frente a 97,25% en fáciles; 40,3% frente a 33,25% en difíciles).
- Docencia y divulgación: el repositorio incluye un comando `demo` que imprime el refinamiento nivel a nivel de puzles de validación, útil para explicar visualmente cómo un modelo paralelo construye una solución.
- Pruebas de infraestructura MLX: al ser un modelo de 6,4M parámetros en float32, sirve como banco de pruebas ligero para validar pipelines de MLX, carga de safetensors y evaluación en CPU o GPU Metal.
- Generación de datos sintéticos de Sudoku: el propio repositorio genera el corpus de 8M de puzles usado en el entrenamiento, reutilizable para otros experimentos de aprendizaje supervisado en tareas de restricciones.
- Benchmarking de codecs residual-VQ: el codec congelado y compartido permite aislar el efecto del decodificador del efecto del generador en experimentos controlados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), decodificación voraz con temperatura 0 sobre 2.000 tableros de test por dificultad del dataset `hazyresearch/ncm-datasets`. Se considera resuelto un tablero si la rejilla es válida y completa y respeta todas las pistas.

| Modelo | Fácil (%) | Medio (%) | Difícil (%) |
|---|---|---|---|
| NCM-Sudoku-6.4M-MLX (E19, seed 0) | 98,10 | 83,40 | 40,30 |
| NCM-Sudoku-6.4M-MLX (E20, seed 1) | 97,25 | 79,60 | 33,25 |
| NCM-Sudoku-25M-Upstream-MLX (referencia del autor) | no disponible | no disponible | 86,10 |

Los tableros publicados tienen 40, 35 y 30 pistas para fácil, medio y difícil respectivamente, según la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6,44M parámetros en float32 el generador ocupa aproximadamente 26 MB, y el codec añade espacio adicional por sus 13,9M valores guardados.
- GPU recomendadas: no se especifican; el autor indica Apple Silicon (Metal) o Linux con MLX CUDA.
- Cabe en GPU de consumo: sí, con enorme holgura; el propio autor señala que la comprobación rápida funciona en CPU (`--device cpu`) y que la evaluación completa requiere GPU.
- Opciones de despliegue: MLX mediante la librería `ncm_mlx` y el repositorio `janmus1c/ncm-mlx`, con `uv` como gestor de entorno. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La ventaja estructural es que resuelve cada tablero en 12 llamadas al generador en lugar de una secuencia autorregresiva de 81 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / jerarquía | Difícil (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NCM-Sudoku-6.4M-MLX | 6,44M (generador) | 12 niveles, hasta 81 posiciones | 40,30 | MIT | Hugging Face, MLX |
| NCM-Sudoku-25M-Upstream-MLX | 25M (según nombre) | no disponible | 86,10 | no disponible | Hugging Face, MLX |
| NCM original (Kumbong et al.) | no disponible | no disponible | no disponible | no disponible | paper arXiv:2610.14162 |

La comparación directa más informativa es con el checkpoint de 25M del mismo autor, que cuadruplica aproximadamente el tamaño y mejora en más de 45 puntos la resolución de tableros difíciles. No se dispone de datos de otros solucionadores de Sudoku neuronales en la información proporcionada.

## Limitaciones y advertencias

- No es un solucionador fiable: falla el 59,7% de los tableros difíciles y el 16,6% de los medios en la mejor semilla.
- Alta varianza entre semillas: la semilla 1 pierde entre 0,85 y 7,05 puntos según dificultad respecto a la semilla 0, lo que indica un entrenamiento sensible a la inicialización.
- Los resultados son declarados por el autor y están marcados como no verificados; no hay evaluación independiente.
- El modelo está especializado exclusivamente en Sudoku: no procesa lenguaje natural, no responde preguntas generales y no admite instrucciones libres.
- No es compatible con los checkpoints NCM publicados por HazyResearch ni está afiliado a ellos.
- El codec incluye estado de entrenamiento EMA en los valores guardados, lo que puede confundir el recuento real de parámetros de inferencia.
- El pipeline de evaluación completo exige reconstruir el corpus de 8M de puzles para obtener el tokenizador y la partición de validación, lo que resulta lento sin caché.
- La licencia MIT permite uso comercial, pero la ausencia de garantías y la baja precisión en tableros difíciles desaconsejan cualquier despliegue en producción sin validación adicional.
- Riesgo de alucinación en el sentido de rejillas inválidas o que violan pistas: es precisamente el modo de fallo dominante en los niveles de dificultad altos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/janmusic/NCM-Sudoku-6.4M-MLX
- Nombre anterior (redirige): https://huggingface.co/janmusic/ncm-mlx-sudoku
- Repositorio GitHub: https://github.com/janmus1c/ncm-mlx
- Documentación: https://janmus1c.github.io/ncm-mlx/
- Working paper (Zenodo): https://doi.org/10.5281/zenodo.23953213
- Paper NCM (arXiv): https://arxiv.org/abs/2610.14162
- Checkpoints de Sudoku en MLX (25M): https://huggingface.co/janmusic/NCM-Sudoku-25M-Upstream-MLX
- Dataset de referencia: https://huggingface.co/datasets/hazyresearch/ncm-datasets
