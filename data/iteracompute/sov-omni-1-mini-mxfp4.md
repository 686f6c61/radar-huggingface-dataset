# IteraCompute/SOV-Omni-1-Mini-MXFP4

## Resumen

SOV-Omni-1-Mini-MXFP4 es una cuantización de precisión mixta en formato OCP MXFP4 (mediante `compressed-tensors`) del modelo SOV-Omni-1-Mini de Salesforce Sovereign Intelligence, un agente de voz nativo de audio de 31.400 millones de parámetros que combina un codificador de audio Whisper large-v3-turbo con un backbone de lenguaje Gemma 4 de 31B. La build la publica IteraCompute y reduce el peso de los safetensors de 58,46 GiB en BF16 a 18,40 GiB, un 68,5 % menos, manteniendo íntegras en BF16 nativo las capas críticas de percepción de audio, el proyector multimodal y los embeddings.

El modelo resuelve el problema de desplegar un agente de voz multimodal de gran tamaño en hardware asequible: pasa de requerir una GPU de 80 GB (H100/H200) a caber en tarjetas de 24 GB y 32 GB como RTX 3090, RTX 4090, RTX 5090 o L40S, además de servidores Hopper/Ampere mediante el kernel Marlin W4A16 de vLLM y GPUs AMD Instinct con ROCm. La cuantización aplica una búsqueda por bloques de 32 elementos de exponentes E8M0 de potencia de dos para minimizar el error cuadrático de reconstrucción, alcanzando un SQNR medio de 18,938 dB (mínimo 18,53 dB) sobre las 410 matrices lineales cuantizadas.

Es relevante ahora porque demuestra que un agente de voz de primer nivel en benchmarks (VoiceBench 90,60, τ-Voice 72,9 %, Big Bench Audio 97,0 %) puede ejecutarse en estaciones de trabajo consumer y en clústeres AMD, sin sacrificar la fidelidad de la percepción de audio ni el router de razonamiento. La licencia Apache 2.0 y la disponibilidad de scripts de validación, SHA256SUMS y un cuaderno de Colab facilitan su verificación y reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal audio-texto: torre de audio Whisper large-v3-turbo (32 capas) + proyector SwiGLU 8x + backbone de lenguaje Gemma 4 31B (transformer) |
| Parametros totales | 31.387.279.676 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (OCP MX, `compressed-tensors`), W4A16, kernel Marlin; pesos en BF16 para capas críticas |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado MXFP4 con `compressed-tensors`) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline multimodal de audio a texto: un codificador de audio Whisper large-v3-turbo de 32 capas (`audio_tower.*`, 1,20 GiB) procesa la señal de voz, un proyector SwiGLU con apilamiento 8x (`multi_modal_projector.*`, 101 MiB) alinea las representaciones acústicas con el espacio del lenguaje, y un backbone Gemma 4 de 31B genera la respuesta. Los embeddings atados de 262K (`language_model.model.embed_tokens.weight`, 2,625 GiB), las normalizaciones `q_norm`/`k_norm`/`layer_scalar` y todas las RMSNorm se conservan en BF16 nativo (3,91 GiB en total) para preservar la fidelidad de percepción y calibración de identidad de voz.

El proceso de cuantización de IteraCompute cuantiza las 410 matrices lineales del backbone Gemma 4 31B en bloques de 32 elementos, evaluando tres candidatos de exponente E8M0 (`floor(log2(amax/6)) + {-1, 0, +1}`) por bloque para minimizar el error cuadrático de reconstrucción de pesos. El artefacto se construye desde el commit fijado `7afe5258479f60e3a1f00d44070fd8ced82f3bb4` del modelo base, con validación estructural previa (`scripts/validate_artifact.py`), `SHA256SUMS` y `quantization-run.json`. No se especifican en la información disponible los detalles del entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) del modelo base, más allá de que es un agente de voz nativo con soporte de tool calling.

## Capacidades

- Generación de texto y razonamiento sobre entradas de audio y texto (pipeline `audio-text-to-text`).
- Comprensión de voz: transcripción y comprensión semántica de audio mediante la torre Whisper large-v3-turbo.
- Agentes de voz multi-turno: pensado para `voice-agents` con calibración de identidad hablada.
- Tool calling / function calling: etiquetado explícitamente en la model card.
- Razonamiento multi-paso mediante un router de razonamiento complementario (`router/`, `head.safetensors`).
- Capacidades multimodales audio-texto con proyector dedicado.
- Idiomas: únicamente inglés según la metadata del modelo.
- Modo de razonamiento: router de razonamiento dedicado (no se documenta un modo thinking explícito con etiquetas think en la información disponible).

## Casos de uso

