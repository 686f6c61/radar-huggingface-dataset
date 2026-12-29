# IteraCompute/MiniCPM-o-4_5-MXFP4

## Resumen

MiniCPM-o-4_5-MXFP4 es una cuantización en MXFP4 (OCP MXFP4, formato de 4 bits con escalas E8M0) del modelo omni-modal MiniCPM-o-4_5 de OpenBMB, publicada por IteraCompute. Reproduce el comportamiento del modelo base (arquitectura MiniCPMO de 9B con encoders SigLip2, Whisper-medium, TTS CosyVoice2 y backbone Qwen3-8B) en un checkpoint de 10,02 GiB, un 42,6 % menos que los 17,46 GiB en BF16.

El modelo procesa y genera texto, imagen, audio y voz, con soporte de conversación full-duplex, y se distribuye bajo licencia Apache 2.0 con pesos en safetensors, configuración de `compressed-tensors` (w4a16) y código remoto (`trust_remote_code=True`). La cuantización solo afecta a las proyecciones lineales FFN del LLM y protege en BF16 nativo la visión, el audio, el TTS, el resampler y la self-attention.

Su relevancia es de despliegue: permite servir un modelo omni-modal completo en una única GPU de 12-16 GB (Blackwell, kernels Marlin en Ampere/Hopper o ROCm en AMD), cuando el checkpoint BF16 exige 24 GB. El autor reporta 18,928 dB de SQNR medio (mínimo 17,77 dB) en las capas cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPMO (transformer multimodal): SigLip2 (vision, 27 capas) + Whisper-medium (audio, 24 capas) + CosyVoice2 (TTS, 20 capas) + LLM Qwen3-8B (36 capas) |
| Parametros totales | ~9B segun la model card (recuento de parametros no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (w4a16, group_size=32, escalas E8M0 con busqueda MSE de 3 candidatos); accuracy 8 bits; vision, audio, TTS, resampler, self-attention, embeddings, lm_head y RMSNorms en BF16 nativo |
| Idiomas soportados | en, zh, multilinguaje (segun etiquetas de idioma del repo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards, 1.522 tensores) + ONNX y assets `token2wav` para TTS; libreria vLLM, `compressed-tensors`, `custom_code` |

## Arquitectura y entrenamiento

El modelo base es MiniCPM-o-4_5, un sistema omni-modal de ~9B construido como pipeline de encoders especializados y un LLM Qwen3-8B: 27 capas de SigLip2 para visión, 24 capas de Whisper-medium para audio, 20 capas de CosyVoice2 para síntesis de voz, además de un resampler y una proyección de audio. La model card indica que el modelo base obtiene 77,6 de promedio en OpenCompass.

Esta versión de IteraCompute no reentrena el modelo: aplica cuantización post-entrenamiento MXFP4 a las 108 proyecciones lineales FFN del LLM (2,69 GiB cuantizados), mientras mantiene 7,33 GiB de módulos en BF16 (self-attention, embeddings, lm_head, RMSNorms, encoders y TTS). Las escalas E8M0 se eligen por micro-bloque de 32 pesos con una búsqueda MSE sobre tres candidatos (E_base-1, E_base, E_base+1); el error RMSE medio por bloque ronda el 11,31 %. No se documentan datos de entrenamiento, tokens ni fases de RLHF/DPO en la información disponible de esta cuantización; los detalles de entrenamiento corresponden al modelo base de OpenBMB.

## Capacidades

- Generación de texto y razonamiento con el backbone Qwen3-8B.
- Comprensión de imagen mediante el encoder SigLip2 (27 capas, en BF16).
- Comprensión de audio mediante Whisper-medium (24 capas, en BF16).
- Síntesis de voz (TTS) con CosyVoice2 (20 capas) y pesos `token2wav` incluidos en `assets/token2wav/`.
- Conversación full-duplex (interacción simultánea de entrada y salida de audio/voz).
- Pipeline `any-to-any`: combinaciones de texto, imagen, audio y voz.
- Capacidades multilingües (etiquetas en, zh, multilingual).
- Soporte de despliegue en vLLM con kernels Marlin y ROCm; código personalizado (`trust_remote_code=True`).
- No se documentan en la información disponible capacidades explícitas de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Asistente de voz en tiempo real: el modo full-duplex y el TTS integrado permiten mantener conversaciones habladas con interrupción natural, usando una sola GPU de 12-16 GB.
- Atención al cliente multimodal: el modelo acepta audio, imagen y texto en la misma conversación y genera respuesta de voz, lo que cubre tickets con capturas de pantalla o llamadas grabadas.
- Descripción y accesibilidad de imágenes: el encoder SigLip2 en BF16 permite generar descripciones o subtítulos de imagen en aplicaciones de lectura asistida.
- Transcripción y análisis de audio: Whisper-medium integrado permite transcribir y resumir reuniones o notas de voz sin un pipeline separado.
- Prototipado de interfaces voz-a-voz: desarrolladores que prueban aplicaciones conversacionales pueden desplegar el checkpoint cuantizado en tarjetas consumer de 12-16 GB con vLLM y kernels Marlin.
- Evaluación de cuantizaciones para producción: comparar SQNR (18,928 dB medio) y comportamiento cualitativo frente al BF16 con licencia Apache 2.0 y sin dependencias de proveedor propietario.
- Despliegue en AMD ROCm: es una de las opciones MXFP4 del catálogo que la model card indica compatible con ROCm, útil para entornos sin GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta cuantización. La model card cita 77,6 de promedio en OpenCompass para el modelo base `openbmb/MiniCPM-o-4_5`, sin desglose por tarea.

| Metrica | Valor |
|---|---|
| SQNR medio (MSE) en lineales cuantizadas | 18,928 dB |
| SQNR minimo | 17,77 dB |
| Tamaño del checkpoint | 10,02 GiB (10,76 GB) |
| Reducción frente a BF16 | -42,6 % (17,46 GiB -> 10,02 GiB) |
| Proyecciones cuantizadas | 108 (2,69 GiB) |
| Módulos preservados en BF16 | 7,33 GiB |
| Shards / tensores | 3 / 1.522 |

## Requisitos de hardware

- VRAM estimada: alrededor de 10,02 GiB para los pesos en MXFP4; con overhead de activaciones y KV cache, la model card recomienda una GPU de 12-16 GB.
- GPU recomendadas: NVIDIA Blackwell (soporte nativo MXFP4), Ampere/Hopper con kernels Marlin, y GPUs AMD con ROCm.
- Cabida en GPU consumer: sí, en tarjetas de 12-16 GB compatibles (Blackwell o con kernels Marlin); el checkpoint BF16 requiere 24 GB (RTX 4090).
- Opciones de despliegue: vLLM (librería declarada), `compressed-tensors`, `trust_remote_code=True`; se incluyen assets ONNX y `token2wav` para TTS. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- La model card advierte de que el conteo de parámetros no está verificado y no deben inferirse requisitos de VRAM a partir de él.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/MiniCPM-o-4_5-MXFP4 | ~9B | no disponible | OCP MXFP4 (w4a16) | apache-2.0 | Hugging Face |
| openbmb/MiniCPM-o-4_5 (BF16) | ~9B | no disponible | BF16 | apache-2.0 | Hugging Face |
| IteraCompute/MiniCPM-o_4_5-NVFP4 | ~9B | no disponible | OCP NVFP4 (group_size=16) | apache-2.0 | Hugging Face |

La diferencia principal entre MXFP4 y NVFP4 aquí es de compatibilidad de hardware: MXFP4 usa grupos de 32 con escalas E8M0 y funciona en Blackwell, Marlin (Ampere/Hopper) y ROCm; NVFP4 usa grupos de 16 con escalas FP8 y está orientado a NVIDIA Blackwell. No se dispone de otros modelos omni-modales comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización MXFP4 introduce pérdida de precisión en las 108 proyecciones FFN (SQNR medio 18,928 dB, mínimo 17,77 dB); puede degradar tareas sensibles comparadas con el BF16.
- Requiere kernels específicos: MXFP4/Marlin en vLLM, con compatibilidad limitada fuera de Blackwell, Ampere/Hopper (Marlin) y ROCm.
- Necesita `trust_remote_code=True`: la ejecución carga código remoto del repositorio, con riesgo asociado de seguridad y de rotura si la librería vLLM cambia.
- Idiomas documentados: inglés, chino y multilingüe; no se garantiza cobertura completa para español u otros idiomas.
- Longitud de contexto no disponible: no puede planificarse de forma fiable el uso en documentos largos sin verificar en el modelo base.
- Riesgo de alucinación: debe asumirse el del modelo base; no se documentan medidas de mitigación específicas en la cuantización.
- Licencia Apache 2.0: permite uso comercial, pero debe revisarse también la licencia y las condiciones de los pesos base `openbmb/MiniCPM-o-4_5`.
- El recuento de parámetros del repo está marcado como no verificado y no debe usarse para dimensionar hardware.
- Los assets TTS (`token2wav`) se incluyen como espejo; su funcionamiento depende de la compatibilidad con el código remoto en la versión de vLLM utilizada.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/MiniCPM-o-4_5-MXFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Modelo hermano NVFP4: https://huggingface.co/IteraCompute/MiniCPM-o-4_5-NVFP4
- Colección FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Página de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
