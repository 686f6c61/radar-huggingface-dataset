# dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-BF16-MTP

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-BF16-MTP es una conversión a formato MLX para Apple Silicon de un checkpoint abliterated (sin mecanismos de rechazo) de Mistral, publicado por el usuario dsif2012. El modelo base es OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, una edición direccional de abliteración sobre mistralai/NemoChonk-Nano-95B-A7B-Preview que modifica 72 tensores residuales densos en los bloques 8 a 35. La arquitectura es un híbrido MoE de 95.000 millones de parámetros totales con 7.000 millones activos, combinando capas GDP (Generalized Dot Product) y DSA (Dynamic Sparse Attention) con 30 capas Latent MoE de 512 expertos y top-10.

La relevancia de esta ficha concreta radica en la preservación de fidelidad: los 14.336 expertos enrutados en MXFP4 se repackean de forma bit-exacta sin pérdida adicional, todos los pesos densos, GDP, DSA, embeddings y LM-head se mantienen en BF16 original, y se conserva la cabeza MTP (Multi-Token Prediction) nativa de profundidad 3 para decodificación especulativa. Esto permite ejecutar el modelo en Macs con Apple Silicon de 96 GB o más (idealmente 128 GB) sin sacrificar precisión respecto al checkpoint upstream.

El modelo está pensado exclusivamente para inferencia de texto (se omiten los tensores del codificador de visión, unos 3,11 GiB) y requiere soporte específico de la arquitectura NemoChonk en mlx-lm y oMLX mediante pull requests aún no fusionados en el momento de la publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida MoE: 32 capas GDP (num_householder=3) + 8 capas DSA (topk=2048, NoPE, MQA 16:1), Wide Residual de 3 flujos, 4 FFN densas con ReLU al cuadrado, 30 capas Latent MoE (512 expertos, top-10, latente 768-d) |
| Parametros totales | 95B (según nombre del modelo; recuento sin verificar según Hugging Face) |
| Parametros activos | 7B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, group_size=32, bits=4) + BF16 (pesos densos, GDP, DSA, embeddings, router, LM-head) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (etiqueta `other`) |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atención y dos tipos de capas feed-forward. Las 32 capas GDP emplean descomposición Householder con `num_householder=3`, mientras que las 8 capas DSA aplican atención dispersa con `topk=2048` sobre MQA con ratio 16:1 y sin codificación posicional (NoPE). El bloque feed-forward alterna 4 FFN densas con activación ReLU al cuadrado y 30 capas Latent MoE con 512 expertos enrutados, top-10 activos y dimensión latente de 768. La red incorpora además un Wide Residual de 3 flujos.

Los datos de entrenamiento originales no se detallan en la model card: no hay cifras de tokens, composición del dataset ni mención a RLHF, DPO u otras etapas de alineamiento. La edición "uncensored" se realizó mediante abliteración direccional sobre 72 tensores residuales densos en los bloques 8 a 35 del checkpoint Preview de Mistral, dejando intactos los 14.336 expertos enrutados MXFP4 y los 2.081 tensores MTP. La conversión a MLX repackea los expertos de OCP MXFP4 (uint8 E2M1 + uint8 UE8M0) a `QuantizedSwitchLinear` con `mode="mxfp4"`, `group_size=32` y 4 bits, con una diferencia máxima absoluta de 0,0 frente a la referencia FP32. Se conserva la cabeza MTP nativa (`mtp_layers.0`, DSA + Latent MoE MXFP4 de 512 expertos, profundidad 3) bajo el prefijo `mtp.*` para decodificación especulativa en oMLX.

## Capacidades

