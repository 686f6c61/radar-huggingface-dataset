# janmusic/ncm-sudoku-mlx

## Resumen

NCM-Sudoku-25M-Upstream-MLX es una conversión a MLX de los checkpoints de Sudoku publicados por HazyResearch dentro del proyecto Next-Concept Modeling (NCM), descrito en el artículo arXiv:2610.14162 de Kumbong et al. El modelo resuelve tableros de Sudoku mediante un esquema no autorregresivo: el tablero incompleto actúa como prefijo de condicionamiento y el generador predice, en paralelo, un nivel completo de códigos latentes discretos en cada una de sus 12 pasadas; una decodificación final del códec produce la rejilla resuelta.

El repositorio incluye tres checkpoints, uno por dificultad (fácil, medio y difícil). El generador tiene 25.457.600 parámetros en float32 (8 bloques, anchura 512, 8 cabezas, atención diagonal por bloques, consultas de nivel 0 aprendidas y cabezas de salida no compartidas) y el códec 14.896.512 parámetros (encoder de búsqueda, GroupNorm, remuestreo de nivel 0 aprendido y un bloque decodificador). La jerarquía de 12 niveles es 1, 2, 4, 6, 9, 13, 18, 26, 37, 50, 67, 89.

La relevancia de esta ficha es doble: por un lado, demuestra que la modelización por conceptos puede resolver una tarea combinatoria con un modelo de apenas 25 M de parámetros; por otro, sirve como ejemplo de conversión lossless (float32 a float32, sin cuantización) de pesos PyTorch a safetensors MLX para Apple Silicon, con paridad verificada frente al original en el conjunto fácil. El autor del port es janmusic; los pesos originales son de HazyResearch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Next-Concept Modeling (NCM): generador transformer no autorregresivo con atención diagonal por bloques y códec de códigos latentes discretos; decodificación paralela por niveles |
| Parametros totales | Generador: 25.457.600; códec: 14.896.512 (por dificultad) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Prefijo de entrada de 91 tokens (81 celdas + 8 separadores de fila); 12 niveles de códigos latentes |
| Tipos de cuantizacion | no disponible (conversión lossless float32 a float32, sin cuantización) |
| Idiomas soportados | no disponible (modelo específico de Sudoku, no lingüístico) |
| Licencia | MIT (Copyright (c) 2025 Hermann Kumbong, HazyResearch) |
| Formato de pesos | safetensors MLX (float32) |
| Checkpoints | easy, medium, hard (uno por dificultad) |
| Tamano de pesos | ~161,4 MB por dificultad; ~484,3 MB las tres (decimal, sin metadatos) |
| Libreria | mlx |
| Revision de origen | hazyresearch/ncm-checkpoints, revision d342ce8aaea58830eef3b8ad473664673e41f692, convertida con ncm-mlx 0.2.0 |

## Arquitectura y entrenamiento

La arquitectura NCM sustituye la generación token a token por una generación de conceptos: cada llamada al generador produce un nivel completo de códigos latentes discretos de forma paralela, y el códec traduce esos códigos a la salida final. El generador consta de 8 bloques con anchura 512 y 8 cabezas de atención, con atención diagonal por bloques, consultas de nivel 0 aprendidas y cabezas de salida no compartidas. El códec emplea un encoder de búsqueda, GroupNorm, remuestreo de nivel 0 aprendido y un bloque decodificador. La jerarquía de 12 niveles (1, 2, 4, 6, 9, 13, 18, 26, 37, 50, 67, 89) define un esquema coarse-to-fine en el que cada pasada refina la representación del tablero.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. El repositorio indica que esta conversión no entrena nada: solo cambia el formato de archivo y la disposición de tensores, de forma lossless (float32 a float32). El dataset de referencia asociado es hazyresearch/ncm-datasets. La innovación técnica destacable es la decodificación paralela por niveles con códigos latentes discretos obtenidos mediante cuantización vectorial residual, que evita la generación autorregresiva secuencial.

## Capacidades

- Resolución de tableros de Sudoku de dificultad fácil, media y difícil a partir de un prefijo de 91 tokens.
- Generación no autorregresiva con 12 pasadas de refinamiento coarse-to-fine.
- Decodificación codiciosa (greedy) determinista.
- Predicción paralela de niveles completos de códigos latentes discretos.
- Verificación implícita de restricciones: las salidas se validan contra filas, columnas, cajas y todas las pistas de entrada; los candidatos inválidos cuentan como fallos en la tasa de resolución.
- Ejecución en GPU Apple Silicon vía Metal, con opción de CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso general ni capacidades multilingües: es un modelo de dominio específico.

## Casos de uso

- Evaluación de investigación en modelización por conceptos: sirve como referencia reproducible para comparar NCM frente a modelos autorregresivos en una tarea combinatoria con solución verificable, gracias a sus checkpoints separados por dificultad y a los conjuntos de test publicados.
- Benchmark de ports a MLX: permite validar la fidelidad de una conversión de pesos PyTorch a MLX comparando salidas codiciosas board a board (paridad idéntica en 2.000/2.000 tableros fáciles).
- Generación de puzzles de Sudoku resueltos para pipelines de datos: se puede usar para producir rejillas resueltas a partir de tableros parciales y filtrar por dificultad según el checkpoint elegido.
- Pruebas de decodificación paralela en Apple Silicon: útil para medir latencia p50/p95 y throughput de un esquema no autorregresivo en Metal con batch 1 y superiores.
- Docencia y demostraciones interactivas: el espacio NCM-Refinement-Replay permite mostrar el refinamiento nivel a nivel de 12 tableros grabados por dificultad, incluido el que no se resuelve.
- Verificación de integridad de conversiones lossless: el informe de paridad (diferencias máximas de 1,4e-6 en embeddings del códec y 7,2e-5 en logits fp32) sirve como plantilla de control de calidad para otros ports.
- Investigación sobre cuantización vectorial residual aplicada a tareas discretas: el códec y la jerarquía de niveles ofrecen un caso de estudio acotado y de bajo coste computacional.

