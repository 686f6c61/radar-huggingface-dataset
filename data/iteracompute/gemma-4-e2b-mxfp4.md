# IteraCompute/gemma-4-E2B-MXFP4

## Resumen

gemma-4-E2B-MXFP4 es una cuantización en formato OCP MXFP4 (E2M1 con escalas compartidas E8M0 y grupo de 32, W4A16) del modelo multimodal `google/gemma-4-E2B`, publicada por IteraCompute sobre la arquitectura `Gemma4ForConditionalGeneration`. El modelo original es "any-to-any": procesa y genera texto, imágenes y audio, con torres de visión y audio además del backbone de lenguaje.

La relevancia de esta versión es la compresión: reduce el artefacto de pesos BF16 de 9,54 GiB a 7,01 GiB (7,52 GB en 3 shards, un -26,6 %), cuantizando 245 matrices lineales del backbone de lenguaje (0,92 GiB empaquetados) mientras mantiene en BF16 nativo (6,09 GiB) la torre de visión, la torre de audio, las proyecciones PLE, los embeddings y todas las normalizaciones. El objetivo declarado es habilitar despliegue en una sola GPU de 6–8 GB en aceleradores NVIDIA Blackwell, AMD ROCm y CPU.

La reconstrucción de pesos medida por el autor arroja un SQNR medio de 18,933 dB (mínimo 18,10 dB, RMSE equivalente del 11,31 %) sobre 2.256 tensores de salida frente a la revisión `433813a6` del modelo base. La licencia es Apache 2.0, heredada del upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (backbone de lenguaje + torre de visión + torre de audio) |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado en la información proporcionada) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantización | OCP MXFP4 (E2M1 + E8M0, grupo 32), esquema W4A16 con `compressed-tensors` |
| Idiomas soportados | inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 7,52 GB; librería `transformers`) |

## Arquitectura y entrenamiento

El modelo base es un modelo condicional multimodal de Gemma 4 con pipeline `any-to-any`: un backbone de lenguaje Transformer junto a una torre de visión y una torre de audio, más tablas y proyecciones PLE (per-layer embeddings). La cuantización de IteraCompute actúa únicamente sobre 245 matrices lineales del backbone de lenguaje, que pasan a MXFP4 (elementos E2M1 de 4 bits con una escala de potencia de dos E8M0 compartida por grupo de 32 elementos, en esquema W4A16). El resto de componentes —torres de visión y audio, proyecciones PLE, `embed_tokens`, `layer_scalar` y todas las capas de normalización— permanece en BF16 nativo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. Tampoco se detalla en la información proporcionada ninguna innovación de decodificación o atención más allá de la propia arquitectura Gemma 4. La cuantización se verificó offline mediante una auditoría de integridad (divisibilidad por grupo 32, formas de las escalas E8M0, ausencia de NaN/Inf y `SHA256SUMS` bit a bit).

## Capacidades

- Generación de texto con razonamiento y conocimiento multilingüe (inglés, chino y otros idiomas).
- Comprensión de imágenes (image-text-to-text) mediante la torre de visión en BF16.
- Comprensión de audio mediante la torre de audio en BF16.
- Pipeline `any-to-any`: entrada y salida combinando texto, imagen y audio.
- Soporte de cuantización MXFP4 compatible con `compressed-tensors` y vLLM.
- Capacidades de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistentes multimodales en el borde: el modelo cabe en una GPU de 6–8 GB gracias a los 7,01 GiB de pesos, lo que permite desplegar un asistente que responde sobre imágenes y audio en hardware de consumo o en clústeres con aceleradores AMD ROCm.
- Descripción y análisis de imágenes: la torre de visión en BF16 procesa la imagen y el backbone cuantizado genera la respuesta textual, adecuado para moderación de contenido visual o generación de alt-text.
- Transcripción y comprensión de audio: la torre de audio en BF16 permite clasificar o resumir fragmentos de audio sin perder precisión en el codificador.
- Atención al cliente con contexto largo: la ventana de 32.768 tokens permite mantener conversaciones multi-turno con historial extenso.
- Procesamiento multilingüe inglés-chino: el soporte de `en` y `zh` lo hace apto para flujos de traducción y atención bilingüe.
- Despliegue en servidores vLLM: el formato `compressed-tensors` MXFP4 se carga directamente con `vllm>=0.8.5` y `transformers>=4.51.0`, integrándose en infraestructura de inferencia estándar.
- Evaluación de cuantización como referencia: útil para investigadores que comparan MXFP4 frente a NVFP4 (existe una edición NVFP4 del mismo modelo) sobre un modelo multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` del autor declara una entrada sin resultados. El único dato de rendimiento de cuantización es el SQNR medio de 18,933 dB (mínimo 18,10 dB, RMSE equivalente del 11,31 %) medido sobre 2.256 tensores.

## Requisitos de hardware

- VRAM estimada: el propio autor indica 1 GPU de 6–8 GB como objetivo mínimo; el artefacto ocupa 7,01 GiB.
- GPU recomendadas: NVIDIA Blackwell (NVFP4/MXFP4), AMD ROCm y aceleradores Open Compute; el upstream BF16 requería 1 GPU de 16 GB.
- GPU de consumo: sí cabe en tarjetas de 8 GB o superiores que soporten MXFP4 o ejecuten el esquema W4A16 mediante el runtime indicado.
- Opciones de despliegue: vLLM (`vllm>=0.8.5`) con `compressed-tensors` y `transformers>=4.51.0`; no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Estado |
|---|---|---|---|---|---|
| `google/gemma-4-E2B` (BF16) | no disponible | no disponible | BF16 nativo | Apache 2.0 | Disponible |
| `IteraCompute/gemma-4-E2B-MXFP4` | no disponible | 32.768 | OCP MXFP4 (E2M1+E8M0, grupo 32) | Apache 2.0 | Disponible, 7,01 GiB |
| `IteraCompute/gemma-4-E2B-NVFP4` | no disponible | no disponible | NVFP4 | Apache 2.0 | Disponible (edición NVFP4) |

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; no debe inferirse el tamaño del modelo a partir de los datos del repo.
- La cuantización introduce una pérdida de fidelidad cuantificada en un SQNR medio de 18,933 dB, con un mínimo de 18,10 dB, lo que puede afectar a tareas sensibles a degradación numérica.
- Los autores solo reportan resultados de integridad y SQNR; no hay benchmarks de tareas, por lo que la calidad real frente al BF16 no está medida en la información proporcionada.
- El modelo base se distribuye con Apache 2.0, pero conviene verificar las políticas de uso upstream de Gemma antes de producción comercial.
- Riesgo de alucinación, sesgos y comportamiento multilingüe fuera de inglés y chino: no disponible en la información proporcionada.
- Es un modelo multimodal con torres de visión y audio en BF16, por lo que el ahorro de VRAM es menor del que cabría esperar de una cuantización a 4 bits completa (6,09 de los 7,01 GiB siguen en BF16).
- El despliegue recomendado requiere runtime con soporte de MXFP4; entornos sin esa compatibilidad deberán recurrir a otras versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/gemma-4-E2B-MXFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Edición NVFP4: https://huggingface.co/IteraCompute/gemma-4-E2B-NVFP4
- Reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/60_colab_gemma_4_e2b_nvfp4_mxfp4.ipynb
- Colección de cuantizaciones de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/
- Catálogo de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot: https://iteracompute.com/harness/
- Especificación OCP MX v1.0: https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf
