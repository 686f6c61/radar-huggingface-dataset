# dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-BF16-MTP

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-BF16-MTP es una conversión a formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario dsif2012. Se trata de un modelo de lenguaje de arquitectura híbrida MoE (Mixture of Experts) con 95.000 millones de parámetros totales y 7.000 millones activos por token, diseñado para ejecutarse en Apple Silicon mediante la librería MLX. La conversión preserva los 512 expertos enrutados por capa en MXFP4 nativo sin pérdida (bit-exact) y mantiene el resto de pesos densos en BF16 original, además de conservar la cabeza MTP (Multi-Token Prediction) de profundidad 3 para decodificación especulativa.

El modelo base pertenece a la familia Mistral 5 y combina capas GDP (Gated Delta Product, con 3 Householder) y capas DSA (Dense Sparse Attention, con top-k de 2048, NoPE y MQA 16:1) en una arquitectura de 3 streams con residual ancho. La relevancia de esta ficha radica en que documenta una build optimizada para hardware Apple con requisitos de memoria muy concretos (96 GB o más de RAM unificada) y con ganancias medidas de hasta 1,38x en velocidad de decodificación gracias a la decodificación especulativa MTP nativa en oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida GDP + DSA con MoE latente; 3-stream Wide Residual |
| Parametros totales | 95B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 7B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible (DSA con topk=2048 y 8 capas de atención dispersa) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, group_size=32, bits=4) + BF16 (pesos densos) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight (licencia "other") |
| Formato de pesos | safetensors (MLX), 13 shards, 1.133 tensores |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer híbrido con 32 capas GDP (Gated Delta Product, con num_householder=3) y 8 capas DSA (Dense Sparse Attention con top-k=2048, sin positional encoding y con MQA 16:1), más 4 FFN densos con squared-ReLU y 30 capas de Latent MoE con 512 expertos, top-10 y dimensión latente de 768. El modelo emplea un residual de 3 streams (Wide Residual). Los expertos enrutados se empaquetan en MXFP4 nativo (OCP MXFP4: uint8 E2M1 + uint8 UE8M0) con diferencia máxima absoluta de 0.0 frente a la referencia FP32, lo que garantiza una conversión sin pérdida. Los pesos no expertos (densos, GDP, DSA, embeddings, router y LM-head) se mantienen en BF16 original.

La build incluye la cabeza MTP nativa (mtp_layers.0, con DSA + Latent MoE de 512 expertos en MXFP4, depth=3) bajo el prefijo mtp.*, pensada para decodificación especulativa. Se han omitido los tensores del codificador de visión (vision_encoder.*, patch_merger.*, vision_language_adapter.*, unos 3,11 GiB) para inferencia solo de texto. El tokenizador es el tekken.json original con la plantilla de chat de Mistral V15, verificado token a token contra mistral_common V15. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (idiomas no especificados en la información disponible).
- Razonamiento y matemáticas (el ejemplo de uso de la model card incluye una multiplicación como prueba).
- Generación de código (capacidad inferida de un modelo de la familia Mistral 5, no confirmada explícitamente en la información).
- Decodificación especulativa nativa mediante la cabeza MTP de profundidad 3 (requiere oMLX con mtp_enabled=true).
- Atención dispersa DSA con top-k=2048, que permite manejar contextos largos con un crecimiento reducido de la caché KV (MQA 16:1 en solo 8 capas).
- Inferencia solo de texto (el codificador de visión ha sido omitido en esta build).
- No se menciona soporte de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Inferencia local en Apple Silicon de alta gama: el modelo está diseñado para ejecutarse en Mac con 96 GB o más de RAM unificada (128 GB ideal), aprovechando MLX y la memoria unificada para cargar los 55,7 GiB de pesos sin necesidad de GPU dedicada.
- Decodificación especulativa de alto rendimiento: con oMLX y mtp_enabled=true (depth=1 o 2), se alcanzan hasta 95,8 tok/s de decodificación en un Mac Studio M5 Max, un 38% más que la línea base de mlx-lm (72,8 tok/s), lo que lo hace adecuado para aplicaciones interactivas de baja latencia.
- Procesamiento de contextos largos con atención dispersa: las capas DSA con top-k=2048 y MQA 16:1 permiten manejar secuencias largas con un crecimiento mínimo de la caché KV; en la prueba needle-in-a-haystack con 2.751 tokens se obtuvo un 100% de recall y un prefill de 1.547,7 tok/s.
- Experimentación e investigación con arquitecturas híbridas MoE: al preservar los pesos en precisión nativa (MXFP4 para expertos, BF16 para densos), sirve como referencia fiel para estudiar el comportamiento de arquitecturas GDP+DSA y MoE latente sin artefactos de cuantización adicional.
- Evaluación de decodificación especulativa MTP: la build conserva la cabeza MTP nativa, lo que permite comparar configuraciones de profundidad (depth=1, 2, 3) y medir el impacto en throughput y memoria (52,1 GiB frente a 50,3 GiB de la línea base).
- Despliegue de texto en entornos con restricciones de memoria: la variante MXFP4+MXFP8 (51,9 GiB) reduce el uso de disco y acelera la decodificación con pérdida casi nula, siendo la opción equilibrada recomendada por el autor para Mac de 96 GB.
- Integración en pipelines de generación de texto con mlx-lm: mediante la rama del PR ml-explore/mlx-lm#2203, el modelo se puede invocar desde la CLI de mlx_lm generate para tareas de generación con temperatura 0.0 y control de max-tokens.

