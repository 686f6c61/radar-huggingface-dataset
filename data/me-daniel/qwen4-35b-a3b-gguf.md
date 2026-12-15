# Me-Daniel/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen (Alibaba), con 35.000 millones de parámetros totales y 3.000 millones activos por token. Esta ficha corresponde a la cuantización GGUF publicada por el usuario Me-Daniel, optimizada para su uso en equipos Apple Silicon y GPUs NVIDIA de gama consumer mediante llama.cpp. El modelo base emplea una arquitectura híbrida con atención lineal y atención dispersa, e incorpora una tabla de n-gramas de 20.000 millones de parámetros que llama.cpp lee desde el SSD, lo que permite reducir drásticamente el uso de memoria en GPU.

La relevancia de esta publicación radica en que ofrece cuatro tamaños de cuantización (9,7 GB, 12,9 GB, 15 GB y 20 GB) diseñados para encajar en GPUs de 10, 16 y 24 GB y en Macs de 16, 24 y 32 GB, manteniendo una divergencia KL menor frente al modelo original BF16 que las cuantizaciones equivalentes de Unsloth. El autor denomina a esta mezcla de bits "DMix" y la construye a partir de los tensores ajustados de Unsloth, redistribuyendo los bits hacia las capas donde más impacto tienen. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal y atención dispersa (cada 4.ª capa dispersa, el resto lineal) |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); el modelo base se describe como 35B MoE + tabla de n-gramas de 20B |
| Parámetros activos | 3B (3.000 millones) |
| Longitud de contexto | Hasta 64K según la tabla de compatibilidad; 32K en la mayoría de configuraciones |
| Tipos de cuantización | DMix-IQ1_S (9,7 GB), DMix-IQ2_XS (12,9 GB), DMix-IQ2_M (15 GB), DMix-IQ4_XS (20 GB); cada tamaño acompañado de un archivo de tabla n-gramas de 11,5 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos. La arquitectura combina capas de atención lineal con capas de atención dispersa (una de cada cuatro), lo que reduce el coste computacional en contextos largos. Adicionalmente, el modelo incorpora una tabla de n-gramas de 20.000 millones de parámetros que en esta cuantización se almacena en disco y llama.cpp lee desde el SSD mediante memory mapping, de modo que no consume VRAM.

La cuantización DMix se construye a partir de los tensores ajustados de Unsloth y redistribuye los bits según mediciones de impacto. El autor reporta que cada tamaño queda más cerca del original BF16 que su equivalente de Unsloth: el archivo de 9,7 GB mejora un 3,2% frente a UD-IQ1_S, el de 12,9 GB un 3,2% frente a UD-IQ2_XS, el de 15 GB un 3,6% frente a UD-IQ2_M y el de 20 GB un 2,7% frente a UD-IQ4_XS. La métrica empleada es la divergencia KL sobre texto no visto durante la construcción de los archivos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modo "thinking" activado por defecto, con parámetros de muestreo recomendados por Qwen (temp 1.0, top-p 0.95, top-k 20).
- Razonamiento multi-paso y resolución de problemas de código; el autor reporta un 67% de resolución en problemas medios de LiveCodeBench con el archivo de 15 GB (64% el original, 51% el de 9,7 GB).
- Soporte de plantilla Jinja (`--jinja`) para chat y tool calling en llama-server.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se mencionan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional local en Mac de 16 GB: el archivo DMix-IQ1_S (9,7 GB) permite ejecutar el modelo con 32K de contexto en un Mac de 16 GB usando aproximadamente 9,4 de 10,7 GiB de memoria GPU, adecuado para prototipos y uso personal sin conexión.
- Generación de código en estación de trabajo con GPU de 16 GB: el archivo DMix-IQ2_XS (12,9 GB) ocupa 13,1 de 16 GiB con margen para el escritorio y permite 64K de contexto, útil para autocompletado y revisión de código en IDE.
- Servidor de inferencia en GPU de 24 GB: el archivo DMix-IQ4_XS (20 GB) ocupa 20,0 de 24 GiB y ofrece la mayor fidelidad al modelo original dentro de esta familia, adecuado para despliegues con llama-server y plantilla Jinja para tool calling.
- Razonamiento en modo thinking para tareas de análisis: el modelo activa el modo thinking por defecto con los parámetros de muestreo recomendados, lo que lo hace apto para resolución de problemas matemáticos y de lógica en local.
- Evaluación de cuantizaciones y benchmarking: los cuatro tamaños permiten comparar el impacto de la reducción de bits sobre tareas como LiveCodeBench, útil para investigadores que estudian el trade-off memoria-calidad.
- Despliegue en Mac de 24 GB con contexto largo: el archivo DMix-IQ2_XS con `iogpu.wired_limit_mb=19456` permite ampliar el contexto en Macs de 24 GB, orientado a procesamiento de documentos largos.
- Integración en pipelines con llama.cpp: el formato GGUF y la compatibilidad con `llama-server` facilitan su uso en entornos de CI/CD o servicios internos que requieran inferencia local sin dependencia de la nube.

