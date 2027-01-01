# IteraCompute/Voxtral-Mini-4B-Realtime-2602-NVFP4

## Resumen

Voxtral-Mini-4B-Realtime-2602-NVFP4 es una cuantización de pesos en formato NVFP4 (perfil W4A16 de `compressed-tensors`) del modelo `mistralai/Voxtral-Mini-4B-Realtime-2602`, un modelo multimodal de tipo any-to-any orientado al reconocimiento de voz en tiempo real desarrollado por Mistral AI y empaquetado por IteraCompute. El modelo resuelve el problema de ejecutar un modelo de voz y lenguaje de aproximadamente 4B parámetros en una única GPU de consumo de 8-12 GB, reduciendo el peso en disco de 8,25 GiB (BF16) a 4,20 GiB (-49,1 %).

La cuantización es consciente de la arquitectura: se cuantifican 182 matrices lineales (1,58 GiB empaquetadas) mientras que 2,61 GiB de módulos sensibles (Normas AdaRMSNorm, embeddings, proyecciones de salida y normas de atención y FFN) se conservan en BF16/FP32 nativo. El modelo base `voxtral_realtime` de Mistral incluye componentes de audio y texto en una arquitectura multimodal con 16,50 GiB en BF16 (según la model card).

Es relevante ahora porque IteraCompute publica la primera cuantización NVFP4/MXFP4/FP8 del modelo upstream, que según la model card contaba con 1,62M+ descargas mensuales y 1.065 likes antes de esta publicación. El formato NVFP4 está orientado a GPUs NVIDIA de última generación con soporte de FP4 (Blackwell) y se integra con el ecosistema vLLM/compressed-tensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `voxtral_realtime` (any-to-any, audio y texto) con condicionamiento AdaRMSNorm (`ada_rms_norm_t_cond`) |
| Parámetros totales | No disponible (el ID indica 4B en el nombre; recuento de parámetros sin verificar) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (perfil W4A16 `compressed-tensors`); 182 matrices lineales cuantizadas, capas sensibles en BF16/FP32; cuantización solo de pesos |
| Idiomas soportados | Inglés (`en`) y chino (`zh`) |
| Licencia | Apache-2.0 (heredada del modelo upstream) |
| Formato de pesos | `safetensors` (`compressed-tensors`), 1 shard, 4,51 GB; librería `transformers`; compatible con vLLM |

## Arquitectura y entrenamiento

El modelo es una cuantización de pesos del upstream `mistralai/Voxtral-Mini-4B-Realtime-2602` (revisión fijada `8160ae27f7475eb76809dc4ac296817a05fc60e8`), con arquitectura `voxtral_realtime` de Mistral. La model card de IteraCompute indica que la arquitectura incluye condicionamiento AdaRMSNorm (`ada_rms_norm_t_cond`), además de normas de atención y FFN, embeddings y proyecciones de salida. No se proporcionan detalles sobre la composición del dataset de entrenamiento, el número de tokens ni si se aplicó RLHF o DPO en la información disponible.

La contribución técnica de esta ficha es la cuantización: IteraCompute aplica NVFP4 a 182 matrices lineales (1,58 GiB empaquetadas) y mantiene 2,61 GiB de módulos sensibles en BF16/FP32. La calidad de la cuantización se verifica mediante SQNR de reconstrucción offline por tensor, con media de 20,437 dB y mínimo de 20,42 dB (equivalente a un RMSE del 9,51 %). Se verifican formas de tensores de escala, ausencia de NaN/Inf y sumas SHA256 bit-exactas.

## Capacidades

- Reconocimiento automático de voz (ASR) en tiempo real, con pipeline any-to-any.
- Generación de texto y comprensión de entrada de audio.
- Soporte de dos idiomas: inglés y chino.
- Compatibilidad con `transformers` y con el servidor vLLM a través de `compressed-tensors`.
- Integración con endpoint de API de IteraCompute (el tag `endpoints_compatible` está presente en el repositorio).
- Capacidades de vision/audio preservadas en BF16, según la descripción de las capas protegidas.
- No se documentan capacidad de tool calling, razonamiento multi-paso ni modo "thinking" en la información disponible.

## Casos de uso

