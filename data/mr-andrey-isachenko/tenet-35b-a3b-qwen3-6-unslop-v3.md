# mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3

## Resumen

Tenet-35B-A3B-Qwen3.6-Unslop-v3 es un ajuste fino (fine-tune) del modelo MoE Qwen/Qwen3.6-35B-A3B, publicado por el usuario mr-andrey-isachenko dentro de la familia Tenet v3. El modelo aplica lo que el autor denomina trabajo de "de-refusal" y "de-slop" mediante su motor Lancet, y se finaliza con una etapa de GRPO (optimización por política relativa a grupo) con filtros de compuerta, orientada a reducir rechazos innecesarios y texto redundante en tareas conversacionales, de agentes y de programación.

El checkpoint se exporta en FP8 (E4M3) listo para proveedores, sin código personalizado ni `trust_remote_code`, por lo que puede cargarse directamente en vLLM, proveedores de OpenRouter, GGUF y MLX. El modelo tiene 35.951.822.704 parámetros totales en formato de mezcla de expertos (MoE) con aproximadamente 3B de parámetros activos por token, y se distribuye bajo licencia Apache-2.0. Su relevancia radica en que ofrece una alternativa afinada con soporte declarado de tool calling, razonamiento agéntico, decodificación especulativa (MTP) y cuantización FP8, manteniendo la licencia permisiva del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen3_5_moe`, multimodal image-text-to-text) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3B (según la denominación A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (E4M3) en el checkpoint principal; GGUF y MLX mencionados como formatos de exportación compatibles |
| Idiomas soportados | Inglés, chino, ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (FP8 E4M3); GGUF y MLX como formatos alternativos |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base Qwen/Qwen3.6-35B-A3B, una arquitectura MoE de 35.951.822.704 parámetros totales con alrededor de 3B de parámetros activos por token, etiquetada en el Hub como `qwen3_5_moe` y con capacidad image-text-to-text. Sobre esa base, el autor aplica un proceso de ajuste denominado Tenet v3, en el que el motor Lancet realiza un trabajo quirúrgico de reducción de rechazos (de-refusal) y eliminación de texto redundante (de-slop), seguido de una etapa de GRPO con compuertas de filtrado (gated unslop GRPO) y exportación a FP8 (E4M3).

El entrenamiento se apoya en tres conjuntos de datos declarados: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Las etiquetas del modelo mencionan explícitamente GRPO, uso de herramientas (tool-use), razonamiento agéntico, programación, decodificación especulativa (MTP) y conversación. No se proporciona en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset. Tampoco se detalla si hubo fases adicionales de RLHF o DPO más allá del GRPO indicado. El autor publica un informe técnico y un paper v4 con DOI de Zenodo como referencia de metodología.

## Capacidades

- Generación de texto conversacional en inglés, chino y ruso.
- Razonamiento matemático y resolución de problemas (evaluado en MATH-500 y GSM8K).
- Generación y asistencia de programación (etiqueta `coding`).
- Soporte de tool calling / function calling (etiqueta `tool-use`).
- Razonamiento agéntico y multi-paso (etiqueta `agentic`).
- Capacidad multimodal image-text-to-text heredada del modelo base, según el pipeline declarado.
- Decodificación especulativa mediante MTP (multi-token prediction), orientada a reducir latencia.
- Modo conversacional con reducción de rechazos y de texto redundante ("unslop").
- Compatibilidad declarada con vLLM, OpenRouter, GGUF y MLX sin código personalizado.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con menor tasa de rechazos gracias al trabajo de "de-refusal" del motor Lancet, lo que resulta adecuado para flujos donde el modelo base tendía a derivar a un humano de forma innecesaria.
- Generación de código en producción: al soportar tool calling y estar etiquetado como `coding`, puede integrarse en pipelines de CI/CD para sugerencias de parches, generación de tests o revisión asistida de código.
- Agentes autónomos con uso de herramientas: la combinación de `agentic`, `tool-use` y decodificación especulativa MTP permite construir agentes multi-paso con latencia reducida en entornos de proveedor (OpenRouter, vLLM).
- Análisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico para tareas de diagnóstico de incidentes y generación/razonamiento sobre SQL, útil en herramientas de observabilidad y SRE.
- Asistencia matemática y educativa: los resultados declarados en MATH-500 (0.824) y GSM8K (0.943) lo hacen adecuado para tutores automáticos y resolución guiada de problemas.
- Despliegue en proveedores gestionados: al exportarse en FP8 (E4M3) sin `trust_remote_code`, encaja directamente en infraestructuras de inferencia tipo vLLM u OpenRouter para servir la API a aplicaciones de terceros.
- Evaluación de instrucciones y formato estricto: con 0.828 de precisión estricta a nivel de prompt en IFEval, es utilizable en tareas que exigen seguir formatos y restricciones de salida de forma consistente.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (fuente: Tenet OpenEvals sobre vLLM; métricas no verificadas externamente):

| Dataset | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0.828096 |
| IFEval | Instruction-level Strict Accuracy | 0.882494 |
| MATH-500 | Accuracy | 0.824 |
| GSM8K | Strict Match | 0.943897 |
| GSM8K | Accuracy | 0.943139 |
| GSM8K | Flexible Extract | 0.943139 |
| GPQA Diamond | Accuracy | 0.434343 |
| GPQA Diamond | Zero-shot Accuracy | 0.434343 |
| MMLU-Pro | Accuracy | 0.746032 |

No se han publicado en la información disponible resultados comparativos frente a modelos de referencia en estos mismos benchmarks, ni datos de HumanEval u otros benchmarks de código.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint principal está en FP8 (E4M3) con 35.951.822.704 parámetros totales, lo que implica aproximadamente 36 GB de pesos en FP8; con overhead de activaciones y KV cache, se recomienda al menos 40-48 GB de VRAM para el checkpoint FP8. Para cuantizaciones GGUF/MLX de menor precisión (Q4/Q5), la huella se reduce notablemente, aunque no se especifican tamaños concretos en la información disponible.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para el checkpoint FP8 sin cuantización adicional; GPU con 48 GB (L40S, A6000) como mínimo práctico para FP8.
- Cabe en consumer GPU: no en el checkpoint FP8 completo; sería necesario recurrir a cuantizaciones GGUF/MLX de baja precisión (4-5 bits) para acercarse a GPUs de 24 GB (RTX 4090), si bien el tamaño exacto resultante no está disponible en la información proporcionada.
- Opciones de despliegue: vLLM (soporte declarado, también usado en la evaluación), OpenRouter, GGUF (llama.cpp, Ollama) y MLX (Apple Silicon).
- Latencia y throughput estimados: no disponibles. La etiqueta MTP (multi-token prediction) sugiere soporte de decodificación especulativa para reducir latencia, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-35B-A3B-Qwen3.6-Unslop-v3 | ~35.95B totales / ~3B activos (MoE) | No disponible | IFEval 0.828; MATH-500 0.824; GSM8K 0.943; MMLU-Pro 0.746 | Apache-2.0 | Hugging Face, vLLM, OpenRouter, GGUF, MLX |
| Qwen/Qwen3.6-35B-A3B (modelo base) | ~35.95B totales / ~3B activos (MoE) | No disponible | No disponible en la información proporcionada | Apache-2.0 (según la licencia del fine-tune) | Hugging Face |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF (familia Tenet v4) | ~16B compactado (MoE REAP) | No disponible | 96.5% retención en coding y math según el autor | No disponible | Hugging Face (tenet-lab) |

El modelo base Qwen/Qwen3.6-35B-A3B es la referencia directa, pero no se han publicado en la información disponible sus cifras de benchmarks para comparar directamente. La familia Tenet v4 Compact se presenta como alternativa más ligera (<10 GiB en GGUF) con retención declarada del 96.5% en coding y math. No hay datos suficientes para comparar con otros MoE de tamaño similar como DeepSeek-MoE o Mixtral.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen3.6, hereda los sesgos del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual (por ejemplo, TruthfulQA) ni tasas de alucinación; en tareas de razonamiento (GPQA Diamond 0.434) el rendimiento es moderado, lo que sugiere cautela en dominios científicos complejos.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada en la información proporcionada; los idiomas declarados son inglés, chino y ruso, sin soporte documentado de español.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de licencia; no obstante, el autor comercializa un "AppSec Pro Pack" de pago, por lo que conviene revisar los términos de la familia Tenet si se va a redistribuir.
- Caveats para producción: los benchmarks son declarados por el autor y no están verificados externamente (`verified: false` en el model-index); el modelo ha sufrido trabajo de "de-refusal", lo que puede reducir salvaguardas en dominios sensibles; el checkpoint FP8 requiere hardware de gama alta (≥40 GB VRAM) para inferencia sin cuantización adicional; el autor recomienda no usar `trust_remote_code`, lo que es una ventaja para despliegue, pero obliga a usar versiones de vLLM/transformers compatibles con FP8 y `qwen3_5_moe`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web del proyecto: https://tenet-lab.org
- Colección Tenet v3 en Hugging Face: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Espacio de inspección FP8 y abliteración: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Foundry (recetas REAP y auditoría): https://foundry.tenet-lab.org
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
