# mr-andrey-isachenko/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4 es una versión compactada y cuantizada del modelo multimodal Qwen3.6-35B-A3B, distribuida en formato GGUF por el autor independiente mr-andrey-isachenko (organización Tenet Lab). El modelo reduce la arquitectura MoE original de 256 expertos enrutados a 112 expertos mediante una técnica propietaria de compactación REAP calibrada por activaciones, manteniendo 40 capas del backbone y el módulo NextN MTP de decodificación especulativa. El resultado son 16.920.781.952 parámetros totales con aproximadamente 3B parámetros activos por token, lo que permite ejecutarlo en GPUs de consumo de 12-16 GB sin offload PCIe.

La relevancia de esta ficha radica en que demuestra una vía práctica de reducir un MoE de 35B a 17B con una retención declarada del 96,5% en precisión de código y matemáticas (GSM8K y HumanEval), algo que el propio autor contrasta con una ablación de poda ingenua que solo retiene el 25,4%. Incluye además un proyector de visión multimodal intacto (`mmproj-model-f16.gguf`) y soporte para decodificación especulativa mediante el drafter NextN MTP integrado.

El modelo se publica bajo licencia Apache-2.0, con pesos en formato GGUF compatibles con llama.cpp, Ollama y LM Studio, y está orientado a tareas de generación de código, AppSec (seguridad de aplicaciones) y razonamiento matemático en entornos con hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con 40 capas de backbone, 112 expertos enrutados (compactados desde 256), expertos compartidos, y módulo NextN MTP para decodificación especulativa |
| Parametros totales | 16.920.781.952 (16,92B) |
| Parametros activos | Aproximadamente 3B por token (A3B) |
| Longitud de contexto | No disponible (la configuración de ejemplo de llama-server usa `-c 16384`, pero no se especifica el máximo del modelo) |
| Tipos de cuantizacion | CKA-Q4_K_M (9,74 GiB), CKA-IQ3_M (7,23 GiB), proyector de visión F16 (858 MiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con `imatrix.dat`, `reap_activation_profile.json` y `compact_report.json` para reproducibilidad |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer MoE multimodal con 256 expertos enrutados. La compactación aplicada por Tenet Lab reduce ese número a 112 expertos en todas las 40 capas del backbone más el bloque MTP `blk.40`, es decir, una reducción del 51,69% en parámetros totales (de 35,95B a 17,37B declarados). El proceso combina tres técnicas: compactación REAP calibrada por activaciones empíricas (perfil de 41 bloques), destilación forward-KL desde el modelo profesor Top-64, y cuantización CKA-GGUF ajustada a la tarea con una importance matrix multidominio que incluye prosa, matemáticas, AST de Python y diffs unificados.

Los routers de expertos (`ffn_gate_inp`) se mantienen en F32 y las proyecciones de expertos compartidos (`ffn_{gate,up,down}_shexp.weight`) se fijan en Q8_0 para preservar la calidad de enrutamiento. El proyector de visión multimodal se conserva intacto en F16, lo que permite mantener capacidades image-text-to-text sin deriva. El módulo NextN MTP actúa como drafter de decodificación especulativa integrado, compatible con llama.cpp.

## Capacidades

- Generación de texto y razonamiento general en modo conversacional.
- Generación de código con retención declarada del 91,67% en HumanEval pass@1 (Q4_K_M).
- Razonamiento matemático con 91,67% en GSM8K 0-shot (Q4_K_M).
- Capacidades multimodales de visión (image-text-to-text) mediante el proyector `mmproj-model-f16.gguf`.
- Decodificación especulativa con el drafter NextN MTP integrado.
- Orientación específica a AppSec (seguridad de aplicaciones), con flujo de triaje determinista de dos turnos verificado en sandbox mediante `tenet audit`.
- Estilo de respuesta "terse-unslop" (conciso y sin relleno), según la nomenclatura del autor.
- Compatibilidad con endpoints OpenAI a través de llama-server (`--api-base http://127.0.0.1:8000/v1`).
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Triaje de seguridad de aplicaciones (AppSec): el modelo está específicamente ajustado para auditorías deterministas de dos turnos contra un servidor llama-server local, con el comando `tenet audit ./your-repo`, lo que permite ejecutar análisis de seguridad en entornos air-gapped sin enviar código a la nube.
- Asistencia de código en estaciones de trabajo con GPU de consumo: con 9,74 GiB en Q4_K_M, cabe en GPUs de 12-16 GB y permite autocompletado, generación de funciones y explicación de código con latencia local.
- Razonamiento matemático en portátiles: la variante IQ3_M (7,23 GiB) permite ejecutar GSM8K con 88,33% de acierto en GPUs de 10-12 GB o Macs con 16 GB de memoria unificada, útil para tutoría o verificación de cálculos.
- Procesamiento de documentos con imágenes: gracias al proyector de visión F16, se pueden enviar capturas de pantalla, diagramas o páginas escaneadas junto con texto para extracción de información o respuesta a preguntas visuales.
- Despliegue en entornos con restricciones de red: al ser GGUF y compatible con Ollama y llama.cpp, puede ejecutarse completamente offline, lo que encaja en auditorías de código propietario o datos sensibles que no pueden salir de la organización.
- Prototipado rápido de agentes de código: la decodificación especulativa NextN MTP reduce la latencia en generación de código, lo que mejora la experiencia en bucles de agente multi-paso sobre repositorios locales.
- Investigación sobre compactación de MoE: los archivos `reap_activation_profile.json` y `compact_report.json` permiten reproducir el proceso de compactación con `tenet compact` sobre el checkpoint original, útil para estudiar técnicas de poda de expertos.

## Benchmarks y rendimiento

Resultados declarados por el autor con llama.cpp CUDA, `temp=0`, modo non-thinking, sin solapamiento con el split de test:

| Checkpoint | Expertos | GGUF estático | GSM8K (0-shot) | HumanEval (pass@1) | Media macro | Retención vs 35B | WikiText-2 PPL (80 chunks) |
|---|---|---|---|---|---|---|---|
| `ggml-org/Qwen3.6-35B-A3B` (Q4_K_M) | 256 | 19,13 GiB | 93,33% | 96,67% | 95,00% | 100,0% | 6,72 ± 0,12 |
| Compact-v4 (CKA-Q4_K_M, REAP + Top-64 KL) | 112 | 9,74 GiB | 91,67% | 91,67% | 91,67% | 96,5% | 9,04 ± 0,17 |
| Compact-v4 (CKA-IQ3_M, REAP + Top-64 KL) | 112 | 7,23 GiB | 88,33% | 90,00% | 89,17% | 93,9% | 9,34 ± 0,18 |
| Ablación: poda ingenua solo de pesos (Q4_K_M, sin perfil ni KD) | 96 | 8,57 GiB | 8,33% | 40,00% | 24,17% | 25,4% | 37,03 ± 0,82 |

## Requisitos de hardware

- VRAM estimada para inferencia: 9,74 GiB en CKA-Q4_K_M y 7,23 GiB en CKA-IQ3_M, más 858 MiB adicionales si se carga el proyector de visión F16.
- GPU recomendadas: GPUs de consumo de 12-16 GB para Q4_K_M (por ejemplo, RTX 4070 Ti, RTX 4080, RTX 4090); GPUs de 10-12 GB o portátiles para IQ3_M.
- Cabe en GPU de consumo: sí, según el autor, en GPUs de 12-16 GB y en Macs Apple Silicon de 16 GB, con cero offload PCIe.
- Opciones de despliegue: llama.cpp (`llama-server -hf ... -ngl 99`), Ollama (`ollama run hf.co/tenet-lab/...:Q4_K_M`), LM Studio, y el CLI `tenet-lab` (v0.3.9+) para inspección y compactación.
- Latencia y throughput: no disponibles de forma numérica; el autor destaca la decodificación especulativa NextN MTP como mecanismo de aceleración, pero no publica tokens/s.
- Notebook de un clic para Google Colab T4 disponible en el repositorio del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | GSM8K | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| Tenet-Qwen3.6-16B-A3B Compact v4 (Q4_K_M) | 16,92B | ~3B | No disponible | 91,67% | 91,67% | Apache-2.0 | GGUF |
| Qwen3.6-35B-A3B (original, Q4_K_M) | 35,95B | ~3B | No disponible | 93,33% | 96,67% | Apache-2.0 (según modelo base) | GGUF |
| Tenet-Qwen3.5-4B-Terse-Unslop-v4 | 4B (denso) | 4B | No disponible | No disponible | No disponible | Apache-2.0 | GGUF |
| Tenet-Gemma-4-E4B-Terse-Unslop-v4 | No disponible | No disponible | No disponible | No disponible | No disponible | Apache-2.0 | GGUF |

La comparación principal es contra el modelo base Qwen3.6-35B-A3B: el compactado reduce el tamaño en disco un 49% (de 19,13 GiB a 9,74 GiB) a cambio de una pérdida de 1,66 puntos en GSM8K y 5 puntos en HumanEval. Frente a las variantes Edge del mismo autor (4B y Gemma-4-E4B), el modelo de 16B ofrece mayor precisión bruta pero requiere el doble de VRAM.

## Limitaciones y advertencias

- El modelo es una compactación de terceros sobre Qwen3.6-35B-A3B; no es una versión oficial de Qwen y sus benchmarks no han sido verificados de forma independiente.
- La pérdida de calidad frente al original es medible: la perplejidad en WikiText-2 sube de 6,72 a 9,04 (Q4_K_M), un incremento del 34,5%, lo que sugiere degradación en texto general aunque se mantenga en código y matemáticas.
- La retención del 96,5% se declara solo sobre GSM8K y HumanEval; no hay datos sobre otros benchmarks (MMLU, razonamiento multilingüe, visión) en la información disponible.
- Los idiomas soportados no están documentados; no se puede garantizar calidad fuera del inglés.
- El modelo está orientado a código y AppSec; su estilo "terse" puede producir respuestas demasiado escuetas en contextos conversacionales generales.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la compactación de expertos y la cuantización IQ3_M (retención del 93,9%).
- La licencia Apache-2.0 permite uso comercial, pero el autor ofrece un add-on "AppSec Pro v4" de pago (49 USD) cuyas condiciones no se detallan en la información disponible.
- El soporte de tool calling y agentes no está confirmado explícitamente en la model card.
- El repositorio incluye enlaces a un sitio externo (tenet-lab.org) con precios; conviene verificar la procedencia y reproducibilidad de los artefactos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Organización Tenet Lab en Hugging Face: https://huggingface.co/tenet-lab
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web del proyecto: https://tenet-lab.org
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI `tenet-lab`: https://pypi.org/project/tenet-lab/
- Variante Edge Qwen 4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
- Variante Edge Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
