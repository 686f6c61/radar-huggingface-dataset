# IteraCompute/Qwen3-Next-80B-A3B-Instruct-MXFP4

## Resumen

Qwen3-Next-80B-A3B-Instruct-MXFP4 es una versión cuantizada en OCP MXFP4 del modelo Qwen3-Next-80B-A3B-Instruct de Qwen (Alibaba), publicada por IteraCompute. Se trata de un modelo de lenguaje de arquitectura híbrida que combina capas de atención completa con capas Gated DeltaNet (atención lineal) y una mezcla de expertos (MoE) con 512 expertos enrutados y 3B de parámetros activos sobre un total de 80B.

El modelo base está orientado a razonamiento, generación de código y conversación multilingüe (inglés y chino, con soporte multilingüe). La aportación de esta versión es la compresión del checkpoint BF16 original (151,49 GiB) hasta 45,75 GiB (-69,8%), lo que permite desplegar un modelo MoE de 80B en una única GPU de 80-96 GB (Blackwell, Hopper/Ampere vía Marlin W4A16 o AMD ROCm). La cuantización MXFP4 se aplica solo a las proyecciones de los expertos, manteniendo en BF16 nativo la atención híbrida, los expertos compartidos, los routers, el MTP y los embeddings.

Es relevante ahora porque demuestra que un MoE de 80B con atención híbrida puede servirse en hardware de gama alta de un solo nodo con una pérdida de fidelidad de reconstrucción cuantificada (SQNR medio de 19,03 dB), lo que reduce drásticamente el coste de inferencia frente al checkpoint BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet (atención lineal) + atención completa, 48 capas, 512 expertos enrutados, MTP |
| Parametros totales | 80B (modelo base Qwen3-Next-80B-A3B-Instruct) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, group_size=32, escalas E8M0 con búsqueda MSE de 3 candidatos); BF16 nativo en atención, expertos compartidos, routers, MTP, embed_tokens y lm_head |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 11 shards, 149.672 tensores, 45,75 GiB (49,12 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Next-80B-A3B-Instruct emplea una arquitectura híbrida de 48 capas que alterna capas Gated DeltaNet (atención lineal, etiquetadas como `linear_attn.*`) con capas de atención completa (`self_attn.*`), junto con un MoE de 512 expertos enrutados y 3B de parámetros activos. Incluye expertos compartidos (196 tensores de expertos compartidos y gates), 48 routers MoE y un módulo MTP (Multi-Token Prediction) con 1.553 tensores `mtp.*`. El checkpoint cuantizado mantiene en BF16 nativo todas las capas de atención híbrida, los expertos compartidos, los routers, el MTP, `embed_tokens` y `lm_head`, y cuantiza únicamente las proyecciones de los expertos enrutados: 73.728 matrices 2D desplegadas (38,25 GiB en MXFP4) más 7,48 GiB en BF16 preservado.

La cuantización utiliza OCP MXFP4 con `group_size=32` y escalas E8M0 seleccionadas mediante búsqueda MSE de tres candidatos (`{E_base - 1, E_base, E_base + 1}`) por bloque de 32 pesos, alcanzando un SQNR medio de 19,030 dB (mínimo 16,93 dB, RMSE aproximado del 11,18%). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional y multilingüe (inglés, chino y otros idiomas).
- Razonamiento y modo de pensamiento (etiquetas think) según los tags del modelo base.
- Generación de código, según los tags `reasoning` y `coding`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Inferencia optimizada en vLLM con kernels Marlin W4A16, compatible con Blackwell, Hopper, Ampere y AMD ROCm.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés y chino; la arquitectura híbrida con Gated DeltaNet reduce el coste de atención en secuencias largas, aunque la longitud de contexto concreta no está publicada.
- Generación de código en producción: los tags de razonamiento y coding del modelo base lo orientan a asistencia de programación; su despliegue en una sola GPU de 80-96 GB permite servirlo con vLLM en un nodo único.
- Asistente de razonamiento en un solo nodo: el MoE de 3B activos ofrece latencia de un modelo pequeño con calidad de un 80B, adecuado para cargas interactivas con presupuesto de GPU limitado.
- Despliegue en hardware AMD ROCm: la build MXFP4 es compatible con MI350X/MI355X, lo que permite servir el modelo en infraestructura AMD sin depender de NVFP4.
- Evaluación e investigación de cuantización: el checkpoint incluye telemetría de SQNR (19,030 dB medio) y un gemelo NVFP4 (20,449 dB) para comparar fidelidad y compatibilidad de hardware.
- Pipelines de inferencia con vLLM y Marlin en H100/A100: permite ejecutar el modelo en GPUs Hopper y Ampere mediante kernels Marlin W4A16, reduciendo el número de GPUs necesarias frente al BF16.
- Fine-tuning o destilación sobre el modelo cuantizado: no disponible en la información proporcionada; el checkpoint está pensado para inferencia con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica de rendimiento publicada es la fidelidad de reconstrucción de la cuantización:

| Metrica | Valor |
|---|---|
| SQNR medio (lineal) | 19,030 dB |
| SQNR minimo | 16,93 dB |
| RMSE aproximado | 11,18% |
| Reduccion de tamano vs BF16 | -69,8% (151,49 GiB → 45,75 GiB) |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 45,75 GiB (49,12 GB) en pesos; el margen para KV cache y activaciones depende de la longitud de contexto (no disponible).
- GPU recomendadas: una única GPU de 80-96 GB (NVIDIA Blackwell como RTX PRO 6000 96GB o B200; AMD ROCm MI350X/MI355X).
- En Hopper (H100) y Ampere (A100): mediante vLLM con kernels Marlin W4A16, según la model card.
- Cabe en consumer GPU: no disponible; el checkpoint de 45,75 GiB excede la VRAM de GPUs de consumo habituales.
- Opciones de despliegue: vLLM (librería declarada del repo, con soporte Marlin W4A16 y ROCm); otras opciones como llama.cpp, Ollama o TGI no están indicadas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| IteraCompute/Qwen3-Next-80B-A3B-Instruct-MXFP4 | 80B totales, 3B activos | no disponible | MXFP4 + BF16, 45,75 GiB | Apache-2.0 | 1× 80-96 GB (Blackwell, Marlin, ROCm) |
| IteraCompute/Qwen3-Next-80B-A3B-Instruct-NVFP4 | 80B totales, 3B activos | no disponible | NVFP4 + BF16, 48,01 GiB, SQNR 20,449 dB | Apache-2.0 | 1× 80-96 GB Blackwell |
| Qwen/Qwen3-Next-80B-A3B-Instruct (BF16) | 80B totales, 3B activos | no disponible | BF16, 151,49 GiB | Apache-2.0 | 2-4× 80 GB H100/A100 |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; se trata de un modelo de lenguaje generativo sin datos de evaluación publicados en esta ficha.
- Limitaciones de contexto o idioma: la longitud de contexto no está publicada; los idiomas declarados son inglés, chino y multilingüe, sin detalle de cobertura.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribución y sin restricciones copyleft; el modelo base también es Apache-2.0.
- Caveats para producción: la cuantización MXFP4 introduce una pérdida de fidelidad de reconstrucción (SQNR medio 19,030 dB, mínimo 16,93 dB); no hay benchmarks de calidad posteriores a la cuantización. El despliegue requiere vLLM con soporte de compressed-tensors y kernels Marlin W4A16 o ROCm; no se garantiza compatibilidad con otros runtimes. El repositorio tiene 6 descargas y 0 likes, por lo que no hay evidencia comunitaria de validación en producción.
- El recuento de parámetros no está verificado según la información de Hugging Face; no se deben inferir tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Qwen3-Next-80B-A3B-Instruct-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Gemelo NVFP4: https://huggingface.co/IteraCompute/Qwen3-Next-80B-A3B-Instruct-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
