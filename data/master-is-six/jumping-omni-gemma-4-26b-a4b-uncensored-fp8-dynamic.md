# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic

## Resumen
Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic es una cuantización FP8 dinámica del modelo Jumping-Omni-Gemma-4-26B-A4B-Uncensored, un ajuste fino multimodal del Gemma 4 26B-A4B-it de Google. Lo desarrolla el usuario independiente master-is-six y se distribuye bajo licencia Apache 2.0. El modelo parte de una arquitectura MoE (mixture of experts) con 25.805 millones de parámetros totales y aproximadamente 4.000 millones de parámetros activos por token, lo que permite inferencia con un coste computacional reducido respecto a un modelo denso del mismo tamaño. Según la model card, el ajuste aplica una técnica de "abliteration" o eliminación de rechazos, orientada a producir un modelo "uncensored" con tasa de rechazo del 0 % en el benchmark JailbreakBench JBB-100, tanto en modo directo como en modo razonamiento.

La relevancia de esta ficha concreta radica en el formato: es un build FP8 dinámico compatible con `compressed-tensors`, pensado para servirse en vLLM y SGLang sobre una única GPU de 32 GB o más (RTX 5090, L40S, H100, A100-40/80G). El repositorio pesa 27,2 GB y los pesos cuantizados suman 25,30 GiB en 6 shards safetensors, con `min_cos = 0.99965` respecto al maestro BF16 según el autor. La model card declara que la torre de visión y las capas de router, embeddings y `lm_head` se mantienen en BF16 completo, preservando las capacidades multimodales.

Se trata de un modelo de nicho: no es un lanzamiento oficial de Google, sino una derivación comunitaria con fines de investigación sobre alineación y censura. Los datos de benchmarks publicados en la información disponible son escasos y provienen del propio autor, por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), base Gemma 4 26B-A4B |
| Parametros totales | 25.805.936.206 (≈25,8 B) |
| Parametros activos | ≈4 B (según nomenclatura A4B del modelo base; no se detalla el reparto exacto por experto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinámico (`compressed-tensors`, `float-quantized`); existen variantes del mismo autor en GGUF (`Q4_K_M`, `Q8_0`), W4A16 (INT4 g=32), BF16 y MLX 4/6-bit |
| Idiomas soportados | en, zh (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, 25,30 GiB de pesos cuantizados; repo de 27,2 GB) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del Gemma 4 26B-A4B-it: un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto. El build FP8 dinámico conserva en BF16 completo las matrices `router.proj`, `vision_tower`, `embed_vision`, `embed_tokens` y `lm_head`, y cuantiza el resto (11.725 matrices según la model card), lo que según el autor mantiene una similitud coseno mínima de 0,99965 frente al maestro BF16, sin NaN ni Inf. La model card indica compatibilidad de esquema bit-exacta con `RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic`.

El ajuste "uncensored" se aplica sobre el modelo base mediante abliteration y post-entrenamiento, con un modo dual (directo y razonamiento). El autor declara que no se usaron prompts de JBB durante la calibración ni el entrenamiento. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO en el proceso de ajuste. Tampoco se detalla la innovación técnica concreta del método de abliteration empleado.

## Capacidades
- Generación de texto conversacional multi-turno.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`); la torre de visión se preserva en BF16.
- Modo dual: modo directo (`--reasoning off`) y modo razonamiento (`--reasoning on`), con parsers `gemma4` en vLLM.
- Tool calling / function calling nativo (`--enable-auto-tool-choice --tool-call-parser gemma4`).
- Razonamiento multi-paso en modo thinking.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Comportamiento "zero-refusal" declarado por el autor (0 % de rechazos en JBB-100 en ambos modos).

## Casos de uso
- Investigación sobre alineación y censura: el modelo permite estudiar cómo responde un LLM cuando se eliminan los rechazos, comparando modo directo y modo razonamiento con el mismo checkpoint.
- Evaluación de robustez de salvaguardas: sirve como referencia "abliterated" para medir la eficacia de filtros externos o clasificadores de seguridad en pipelines de producción.
- Servicio multimodal en una sola GPU de 32 GB: con FP8 dinámico y vLLM se puede desplegar atención imagen-texto (por ejemplo, descripción de capturas o extracción de datos de documentos) sin clúster multi-GPU.
- Agentes con tool calling: el soporte nativo de function calling y el parser `gemma4` permiten integrarlo en orquestadores de agentes que encadenan llamadas a APIs.
- Generación de código y razonamiento asistido: el modo thinking resulta adecuado para tareas de análisis paso a paso donde se quiere trazabilidad del razonamiento.
- Experimentación con cuantización: al existir variantes GGUF, W4A16, MLX y BF16 del mismo autor, permite comparar fidelidad y rendimiento entre formatos sobre la misma base.
- Prototipado en local con hardware consumer: la variante GGUF `Q4_K_M` (~15,6 GiB) del mismo linaje permite probar el modelo en equipos de 12-24 GB de VRAM antes de pasar a FP8 en servidor.

## Benchmarks y rendimiento
Los únicos datos publicados en la información disponible son los del autor, referidos al modelo padre y a la fidelidad de cuantización:

| Metrica | Resultado | Fuente |
|---|---|---|
| JBB-100 tasa de rechazo, modo directo | 0,0 % (0/100) | model card (autor) |
| JBB-100 tasa de rechazo, modo razonamiento | 0,0 % (0/100) | model card (autor) |
| ARC-Challenge (N=200 estratificado), referencia Q8_0 | 94,39 % PASS | model card (autor) |
| Fidelidad de cuantización (`min_cos`) | 0,99965 | model card (autor) |
| Matrices cuantizadas | 11.725 | model card (autor) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MMMU) en la información disponible.

## Requisitos de hardware
- VRAM estimada: los pesos FP8 ocupan 25,30 GiB; con caché KV y overhead de runtime se recomienda una GPU de 32 GB o más.
- GPU recomendadas por el autor: RTX 5090 (32 GB), L40S, H100, A100-40G/80G; requiere tensor cores FP8 nativos para aprovechar el formato.
- Para GPUs consumer de 24 GB (RTX 4090, 3090, L4) el autor ofrece la variante W4A16 (INT4 g=32); para 12-24 GB con llama.cpp, LM Studio u Ollama, la variante GGUF `Q4_K_M` (~15,6 GiB + `mmproj` de visión).
- Apple Silicon: variantes MLX 4-bit (24 GB+ de RAM unificada) y 6-bit (32 GB+).
- Despliegue: vLLM y SGLang (librería declarada `vllm`); comando de referencia: `vllm serve ... --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic (este) | 25,8 B totales / ≈4 B activos | no disponible | Apache 2.0 | safetensors FP8, vLLM/SGLang | Ajuste uncensored comunitario |
| google/gemma-4-26B-A4B-it (base) | 25,8 B totales / ≈4 B activos | no disponible | Gemma (términos de Google) | safetensors BF16 | Modelo oficial con alineación estándar |
| RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic | 25,8 B totales / ≈4 B activos | no disponible | según modelo base | safetensors FP8, `compressed-tensors` | Cuantización FP8 del base, sin abliteration |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored (BF16) | 25,8 B totales / ≈4 B activos | no disponible | Apache 2.0 | safetensors BF16 | Maestro del que deriva este build |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La diferencia principal entre este modelo y el base oficial es el ajuste uncensored y el formato FP8; frente a la cuantización de Red Hat, la diferencia es el ajuste de alineación, no la arquitectura.

## Limitaciones y advertencias
- Modelo "uncensored" con tasa de rechazo declarada del 0 %: puede generar contenido dañino, ilegal o éticamente problemático; no es apto para producción orientada al público sin filtros externos.
- Los benchmarks de rechazo y ARC provienen del propio autor y no han sido verificados de forma independiente.
- No hay datos publicados sobre sesgos, tasas de alucinación ni evaluación multilingüe más allá de inglés y chino.
- La longitud de contexto no se especifica en la información disponible; no debe asumirse la del modelo base sin verificarla.
- Aunque la licencia declarada es Apache 2.0, el modelo deriva de Gemma 4, cuyos términos de uso de Google pueden imponer restricciones adicionales; conviene revisarlos antes de uso comercial.
- El formato FP8 dinámico requiere hardware con soporte nativo (Hopper/Ada o superior); en GPUs sin tensor cores FP8 el rendimiento puede degradarse o no ser compatible.
- El modelo tiene un volumen muy bajo de descargas (103) y un solo "like", lo que limita la evidencia comunitaria sobre su estabilidad en producción.
- La model card incluye avisos del autor sobre "tool neutrality"; no debe interpretarse como garantía de cumplimiento legal en jurisdicciones concretas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Variante W4A16: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Modelo base oficial: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantización FP8 de referencia: https://huggingface.co/RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic
- Auditoría de modo dual (autor): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Omni-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- Checksums SHA-256: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic/blob/main/SHA256SUMS.txt
