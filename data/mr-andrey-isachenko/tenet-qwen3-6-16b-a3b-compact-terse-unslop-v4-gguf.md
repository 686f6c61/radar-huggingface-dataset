# mr-andrey-isachenko/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen
Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF es una versión compactada mediante poda de expertos (REAP) y cuantizada en GGUF del modelo Qwen/Qwen3.6-35B-A3B, publicada por el autor mr-andrey-isachenko bajo el sello tenet-lab. El modelo reduce el número de expertos enrutados de 256 a 112 en las 40 capas del backbone (más el bloque NextN MTP `blk.40`), pasando de 35,95B a 17,37B parámetros totales (un -51,69%) manteniendo 3B parámetros activos por token.

El objetivo es ofrecer un modelo MoE con capacidades de codificación, matemáticas y visión que quepa en GPUs de consumo de 12–16 GB y Macs con 16 GB de memoria unificada, con soporte de decodificación especulativa mediante el bloque NextN MTP y un proyector multimodal intacto (`mmproj-model-f16.gguf`). El autor declara una retención del 96,5% de la precisión del modelo original en tareas de código y matemáticas, y publica la receta de compactación y los perfiles de activación para reproducibilidad.

La ficha se centra en la versión cuantizada CKA-Q4_K_M (9,74 GiB) y CKA-IQ3_M (7,23 GiB), ambas calibradas con una matriz de importancia multi-dominio (`imatrix.dat`) que cubre prosa, matemáticas, AST de Pythonполу y diffs unificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloque NextN MTP y torre de visión multimodal (proyector `mmproj`) |
| Parametros totales | 16.920.781.952 (≈16,92B en metadatos del Hub; el autor declara 17,37B tras la compactación) |
| Parametros activos | ≈3B por token (según el autor) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | CKA-Q4_K_M (10,46 GB / 9,74 GiB) y CKA-IQ3_M (7,76 GB / 7,23 GiB); proyector de visión en F16 (0,90 GB) |
| Idiomas soportados | en, zh, ru (según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer MoE con 35,95B parámetros totales y 256 expertos enrutados por capa. La compactación aplicada por tenet-lab combina poda de expertos guiada por activaciones (REAP, "Activation-Calibrated REAP MoE Compaction") que reduce los 256 expertos enrutados a 112 en las 40 capas del backbone y en el bloque NextN MTP `blk.40`, con una destilación forward-KL desde el profesor Top-64. El resultado son 17,37B parámetros totales con 3B activos por token.

Los routers de expertos (`ffn_gate_inp`) se mantienen en F32 y las proyecciones del experto compartido (`ffn_{gate,up,down}_shexp.weight`) se fijan en Q8_0. La cuantización CKA-GGUF se calibra con una matriz de importancia multi-dominio (prosa, matemáticas, AST de Python y diffs unificados). El bloque NextN MTP permite decodificación especulativa con un drafter integrado, y el proyector multimodal se distribuye sin modificar en F16 para evitar deriva en la torre de visión.

## Capacidades
- Generación de texto conversacional con etiquetas think (modo de razonamiento) heredadas de Qwen3.6.
- Razonamiento matemático y resolución de problemas de varios pasos (GSM8K reportado en 91,67% 0-shot con CKA-Q4_K_M).
- Generación de código (HumanEval Pass@1 de 91,67% con CKA-Q4_K_M) y tareas de AppSec/DevSecOps según los tags del autor.
- Capacidades multimodales de imagen-a-texto mediante el proyector `mmproj-model-f16.gguf` (pipeline `image-text-to-text`).
- Decodificación especulativa con el bloque NextN MTP integrado.
- Soporte multilingüe limitado a inglés, chino y ruso según la model card.
- Calibración de rechazos ("low-overrefusal", "false-refusal-calibration") orientada a reducir rechazos falsos en tareas de seguridad y desarrollo.
- Compatible con llama.cpp, Ollama y LM Studio por el formato GGUF.

## Casos de uso
- Asistente de código en estación de trabajo: con 9,74 GiB en Q4_K_M cabe en una RTX 4090 o en un Mac de 16 GB, permitiendo autocompletado, generación de tests y revisión de diffs sin depender de la nube; el bloque NextN MTP acelera la decodificación especulativa en llama.cpp.
- Revisión de seguridad de aplicaciones (AppSec): el autor etiqueta el modelo para DevSecOps y calibración de rechazos, de modo que puede analizar parches y diffs unificados en pipelines de CI/CD sin rechazar peticiones legítimas de análisis.
- Análisis de capturas y diagramas: el proyector de visión en F16 permite pasar imágenes (pantallazos de errores, diagramas de arquitectura) junto a texto para diagnóstico técnico.
- Tutor de matemáticas en local: con 91,67% en GSM8K 0-shot en Q4_K_M, es adecuado para resolución guiada de problemas aritméticos y explicaciones paso a paso en entornos sin conexión.
- Despliegue en edge AI: los 3B parámetros activos por token y el tamaño de 7,23 GiB en IQ3_M permiten ejecutarlo en portátiles con GPU de 10–12 GB o en Macs de 16 GB sin offload por PCIe.
- Evaluación reproducible de compactación MoE: los ficheros `reap_activation_profile.json`, `compact_report.json` e `imatrix.dat` permiten reproducir la poda y comparar recetas con `tenet compact`.
- Agente multi-paso con tool calling: al heredar el formato conversacional de Qwen3.6 y soportar etiquetas think, puede encadenar llamadas a herramientas en flujos de automatización locales.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| GSM8K | Accuracy 0-shot | 91,67 | CKA-Q4_K_M |
| HumanEval | Pass@1 | 91,67 | CKA-Q4_K_M |

El autor declara además una retención del 96,5% de la precisión del Qwen3.6-35B-A3B original en código y matemáticas con CKA-Q4_K_M, y del 93,9% con CKA-IQ3_M. No se han publicado resultados de benchmarks adicionales (MMLU, MMLU-Pro, BBH, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 9,74 GiB con CKA-Q4_K_M; 7,23 GiB con CKA-IQ3_M; añadir 0,90 GB si se usa el proyector de visión F16.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080/4070 Ti para Q4_K_M con margen; GPUs de 10–12 GB (RTX 3060 12 GB, RTX 4070) para IQ3_M.
- Cabe en GPU de consumo: sí, en el rango 12–16 GB para Q4_K_M y 10–12 GB para IQ3_M, según el autor.
- Apple Silicon: Macs con 16 GB de memoria unificada, sin offload por PCIe según la model card.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio; el autor menciona compatibilidad con endpoints y un notebook de Colab para T4.
- Latencia y throughput: no disponibles en la información proporcionada; el autor indica soporte de decodificación especulativa mediante NextN MTP, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-16B-A3B-Compact (este) | ≈16,92B / ≈3B | No disponible | Apache-2.0 | GGUF | Poda REAP de Qwen3.6-35B-A3B; visión; MTP |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B / 3B | No disponible | Apache-2.0 | safetensors | Modelo original sin poda; requiere más VRAM |
| Tenet-Qwen4-16B-A3B-Compact v4 | No disponible | No disponible | Apache-2.0 | GGUF (10,1 GiB) | Variante del mismo autor sobre Qwen4 |
| Tenet-Gemma-4-14B-A4B-Compact v4 | No disponible | No disponible | Apache-2.0 | GGUF (9,7 GiB) | Variante del mismo autor sobre Gemma-4 |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias
- Los benchmarks publicados (GSM8K y HumanEval) están marcados como `verified: false` y proceden del propio autor; conviene validarlos de forma independiente antes de usarlos en producción.
- La poda de expertos de 256 a 112 puede degradar capacidades no cubiertas por la matriz de importancia (por ejemplo, idiomas distintos de en/zh/ru o dominios muy especializados).
- Los idiomas soportados se limitan a inglés, chino y ruso según la model card; el rendimiento en castellano no está documentado.
- La longitud de contexto no se especifica en la información disponible; no debe asumirse la del modelo base sin verificación.
- El modelo hereda los sesgos y el riesgo de alucinación de Qwen3.6-35B-A3B; la calibración de rechazos ("low-overrefusal") puede aumentar la probabilidad de responder a peticiones sensibles que el modelo base rechazaría.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.6-35B-A3B tiene sus propios términos que deben respetarse.
- El repositorio ocupa 35,5 GB e incluye ficheros auxiliares (imatrix, perfiles REAP, informes de compactación) que no son necesarios para la inferencia.
- La model card incluye enlaces promocionales y de pago (AppSec Pro Pack, créditos Foundry); no forman parte del modelo y deben ignorarse al evaluarlo técnicamente.

## Enlaces
- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Colección HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Foundry: https://foundry.tenet-lab.org
- Variante Qwen4-16B: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Variante Qwen4-12B: https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF
- Variante Gemma-4-14B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Variante Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Variante Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
