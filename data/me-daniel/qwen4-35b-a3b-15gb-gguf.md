# Me-Daniel/Qwen4-35B-A3B-15GB-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Esta ficha cubre la cuantización GGUF publicada por Me-Daniel, orientada a ejecución local en Macs con Apple Silicon y GPUs NVIDIA de consumo, con archivos que van de 9,7 GB a 20 GB.

La particularidad de esta publicación es la mezcla de cuantización denominada DMix, construida a partir de los tensores ajustados de Unsloth y con redistribución de bits hacia las capas donde el autor midió mayor impacto. Según la model card, cada tamaño mantiene el mismo consumo de memoria GPU que su equivalente de Unsloth pero se aleja menos del modelo original en texto de validación: entre un 2,7% y un 3,6% menos de deriva según el archivo.

El modelo incorpora una tabla de n-gramas de 20.000 millones de parámetros (11,5 GB) que llama.cpp lee desde el SSD, y una arquitectura híbrida de atención con 40 capas, de las cuales cada cuarta es de atención dispersa y las otras 30 de atención lineal. La relevancia actual radica en que permite ejecutar un MoE de 35B en equipos de 16-24 GB con contexto de 32K, algo fuera de alcance para cuantizaciones convencionales del mismo modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas, cada 4.ª de atención dispersa y el resto de atención lineal, más tabla de n-gramas de 20B parámetros |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); 35B según la model card |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | 32K por defecto en los comandos recomendados; 64K viable en GPU de 16 GB sin display y en Mac de 24 GB con el archivo de 12,9 GB |
| Tipos de cuantización | DMix-IQ1_S (9,7 GB), DMix-IQ2_XS (12,9 GB), DMix-IQ2_M (15 GB), DMix-IQ4_XS (20 GB); KV cache opcional q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros con 3B activos y 40 capas. La arquitectura combina atención lineal en 30 capas con atención dispersa en las 10 restantes (una de cada cuatro). Adicionalmente, el modelo incluye una tabla de n-gramas de 20B parámetros (11,5 GB en GGUF) que llama.cpp carga desde el SSD y que es idéntica en los cuatro tamaños de esta publicación y en los archivos de Unsloth.

La cuantización DMix se construyó partiendo de los tensores ajustados de Unsloth, redistribuyendo los bits hacia las capas donde el autor midió mayor beneficio. Cada tamaño se distribuye en dos archivos: uno con todo lo que se ejecuta en GPU (9,7, 12,9, 15,3 o 20,5 GB) y otro con la tabla de n-gramas (11,5 GB). Los archivos incluyen la capa MTP actualizada de Qwen (release del 7 de diciembre), que llama-server puede usar para decodificación especulativa mediante `--spec-type draft-mtp`; en pruebas del autor con el archivo de 15 GB la tasa de aceptación del borrador subió de 0,43 a 0,59 y la generación resultó aproximadamente un 20% más rápida. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modo thinking activado por defecto, con muestreo recomendado por Qwen (`--temp 1.0 --top-p 0.95 --top-k 20`).
- Razonamiento de varios pasos y resolución de problemas de código; la model card reporta un 67% de acierto en problemas medios de LiveCodeBench con el archivo de 15 GB (64% el modelo original, 51% el de 9,7 GB).
- Decodificación especulativa mediante la capa MTP incluida en los archivos.
- Ejecución con plantilla Jinja (`--jinja`), lo que habilita el formato de chat y el soporte de tool calling del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código local en un portátil Mac de 16 GB: con el archivo DMix-IQ1_S (9,7 GB) y `llama-server` se puede mantener una sesión de 32K tokens de contexto para autocompletado, revisión y generación de código sin salir del equipo; el autor reporta un 51% de acierto en LiveCodeBench medio, suficiente para tareas de asistencia más que para generación autónoma.
- Servidor de chat en una GPU de 16 GB con monitor: el archivo DMix-IQ2_XS (12,9 GB) ocupa 13,1 de 16 GiB y deja margen para el display, con contexto de 32K y opción de 64K; adecuado para un endpoint conversacional interno con varios usuarios.
- Razonamiento con contexto largo en Mac de 24 GB: el archivo DMix-IQ2_XS con 64K de contexto y KV cache en q8_0 (`-fa on -ctk q8_0 -ctv q8_0`, unos 340 MiB menos a 32K) permite analizar documentos extensos o repositorios completos.
- Despliegue en GPU de 24 GB para producción ligera: DMix-IQ4_XS (20 GB) ocupa 20,0 de 24 GiB y ofrece la menor deriva respecto al original (2,7% frente a UD-IQ4_XS), apto para pipelines de generación aumentada por recuperación.
- Ajuste fino de memoria en GPU de 10 GB: con DMix-IQ1_S y el flag `-ot` que mueve los expertos de las cuatro últimas capas a CPU se ahorran 0,8 GiB, permitiendo 16K de contexto en una RTX 3080; útil para prototipos y demos locales.
- Aceleración de inferencia con MTP: añadiendo `--spec-type draft-mtp` a cualquier comando se obtiene aproximadamente un 20% más de velocidad de generación, relevante en entornos interactivos donde la latencia percibida importa.
- Evaluación comparativa de cuantizaciones: los cuatro tamaños permiten medir el compromiso entre memoria y calidad (deriva del 2,6x en el archivo de 9,7 GB frente al de 15 GB) para elegir el punto de operación según el hardware disponible.

## Benchmarks y rendimiento

| Prueba | Original | DMix 15 GB | DMix 9,7 GB |
|---|---|---|---|
| LiveCodeBench (problemas medios) | 64% | 67% | 51% |
| Deriva frente al original (texto de validación) | — | referencia | ~2,6x la del 15 GB |

El resto de comparaciones de la model card son relativas a las cuantizaciones de Unsloth en el mismo consumo de memoria GPU: el archivo de 9,7 GB queda un 3,2% más cerca del original que UD-IQ1_S, el de 12,9 GB un 3,2% más cerca que UD-IQ2_XS, el de 15 GB un 3,6% más cerca que UD-IQ2_M y el de 20 GB un 2,7% más cerca que UD-IQ4_XS. No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada (pesos + KV cache + buffers, medido con llama.cpp en CUDA y Mac a 32K de contexto): 9,9 GiB para el archivo de 9,7 GB (demasiado ajustado con display), 13,1 de 16 GiB para el de 12,9 GB, 15,1 de 16 GiB para el de 15 GB y 20,0 de 24 GiB para el de 20 GB.
- GPU recomendadas: RTX 3080 (10 GB) con el archivo de 9,7 GB y expertos de las cuatro últimas capas en CPU; GPU de 16 GB con DMix-IQ2_XS o DMix-IQ2_M; GPU de 24 GB con DMix-IQ4_XS.
- Macs: 16 GB con DMix-IQ1_S (unos 9,4 de 10,7 GiB), 24 GB con DMix-IQ2_M (14,4 de 16 GiB) o DMix-IQ2_XS para contexto largo, 32 GB con DMix-IQ4_XS (unos 19,3 de 21,3 GiB).
- Ajustes de memoria: `-ot "blk\.(36|37|38|39)\.ffn_(gate|up|down)_exps\.=CPU"` ahorra 0,8 GiB con el archivo de 9,7 GB y 1,2 GiB con el de 15 GB, a costa de velocidad no medida; reducir de 32K a 16K ahorra otros 0,4 GiB; KV cache q8_0 ahorra unos 340 MiB a 32K sin deriva medible en el archivo de 15 GB.
- Despliegue: llama.cpp con soporte de Qwen4 (b12973 o posterior), mediante `llama-server`; los archivos son compatibles con endpoints.
- Latencia y throughput: no disponibles; la única cifra es la mejora relativa del ~20% con decodificación especulativa MTP en una prueba con 8 prompts y decodificación greedy en un Mac en modo de bajo consumo.
- Nota del autor: en 10 GB de GPU o Mac de 16 GB puede convenir un modelo más pequeño con más bits por peso, como Inkling 2 Mini (8,9 GB) o MiniCPM5-15B-A2.5B (8,1 GB), aunque no se han hecho pruebas cara a cara.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | 32K+ | Apache 2.0 | Hugging Face | Referencia de calidad; requiere hardware muy superior |
| Qwen4-35B-A3B GGUF (Unsloth, UD-IQ1_S a UD-IQ4_XS) | 35B / 3B | 32K+ | Apache 2.0 | Hugging Face | Mismo consumo GPU por tamaño; DMix queda 2,7-3,6% más cerca del original |
| Inkling 2 Mini (Me-Daniel, Metal GGUF) | no disponible | no disponible | no disponible | Hugging Face | 8,9 GB; alternativa para Mac de 16 GB |
| MiniCPM5-15B-A2.5B (Me-Daniel, GGUF) | 15B / 2,5B activos | no disponible | no disponible | Hugging Face | 8,1 GB; alternativa para GPU de 10 GB |

## Limitaciones y advertencias

- Las cuantizaciones de 1-2 bits del archivo de 9,7 GB degradan notablemente la calidad: deriva unas 2,6 veces más que el archivo de 15 GB y cae al 51% en LiveCodeBench medio frente al 64% del original.
- El modelo requiere llama.cpp b12973 o posterior; versiones anteriores no cargarán la arquitectura Qwen4 ni la capa MTP.
- La tabla de n-gramas (11,5 GB) se lee desde el SSD, por lo que el rendimiento depende de la velocidad del almacenamiento y del espacio libre en disco.
- El contexto de 32K consume parte importante de la VRAM; en GPU de 16 GB con varios monitores el archivo de 12,9 GB a 64K resulta ajustado (13,9 GiB).
- Mover capas de expertos a CPU con `-ot` reduce la memoria pero ralentiza la inferencia en una cuantía no medida por el autor.
- El modo thinking está activado por defecto; sin el muestreo recomendado por Qwen el comportamiento puede degradarse.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de esta cuantización.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la fidelidad de la cuantización en dominios sensibles.
- Las comparaciones con Inkling 2 Mini y MiniCPM5 se basan en el número de bits por peso, no en pruebas directas frente a Qwen4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-15GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Inkling 2 Mini (Metal GGUF): https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF
- MiniCPM5-15B-A2.5B (GGUF): https://huggingface.co/Me-Daniel/MiniCPM5-15B-A2.5B-8GB-GGUF
