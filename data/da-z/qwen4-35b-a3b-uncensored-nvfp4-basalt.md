# da-z/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

`da-z/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt` es un paquete cuantizado en formato `.basalt` del modelo Qwen4-35B-A3B en su variante "uncensored" (abliterated), desarrollado por el usuario da-z a partir del checkpoint de OpenUncensored. El modelo subyacente es un Mixture-of-Experts (MoE) de la familia Qwen4 con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, editado mediante técnicas de abliteration sobre las capas 8 a 33 para reducir los rechazos del modelo original.

Este repositorio no es un modelo nuevo, sino una conversión de precisión: cuantiza los expertos enrutados a NVFP4, las proyecciones densas y la cabeza de salida a int8, las hyper-connections a FP8 y añade dos drafters (MTP y DFlash 2) para decodificación especulativa. El resultado es un único archivo de 32,02 GiB pensado para ejecutarse en GPUs NVIDIA Blackwell (sm_120) mediante el motor Basalt, lo que permite desplegar un modelo MoE multimodal de 35B en una tarjeta de consumo de 16 GB.

Su relevancia radica en la combinación de tres factores: cuantización agresiva con preservación de calidad (KLD de 0,1341 frente a la referencia BF16), aceleración por drafters entrenados y un pipeline multimodal image-text-to-text. La licencia Apache 2.0 facilita su uso comercial, aunque la eliminación deliberada de salvaguardas plantea consideraciones éticas y de responsabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con hyper-connections y torre de visión |
| Parametros totales | 35B (aproximado, según nomenclatura A3B) |
| Parametros activos | 3B (aproximado, según nomenclatura A3B) |
| Longitud de contexto | No disponible (benchmarks evaluados hasta 64K tokens) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 por fila (proyecciones densas y cabeza de salida), FP8 E4M3 (hyper-connections), IQ4_NL (tabla N-gram), Q8_0 (embeddings y proyecciones DFlash 2) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`, archivo único de 32,02 GiB, SHA-256 `78007d80d2defb1fb1f574b4a2b361aff6ac26390e14cb3ef029522f75118c53`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer Mixture-of-Experts de la familia Qwen4 con 35B parámetros totales y 3B activos. Sobre ese checkpoint, OpenUncensored aplicó una edición de abliteration que modifica las capas 8 a 33 para reducir los rechazos del modelo ante peticiones que el original declinaría. Este repositorio no entrena el modelo, sino que realiza una conversión de precisión con el script `tools/convert/convert.py` de Basalt (commit `2c7b02ca`): los expertos enrutados se redondean de BF16 a NVFP4 con escalas ponderadas y feedback de error GPTQ contra las estadísticas del propio modelo; las proyecciones densas y la cabeza de salida pasan a int8 con una escala FP32 por fila; las hyper-connections a FP8 E4M3; la tabla N-gram a IQ4_NL (10,7 GiB) y los embeddings a Q8_0.

Se añaden dos drafters para decodificación especulativa: el MTP de Qwen (revisión `e45bb952`, con vocabulario de draft) y el DFlash 2 de RadixArk/Qwen4-35B-A3B-Dflash2 (proyecciones Q8_0, entrenado sobre el modelo original). La torre de visión se conserva del checkpoint original, lo que mantiene la capacidad image-text-to-text. El paquete resultante tiene las mismas 20 secciones que el paquete oficial de Basalt, con diferencias de 32 bytes en un archivo de vocabulario y 200 bytes de metadatos.

## Capacidades

- Generación de texto en modo conversacional y de prosa.
- Razonamiento de múltiples pasos y soporte de salida estructurada (JSON y tool calling), donde DFlash 2 rinde aproximadamente un 6% más rápido que MTP.
- Capacidades multimodales image-text-to-text heredadas de la torre de visión del checkpoint original.
- Decodificación especulativa mediante dos drafters intercambiables (`--drafter mtp` o DFlash 2 por defecto).
- Modo "uncensored": el modelo está editado para reducir rechazos, lo que amplía el rango de respuestas pero elimina salvaguardas.
- Contexto largo: los benchmarks de prefill se han medido hasta 64K tokens, aunque la longitud máxima de contexto no está documentada en la información disponible.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con el Qwen4-35B-A3B original, ya que las capas 8 a 33 están modificadas de forma deliberada y documentada.
- Generación de código y salida estructurada en pipelines de CI/CD: el soporte de tool calling y JSON con DFlash 2 (un 6% más rápido que MTP en salida estructurada) lo hace adecuado para tareas de extracción de datos y generación de parches automatizados.
- Procesamiento de documentos con imagen y texto: al mantener la torre de visión, puede usarse para extraer información de capturas, diagramas o PDFs escaneados en flujos de digitalización.
- Asistentes conversacionales sin filtros editoriales: para aplicaciones donde el operador asume la responsabilidad del contenido (por ejemplo, análisis de contenido sensible en investigación periodística o forense), la reducción de rechazos evita bloqueos no deseados.
- Evaluación de cuantización NVFP4 en hardware Blackwell: el paquete sirve como referencia práctica para medir la pérdida de calidad (KLD 0,1341, top-1 91,03%) frente a BF16 en un MoE de 35B.
- Despliegue en GPU de consumo: con 32,02 GiB de archivo y ejecución en RTX 5080 de 16 GB con 60 GB de RAM (usando `--ple-io ram`), es viable para prototipado local de un modelo MoE de 35B con contexto largo.
- Benchmarking de decodificación especulativa: permite comparar MTP frente a DFlash 2 en distintos tipos de salida (conversación, JSON, prosa) sobre el mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos proporcionados son de velocidad y calidad de cuantización medidos con el harness de Basalt.

Velocidad en RTX 5080 16 GB (PCIe 5.0 x16, 60 GB RAM, Basalt 0.7.3, `basalt-bench --seed 1 --kv int8 --ple-io ram`, tokens por segundo):

| Test | Este archivo | Paquete oficial (modelo original) |
|---|---:|---:|
| Prefill, prompt de 32K tokens | 20.4K, 20.8K | 20.1K, 20.2K |
| Conversación | 339, 360 | 368, 349 |
| Salida estructurada | 710, 734 | 710, 700 |
| Prosa | 295, 302 | 312, 297 |
| Decode plano sin drafter (conversación) | 181, 176 | 172, 188 |

Preset comunitario (`basalt-bench --community`, en frío, drafter DFlash 2 por defecto): decode de 525 para este archivo frente a 522 para el paquete oficial. Prefill a 16K y 64K tokens: 18,1K y 18,7K para este archivo, 17,0K y 18,6K para el oficial. Las diferencias entre paquetes están dentro de la variación entre ejecuciones (hasta ~8%).

Calidad frente a la referencia BF16 del Qwen4-35B-A3B original (suite de Basalt, 410 conversaciones, 201.448 tokens de asistente, `--kv int8`):

| Paquete | KLD | Top-1 | Ratio PPL |
|---|---:|---:|---:|
| Este archivo | 0.1341 ± 0.0070 | 91.03% | 1.126 |
| Paquete oficial (modelo original) | 0.0719 ± 0.0038 | 93.65% | 1.046 |

La comparación no es homogénea: la referencia es el modelo original y la abliteration modifica las capas 8 a 33, por lo que la KLD incluye tanto el error de redondeo como la diferencia intencional de la edición. No se ha construido una referencia BF16 del propio modelo abliterated.

## Requisitos de hardware

- VRAM estimada: el archivo ocupa 32,02 GiB; con `--ple-io ram` parte de los pesos (tabla N-gram, 10,7 GiB) se descargan a RAM, permitiendo ejecución en una GPU de 16 GB con 60 GB de RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell (sm_120) por el formato NVFP4; el benchmark se realizó en RTX 5080 de 16 GB. No hay datos para A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 5080 16 GB con 60 GB de RAM del sistema, según la configuración medida.
- Opciones de despliegue: motor Basalt 0.7.0 o superior (`basalt serve`), con drafters MTP o DFlash 2 seleccionables. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles con el formato `.basalt`.
- Latencia y throughput: prefill de 18,1K–20,8K tokens/s; decode de 295–734 tokens/s según tipo de salida y drafter; 525 tokens/s en preset comunitario con DFlash 2. Medido con un solo request y prompts cortos; no se han medido contextos largos ni peticiones en paralelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este archivo (Qwen4-35B-A3B-Uncensored NVFP4 Basalt) | 35B totales, 3B activos | No disponible (evaluado hasta 64K) | NVFP4 + int8 + FP8, `.basalt` 32,02 GiB | Apache 2.0 | Abliterated, con MTP y DFlash 2 |
| Paquete oficial Qwen4-35B-A3B-Basalt (jesdga) | 35B totales, 3B activos | No disponible | Basalt, mismas 20 secciones | Apache 2.0 (heredada) | Modelo original sin abliteration; KLD 0,0719 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales, 3B activos | No disponible | Checkpoint BF16 (revisión `0b86787a`) | Apache 2.0 | Base de este paquete, sin cuantizar |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | Proyecciones Q8_0 | No disponible | Drafter DFlash 2, entrenado sobre el modelo original |

## Limitaciones y advertencias

- La abliteration modifica las capas 8 a 33 de forma deliberada: el modelo puede producir contenido dañino, ofensivo o falso con mayor frecuencia que el original. La responsabilidad de uso recae en el operador.
- La KLD de 0,1341 frente a la referencia BF16 no separa el error de cuantización de la diferencia intencional por abliteration; no existe una referencia BF16 del propio modelo abliterated para aislar ambos efectos.
- Los drafters MTP y DFlash 2 se entrenaron sobre el modelo original, no sobre la versión abliterated; con MTP los drafts son algo más cortos en conversación y prosa, lo que reduce la aceleración en esos modos.
- Los benchmarks de velocidad usan prompts cortos y un único request; no se han medido contextos largos ni concurrencia, por lo que el throughput en producción con múltiples usuarios es desconocido.
- El formato `.basalt` requiere Basalt 0.7.0 o superior y GPUs NVIDIA Blackwell (sm_120); no hay soporte documentado para otros motores de inferencia ni para GPUs no Blackwell.
- La longitud máxima de contexto no está documentada en la información disponible; los benchmarks llegan a 64K tokens pero no confirman el límite del modelo.
- Los idiomas soportados no están documentados.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de salvaguardas puede incumplir políticas de proveedores o marcos regulatorios según el sector.

## Enlaces

- Hugging Face: https://huggingface.co/da-z/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Modelo base (abliterated): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Paquete oficial de Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Suite de calidad de Basalt: https://huggingface.co/datasets/jesdga/basalt-quality-v2
- Evaluación de rechazos de OpenUncensored: https://huggingface.co/datasets/OpenUncensored/uncensored-agent-eval