## Benchmarks y rendimiento

Decodificación codiciosa, MLX sobre Metal, conjuntos de test publicados (2.000 tableros por dificultad):

| Checkpoint | MLX, primeros 200 | MLX, 2.000 completos | PyTorch CPU upstream, 2.000 | Artículo (Kumbong et al.) |
|---|---:|---:|---:|---:|
| easy | 99,0% (198/200) | 99,40% (1.988) | 99,40% (1.988), mismos tableros | 99,5% |
| medium | no disponible | 96,30% (1.926) | no ejecutado | 96,5% |
| hard | no disponible | 86,20% (1.724) | no ejecutado | 86,1% |

Paridad con PyTorch upstream (Sudoku-easy):

| Comprobacion | Resultado |
|---|---|
| Embedding del códec, diferencia absoluta máxima | 1,4e-6 |
| Códigos del códec con entradas reales | 100% (64 tableros) |
| Logits por nivel, fp32, diferencia absoluta máxima | 7,2e-5 a escala 29 |
| Mismos logits, ambos lados en fp64 exacto | 1,2e-13 |
| Generación codiciosa, códigos y texto decodificado | idénticos, 64/64 tableros |
| Codiciosa, 2.000 tableros fáciles | idéntica a upstream en 2.000/2.000, en Metal y CPU |

La diferencia de 0,1 puntos en easy frente al artículo no se debe al port, ya que PyTorch upstream produce exactamente las mismas 2.000 salidas en la misma máquina. La paridad con upstream en el conjunto completo no se ha establecido para medium ni hard.

## Requisitos de hardware

- VRAM estimada: ~161,4 MB por dificultad en float32 para los pesos; las tres dificultades suman ~484,3 MB. El modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: Apple Silicon con Metal (probado en Apple M5 Pro, 64 GB, MLX 0.32.3); ejecución en CPU también soportada (opción --cpu).
- Cabe en GPU consumer: sí, cualquier GPU Apple Silicon moderna; no se han publicado requisitos para GPU NVIDIA.
- Opciones de despliegue: MLX (librería mlx), paquete ncm-mlx 0.4.0 con Python 3.12; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card incluye una tabla de velocidad p50/p95 en ms para batch 1 y superiores, pero los valores numéricos no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NCM-Sudoku-25M-Upstream-MLX | 25,5 M (generador) + 14,9 M (códec) | prefijo de 91 tokens, 12 niveles | Sudoku (easy/medium/hard) | MIT | Hugging Face, MLX |
| NCM-Sudoku-6.4M-MLX (mismo autor) | 6,4 M | no disponible | Sudoku | MIT | Hugging Face, MLX |
| Checkpoints originales HazyResearch (PyTorch) | mismos pesos | mismos | Sudoku | MIT | Hugging Face, PyTorch |

No se dispone de datos de benchmarks de NCM-Sudoku-6.4M-MLX ni de otros modelos comparables en la información proporcionada; la comparación con alternativas de la misma categoría (resolución de Sudoku con modelos pequeños) queda como no disponible.

## Limitaciones y advertencias

- Modelo de dominio específico: solo resuelve Sudoku; no es un modelo de lenguaje general ni soporta otras tareas.
- Tasa de error no despreciable en dificultad alta: 13,8% de fallos en hard (86,20% de acierto) y 3,7% en medium.
- Las salidas inválidas se contabilizan como fallos; no hay mecanismo de reintento ni corrección integrado.
- Decodificación codiciosa únicamente; no se documentan estrategias de muestreo alternativas.
- Paridad con upstream no verificada en medium y hard para el conjunto completo de 2.000 tableros.
- Diferencia de 0,1 puntos en easy frente al artículo, atribuida al modelo original y no al port.
- Sin información sobre sesgos, alucinación en sentido lingüístico ni limitaciones idiomáticas (no aplica).
- Licencia MIT permite uso comercial, pero el port no está afiliado ni respaldado por HazyResearch; conviene citar a los autores originales.
- Requiere Apple Silicon para el flujo MLX documentado; el soporte en otras plataformas no está descrito.

## Enlaces

- Hugging Face: https://huggingface.co/janmusic/ncm-sudoku-mlx
- Checkpoints originales (HazyResearch): https://huggingface.co/hazyresearch/ncm-checkpoints
- Artículo NCM (arXiv:2610.14162): https://arxiv.org/abs/2610.14162
- Port MLX en GitHub: https://github.com/janmus1c/ncm-mlx
- Informe de paridad: https://janmus1c.github.io/ncm-mlx/official-checkpoints/
- Demo de replay: https://huggingface.co/spaces/janmusic/NCM-Refinement-Replay
- Código de referencia HazyResearch: https://github.com/HazyResearch/ncm
- Dataset: https://huggingface.co/datasets/hazyresearch/ncm-datasets
- Modelo relacionado (entrenado desde cero): https://huggingface.co/janmusic/NCM-Sudoku-6.4M-MLX