- Generación de texto y conversación multi-turno en modo texto puro (la visión está eliminada).
- Razonamiento y matemáticas mediante arquitectura MoE con 512 expertos por capa.
- Generación de código y tareas de razonamiento de varios pasos (capacidad esperable del modelo base, no verificada en benchmarks publicados en esta ficha).
- Decodificación especulativa nativa mediante la cabeza MTP de profundidad 3 en oMLX.
- Repackado bit-exacto de expertos en MXFP4 sin pérdida adicional de calidad.
- Comportamiento sin rechazo (abliterated): responde a solicitudes que el modelo original rechazaría.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon de 96 GB o 128 GB: el modelo cabe en el límite de memoria GPU cableada de macOS (~75% de la RAM) gracias a los ~55,7 GiB del build MXFP4+BF16 y al reducido crecimiento del KV cache con DSA.
- Investigación sobre abliteración y edición direccional de pesos: permite estudiar el efecto de modificar 72 tensores residuales en bloques 8-35 sin tocar los expertos enrutados ni la cabeza MTP.
- Evaluación comparativa de cuantizaciones MXFP4+BF16 frente a MXFP4+MXFP8: los cuatro builds del autor permiten medir el impacto de mantener los pesos densos en BF16 frente a MXFP8 (~3,8 GiB de diferencia).
- Decodificación especulativa con MTP en oMLX: la cabeza MTP de profundidad 3 permite acelerar la generación sin recomputar el estado GDP gracias al rollback de snapshot implementado en el PR de oMLX.
- Desarrollo de pipelines de texto con modelos MoE de gran tamaño en entornos sin GPU NVIDIA: alternativa a despliegues CUDA para experimentación con modelos de 95B totales y 7B activos.
- Estudio de atención dispersa DSA con `topk=2048` y MQA 16:1: el modelo sirve como banco de pruebas para analizar el comportamiento de contextos largos con KV cache reducido.
- Base para fine-tuning o destilación sobre un checkpoint sin mecanismos de rechazo, siempre que se cumpla la licencia Mistral 5 Ecosystem Open-Weight.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: ~55,7 GiB en disco para este build (MXFP4 expertos + BF16 densos). La variante MXFP4+MXFP8 ocupa ~51,9 GiB.
- Mac recomendado: 96 GB o superior, idealmente 128 GB. Con el límite de memoria GPU cableada por defecto de macOS (~75% de la RAM), 96 GB ofrecen ~72 GB y 128 GB ofrecen ~96 GB.
- GPU NVIDIA: no aplica; el formato MLX está diseñado para Apple Silicon. No se proporcionan requisitos para CUDA.
- Cabe en GPU consumer: no en el sentido habitual; requiere un Mac con memoria unificada de al menos 96 GB.
- Opciones de despliegue: `mlx-lm` (requiere el PR ml-explore/mlx-lm#2203) y `oMLX` (requiere el PR jundot/omlx#6564, que añade MTP especulativo nativo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que el KV cache crece muy poco en contextos largos gracias a DSA con 16:1 MQA sobre solo 8 capas dispersas (`topk=2048`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-BF16-MTP (este) | 95B totales / 7B activos | no disponible | MXFP4 expertos + BF16 densos | mistral-5-ecosystem-open-weight | Hugging Face, MLX |
| NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP | 95B / 7B | no disponible | MXFP4 expertos + MXFP8 densos | mistral-5-ecosystem-open-weight | Hugging Face, MLX |
| NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-BF16-MTP | 95B / 7B | no disponible | MXFP4 expertos + BF16 densos | mistral-5-ecosystem-open-weight | Hugging Face, MLX |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible | BF16 original | licencia Mistral | Hugging Face |

Los cuatro builds comparten la misma arquitectura y difieren en cuantización de pesos densos (BF16 frente a MXFP8) y en si aplican o no la abliteración. El modelo Preview original de Mistral conserva los mecanismos de rechazo y no está adaptado a MLX.

## Limitaciones y advertencias

- El checkpoint está abliterated: elimina el comportamiento de rechazo y responderá a solicitudes que el modelo original declina. El autor advierte explícitamente de no desplegarlo sin filtros a usuarios finales no confiables.
- La licencia mistral-5-ecosystem-open-weight impone condiciones específicas de uso; es responsabilidad del usuario cumplir con la licencia y la legislación aplicable.
- El modelo es solo texto: se han omitido los tensores del codificador de visión (~3,11 GiB), por lo que no soporta entrada de imágenes.
- Requiere versiones específicas de mlx-lm y oMLX con soporte de la arquitectura NemoChonk (PRs #2203 y #6564 respectivamente); sin ellas no carga.
- La compatibilidad con mlx-lm estándar ignora `mtp.*` en `sanitize()`, por lo que la decodificación especulativa solo está disponible en oMLX.
- No se han publicado datos de benchmarks, idiomas soportados ni longitud de contexto en la información disponible.
- El recuento de parámetros (95B/7B) procede del nombre del modelo y no está verificado por Hugging Face.
- Riesgo de alucinación y sesgos: no cuantificados en la información disponible; la abliteración puede alterar la calibración del modelo en dominios sensibles.
- La model card recomienda usar el build MXFP4+MXFP8 como opción equilibrada (~3,8 GiB menos y decodificación más rápida con pérdida casi nula) y advierte de que los builds oficiales más recientes de oMLX (oQ2e/oQ3e/oQ4e con visión y MTP nativo) cubren Macs de 48 a 128 GB.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-BF16-MTP
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build MXFP4+MXFP8 (Uncensored): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP
- Build Preview MXFP4+MXFP8: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP
- Build Preview MXFP4+BF16: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-BF16-MTP
- Colección completa (6 modelos): https://huggingface.co/collections/dsif2012/nemochonk-nano-95b-a7b-mlx-mtp-6b24355420354b8287418de9
- PR de mlx-lm con soporte NemoChonk: https://github.com/ml-explore/mlx-lm/pull/2203
- PR de oMLX con MTP nativo: https://github.com/jundot/omlx/pull/6564
- Repositorio oMLX: https://github.com/jundot/omlx
- Builds oficiales oMLX con visión y MTP (oQ4e): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp
- Builds oficiales oMLX (oQ3e): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ3e-mtp
- Builds oficiales oMLX (oQ2e): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ2e-mtp
- Licencia: LICENSE.md en el repositorio del modelo
