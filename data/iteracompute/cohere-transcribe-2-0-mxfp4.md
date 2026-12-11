# IteraCompute/cohere-transcribe-2.0-MXFP4

## Resumen

IteraCompute/cohere-transcribe-2.0-MXFP4 es una version cuantizada en formato OCP MXFP4 del modelo de reconocimiento automatico del habla (ASR) CohereLabs/cohere-transcribe-2.0, desarrollado por Cohere y cuantizado por IteraCompute. El modelo base es un sistema ASR multilingue de 2.147 millones de parametros construido sobre una arquitectura FastConformer con atencion GQA (grouped query attention) y decodificador Transformer, capaz de transcribir audio en 14 idiomas. Esta version MXFP4 reduce el peso de los pesos de 4.00 GiB (BF16) a 1.45 GiB, un 63.8% menos, manteniendo las capas criticas (front-end acustico, cabezas CTC de timestamps, embeddings y normas) en BF16 nativo.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de 2B parametros en GPUs de consumo de 4-8 GB (RTX 3060, 4060, 4090, 5070, 5090), en servidores Ampere/Hopper (A100, L40S, H100) mediante vLLM Marlin W4A16, y en AMD Instinct con ROCm. La cuantizacion utiliza busqueda de escala E8M0 por bloques de 32 elementos con tres candidatos de exponente, alcanzando un SQNR medio de 18.975 dB (minimo 18.70 dB) sobre las 568 matrices lineales cuantizadas del encoder y decoder.