- Atención al cliente por voz: el modelo puede gestionar conversaciones habladas multi-turno combinando la percepción de audio de Whisper con la generación de Gemma 4, y su reducción a 18,40 GiB permite desplegarlo en una sola RTX 4090 o L40S en lugar de un nodo H100.
- Agentes de voz para automatización telefónica: con soporte de tool calling, puede invocar APIs de reservas, consultas de estado o transferencias durante una llamada, integrándose en pipelines de vLLM con kernel Marlin W4A16.
- Asistentes de escritorio con IA: la build encaja en el ecosistema IteraBot Desktop y en GPUs consumer de 24 GB, lo que habilita asistentes locales con entrada de voz sin depender de la nube.
- Transcripción y análisis de reuniones: la torre de audio en BF16 nativo preserva la fidelidad acústica, útil para diarización y resumen de audio en entornos con requisitos de privacidad.
- Evaluación de agentes de voz en investigación: los benchmarks VoiceBench, τ-Voice y Big Bench Audio permiten comparar variantes cuantizadas frente al BF16 en el mismo hardware, con SQNR medido de 18,938 dB.
- Despliegue en clústeres AMD: la compatibilidad con ROCm permite ejecutar el agente de voz en GPUs Instinct, ampliando las opciones de infraestructura frente a la dependencia de NVIDIA.
- Prototipado rápido en Colab: el cuaderno de un clic del toolkit permite validar el artefacto y ejecutar inferencias de prueba sin aprovisionar hardware dedicado.

## Benchmarks y rendimiento

Resultados del modelo base reportados en la model card (no son mediciones de la build cuantizada):

| Benchmark | Resultado | Nota |
|---|---|---|
| VoiceBench | 90,60 | Posición #1 según la model card |
| τ-Voice | 72,9 % | #1 entre modelos open-weight según la model card |
| Big Bench Audio | 97,0 % | — |

Métricas de fidelidad de la cuantización:

| Métrica | Valor |
|---|---|
| SQNR medio (lineal) | 18,938 dB |
| SQNR mínimo | 18,53 dB |
| Matrices lineales cuantizadas | 410 |
| Tamaño safetensors | 18,40 GiB (frente a 58,46 GiB en BF16) |
| Reducción de VRAM | 68,5 % |

No se han publicado resultados de benchmarks del modelo cuantizado frente al BF16 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,40 GiB de pesos, por lo que se recomienda al menos 24 GB de VRAM para margen de activaciones y caché KV.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090, L40S (24-32 GB); A100 y H100 mediante vLLM con kernel Marlin W4A16; AMD Instinct con ROCm.
- Cabe en GPU consumer: sí, en RTX 3090, RTX 4090 y RTX 5090; también en Blackwell con soporte MXFP4 nativo.
- Opciones de despliegue: vLLM (librería declarada, con Marlin W4A16), `compressed-tensors`; no se documentan en la información disponible otras opciones como llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.
- La build NVFP4 hermana ocupa 19,26 GiB y ofrece 20,472 dB de SQNR, orientada a Blackwell con `group_size=16`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOV-Omni-1-Mini-MXFP4 (esta build) | 31,4B | no disponible | MXFP4, 18,40 GiB | Apache 2.0 | Hugging Face, vLLM |
| SOV-Omni-1-Mini-NVFP4 (build hermana) | 31,4B | no disponible | NVFP4, 19,26 GiB | Apache 2.0 | Hugging Face, Blackwell |
| SOV-Omni-1-Mini (BF16) | 31,4B | no disponible | BF16, 58,46 GiB | Apache 2.0 | Hugging Face, 1× H100/H200 |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (agentes de voz nativos de audio) con parámetros, contexto y licencia verificables.

## Limitaciones y advertencias

- Solo soporta inglés según la metadata del modelo; no se declaran otros idiomas.
- La cuantización introduce pérdida de fidelidad: SQNR medio de 18,938 dB y mínimo de 18,53 dB, lo que puede degradar tareas sensibles frente al BF16.
- No se han publicado benchmarks del modelo cuantizado frente al BF16; el rendimiento en VoiceBench, τ-Voice y Big Bench Audio corresponde al modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje generativos, no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Longitud de contexto no especificada; conviene verificarla antes de desplegar conversaciones largas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base de Salesforce.
- El despliegue óptimo depende del kernel Marlin W4A16 en vLLM y de hardware compatible (Blackwell, RTX 30/40, Hopper, ROCm); otras combinaciones pueden no aprovechar la cuantización.
- El número de descargas (51) y likes (0) es bajo, por lo que la validación comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/SOV-Omni-1-Mini-MXFP4
- Modelo base: https://huggingface.co/salesforce-sovereign-intelligence/SOV-Omni-1-Mini
- Build NVFP4 hermana: https://huggingface.co/IteraCompute/SOV-Omni-1-Mini-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Toolkit de cuantización en GitHub: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
