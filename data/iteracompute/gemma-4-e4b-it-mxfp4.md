# IteraCompute/gemma-4-E4B-it-MXFP4

## Resumen

`gemma-4-E4B-it-MXFP4` es una cuantización en formato OCP MXFP4 (E2M1 con escalas compartidas E8M0 y grupo de 32) del modelo multimodal `google/gemma-4-E4B-it`, publicada por IteraCompute. El modelo base es un `Gemma4ForConditionalGeneration` any-to-any que procesa texto, imagen y audio, y esta cuantización reduce el peso en disco de 14,89 GiB (BF16) a 9,50 GiB, un 36,2 % menos, manteniendo en BF16 nativo el vision tower, el audio tower, las proyecciones PLE, los embeddings y todas las capas de normalización.

La relevancia práctica está en el objetivo de despliegue: con 9,50 GiB de pesos es posible ejecutar el modelo en una sola GPU de 12 GB (NVIDIA Blackwell, AMD ROCm o aceleradores con soporte de microscaling OCP), frente a los 24 GB que requiere la versión BF16. Solo se cuantizan 294 matrices lineales del backbone de lenguaje (1,95 GiB empaquetados), con una SQNR media de reconstrucción de 18,873 dB.

La ficha describe el artefacto cuantizado, no el modelo original: la arquitectura, el entrenamiento y el contexto son los heredados de `google/gemma-4-E4B-it`, y la información disponible sobre ellos en este repositorio es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (`Gemma4ForConditionalGeneration`): backbone de lenguaje con torres de visión y audio, proyecciones PLE |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información del repositorio; el ejemplo de despliegue con vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | OCP MXFP4 (E2M1 + E8M0, group size 32, esquema W4A16) mediante `compressed-tensors`; torres, embeddings, PLE y norms en BF16 nativo |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (3 shards, 10,20 GB en repositorio, 9,50 GiB de pesos), compatible con `compressed-tensors` |

## Arquitectura y entrenamiento

El artefacto cuantiza el modelo `google/gemma-4-E4B-it`, etiquetado en el repositorio como `Gemma4ForConditionalGeneration` con pipeline `any-to-any`: acepta y genera texto, imagen y audio. La cuantización se aplica únicamente a 294 matrices lineales del backbone de lenguaje, que ocupan 1,95 GiB empaquetados. El resto del modelo (7,54 GiB) se conserva en BF16: vision tower, audio tower, tablas y proyecciones PLE (`embed_tokens_per_layer`, `per_layer_model_projection`, `per_layer_input_gate`, `per_layer_projection`), `embed_tokens`, `layer_scalar` y todas las normas. De los 2.130 tensores BF16 del modelo original se pasa a un esquema mixto MXFP4/BF16.

El esquema sigue la especificación OCP Microscaling v1.0: valores E2M1 con una escala de potencia de dos E8M0 compartida por cada grupo de 32 elementos. La reconstrucción de pesos frente al upstream (`google/gemma-4-E4B-it@4ecc2ba6`) presenta una SQNR media de 18,873 dB (mínima de 17,66 dB, RMSE equivalente del 11,38 %), medida sobre 2.424 tensores de salida. El autor declara verificación de divisibilidad por grupo 32, formas de las escalas E8M0, ausencia de NaN/Inf y sumas SHA-256 bit-exactas. No se dispone de información sobre los datos de entrenamiento del modelo base, su composición ni sobre si hubo RLHF o DPO en su ajuste instruccional.

## Capacidades

- Generación de texto con ajuste instruccional (sufijo `-it` del modelo base).
- Entrada multimodal: imagen (image-text-to-text, pipeline `any-to-any`) y audio, con las torres de visión y audio intactas en BF16.
- Soporte multilingüe declarado en inglés, chino y categoría `multilingual`.
- Despliegue servido con vLLM (`vllm>=0.8.5`) y compatible con el ecosistema `transformers` (`transformers>=4.51.0`).
- Capacidad de razonamiento, código, matemáticas, tool calling, modo thinking o agentes: no disponible en la Información proporcionada para este artefacto.

## Casos de uso

