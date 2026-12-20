# BlivionIaG/Mistral-5-Nano-95B-A7B-HI2-v6.2-3.9bpw

## Resumen

Mistral-5-Nano-95B-A7B-HI2-v6.2-3.9bpw es una cuantizacion de 3,9 bits del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario BlivionIaG. Se trata de un checkpoint MoE de 95,2B parametros totales con 6,7B activos por token, pensado para servir en GPU AMD RDNA2 (gfx1030, como la Radeon PRO V620) mediante el motor hix2 y el cuantizador hi2 desarrollados por el mismo autor.

El modelo conserva la arquitectura hibrida GDP/DSA/MoE del original, con contexto de 1M tokens y capacidad image-text-to-text, pero comprime los pesos a un payload codificado de 3,901382 bpw (3,926004 bpw incluyendo escalas). El checkpoint ocupa 48,97 GiB en 13 shards safetensors, mas un companero MTP de 1,74 GiB, lo que reduce el espacio de almacenamiento frente a los 58,94 GiB del modelo base.

Su relevancia es tecnica: demuestra una via de cuantizacion agresiva (codigos trellis u24 + proyecciones no-expertas en INT8) con ajuste posterior mediante QAD guiado por profesor, orientada a hardware AMD consumer/prosumer donde las alternativas de 4 bits suelen depender de kernels NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido GDP/DSA/MoE, 72 subcapas, 44 bloques poblados, 28 capas MoE con 512 expertos enrutados y 1 compartido |
| Parametros totales | 95,2B (93,53B cuantizados en 29.000 tensores lineales) |
| Parametros activos | 6,7B por token (10 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | HI2 v6.2: 96,44 % `u24_p3sum_k3p75` (3,75 bpw codificados) en expertos enrutados; 3,56 % `plain8` (8 bpw) en proyecciones no expertas; activaciones INT8 simetricas por token |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria `other`) |
| Formato de pesos | safetensors (13 shards principales + `mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un hibrido GDP/DSA/MoE de 95,2B parametros totales y 6,7B activos, con 72 subcapas organizadas en 44 bloques poblados. Las capas MoE concentran 28 bloques con 512 expertos enrutados cada uno, de los que se activan 10 por token mas un experto compartido. El checkpoint incluye un codificador de vision y un `patch_merger` (273 tensores, 3,08 GiB) que habilitan el pipeline image-text-to-text, ademas de embeddings y cabeza de salida en BF16 de 262.144 x 3.072.

La cuantizacion HI2 v6.2 aplica transformadas FWHT-128 a la entrada (`rot_in = 128`) y `outer_svh` a la salida, con teselas 16x16 y codebooks `u24_trellis`. El 96,44 % de los pesos cuantizados corresponde a expertos enrutados con codec `u24_p3sum_k3p75` (3,75 bpw codificados, 3,775126 bpw totales); el 3,56 % restante son proyecciones de atencion, GDP, DSA, FFN denso, experto compartido y atajos, codificadas en `plain8` con escalado `--plain8-amax-scale` (row_scale = amax/127). Los tensores no cuantizados (embeddings, cabeza, vision, normas, routers) suman 6,21 GiB.

Sobre esa base se aplico un ajuste QAD (quantization-aware distillation) en dos etapas guiado por el modelo profesor mistralai/NemoChonk-Nano-95B-A7B-Preview, con 835.584 tokens de calibracion Tekken en 6 dominios (816 ventanas de 1.024 tokens, 808 de entrenamiento y 8 de evaluacion retenida). Se ejecutaron 300 pasos por bloque con `lr_scale = 2e-4` y `lr_cb = 1e-2`, actualizando 29.000 tensores `row_scale`; se aceptaron 28 de 44 bloques (28/28 bloques MoE, 16 bloques no-MoE omitidos), con MSE retenido bajando de 357,2047 a 356,3802. El entrenamiento y la cuantizacion se realizaron en un AMD EPYC 7K62 con Radeon PRO V620 (gfx1030).

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation` y `conversational`).
- Procesamiento multimodal image-text-to-text: el checkpoint incluye codificador de vision y `patch_merger` funcionales.
- Razonamiento y generacion de codigo heredados del modelo base Mistral-5 Nano (no verificados en esta ficha).
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Arquitectura MoE con 6,7B parametros activos, lo que reduce coste por token frente a un denso de 95B.
- Companion MTP (`mtp.safetensors`) para decodificacion especulativa o multi-token prediction.
- Soporte de despliegue en AMD RDNA2 via hix2; no se documentan tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Servicio multimodal en GPU AMD RDNA2: el checkpoint esta cuantizado y verificado para `gfx1030` (Radeon PRO V620), por lo que puede desplegarse con hix2 en estaciones o servidores con esa arquitectura sin depender de kernels CUDA.
- Analisis de documentos largos con imagenes: la ventana de 1M tokens y el codificador de vision permiten procesar informes, facturas o articulos con figuras en una sola pasada.
- Asistente conversacional de contexto extendido: con 1M tokens y 6,7B activos por token, es viable mantener historiales muy largos con coste de inferencia contenido.
- Generacion de codigo asistida en pipelines locales: al ser un MoE de bajo coste por token, puede integrarse en editores o flujos de CI/CD en hardware AMD prosumer.
- Prototipado de investigacion en cuantizacion: el repo expone `config.json`, `qad.json` y el index de shards, lo que permite reproducir y auditar el esquema HI2 v6.2.
- Evaluacion de decodificacion especulativa: el companero MTP incluido permite medir ganancias de throughput con prediccion multi-token.
- Despliegue en entornos con VRAM limitada: el checkpoint de 48,97 GiB (mas 1,74 GiB de MTP) cabe en GPU de 48-80 GB, algo inviable para el modelo base de 58,94 GiB en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de cuantizacion y QAD: bpw medido de 3,901382 (payload) y 3,926004 (total), MSE de bloque retenido de 357,2047 a 356,3802 tras el ajuste, y MSE de bloque 0 de `plain8` de 1,5245e-6 frente a 3,1087e-4 antes del escalado amax.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 48,97 GiB en 13 shards safetensors mas 1,74 GiB de MTP; con cache KV para 1M tokens y activaciones, se recomienda GPU de 64-80 GB para contexto completo y de 48 GB para contextos reducidos.
- GPU recomendadas: AMD Radeon PRO V620 (gfx1030) es el objetivo declarado; GPUs AMD RDNA2 de 16-32 GB pueden servir con offload o contexto corto; no se documenta soporte para NVIDIA A100/H100 ni RTX 4090 con este formato HI2.
- Cabe en consumer GPU: parcialmente, en RDNA2 de 16-24 GB solo con descarga de capas o contexto muy reducido; el formato esta disenado para hix2, no para llama.cpp ni Ollama.
- Opciones de despliegue: hix2 (motor oficial del autor); no se documenta compatibilidad con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-HI2-v6.2-3.9bpw | 95,2B totales / 6,7B activos | 1M | HI2 v6.2 (3,9 bpw) | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | 1M | BF16 (58,94 GiB) | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |
| Alternativas MoE de ~100B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa verificable es con su modelo base: misma arquitectura y contexto, pero el checkpoint HI2 reduce el almacenamiento de 58,94 GiB a 48,97 GiB y anade un companero MTP de 1,74 GiB, a cambio de una perdida de precision cuantificada por el MSE reportado. No se dispone de datos de benchmarks que permitan comparar calidad con otras alternativas.

## Limitaciones y advertencias

- Cuantizacion agresiva de 3,9 bpw: la perdida de calidad frente al modelo base no esta cuantificada con benchmarks, solo con MSE de calibracion.
- El checkpoint esta ligado al motor hix2 y a AMD RDNA2 (gfx1030); no se documenta compatibilidad con ecosistemas CUDA ni con formatos GGUF.
- La licencia `mistral-5-ecosystem-open-weight-license` es de categoria `other`: es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- No se especifican los idiomas soportados; el tokenizador Tekken v15 del modelo base sugiere cobertura multilingue, pero no esta confirmado en esta ficha.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; hereda los del modelo base, no evaluados aqui.
- Repositorio con 0 descargas y 0 likes, publicado en 2026-12-19: no hay evidencia de uso en produccion ni validacion comunitaria.
- El campo de parametros del repo no esta verificado por la plataforma; los datos de tamano provienen de la model card.
- El ajuste QAD solo acepto 28 de 44 bloques (los 16 bloques no-MoE se omitieron con 0 pasos), por lo que las proyecciones `plain8` no recibieron ajuste guiado por profesor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlivionIaG/Mistral-5-Nano-95B-A7B-HI2-v6.2-3.9bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizador hi2: https://github.com/BlivionIaG/hi2
- Motor de serving hix2: https://github.com/BlivionIaG/hix2
