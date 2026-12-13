# IteraCompute/Sage-Interaction-MXFP4

## Resumen

Sage-Interaction-MXFP4 es una cuantizacion de precision mixta en formato OCP MXFP4 del modelo multimodal internlm/Sage-Interaction, desarrollada por IteraCompute. El modelo base pertenece a la familia MiniCPMO (MiniCPM-Omni) de InternLM y esta disenado como un modelo "any-to-any" de tipo omni: acepta y genera multiples modalidades (texto, vision, audio y voz) en un unico transformer de aproximadamente 9.370 millones de parametros.

La aportacion de esta build de IteraCompute no es un nuevo modelo, sino una compresion agresiva de los pesos: reduce el checkpoint de 17,46 GiB en BF16 a 7,96 GiB (una reduccion del 54,4%), manteniendo intactas en BF16 las torres de vision SigLIP, el codificador de audio Whisper, el vocoder TTS, el resampler y las capas de embeddings y normalizacion. Solo se cuantizan las 252 matrices lineales del backbone LLM.

El interes practico es que permite servir un modelo omni full-duplex (conversacion de voz bidireccional) en una sola GPU de consumo de 12 a 16 GB, como las RTX 30/40/50, ademas de A100/H100 y aceleradores AMD ROCm, algo inviable con el checkpoint original. Se distribuye bajo licencia Apache 2.0 y esta orientado a despliegue con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer omni multimodal (MiniCPMO) con backbone LLM, torre de vision SigLIP, codificador de audio Whisper, resampler Perceiver y cabecera TTS/token2wav |
| Parametros totales | 9.371.795.858 (~9,37 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (W4A16 en Marlin, W4A4 en Blackwell), group_size=32, escalas E8M0 en uint8; resto de modulos en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con esquema compressed-tensors (mxfp4-pack-quantized), 2 shards, 1.666 tensores; assets/token2wav para el vocoder |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal "omni" de la familia MiniCPMO. Combina un backbone LLM de aproximadamente 9,37 mil millones de parametros con modulos especializados: una torre de vision SigLIP (prefijo vpm), un resampler Perceiver para comprimir tokens visuales, un codificador de audio Whisper (prefijo apm) con su capa de proyeccion, y un cabezal de sintesis de voz TTS apoyado en vocoders token2wav. El vocabulario de embeddings es de 151.749 tokens.

La cuantizacion de IteraCompute aplica el esquema compressed-tensors de vLLM en formato mxfp4-pack-quantized con group_size=32 y escalas E8M0 codificadas en uint8. Para cada bloque de las 252 matrices lineales del backbone se realiza una busqueda MSE entre tres candidatos, alcanzando un SQNR medio de 18,931 dB (minimo 17,76 dB, RMSE aproximado del 11,31%). El resto de componentes (vision, audio, TTS, resampler, embeddings, lm_head y normas) se conserva en BF16 original. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional sobre el backbone LLM cuantizado.
- Comprension de vision: procesamiento de imagenes mediante la torre SigLIP preservada en BF16.
- Comprension de audio: transcripcion y comprension mediante el codificador Whisper preservado en BF16.
- Sintesis de voz (TTS): generacion de audio hablado a traves del cabezal TTS y los vocoders token2wav.
- Interaccion full-duplex: capacidad de conversacion de voz bidireccional en tiempo real, rasgo distintivo de la familia Sage-Interaction.
- Modalidad any-to-any: combinacion de entradas y salidas de texto, imagen y audio.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de voz en tiempo real: el modelo puede mantener conversaciones habladas full-duplex, escuchando y respondiendo de forma simultanea, lo que encaja en asistentes telefonicos o de atencion al cliente donde la latencia y la naturalidad son criticas.
- Asistentes de escritorio con IA: al caber en GPUs de 12-16 GB, permite desplegar un asistente local que procesa voz, imagen y texto en un solo equipo, como propone el propio autor con IteraBot Desktop.
- Transcripcion y resumen de reuniones: combinando el codificador Whisper y el LLM, se puede transcribir audio y generar resumenes o actas de forma local sin enviar datos a la nube.
- Descripcion de imagenes por voz: la torre de vision SigLIP mas la salida TTS permiten crear aplicaciones de accesibilidad que describan imagenes hablando al usuario.
- Kioscos y terminales interactivos: despliegue en hardware de consumo para puntos de informacion con interaccion por voz e imagen, gracias al bajo requisito de VRAM.
- Prototipado e investigacion multimodal: el formato MXFP4 con vLLM facilita experimentar con modelos omni en estaciones de trabajo con RTX 4090 o RTX 5090 sin necesidad de GPUs de datacenter.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia para estudiar el impacto del formato MXFP4 frente a NVFP4 en modelos multimodales con componentes sensibles preservados en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento publicados son metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio (backbone LLM) | 18,931 dB |
| SQNR minimo por bloque | 17,76 dB |
| RMSE aproximado | 11,31% |
| Tamano de pesos BF16 | 17,46 GiB (18,74 GB) |
| Tamano de pesos MXFP4 | 7,96 GiB (8,54 GB) |
| Reduccion de memoria | 54,4% |
| Tensores cuantizados | 252 matrices lineales del backbone |
| Tensores preservados en BF16 | 4,52 GiB (vision, audio, TTS, resampler, embeddings, lm_head, normas) |

## Requisitos de hardware

- VRAM estimada para inferencia: pesos de 7,96 GiB mas cache KV y cabecera token2wav; el autor indica que cabe en GPUs de 12-16 GB dejando margen para audio y video.
- GPUs recomendadas: NVIDIA Blackwell (W4A4 nativo), Ampere/Hopper con kernels Marlin W4A16 (A100, H100), RTX 30/40/50 (RTX 4090, RTX 5090 mencionadas explicitamente) y aceleradores AMD Instinct con ROCm.
- Cabe en GPU de consumo: si, en RTX 3060/4060/5060 de 12-16 GB y superiores.
- Opciones de despliegue: vLLM como libreria principal (esquema compressed-tensors); tambien se menciona exportacion ONNX. Otros runners (llama.cpp, Ollama, TGI) no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano de pesos | Formato | SQNR medio | GPUs soportadas | Licencia |
|---|---|---|---|---|---|---|
| internlm/Sage-Interaction (BF16) | ~9,37 B | 17,46 GiB | BF16 | Referencia | 24-32 GB | Apache 2.0 |
| IteraCompute/Sage-Interaction-NVFP4 | ~9,37 B | 8,16 GiB | NVFP4 (group_size=16) | 20,467 dB | Solo Blackwell | Apache 2.0 |
| IteraCompute/Sage-Interaction-MXFP4 (este) | ~9,37 B | 7,96 GiB | MXFP4 (group_size=32) | 18,931 dB | Blackwell, Ampere/Hopper, ROCm | Apache 2.0 |

La build NVFP4 ofrece mayor fidelidad (20,467 dB) pero queda restringida a NVIDIA Blackwell, mientras que MXFP4 sacrifica algo de precision a cambio de compatibilidad cruzada con Ampere, Hopper y AMD ROCm. No se dispone de comparativas con otros modelos omni de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- La cuantizacion introduce perdida de precision (SQNR medio de 18,931 dB, RMSE del 11,31%), lo que puede degradar tareas sensibles del backbone LLM frente al modelo BF16.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan tasas especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La longitud de contexto no esta documentada, lo que dificulta planificar cargas con audio o video extensos.
- El rendimiento real depende del backend: W4A4 solo en Blackwell, W4A16 via Marlin en Ampere/Hopper; en ROCm el soporte puede ser experimental.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los componentes de terceros (SigLIP, Whisper, vocoders) antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Sage-Interaction-MXFP4
- Modelo base: https://huggingface.co/internlm/Sage-Interaction
- Build hermana NVFP4: https://huggingface.co/IteraCompute/Sage-Interaction-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de herramientas de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
