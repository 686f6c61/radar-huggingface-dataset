# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-FLARE

## Resumen

`abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-FLARE` es una cuantizacion extrema de punto flotante mixto (1.8907 bits por peso) del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral, publicada por el usuario abliter8-ai. El modelo base es un transformer hibrido de mezcla de expertos (MoE) con 95.200 millones de parametros totales y unos 6.700 millones activos por token, capaz de procesar texto e imagen con una ventana de contexto de 1.048.576 tokens. La cuantizacion emplea la tecnica FITQ 2.0 (Fewest-Instruction Trellis Quantisation), disenada para reducir el coste de memoria por debajo de 2 bits por peso manteniendo la fidelidad respecto al modelo original.

La relevancia de esta publicacion radica en que demuestra que un modelo MoE de casi 100.000 millones de parametros puede servirse en GPUs de consumo (NVIDIA Blackwell, AMD Radeon 8060S) gracias a una asignacion de tasas de bits mixta que, segun la model card, reduce la KLD mediana un 31,9% y la KLD media un 19,6% frente a un control EXL3 de 1,94 bpw. El paquete incluye los pesos en formato safetensors con layout EXL3, kernels CUDA compilados (`.so`) para `sm_80..sm_121a`, parches de integracion y una cabeza de prediccion multi-token (MTP) propia denominada `s125`.

Es importante advertir de que este repositorio no es un modelo autonomo: se trata de un kit de integracion Hyperflare/`b12x` que requiere el pack `-BASALT` correspondiente para un despliegue en GPU con un solo comando. La model card indica que no hay ejecuciones registradas para esta revision concreta y que las cifras citadas provienen de revisiones anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de 40 bloques: Mamba-2 + DSA (atención dispersa) + Latent MoE de 512 expertos; transformer con capas de mezcla de expertos |
| Parametros totales | 95.200 millones (modelo base) |
| Parametros activos | Aproximadamente 6.700 millones por token (10 expertos enrutados + 1 compartido por capa) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FITQ 2.0 (Fewest-Instruction Trellis Quantisation), 1,8907 bpw, asignacion mixta sub-2-bit |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con nombre propio) |
| Formato de pesos | Safetensors con layout EXL3; kernels CUDA `.so`; overlay BF16 para cabeza MTP (`mtp-s125-bf16-overlay.safetensors`, 147,04 MiB) |
| Tamano del repositorio | 27,6 GB (25,63 GiB en 14 archivos grandes de 39 archivos totales) |
| Biblioteca | fitq2 |
| Pipeline | image-text-to-text |
| Modalidades | Texto e imagen (entrada) |
| Entrenamiento / destilacion | No disponible (modelo cuantizado, no reentrenado) |

## Arquitectura y entrenamiento

El modelo base `NemoChonk-Nano-95B-A7B-Preview` sigue una arquitectura hibrida de 40 bloques que combina bloques Mamba-2 (modelo de espacio de estados), atención dispersa DSA y capas de Latent MoE con 512 expertos enrutados de los que se seleccionan 10 por token, mas 1 experto compartido. Esta estructura hibruda permite procesar contextos muy largos (1.048.576 tokens) con un coste de computo y memoria menor que un transformer denso equivalente. La cabeza de prediccion multi-token propia de Mistral redacta 3 tokens por adelantado; el autor de esta cuantizacion entrena ademas una cabeza `s125` que redacta hasta 5 tokens, lo que habilita decodificacion especulativa sin un modelo borrador separado. Existe tambien un borrador opcional independiente, DFlash2.

Sobre el entrenamiento del modelo base no hay informacion disponible en la model card (ni numero de tokens, ni composicion del dataset, ni si hubo RLHF/DPO). Lo que si documenta el autor es el proceso de cuantizacion: FITQ 2.0 con una asignacion de tasas de bits mixta de 1,8907 bpw, comparada con un control EXL3 de 1,94 bpw. Los resultados publicados (PPL 1,76736 frente a 1,83986; KLD mediana 0,02572; KLD media 0,13307 frente a 0,16549) indican una degradacion menor que la del control de mayor tasa de bits. La model card tambien menciona una evaluacion post-fix denominada STRATA-HIP 4x10 con un 85,0% de acierto (34/40) y un 0,0% de rechazos.