## Benchmarks y rendimiento

| Benchmark | DMix-IQ1_S (9,7 GB) | DMix-IQ2_M (15 GB) | Original BF16 |
|---|---|---|---|
| LiveCodeBench (problemas medios) | 51% | 67% | 64% |
| Divergencia KL frente a BF16 | ~2,6× la del archivo de 15 GB | Referencia de la familia | 0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada a 32K de contexto: 9,9 GiB (DMix-IQ1_S), 13,1 GiB (DMix-IQ2_XS), 15,1 GiB (DMix-IQ2_M), 20,0 GiB (DMix-IQ4_XS).
- GPU recomendadas: RTX 3080 (10 GB) con DMix-IQ1_S y las últimas cuatro capas de expertos en CPU; GPUs de 16 GB con DMix-IQ2_XS o DMix-IQ2_M; GPUs de 24 GB con DMix-IQ4_XS.
- Apple Silicon: Mac de 16 GB con DMix-IQ1_S (~9,4 de 10,7 GiB); Mac de 24 GB con DMix-IQ2_M (14,4 de 16 GiB) o DMix-IQ2_XS para contexto largo; Mac de 32 GB con DMix-IQ4_XS (~19,3 de 21,3 GiB).
- Despliegue: llama.cpp b12973 o posterior con soporte Qwen4; `llama-server` con `--jinja` y `-ngl 99`. No se mencionan vLLM, Ollama ni TGI.
- Ajustes de memoria: `-ot "blk\.(36|37|38|39)\.ffn_(gate|up|down)_exps\.=CPU"` ahorra 0,8 GiB con el archivo de 9,7 GB y 1,2 GiB con el de 15 GB; contexto de 16K ahorra 0,4 GiB; KV cache `q8_0` ahorra unos 340 MiB a 32K.
- Latencia y throughput: no disponibles; el autor indica que el primer prompt es más lento mientras se cachean filas de la tabla desde el SSD y que el impacto del offload a CPU no está medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (DMix, este) | 35B MoE / 3B activos | 32K-64K | Apache 2.0 | GGUF en HF | Cuatro tamaños, KL menor que Unsloth |
| Qwen4-35B-A3B (Unsloth GGUF) | 35B MoE / 3B activos | 32K-64K | Apache 2.0 | GGUF en HF | Referencia de comparación; DMix mejora 2,7-3,6% en KL |
| MiniCPM5-15B-A2.5B (Me-Daniel) | 15B / 2,5B activos | No disponible | No disponible | GGUF en HF | Recomendado por el autor para GPU de 10 GB (8,1 GB) |
| Inkling 2 Mini (Me-Daniel) | No disponible | No disponible | No disponible | GGUF en HF | Recomendado para Mac de 16 GB (8,9 GB) |

## Limitaciones y advertencias

- El archivo de 9,7 GB tiene la mayoría de pesos de expertos a 1-2 bits y se aleja unas 2,6 veces más del original que el de 15 GB; en LiveCodeBench cae al 51% frente al 64% del original.
- La tabla de n-gramas de 11,5 GB se lee desde el SSD; el primer prompt es más lento hasta que el sistema cachea filas, y `--no-mmap` cargaría toda la tabla en RAM.
- El offload de las últimas cuatro capas de expertos a CPU reduce la memoria pero ralentiza la inferencia en una magnitud no medida.
- En Macs, el límite de memoria GPU cableada es reducido por defecto; ampliarlo con `iogpu.wired_limit_mb` requiere cerrar aplicaciones grandes y compartir el resto de memoria con el sistema.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantización deben verificarse en sus respectivas páginas para confirmar condiciones.
- El autor advierte que la comparación con modelos alternativos (MiniCPM5, Inkling 2 Mini) se basa en bits por peso y no en pruebas cara a cara.

## Enlaces

- Hugging Face (cuantización): https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de referencia Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- MiniCPM5-15B-A2.5B (Me-Daniel): https://huggingface.co/Me-Daniel/MiniCPM5-15B-A2.5B-8GB-GGUF
- Inkling 2 Mini (Me-Daniel): https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF
