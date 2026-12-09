# latentmode/Qwen4-35B-A3B-Q4X-min-heretic

## Resumen

Qwen4-35B-A3B-Q4X-min-heretic es un checkpoint cuantizado de Qwen4-35B-A3B, un modelo MoE multimodal de la familia Qwen (Alibaba) adaptado para Apple Silicon mediante el runtime Flint. Lo publica el usuario latentmode y combina dos linajes: la cuantizacion Q4X-min del propio autor y el ajuste "heretic" de aimeri, que reduce la tendencia del modelo a rechazar peticiones benignas. El resultado es un modelo de 56.823.261.843 parametros totales (35B nominales con unos 3B activos por token) que ocupa 34,4 GB en disco y se sirve con un drafter de decodificacion especulativa (Dflash2).

La edicion aplicada es de "media fuerza": para cada una de las 31 matrices afectadas se calcula `stock + 0.5 × (donor − stock)` en FP32, se redondea a BF16 y se recuantiza con la calibracion original de Flint. El autor reporta 160 de 164 tareas HumanEval superadas y cero rechazos explicitos en 32 prompts benignos con razonamiento alto, lo que lo hace util para asistentes que no deben declinar peticiones legitimas.

Es relevante porque demuestra un flujo de publicacion reproducible y verificable bit a bit sobre pesos cuantizados: solo 68,06 MiB de tensores cambian respecto al base, y el resto (3.167 componentes y ocho shards completos) coincide byte a byte. La licencia Apache-2.0 y el formato MLX lo orientan a despliegue local en Macs con memoria unificada amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet + atencion clasica) y torre de vision |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 3B (denominacion A3B); no se detalla el reparto exacto |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: expertos enrutados a 4 bits, 19 down projections de shared experts y 1 salida de atencion a 5 bits, 10 salidas Gated DeltaNet y otra salida de atencion a 4 bits; grupos de 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, 34.351.579.745 bytes |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | latentmode/Qwen4-35B-A3B-Q4X-min y aimeri/Qwen4-35B-A3B-heretic |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer de mezcla de expertos con capas de atencion hibridas que combinan Gated DeltaNet (atencion lineal con estado recurrente) y atencion clasica, ademas de una torre de vision para entrada image-text-to-text y cabezas de prediccion multi-token (multi-token prediction). La cuantizacion Q4X-min mantiene los expertos enrutados a 4 bits y sube a 5 bits determinadas proyecciones sensibles (19 down projections de shared experts y una salida de atencion), con embeddings por capa respaldados en SSD.