## Benchmarks y rendimiento

Los datos disponibles corresponden a mediciones de rendimiento (no de calidad) realizadas en un Mac Studio M5 Max con 128 GB de RAM, ejecutando la build Uncensored-MXFP4-MXFP8-MTP con otros servicios en segundo plano:

| Motor / Modo | Contexto | Prefill | Decode | Memoria Metal pico |
|---|---|---:|---:|---:|
| mlx-lm (ml-explore/mlx-lm#2203, línea base) | Corto | 105,8 tok/s | 72,8 tok/s | 50,3 GiB (54,0 GB) |
| oMLX (jundot/omlx#6564, mtp_enabled=False) | Corto | — | 69,2 tok/s | 50,4 GiB |
| oMLX (mtp_enabled=True, depth=1) | Corto | — | 95,8 tok/s (1,38x) | 52,1 GiB |
| oMLX (mtp_enabled=True, depth=2) | Corto | — | 95,6 tok/s (1,38x) | 52,1 GiB |
| oMLX (mtp_enabled=True, depth=3) | Corto | — | 91,6 tok/s (1,32x) | 52,1 GiB |
| DSA needle-in-a-haystack (S > topk=2048) | 2.751 tok | 1.547,7 tok/s | 53,2 tok/s | 52,2 GiB (100% recall) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 55,7 GiB en disco para esta build (MXFP4+BF16); 51,9 GiB para la variante MXFP4+MXFP8. Se asume el límite de GPU wired por defecto de macOS (~75% de la RAM): 96 GB de RAM dan ~72 GB utilizables y 128 GB dan ~96 GB.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada de 96 GB o más (Mac Studio M5 Max de 128 GB es el entorno de referencia). No está pensado para GPUs NVIDIA/AMD, ya que requiere MLX.
- ¿Cabe en consumer GPU? No en el sentido tradicional: no cabe en una RTX 4090 (24 GB) ni en GPUs de consumo con menos de 96 GB de memoria unificada. Requiere un Mac con 96 GB o más.
- Opciones de despliegue: mlx-lm (rama del PR ml-explore/mlx-lm#2203) y oMLX (rama feat/nemochonk-support del PR jundot/omlx#6564). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: prefill de 105,8 tok/s en contexto corto (mlx-lm) y 1.547,7 tok/s en la prueba DSA con 2.751 tokens; decode de 72,8 tok/s en línea base y hasta 95,8 tok/s con MTP depth=1 en oMLX.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento (decode, M5 Max) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Preview-MXFP4-BF16-MTP) | 95B / 7B | No disponible (DSA topk=2048) | No medido directamente; la variante MXFP8 alcanza 72,8–95,8 tok/s | mistral-5-ecosystem-open-weight | Hugging Face (dsif2012) |
| NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-MXFP8-MTP | 95B / 7B | No disponible | 72,8 tok/s (mlx-lm), 95,8 tok/s (oMLX MTP) | mistral-5-ecosystem-open-weight | Hugging Face (dsif2012) |
| NemoChonk-Nano-95B-A7B-Preview-MXFP4-MXFP8-MTP | 95B / 7B | No disponible | No medido en la información disponible | mistral-5-ecosystem-open-weight | Hugging Face (dsif2012) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B | No disponible | No disponible | mistral-5-ecosystem-open-weight | Hugging Face (mistralai) |

No se dispone de información sobre modelos comparables de otros fabricantes con la misma arquitectura o tamaño en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo derivado de Mistral 5, puede heredar los sesgos del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o alucinación en la información disponible.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada; los idiomas soportados no están disponibles. La atención DSA usa top-k=2048, lo que puede limitar el acceso a información fuera de esa ventana en las capas dispersas.
- Restricciones de licencia: la licencia es mistral-5-ecosystem-open-weight (etiquetada como "other"); es necesario revisar el archivo LICENSE.md del repositorio antes de cualquier uso comercial.
- Caveats para producción: la build requiere ramas de PR no fusionadas de mlx-lm y oMLX, lo que implica inestabilidad potencial y dependencia de código no oficial. El recuento de parámetros (95B/7B) no está verificado. La build es solo de texto (se omitió el codificador de visión). El rendimiento medido corresponde a la variante MXFP8, no a esta build MXFP4+BF16, y se obtuvo con otros servicios residentes en la máquina, por lo que las cifras pueden variar. El modelo tiene 0 descargas y 3 likes en el momento de la consulta, lo que indica una adopción muy limitada.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-BF16-MTP
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build Uncensored-MXFP4-MXFP8-MTP: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP
- Build Uncensored-MXFP4-BF16-MTP: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-BF16-MTP
- Build Preview-MXFP4-MXFP8-MTP: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP
- PR de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2203
- PR de oMLX: https://github.com/jundot/omlx/pull/6564
- Rama de mlx-lm con soporte NemoChonk: https://github.com/dsif2012/mlx-lm/tree/add-nemochonk
- Rama de oMLX con soporte NemoChonk: https://github.com/dsif2012/omlx/tree/feat/nemochonk-support
