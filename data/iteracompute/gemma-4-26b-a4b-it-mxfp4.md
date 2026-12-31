# IteraCompute/gemma-4-26B-A4B-it-MXFP4

## Resumen

`IteraCompute/gemma-4-26B-A4B-it-MXFP4` es una cuantización en formato OCP MXFP4 (W4A16, grupo 32, escala E8M0) del modelo multimodal `google/gemma-4-26B-A4B-it`, un modelo de lenguaje y visión con arquitectura MoE dispersa de 128 expertos y 4B de parámetros activos por token. La publica IteraCompute, un proveedor de infraestructura de inferencia y cuantizaciones reproducibles, y hereda la licencia Apache 2.0 del modelo original de Google.

El objetivo de esta versión es reducir el checkpoint BF16 original de 48,07 GiB a 14,58 GiB (una reducción del 69,7%) para que el modelo quepa en una única GPU de 24 GB de consumo (RTX 3090, RTX 4090, L4) sin sacrificar la torre de visión ni la precisión del enrutado MoE, que se mantienen en BF16 nativo. Es relevante ahora porque permite desplegar un modelo multimodal MoE de 26B en hardware asequible usando el formato estándar `compressed-tensors` compatible con vLLM en Blackwell y ROCm.

La cuantización aplica a 7.885 matrices lineales del decodificador y de los expertos MoE, mientras que 2,46 GiB de pesos críticos (torre de visión, proyección de embeddings visuales, routers, `layer_scalar`, embeddings y normas) permanecen en BF16. El SQNR medio de reconstrucción de pesos medido es de 18,959 dB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa (128 expertos, top-k) multimodal vision-language, con torre de visión |
| Parametros totales | 26B (según nomenclatura del modelo base; no verificado en este repo) |
| Parametros activos | 4B por token |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de vLLM usa `--max-model-len 32768`) |
| Tipos de cuantizacion | OCP MXFP4 (E2M1, grupo 32, escala E8M0), W4A16; pesos protegidos en BF16 |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors con `compressed-tensors` (`mxfp4-pack-quantized`), 4 shards, 15,7 GB de repo |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un modelo vision-language con arquitectura Mixture-of-Experts dispersa: 128 expertos con 4B de parámetros activos por token, más una torre de visión para entrada image-text-to-text. La variante de IteraCompute no reentrena el modelo: es una cuantización post-entrenamiento que comprime 7.885 matrices lineales del decodificador y de los expertos MoE a MXFP4 (12,11 GiB empaquetados) y mantiene en BF16 nativo 2,46 GiB correspondientes a `model.vision_tower.*`, `model.embed_vision.*`, todos los routers MoE (`router.proj`, `router.scale`, `per_expert_scale`), `layer_scalar`, `embed_tokens` y todas las normas.