- Transcripción de audio en tiempo real: el modelo está diseñado para reconocimiento de voz en streaming (según la descripción `realtime`), lo que permite integrarlo en pipelines de transcripción de baja latencia con una GPU de consumo.
- Asistentes de voz locales: al caber en una GPU de 8-12 GB, se puede ejecutar un asistente de voz en inglés o chino en un equipo personal o en un servidor de borde sin depender de la nube.
- Sistemas de atención al cliente sobre audio: transcripción y respuesta multimodal en un único modelo any-to-any, con integración vía API compatible con OpenAI si se usa la plataforma de IteraCompute.
- Evaluación y prototipado de investigación: la reducción de 8,25 GiB a 4,20 GiB facilita experimentar con el modelo en hardware limitado antes de escalar a una evaluación completa.
- Servicios de transcripción multilingüe en inglés y chino: para aplicaciones que solo necesitan esos dos idiomas, el modelo cubre ASR y generación de texto en el mismo artefacto.
- Integración en aplicaciones de escritorio: el ecosistema IteraBot de IteraCompute permite empaquetar el modelo dentro de un asistente desktop local-first con workers paralelos.
- Despliegue con vLLM en producción: al ser compatible con el formato `compressed-tensors`, se puede servir con vLLM y endpoints compatibles con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que no se reclama ningún nivel de precisión a nivel de tarea más allá del modelo upstream, y que la verificación se limita a SQNR de reconstrucción offline, integridad estructural y comprobaciones de NaN/Inf.

Se recomienda ejecutar evaluaciones downstream en el hardware objetivo antes de desplegar en producción.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,51 GB (4,20 GiB) en disco. El objetivo del autor es una única GPU de consumo de 8-12 GB de VRAM.
- GPU recomendadas: GPUs con soporte FP4 NVIDIA (familia Blackwell) para ejecución nativa NVFP4; no se enumeran modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, según el autor, en el rango de 8-12 GB (dependiendo de la cuantización de la caché KV y la longitud de secuencia).
- Opciones de despliegue: `transformers` (librería indicada), vLLM (tag `vllm` y `compressed-tensors`), y la plataforma API de IteraCompute. No se menciona llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño en disco | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Voxtral-Mini-4B-Realtime-2602-NVFP4 | NVFP4 (W4A16, compressed-tensors) | 4,20 GiB / 4,51 GB | Apache-2.0 | en, zh | Hugging Face |
| mistralai/Voxtral-Mini-4B-Realtime-2602 (upstream) | BF16 | 8,25 GiB / 8,86 GB | Apache-2.0 | en, zh | Hugging Face |
| IteraCompute/Voxtral-Mini-4B-Realtime-2602-MXFP4 | MXFP4 | No disponible | Apache-2.0 | en, zh | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes. Los modelos comparables de la misma categoría (ASR multimodal de aproximadamente 4B) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 solo está verificada mediante SQNR de reconstrucción offline; no hay evaluación de precisión downstream a nivel de tarea. El propio autor recomienda evaluar antes de producción.
- El formato NVFP4 requiere hardware con soporte de FP4 para ejecución nativa; en GPUs sin esa capacidad el rendimiento puede degradarse o requerir emulación.
- El modelo solo cubre inglés y chino según la model card; no hay datos sobre otros idiomas.
- Riesgo de alucinación habitual en modelos de lenguaje, no cuantificado en esta model card.
- Sesgos conocidos: no disponibles.
- La cuantización solo de pesos (W4A16) modifica las matrices lineales y puede degradar levemente las tareas de audio; las normas, embeddings y proyecciones se conservan en BF16 para mitigarlo.
- Longitud de contexto no documentada, por lo que no se puede garantizar el funcionamiento en secuencias de audio largas.
- El uso comercial está permitido por la licencia Apache-2.0, pero conviene verificar las condiciones de los servicios de IteraCompute (pago con comisión del 8 % según la model card).
- La cuantización la realizada por un tercero (IteraCompute) no la genera el autor original, Mistral AI, y no está avalada oficialmente por este.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Voxtral-Mini-4B-Realtime-2602-NVFP4
- Modelo upstream: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Plataforma IteraCompute: https://iteracompute.com/
- Catálogo de modelos IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio IteraBot (GitHub Releases): https://github.com/IteraCompute/IteraBot-Releases
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