El modelo esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, y se distribuye en formato safetensors compatible con la libreria vLLM. Es la primera build abierta de este modelo en MXFP4, con artefactos de verificacion (SHA256SUMS, quantization-run.json) y validacion estructural previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + Transformer decoder con GQA |
| Parametros totales | 2.147.302.279 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (OCP microscaling, W4A16, bloques de 32 elementos con escala E8M0); capas criticas en BF16 nativo |
| Idiomas soportados | en, zh, ja, ko, vi, ar, de, el, es, fr, it, nl, pl, pt (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 1 shard, 2.395 tensores |

## Arquitectura y entrenamiento

El modelo base CohereLabs/cohere-transcribe-2.0 emplea una arquitectura FastConformer como encoder acustico y un decodificador Transformer con atencion GQA. Incluye un front-end de subsampling de audio (encoder.pre_encode), un puente encoder-decoder (encoder_bridge), embeddings de vocabulario de 16K tokens compartidos (token_embedding) y cabezas CTC auxiliares para timestamps de palabra y limites (aux_ctc). La cuantizacion MXFP4 se aplica exclusivamente a las 568 matrices lineales del encoder FastConformer y del decoder Transformer, mientras que el front-end acustico (10.3 MiB), las cabezas CTC (40.5 MiB), el puente encoder-decoder (2.5 MiB), los embeddings (32.0 MiB), las convoluciones depthwise del Conformer, las BatchNorm y las RMSNorm se conservan en BF16 nativo (0.53 GiB en total). Los pesos cuantizados y las escalas E8M0 ocupan 0.92 GiB.

La innovacion tecnica principal de esta build es la busqueda de escala E8M0 por bloques de 32 elementos: para cada bloque se evaluan tres candidatos de exponente (floor(log2(amax/6)) + {-1, 0, +1}) y se selecciona el que minimiza el error cuadratico de reconstruccion de pesos, alcanzando un SQNR medio de 18.975 dB y minimo de 18.70 dB. La build se genero desde el commit fijado 48365bd792a8542f8a833ee468c261106a9dc80d del modelo base, con validacion estructural previa (scripts/validate_artifact.py), sumas SHA256 y registro de la ejecucion de cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 14 idiomas: ingles, chino, japones, coreano, vietnamita, arabe, aleman, griego, espanol, frances, italiano, neerlandes, polaco y portugues.
- Transcripcion de audio con timestamps de palabra y limites gracias a las cabezas CTC auxiliares (aux_ctc) preservadas en BF16.
- Procesamiento de audio mediante front-end de subsampling acustico integrado en el modelo.
- Generacion de transcripciones con decodificador Transformer y atencion GQA.
- Compatibilidad con vLLM para despliegue en produccion.
- Soporte de cuantizacion W4A16 con kernels Marlin en GPUs Ampere, Ada y Hopper, y en Blackwell y AMD ROCm.
- No se dispone de informacion sobre tool calling, function calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo thinking en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones y actas automaticas: el modelo puede procesar audio multilingue de reuniones y generar transcripciones con timestamps de palabra, adecuado para equipos distribuidos en los 14 idiomas soportados y desplegable en una RTX 4090 con 1.45 GiB de pesos.
- Subtitulado y generacion de subtitulos: las cabezas CTC de timestamps de palabra y limites permiten alinear el texto transcrito con el audio, util para plataformas de video que necesitan subtitulos sincronizados en varios idiomas.
- Atencion al cliente con transcripcion de llamadas: el modelo puede transcribir conversaciones telefonicas en tiempo de ejecucion en GPUs de consumo (RTX 3060/4060 con 4-6 GB), facilitando el analisis de calidad y el cumplimiento normativo.
- Investigacion en linguistica y analisis de corpus orales: la licencia Apache 2.0 y el formato safetensors permiten integrar el modelo en pipelines de investigacion para transcribir grandes volumenes de audio en 14 idiomas sin restricciones comerciales.
- Accesibilidad para personas con discapacidad auditiva: transcripcion en tiempo real de audio a texto en multiples idiomas, desplegable en estaciones de trabajo con GPUs consumer gracias a la reduccion de VRAM del 63.8%.
- Procesamiento por lotes en servidores: con vLLM y kernels Marlin W4A16 en A100, L40S o H100, el modelo puede servir transcripciones concurrentes en produccion con un footprint de 1.45 GiB por instancia, permitiendo multiples replicas por GPU.
- Transcripcion de contenido multimedia multilingue: plataformas de podcasts, videos y streaming pueden transcribir contenido en los 14 idiomas soportados usando una unica instancia del modelo en GPUs de 8 GB o superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad ASR (WER, CER) en la informacion disponible. La unica metrica de rendimiento publicada es el SQNR de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio (568 matrices lineales) | 18.975 dB |
| SQNR minimo | 18.70 dB |
| Tamano de pesos BF16 (referencia) | 4.00 GiB |
| Tamano de pesos MXFP4 (esta build) | 1.45 GiB |
| Reduccion de VRAM | 63.8% |
| Tensores totales | 2.395 |
| Shards | 1 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.45 GiB de pesos mas overhead de activaciones y cache; cabe en GPUs de 4 GB en adelante.
- GPUs recomendadas: RTX 3060 (4-6 GB), RTX 4060 (8 GB), RTX 4090 (24 GB), RTX 5070, RTX 5090 (Blackwell); servidores A100, L40S, H100 con vLLM Marlin W4A16; AMD Instinct con ROCm.
- Cabe en GPU de consumo: si, en RTX 3060, 4060, 4090, 5070 y 5090.
- Opciones de despliegue: vLLM (libreria declarada), kernels Marlin W4A16 para Ampere/Ada/Hopper, soporte Blackwell y AMD ROCm. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | GPUs soportadas |
|---|---|---|---|---|---|
| IteraCompute/cohere-transcribe-2.0-MXFP4 (esta build) | 2.147 M | no disponible | MXFP4, 1.45 GiB | Apache 2.0 | Blackwell, RTX 30/40 & Hopper Marlin, AMD ROCm |
| IteraCompute/cohere-transcribe-2.0-NVFP4 (build hermana) | 2.147 M | no disponible | NVFP4, ~1.6 GiB | Apache 2.0 | NVIDIA Blackwell (group_size=16) |
| CohereLabs/cohere-transcribe-2.0 (BF16) | 2.147 M | no disponible | BF16, 4.00 GiB | Apache 2.0 | GPU de 8 GB o superior |

La build NVFP4 ofrece un SQNR de aproximadamente 20.5 dB (unos 1.5 dB mas que MXFP4) pero con soporte limitado a NVIDIA Blackwell y group_size=16. La build MXFP4 prioriza la compatibilidad cruzada (Ampere, Ada, Hopper, Blackwell y ROCm) y el menor footprint de VRAM (1.45 GiB frente a ~1.6 GiB).

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce un error de reconstruccion de pesos con SQNR medio de 18.975 dB; aunque las capas criticas se preservan en BF16, no se han publicado mediciones de WER/CER que cuantifiquen el impacto en la calidad de transcripcion.
- El modelo base es ASR y no un modelo de lenguaje general: no soporta generacion de texto libre, codigo, matematicas ni razonamiento, por lo que no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion en transcripcion, ni limitaciones de contexto o idioma mas alla de los 14 idiomas listados.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base CohereLabs/cohere-transcribe-2.0 y las condiciones de la cuantizacion.
- El soporte de despliegue esta orientado a vLLM y kernels Marlin; no se mencionan integraciones con llama.cpp, Ollama o TGI, lo que puede limitar opciones en entornos sin vLLM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.
- La fecha de creacion del repositorio (2026-12-11) es posterior a la de la mayoria de los modelos en produccion; verificar la vigencia de los enlaces y artefactos de verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/cohere-transcribe-2.0-MXFP4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Build hermana NVFP4: https://huggingface.co/IteraCompute/cohere-transcribe-2.0-NVFP4
- Sitio de IteraCompute: https://iteracompute.com/
- Toolkit y notebook: https://github.com/IteraCompute/qwen4-35b-a3b-quant