La cuantización usa el esquema OCP MXFP4 con escala de bloque E8M0 de potencia de dos y grupo 32, orientado a hardware Blackwell y AMD ROCm. La verificación declarada por el autor incluye divisibilidad de grupos, formas de doble escala/E8M0, ausencia de NaN/Inf y sumas SHA256 bit-exactas. El SQNR medio de reconstrucción de pesos es de 18,959 dB (mínimo 18,02 dB, equivalente a un RMSE del 11,27%) medido sobre 1.278 tensores de salida frente a la revisión `4d7ae498` del modelo base. No se dispone de datos sobre el dataset de entrenamiento del modelo original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional en modo instruction-tuned.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), con torre de visión intacta en BF16.
- Razonamiento multi-paso y conversaciones multi-turno.
- Capacidades multilingües: inglés, chino y cobertura multilingüe declarada.
- Enrutado MoE de 128 expertos con precisión de router preservada en BF16.
- Compatibilidad con vLLM (`vllm>=0.8.5`) y `transformers>=4.51.0` mediante `compressed-tensors`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue multimodal en una sola GPU de consumo: el checkpoint de 14,58 GiB cabe en una RTX 4090 o RTX 3090 de 24 GB, permitiendo servir un modelo vision-language de 26B en estaciones de trabajo sin GPU de centro de datos.
- Asistente de documentos con imágenes: al conservar la torre de visión en BF16, el modelo puede procesar capturas, diagramas y páginas escaneadas junto con texto para resumen y extracción de información.
- Atención al cliente multilingüe: el soporte declarado de inglés, chino y multilingüe permite gestionar conversaciones multi-turno con usuarios de distintos idiomas.
- Prototipado de agentes con MoE eficiente: los 4B de parámetros activos por token reducen el coste de cómputo por petición frente a un modelo denso de 26B, adecuado para iterar sobre flujos de razonamiento multi-paso.
- Inferencia en servidores AMD ROCm o NVIDIA Blackwell: el formato MXFP4 está orientado a estas plataformas, lo que permite aprovechar kernels nativos de FP4 en vLLM.
- Evaluación comparativa de cuantizaciones: al existir una edición NVFP4 del mismo modelo, este repositorio sirve para medir el impacto de MXFP4 frente a NVFP4 en calidad y rendimiento.
- Generación de código asistida: el modo instruction-tuned del modelo base permite tareas de programación, aunque no hay benchmarks publicados que cuantifiquen el rendimiento tras la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` de la model card declara una entrada con `results: []` (lista vacía). El único dato cuantitativo de calidad es el SQNR de reconstrucción de pesos: 18,959 dB de media (mínimo 18,02 dB, RMSE equivalente del 11,27%) sobre 1.278 tensores de salida. El autor advierte de que esta métrica de reconstrucción de pesos no equivale a una validación de calidad en servicio con GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 14,58 GiB (15,65 GB) en 4 shards; el autor indica que el modelo ocupa aproximadamente 16-17 GiB en ejecución, por lo que cabe en una GPU de 24 GB.
- GPU recomendadas: RTX 3090, RTX 4090 y L4 para el objetivo de una sola GPU de 24 GB; el formato MXFP4 está orientado a NVIDIA Blackwell y AMD ROCm.
- El modelo base en BF16 requiere 1 GPU de 80 GB (A100/H100); esta cuantización reduce el requisito a 1 GPU de 24 GB.
- Opciones de despliegue: vLLM (`vllm>=0.8.5`, `transformers>=4.51.0`, `compressed-tensors`) con `--dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.90`. No se mencionan llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `google/gemma-4-26B-A4B-it` (BF16) | 26B totales, 4B activos | No disponible | BF16 nativo, 48,07 GiB | Apache 2.0 | Hugging Face |
| `IteraCompute/gemma-4-26B-A4B-it-MXFP4` | 26B totales, 4B activos | No disponible (ejemplo vLLM: 32.768) | MXFP4 W4A16, 14,58 GiB | Apache 2.0 | Hugging Face |
| `IteraCompute/gemma-4-26B-A4B-it-NVFP4` | 26B totales, 4B activos | No disponible | NVFP4 | Apache 2.0 | Hugging Face |

La diferencia clave frente al modelo base es el requisito de hardware: 80 GB frente a 24 GB de VRAM. Frente a la edición NVFP4 del mismo autor no se dispone de datos comparativos de calidad o rendimiento en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión: el SQNR medio de 18,959 dB y el RMSE del 11,27% indican degradación respecto al BF16 original, que puede afectar tareas sensibles como matemáticas o razonamiento fino.
- El autor señala explícitamente que la validación de calidad en servicio con GPU es distinta del SQNR de reconstrucción de pesos; no hay benchmarks de tarea publicados para esta variante.
- Riesgo de alucinación: no evaluado en la información proporcionada; debe asumirse el comportamiento del modelo base.
- La longitud de contexto no está declarada en la model card; el valor de 32.768 del ejemplo de vLLM es una configuración de despliegue, no una especificación confirmada.
- Idiomas: el soporte declarado se centra en inglés, chino y multilingüe; el rendimiento en castellano no está verificado.
- Licencia Apache 2.0: permite uso comercial, pero hereda las condiciones del modelo base de Google, que conviene revisar antes de producción.
- Compatibilidad de hardware limitada: el formato MXFP4 W4A16 está orientado a Blackwell y ROCm; en GPUs más antiguas el soporte de kernels puede ser parcial o inexistente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/gemma-4-26B-A4B-it-MXFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Edición NVFP4: https://huggingface.co/IteraCompute/gemma-4-26B-A4B-it-NVFP4
- Colección de cuantizaciones NVFP4, MXFP4 y FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Notebook de reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/63_colab_gemma_4_26b_a4b_it_nvfp4_mxfp4.ipynb
- Sitio de IteraCompute: https://iteracompute.com/
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- Perfil de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
