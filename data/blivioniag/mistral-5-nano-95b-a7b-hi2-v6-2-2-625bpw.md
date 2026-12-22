# BlivionIaG/Mistral-5-Nano-95B-A7B-HI2-v6.2-2.625bpw

## Resumen

Mistral-5-Nano-95B-A7B-HI2-v6.2-2.625bpw es un checkpoint cuantizado a 2,625 bits (bpw real medido de 2,773) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario BlivionIaG. El modelo base es un transformer MoE hibrido de 95,2 mil millones de parametros totales y 6,7 mil millones activos, con 1M de tokens de contexto, 72 subcapas GDP/DSA/MoE, 44 bloques poblados y 28 capas MoE con 512 expertos enrutados cada una (10 activos por token mas 1 experto compartido). La cuantizacion emplea el esquema propietario HI2 v6.2 con codebooks u24_trellis para expertos y proyecciones lineales no-expertas en plain6/plain8, embeddings hi2v5_row_i8 y LM head hix2vhb1.

El objetivo del checkpoint es permitir servir un modelo de casi 100.000 millones de parametros en una unica GPU AMD RDNA2 (gfx1030, Radeon PRO V620 de 32 GiB) mediante el motor hix2, reduciendo el peso a 34,80 GiB en 9 shards safetensors (35,89 GiB incluyendo el modulo MTP). Se conservan tanto el codificador de vision (275 tensores, 3,08 GiB) como el modulo MTP para decodificacion especulativa. Es relevante porque demuestra cuantizacion agresiva sub-3-bit con ajuste QAD guiado por profesor sobre un MoE multimodal de contexto millonario, orientado a hardware AMD consumer/prosumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido GDP/DSA/MoE (72 subcapas, 44 bloques poblados, 28 capas MoE) |
| Parametros totales | 95,2 B (modelo base); 97.552.171.008 pesos cuantizados en este checkpoint |
| Parametros activos | 6,7 B (10 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1M tokens (hasta 262.144 configurados en el ejemplo de servicio) |
| Tipos de cuantizacion | 2,625 bpw objetivo (2,773019 bpw real codificado); codebooks u24_tri_k2p5, u24_tri_f1_k2p75_d4, u24_tri_f1_k3_d3, u24_tri_f2_k4_d2, plain6, plain8; activaciones INT8 simetricas por token |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (9 shards principales + mtp.safetensors) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de 72 subcapas que combina bloques GDP, DSA y MoE, con 44 bloques poblados y 28 capas MoE de 512 expertos enrutados cada una, activando 10 expertos mas 1 compartido por token. El checkpoint conserva 30.025 tensores cuantizados logicos (29.001 en los shards principales incluyendo la LM head `output`, mas 1.024 en `mtp.safetensors`), con transformadas 1D FWHT-128 en la entrada y `outer_svh` en la salida, tiles 16x16 y codebooks u24_trellis. Los embeddings usan formato hi2v5_row_i8 (I8 [262144, 3072] mas escala F16) y la LM head hix2vhb1.

El entrenamiento de cuantizacion consistio en una fase Stage 2 de QAD (Quantization-Aware Distillation) guiada por profesor contra el modelo original mistralai/NemoChonk-Nano-95B-A7B-Preview, sobre 939.008 tokens de calibracion tokenizados con Tekken (917 ventanas de 1.024 tokens: 909 de entrenamiento y 8 de evaluacion retenidas), con 300 pasos por bloque, lr_scale 5e-4, lr_cb 1e-2 y bpw objetivo 2,625. Se actualizaron 29.000 tensores `row_scale` y se aceptaron 31 de 44 bloques (32 bloques activos ejecutados, 12 bloques no-MoE omitidos con 0 pasos); el MSE total en bloques retenidos bajo de 423,3686 a 417,4938. El proceso se ejecuto en un nodo con host AMD EPYC 7K62 y GPU AMD Radeon PRO V620 (gfx1030).

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text (pipeline `image-text-to-text`).
- Codificador de vision conservado (275 tensores, 3,08 GiB) con `patch_merger` y `vision_language_adapter`.
- Razonamiento y matematicas (el benchmark propio usa tarea `math512`).
- Decodificacion especulativa mediante el modulo MTP incluido (`mtp.safetensors`, 1,09 GiB, codebook u24_tri_k2p5).
- Contexto largo: recuperacion tipo needle verificada de 64K a 265K con 4/4 aciertos.
- Servicio en una unica GPU AMD RDNA2 (gfx1030) via hix2, con KV cache INT8 y hasta 262.144 tokens de secuencia.
- Capacidades de tool calling, agentes o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo admite conversaciones multi-turno con hasta 262.144 tokens de contexto en el ejemplo de servicio, lo que permite mantener historial extenso de cliente y documentacion de producto en una sola ventana.
- Analisis de documentos largos con imagenes: al conservar el codificador de vision y un contexto de 1M, puede procesar informes extensos con figuras, tablas escaneadas y anexos graficos en una unica pasada.
- Despliegue en hardware AMD de gama prosumer: es uno de los pocos checkpoints de ~95B MoE que cabe en una Radeon PRO V620 de 32 GiB con 34,80 GiB de pesos comprimidos y KV cache INT8, util para laboratorios con equipos AMD.
- Generacion de codigo y matematicas en pipelines locales: el benchmark `math512` con 31,68 tok/s (MTP activo, sin vision) lo hace viable para asistencia interactiva de codigo y resolucion de problemas matematicos en entornos sin GPU NVIDIA.
- Recuperacion de informacion en contexto muy largo: la verificacion needle 64K-265K con 4/4 aciertos lo respalda para tareas de QA sobre corpus extensos o registros de auditoria.
- Experimentacion en investigacion de cuantizacion: al publicar `config.json`, `qad.json`, `model.safetensors.index.json`, `params.json` y `tekken.json`, sirve como referencia reproducible para estudiar QAD sub-3-bit en MoE multimodales.
- Servicio multimodal con decodificacion especulativa: el modulo MTP incluido permite acelerar la generacion en produccion con `hix2 serve` usando MTP activo.

## Benchmarks y rendimiento

Datos publicados por el autor en una Radeon PRO V620 de 32 GiB (ventana silenciosa):

| Metrica | Valor | Configuracion |
|---|---|---|
| Decode (`math512`) | 31,68 tok/s | MTP activo, `--no-vision` |
| Decode (`math512`) | 25,72 tok/s | MTP activo, vision activa (por defecto) |
| Cold prefill (265K contexto) | 194,5 tok/s | — |
| Needle retrieval (64K-265K) | 4/4 PASS | — |
| KFD evictions | 0,0 | — |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 34,80 GiB para los 9 shards principales; 35,89 GiB incluyendo `mtp.safetensors`; directorio total 35,93 GiB. Con KV cache INT8 residente de 65.536 tokens y secuencia maxima de 262.144, el ejemplo de servicio cabe en una GPU de 32 GiB (Radeon PRO V620).
- GPU recomendadas: AMD Radeon PRO V620 (gfx1030, 32 GiB) es el objetivo declarado; el motor hix2 apunta a RDNA2 (`gfx1030`). No se documentan otras GPU compatibles.
- Cabe en GPU consumer: si, en GPUs AMD RDNA2 con 32 GiB como la Radeon PRO V620. No se indica compatibilidad con GPUs NVIDIA ni con modelos consumer de 24 GiB.
- Opciones de despliegue: `hix2 serve` (motor propio del autor, repositorio BlivionIaG/hix2) con flags `--gpus`, `--kv-cache int8`, `--kv-resident 65536`, `--max-seq-len 262144` y `--no-vision` para liberar VRAM del codificador de vision. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode 31,68 tok/s (text-only, MTP) y 25,72 tok/s (con vision); prefill en frio de 265K a 194,5 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-HI2-v6.2-2.625bpw (este) | 95,2 B totales / 6,7 B activos | 1M (262.144 en servicio) | 2,625 bpw (2,773 real) | mistral-5-ecosystem-open-weight-license | safetensors, motor hix2 (AMD) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2 B totales / 6,7 B activos | 1M | BF16 original | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo multimodal entrenado con datos web, es esperable que herede sesgos del modelo base, pero no se documentan.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; la cuantizacion a 2,625 bpw con QAD aceptado en 31/44 bloques introduce perdida de calidad frente al modelo BF16 original (MSE retenido 423,37 -> 417,49), que puede amplificar errores en tareas sensibles.
- Limitaciones de contexto o idioma: la lista de idiomas no esta disponible; la ventana de 1M es nominal y el ejemplo de servicio limita a 262.144 tokens.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license ("other") debe revisarse en `LICENSE.md` antes de uso comercial; no se detallan terminos en la informacion disponible.
- Caveats de produccion: el motor hix2 es especifico para AMD RDNA2 (gfx1030) y no se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni GPUs NVIDIA; el autor es un usuario individual (9 descargas, 0 likes) y el checkpoint tiene fecha de creacion 2026-12-22, por lo que la madurez y el mantenimiento no estan garantizados. El modo `--no-vision` desactiva el codificador de vision, por lo que en ese modo se pierden las capacidades multimodales.
- El recuento de parametros del repo no esta verificado por la plataforma; las cifras de tamano provienen de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlivionIaG/Mistral-5-Nano-95B-A7B-HI2-v6.2-2.625bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizador (hi2): https://github.com/BlivionIaG/hi2
- Motor de servicio (hix2): https://github.com/BlivionIaG/hix2