## Capacidades

- Generacion de texto, razonamiento, matematicas y codigo (evaluados en la model card con subconjuntos LCB, MATH, MMLU e IFEval).
- Entrada multimodal de imagen y texto (`pipeline_tag: image-text-to-text`).
- Ventana de contexto muy larga: 1.048.576 tokens, adecuada para documentos extensos, codigo de repositorios completos o conversaciones multi-turno largas.
- Decodificacion especulativa nativa mediante cabeza MTP de Mistral (3 tokens) y cabeza `s125` propia (hasta 5 tokens).
- Compatibilidad con tool calling / function calling: no disponible (no aparece documentado en la model card).
- Soporte para agentes y razonamiento multi-paso: inferido por la arquitectura y el contexto, pero no documentado explicitamente.
- Capacidades multilingues: no disponibles.
- Despliegue con kernels CUDA optimizados (`b12x`, soporte `sm_80` a `sm_121a`) e integracion Hyperflare/FlashInfer.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede procesar contratos, tesis o bases de codigo completas en una sola pasada sin fragmentacion, evitando perdida de informacion en los bordes de contexto.
- Servicio de asistencia sobre codigo de repositorios: admite imagen y texto, por lo que puede analizar capturas de errores o diagramas junto a fragmentos de codigo, y la cabeza MTP acelera la generacion en bucles interactivos.
- Investigacion en eficiencia de modelos: este kit sirve como referencia reproducible para estudiar el impacto de cuantizaciones sub-2-bit en MoE de gran tamano, comparando KLD y PPL frente a controles EXL3 y FITQ de mayor tasa.
- Despliegue en hardware de consumo (NVIDIA Blackwell, AMD Radeon 8060S): el paquete incluye kernels y parches para ejecutar el modelo cuantizado en GPUs de gama alta de consumo, con metricas de rendimiento publicadas (`1.283,0 GB/s` en 5070 Ti, `37,6-38,6 tok/s` en Radeon 8060S).
- Sistemas de agentes con razonamiento largo: la ventana de casi un millon de tokens permite mantener historiales extensos de herramientas y observaciones sin compresion agresiva; conviene validar empiricamente el soporte de function calling en el motor elegido.
- Evaluacion comparativa de cuantizaciones: los scripts y ecosistema asociados (scripts `mtp_train_v2.py`, reposicion de `s125`) permiten reproducir experimentos de destilacion adversarial o ajuste de cabezas MTP sobre el modelo base.
- Despliegue en entornos CUDA con recompilacion: los kernels `.so` cubren `sm_80..sm_121a`, lo que permite utilizarlo en GPUs Ampere/Hopper/Blackwell siempre que se apliquen los parches incluidos.

## Benchmarks y rendimiento

La model card publica las siguientes metricas de fidelidad de la cuantizacion y de evaluacion interna (no comparables a benchmarks publicos estandar):

| Metrica | FITQ 2.0 1.9 bpw | Control EXL3 1.94 bpw |
|---|---|---|
| Perplejidad (PPL) | 1,76736 | 1,83986 |
| KLD mediana | 0,02572 | no disponible |
| KLD media | 0,13307 | 0,16549 |
| Acierto STRATA-HIP 4x10 | 85,0% (34/40) | no disponible |
| Refusals (tasa de rechazo) | 0,0% | no disponible |
| LCB | 5/10 | no disponible |
| MATH | 9/10 | no disponible |
| MMLU | 10/10 | no disponible |
| IFEval | 10/10 | no disponible |
| MTP-2 | 54,40% (2,09 tokens/ronda) | no disponible |

No se han publicado resultados de benchmarks publicos estandar (MMLU completo, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 25,5-27,4 GiB (peso del repositorio, 27,6 GB) mas overhead de activaciones, kernels y cache KV. La longitud de contexto de 1.048.576 tokens puede elevar sustancialmente el consumo de memoria en funcion del numero de capas y del tipo de atencion; la model card no cuantifica ese overhead.
- GPUs compatibles segun los kernels incluidos: `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100`, `sm_120` y `sm_121a` (Ampere, Ada, Hopper y Blackwell).
- GPU recomendada: NVIDIA Blackwell (serie 50xx, por ejemplo RTX 5070 Ti); AMD Radeon 8060S (iGPU Strix Halo con memoria unificada). Spark GB10 igualmente compatible.
- Cabe en GPU de consumo: si, en GPU Blackwell con 32 GB de VRAM (RTX 5090) o en Radeon 8060S con memoria unificada; la model card cita 5070 Ti con 1.283,0 GB/s y Spark GB10 con 495,9 GB/s.
- Opciones de despliegue: kit Hyperflare/`b12x` (FlashInfer) con los `.so` aportados; requiere el pack `-BASALT` correspondiente para un despliegue de un solo comando; no consta soporte nativo de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 37,6/38,6 tok/s en Radeon 8060S con STRATA-HIP; MTP-2 con 2,09 tokens/ronda y 54,40% de acierto; throughput de memoria de 1.283,0 GB/s en 5070 Ti y 495,9 GB/s en Spark GB10 (`opt2`, 0 spills).

## Comparativa con modelos similares

| Modelo | Parametros | Activos/token | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|---|
| Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-FLARE | 95.200 M | ~6.700 M | 1.048.576 | FITQ 2.0 1,8907 bpw | Mistral 5 ecosystem | Kit Hyperflare, requiere pack BASALT |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95.200 M | ~6.700 M | 1.048.576 | BF16 (original) | Mistral 5 ecosystem | Modelo de partida sin cuantizar |
| NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw | 95.200 M | ~6.700 M | 1.048.576 | EXL3 8 bpw | Mistral 5 ecosystem | Version de mayor tasa de bits del mismo linaje |

No se identifican en la informacion disponible otros modelos comparables de terceros con las mismas caracteristicas (MoE hibrida 95B/total 6,7B activos, contexto 1 M).

## Limitaciones y advertencias

- El repositorio no esta verificado en el registro del autor: "No run of this repository is recorded in our registry". Las cifras publicadas provienen de revisiones anteriores.
- Es un kit de integracion Hyperflare/`b12x`, no un motor autonomo: no produce un `.flare` ejecutable por si solo y requiere el pack `-BASALT`.
- Requiere aplicar los parches de integracion y disponer de los kernels CUDA compatibles con la arquitectura GPU concreta; no consta soporte de motores estandar de despliegue.
- La cuantizacion sub-2-bit puede introducir degradaciones en tareas de razonamiento o generacion de codigo no evaluadas en la model card; se recomienda validar sobre el caso de uso concreto.
- La licencia "mistral-5-ecosystem-open-weight-license" impone condiciones propias; conviene revisar los terminos antes de uso comercial.
- No disponible: idiomas soportados, datos de entrenamiento del modelo base, e informacion sobre el comportamiento de la cabeza MTP entrenada por el autor en escenarios fuera de los benchmarks publicados.
- El contexto nominal de 1.048.576 tokens no cuenta con evaluacion publicada de calidad a largo plazo (RULER o similar) en la informacion disponible.
- La etiqueta de perfil de seguridad (`abliter8-ai`) sugiere ajustes de reduccion de rechazos; los usuarios deben considerar los posibles efectos sobre fiabilidad y alineamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-FLARE
- Revision concreta: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-FLARE/tree/0abb4b45c536aba626d5e88ee8178aadcd74df21
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Parametros del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/001e8a39c5a0/params.json
- Coleccion FITQ2 Mistral 5 Nano: https://huggingface.co/collections/abliter8-ai/fitq2-mistral-5-nano-6b2e6160fcb7fc2add767397
- Borrador DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Version EXL3 8 bpw de DFlash2: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Script de entrenamiento MTP: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py
- Overlay MTP s125: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-FLARE/blob/0abb4b45c536aba626d5e88ee8178aadcd74df21/mtp-s125-bf16-overlay.safetensors