- Atención al cliente multimodal: recibir capturas de pantalla o fotos de producto adjuntas a la conversación y responder con texto, aprovechando la torre de visión en BF16 dentro de una GPU de 12 GB.
- Análisis de audio en dispositivos periféricos: transcripción y respuesta sobre fragmentos de audio mediante la torre de audio, desplegando el modelo en una GPU consumer de 12 GB en lugar de un nodo de 24 GB.
- Asistente de escritorio local: integración como backend de aplicaciones tipo asistente de escritorio (el ecosistema IteraBot se menciona en la model card) con pesos de 9,50 GiB en el disco del usuario.
- Prototipado de pipelines any-to-any en investigación: evaluar entradas de imagen y audio sin disponer de hardware de datacenter, gracias a la reducción del 36,2 % de huella frente a BF16.
- Despliegue en aceleradores AMD ROCm y NVIDIA Blackwell: el formato MXFP4 con escalas E8M0 y grupo 32 está pensado para portabilidad entre fabricantes, frente a NVFP4 ligado a NVIDIA.
- Evaluación de calidad de cuantización: usar la SQNR de 18,873 dB y la política de capas protegidas como referencia al comparar esquemas FP4 y FP8 sobre modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` del repositorio declara una entrada para `gemma-4-E4B-it-MXFP4` con la lista de resultados vacía. El único dato cuantitativo reportado es la SQNR de reconstrucción de pesos:

| Metrica | BF16 upstream | MXFP4 IteraCompute |
|---|---|---|
| Huella del artefacto | 14,89 GiB (15,99 GB, 1 shard) | 9,50 GiB (10,20 GB, 3 shards, -36,2 %) |
| Matrices lineales cuantizadas | ninguna (2.130 tensores BF16) | 294 (1,95 GiB empaquetados) |
| Precision BF16 protegida | modelo completo | 7,54 GiB (torres, PLE, embeddings, norms) |
| SQNR media de reconstrucción | referencia | 18,873 dB (mín. 17,66 dB, RMSE eq. 11,38 %) |
| GPU mínima | 1x 24 GB | 1x 12 GB |

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 9,50 GiB (10,20 GB); el repositorio apunta a una GPU de 12 GB como objetivo mínimo con una única tarjeta. No se dispone de cifras de VRAM pico medidas con KV cache.
- GPU recomendadas: NVIDIA Blackwell, AMD CDNA 3/4 (ROCm) y aceleradores con soporte de microscaling OCP; el ejemplo de despliegue es `vllm serve ... --dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.90`.
- GPU consumer: el propio autor indica una tarjeta de 12 GB como objetivo mínimo, lo que incluye modelos consumer de 12 GB o superiores; no se especifican modelos concretos.
- Opciones de despliegue: vLLM (>=0.8.5) con `compressed-tensors` y `transformers>=4.51.0`; no se confirma soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Huella de pesos | GPU mínima | Licencia | Notas |
|---|---|---|---|---|---|
| `google/gemma-4-E4B-it` (BF16) | bfloat16 nativo | 14,89 GiB | 1x 24 GB | Apache-2.0 | Referencia de calidad |
| `IteraCompute/gemma-4-E4B-it-MXFP4` | OCP MXFP4 W4A16 | 9,50 GiB | 1x 12 GB | Apache-2.0 | SQNR 18,873 dB; objetivo cross-vendor |
| `IteraCompute/gemma-4-E4B-it-NVFP4` | NVFP4 | no disponible | no disponible | Apache-2.0 | Variante específica para NVIDIA |
| Otras cuantizaciones (GGUF, FP8, AWQ/GPTQ) de `gemma-4-E4B-it` | no disponible | no disponible | no disponible | no disponible | No incluidas en la búsqueda |

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión: la SQNR media de 18,873 dB y el RMSE equivalente del 11,38 % implican degradación medible frente a BF16; no hay benchmarks públicos que cuantifiquen esa pérdida en tareas concretas.
- Soporte de runtime restringido: depende de `compressed-tensors` con MXFP4 y de vLLM >=0.8.5; otros motores de inferencia populares no están documentados como compatibles.
- Los datos de arquitectura, entrenamiento, contexto real y sesgos del modelo base no están detallados en este repositorio; deben consultarse en la model card de `google/gemma-4-E4B-it`.
- Riesgo de alucinación, sesgos y comportamiento idiomático fuera de inglés y chino: no evaluados en la información proporcionada.
- Licencia Apache-2.0 con uso comercial permitido, heredada del upstream; las condiciones adicionales del modelo base, si las hay, no se recogen en este repositorio.
- No se han publicado benchmarks, latencias ni throughput; cualquier decisión de despliegue en producción debería ir precedida de una evaluación propia.
- El recuento de parámetros no está verificado y no es seguro inferir el tamaño del modelo a partir del tamaño de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/gemma-4-E4B-it-MXFP4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Edición NVFP4: https://huggingface.co/IteraCompute/gemma-4-E4B-it-NVFP4
- Notebook de reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/54_colab_gemma_4_e4b_it_nvfp4_mxfp4.ipynb
- Colección de cuantizaciones FP4/FP8: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Organización en Hugging Face: https://huggingface.co/IteraCompute
- Sitio de IteraCompute: https://iteracompute.com/
- Plataforma API: https://iteracompute.com/models/
- Asistente de escritorio IteraBot: https://iteracompute.com/harness/
- Aplicación en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Especificación OCP Microscaling v1.0: https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf
