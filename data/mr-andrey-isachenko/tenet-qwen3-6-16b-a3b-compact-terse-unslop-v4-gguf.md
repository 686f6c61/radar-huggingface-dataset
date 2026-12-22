# mr-andrey-isachenko/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF es un modelo derivado de Qwen/Qwen3.6-35B-A3B, publicado por el usuario mr-andrey-isachenko (tenet-lab). Se trata de una compactación MoE que reduce el modelo base de 35,95B a 17,37B de parámetros totales (una reducción del 51,69%) mediante poda de expertos enrutados (REAP) de 256 a 112 expertos por capa en las 40 capas del backbone, manteniendo 3B de parámetros activos por token. El resultado son pesos GGUF cuantizados con un esquema propio (CKA-GGUF) que caben en GPUs de consumo de 12-16 GB.

La relevancia del modelo radica en su enfoque de compresión agresiva con preservación de capacidades: según el autor, retiene el 96,5% de la precisión del modelo base en tareas de código y matemáticas, con soporte de decodificación especulativa NextN MTP y un proyector de visión multimodal intacto (mmproj-model-f16.gguf). Está orientado a despliegue local en hardware de consumo y a flujos de trabajo de desarrollo y seguridad de aplicaciones (appsec, devsecops).

La ficha se basa exclusivamente en la información publicada en la model card y los metadatos del repositorio de Hugging Face; los datos de benchmarks son los declarados por el autor y no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.6-35B-A3B podado; tag `qwen3_5_moe`, con NextN MTP) |
| Parametros totales | 17,37B (16.920.781.952 según metadatos del Hub) |
| Parametros activos | 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | CKA-Q4_K_M (10,46 GB / 9,74 GiB), CKA-IQ3_M (7,76 GB / 7,23 GiB); routers en F32, shared experts en Q8_0; proyector visión en F16 |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer con arquitectura Mixture-of-Experts. La compactación aplica REAP (poda de expertos enrutados) calibrada con perfiles de activación: se reduce de 256 a 112 expertos enrutados en las 40 capas del backbone, más el bloque NextN MTP (blk.40). El proceso se complementa con destilación forward-KL desde el profesor Top-64 y cuantización CKA-GGUF ajustada a la tarea. Los routers (`ffn_gate_inp`) permanecen en F32 y las proyecciones de shared experts (`ffn_{gate,up,down}_shexp.weight`) se fijan en Q8_0, calibradas con una matriz de importancia (`imatrix.dat`) que combina prosa, matemáticas, AST de Python y diffs unificados.

La model card menciona etiquetas think, modo de razonamiento y soporte de decodificación especulativa mediante NextN MTP. También se conserva sin modificaciones el proyector de visión multimodal (`mmproj-model-f16.gguf`, 0,90 GB), lo que habilita la entrada de imagen y texto. El autor declara una retención del 96,5% de capacidad con CKA-Q4_K_M y del 93,9% con CKA-IQ3_M respecto al modelo base.

## Capacidades

- Generación de texto y razonamiento en modo conversacional, con etiquetas think para razonamiento explícito.
- Generación de código y matemáticas (orientado a coding y appsec según los tags).
- Capacidades multimodales de visión: pipeline `image-text-to-text` con proyector F16.
- Soporte de decodificación especulativa con NextN MTP, que acelera la inferencia en llama.cpp.
- Multilingüe en inglés, chino y ruso.
- Calibración de rechazos (tags `low-overrefusal`, `false-refusal-calibration`), pensada para reducir rechazos falsos en tareas técnicas.
- Compatible con endpoints y despliegue en llama.cpp, Ollama y LM Studio.

## Casos de uso

- Desarrollo local en portátil o GPU de consumo: con 9,74 GiB en Q4_K_M cabe en GPUs de 12-16 GB y Macs de 16 GB, permitiendo asistencia de código sin conexión a la nube.
- Revisión de código y seguridad de aplicaciones (appsec): el modelo está afinado con tags de devsecops y appsec, y puede usarse para analizar diffs y detectar patrones inseguros en pipelines de CI.
- Generación de código en producción: la retención declarada del 96,5% en HumanEval Pass@1 (91,67 según el autor) lo hace adecuado para autocompletado y generación de funciones en entornos con restricciones de VRAM.
- Resolución de problemas matemáticos: GSM8K con 91,67 de precisión declarada en Q4_K_M lo hace viable para tutores o asistentes de cálculo en local.
- Asistente multimodal de documentos: el proyector de visión permite describir imágenes, capturas de pantalla o diagramas técnicos junto con texto.
- Despliegue air-gapped: al ser GGUF y Apache-2.0, puede ejecutarse en entornos sin red para auditorías de seguridad o análisis de código propietario.
- Atención al cliente multilingüe: soporte de en, zh y ru para conversaciones multi-turno en local.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente), medidos en llama.cpp con CUDA y cuantización CKA-Q4_K_M:

| Benchmark | Métrica | Valor |
|---|---|---|
| GSM8K | Accuracy (0-shot, CKA-Q4_K_M) | 91,67 |
| HumanEval | Pass@1 (CKA-Q4_K_M) | 91,67 |

La model card indica además una retención del 96,5% de capacidad con CKA-Q4_K_M y del 93,9% con CKA-IQ3_M respecto a Qwen3.6-35B-A3B. No se han publicado en la información disponible resultados comparativos con otros modelos ni datos de MMLU u otros benchmarks.

## Requisitos de hardware

- VRAM estática: 9,74 GiB con CKA-Q4_K_M (10,46 GB en disco) y 7,23 GiB con CKA-IQ3_M (7,76 GB en disco).
- Proyector de visión opcional: 0,90 GB (858 MiB) en F16.
- GPU recomendadas: 12-16 GB para Q4_K_M (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090); 10-12 GB para IQ3_M.
- Apple Silicon: cabe en Macs de 16 GB de memoria unificada.
- Despliegue: llama.cpp, Ollama, LM Studio; compatible con endpoints. No se menciona soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la model card menciona soporte de decodificación especulativa NextN MTP para acelerar la inferencia, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-16B-A3B (este) | 17,37B | 3B | No disponible | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B | 3B | No disponible | No disponible en la ficha | HF |
| Tenet-Qwen4-16B-A3B (misma familia) | No disponible | No disponible | No disponible | No disponible | GGUF en HF |
| Tenet-Gemma-4-14B-A4B (misma familia) | No disponible | No disponible | No disponible | No disponible | GGUF en HF |

La comparativa se limita a los modelos citados en la model card; no hay datos de benchmarks de los alternativos en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks (GSM8K y HumanEval con 91,67) son declarados por el autor y no están verificados de forma independiente.
- La poda de expertos (51,69% de reducción) implica una pérdida de capacidad declarada del 3,5% en Q4_K_M y del 6,1% en IQ3_M respecto al modelo base; en tareas fuera de código y matemáticas la degradación puede ser mayor y no está medida.
- La longitud de contexto no está documentada en la información disponible; no debe asumirse la del modelo base sin verificación.
- Idiomas limitados a inglés, chino y ruso; el rendimiento en castellano no está evaluado.
- La cuantización CKA-GGUF es un esquema propio del autor; la compatibilidad con herramientas distintas de llama.cpp/Ollama/LM Studio no está garantizada.
- Riesgo de alucinación propio de modelos de 3B activos, especialmente en tareas de razonamiento largo o con contexto extenso.
- Aunque la licencia es Apache-2.0, la procedencia del modelo base y las condiciones de la destilación deben revisarse antes de uso comercial en producción.
- El repositorio tiene 6.480 descargas y 1 like en el momento de la consulta; la adopción comunitaria es baja, lo que reduce la validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Dataset SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