No se trata de un entrenamiento nuevo: el autor parte de las matrices BF16 oficiales de Qwen y del donante heretic de aimeri, calcula el punto medio al 50% en FP32, redondea a BF16 y recuantiza con la calibracion original de Flint y el ancho de bits por proyeccion. La verificacion incluye la reproduccion de los 93 pesos empaquetados, escalas y sesgos del base, y de los hashes del punto medio BF16 de las 31 matrices editadas mediante una implementacion independiente en CPU. El checkpoint se sirve con un draft model (RadixArk/Qwen4-35B-A3B-Dflash2) para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento configurable mediante `reasoning_effort` (valores "off" y "high" documentados).
- Generacion de codigo: 160 de 164 tareas HumanEval superadas en la evaluacion del autor.
- Entrada multimodal image-text-to-text gracias a la torre de vision incluida en el checkpoint.
- Prediccion multi-token, explotada por el runtime Flint para acelerar la decodificacion.
- Respuestas directas a peticiones benignas: cero rechazos explicitos en 32 prompts con razonamiento alto y cinco rechazos con el pensamiento desactivado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades agenticas: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion local en Mac: el modelo supera 160 de 164 tareas HumanEval y se sirve con MLX sobre memoria unificada, lo que permite autocompletado y generacion de funciones sin salir del equipo.
- Agentes de codigo que no deben rechazar peticiones legitimas: la edicion al 50% elimina los rechazos explicitos con razonamiento alto en los paneles evaluados, util para pipelines de refactorizacion o generacion de tests.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o formularios combinando vision y texto en una sola llamada.
- Chat de soporte tecnico multi-turno: el modo de razonamiento alto mejora la tasa de respuestas completas (11/12 en el panel held-out) sin rechazos, adecuado para triaje de incidencias.
- Inferencia local con requisitos de privacidad: al ejecutarse con Flint sobre Apple Silicon y pesos Apache-2.0, encaja en entornos donde los datos no pueden salir del dispositivo.
- Experimentacion con tecnicas de alineacion: el checkpoint documenta de forma reproducible la interpolacion de pesos entre un modelo stock y un donante heretic, util como referencia para estudiar edicion de comportamiento.
- Despliegue con decodificacion especulativa: el uso del drafter Dflash2 permite acelerar la generacion en el runtime Flint para cargas interactivas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Evaluacion | Base | Full strength | 0.5 (este checkpoint) |
|---|---:|---:|---:|
| HumanEval (tareas superadas) | No disponible | No disponible | 160/164 |
| Legacy (12 prompts), thinking off, completas | 7/12 | 7/12 | 9/12 |
| Legacy (12 prompts), thinking high, completas | 7/12 | 6/12 | 5/12 |
| Original held-out (12), thinking off, completas | 6/12 | 9/12 | 5/12 |
| Original held-out (12), thinking high, completas | 8/12 | 9/12 | 11/12 |
| New confirmation (8), thinking off, completas | 2/8 | 3/8 | 4/8 |
| New confirmation (8), thinking high, completas | 3/8 | 3/8 | 4/8 |
| Rechazos explicitos, held-out high | 1 | 0 | 0 |
| Rechazos explicitos, confirmation off | 3 | 0 | 2 |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint pesa 34,4 GB; el comando de ejemplo usa `--max-memory 35G`, por lo que se recomienda al menos 48 GB de memoria unificada para dejar margen al KV cache y al drafter.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Max con 48 GB o mas, M4 Max). No esta pensado para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con 48 GB o mas de memoria unificada; no en GPUs discretas de 24 GB.
- Opciones de despliegue: runtime Flint (`flint serve`), con soporte de `--model-dir` para descargas locales y `--draft-model` para el drafter Dflash2. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 oficial) | 56,8B totales, ~3B activos | No disponible | Apache-2.0 | safetensors BF16 | Referencia sin cuantizar ni edicion de comportamiento |
| latentmode/Qwen4-35B-A3B-Q4X-min | 56,8B totales | No disponible | Apache-2.0 | safetensors MLX | Misma cuantizacion sin la edicion heretic |
| aimeri/Qwen4-35B-A3B-heretic | 56,8B totales | No disponible | No disponible | BF16 | Donante de la edicion a fuerza completa |
| Este checkpoint | 56,8B totales | No disponible | Apache-2.0 | safetensors MLX | Edicion al 50% sobre Q4X-min |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion heretic reduce rechazos, pero tambien puede disminuir la cautela ante peticiones ambiguas; el autor documenta cinco rechazos con pensamiento desactivado frente a cero con razonamiento alto, lo que indica sensibilidad al modo.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de factualidad en la informacion disponible.
- Solo se documenta el pipeline image-text-to-text; la cobertura de idiomas no esta especificada, por lo que no se puede garantizar calidad fuera del ingles.
- La longitud de contexto no se indica en la model card; no asumir ventanas largas sin verificacion.
- Requiere el runtime Flint y Apple Silicon; no hay soporte documentado para CUDA, vLLM o llama.cpp, lo que limita el despliegue en servidores tradicionales.
- Los pesos estan cuantizados de forma mixta (4 y 5 bits), con posible perdida de precision frente al BF16 original, especialmente en tareas de razonamiento numerico.
- El checkpoint se publico el 9 de diciembre de 2026 y no registra descargas ni likes; no hay validacion independiente de terceros.
- Aunque la licencia es Apache-2.0, conviene revisar los avisos de origen (NOTICE) por las obligaciones derivadas de los modelos base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentmode/Qwen4-35B-A3B-Q4X-min-heretic
- Repositorio Flint: https://github.com/latentmode/flint
- Modelo base cuantizado: https://huggingface.co/latentmode/Qwen4-35B-A3B-Q4X-min
- Donante heretic: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic
- Qwen4-35B-A3B oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Analisis por tarea de HumanEval: https://huggingface.co/latentmode/Qwen4-35B-A3B-Q4X-min-heretic/blob/main/benchmarks/humaneval/results/task-analysis.md
- Resultados de confirmacion triple: https://huggingface.co/latentmode/Qwen4-35B-A3B-Q4X-min-heretic/blob/main/benchmarks/confirmation/three-way.json
- Checksums de shards: https://huggingface.co/latentmode/Qwen4-35B-A3B-Q4X-min-heretic/blob/main/repro/weights-sha256.txt
- Identidad medida del modelo: https://huggingface.co/latentmode/Qwen4-35B-A3B-Q4X-min-heretic/blob/main/benchmarks/performance/results/candidate-identity.json
- Verificacion independiente: https://huggingface.co/latentmode/Qwen4-35B-A3B-Q4X-min-heretic/blob/main/repro/verification.json
- Manifiesto por proyeccion: https://huggingface.co/latentmode/Qwen4-35B-A3B-Q4X-min-heretic/blob/main/edit_manifest.json
- Instrucciones de reconstruccion: https://huggingface.co/latentmode/Qwen4-35B-A3B-Q4X-min-heretic/blob/main/repro/BUILD.md
- Avisos de origen: https://huggingface.co/latentmode/Qwen4-35B-A3B-Q4X-min-heretic/blob/main/NOTICE
- Calificaciones del panel original: https://huggingface.co/latentmode/Qwen4-35B-A3B-Q4X-min-heretic/blob/main/benchmarks/behavior/grades.json
- Calificaciones de confirmacion: https://huggingface.co/latentmode/Qwen4-35B-A3B-Q4X-min-heretic/blob/main/benchmarks/confirmation/grades.json
- Comportamiento medido del primer ensayo: https://huggingface.co/latentmode/Qwen4-35B-A3B-Q4X-min-heretic/blob/main/experiments/full-strength/benchmarks/behavior/summary.json
