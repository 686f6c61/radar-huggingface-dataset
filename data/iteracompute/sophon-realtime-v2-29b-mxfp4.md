# IteraCompute/Sophon-Realtime-v2-29B-MXFP4

## Resumen

Sophon-Realtime-v2-29B-MXFP4 es una cuantización en formato OCP MXFP4 (W4A16, E8M0 MSE, `group_size=32`) del modelo `adventists-ai/Sophon-Realtime-v2-29B`, publicada por IteraCompute. El modelo original es un agente de voz y visión full-duplex de 29B parámetros, orientado a conversación speech-to-speech en tiempo real con capacidad de razonar mientras habla. La cuantización reduce el componente Thinker de 50,82 GiB en BF16 a 17,55 GiB (-65,5 %), y el paquete completo multi-componente de 56,08 GiB a 22,80 GiB (-59,3 %), manteniendo en BF16 nativo todos los subsistemas acústicos, de visión y recurrentes.

La relevancia de esta versión reside en que permite desplegar un agente de voz multimodal de 29B en una única GPU de 32 GB (Blackwell), en GPUs Marlin (Hopper/Ampere) o en AMD ROCm, algo inviable con el checkpoint BF16 original que requiere 80 GB. La cuantización se aplica únicamente a las 400 matrices lineales densas del Thinker, con una SQNR media de 18,957 dB (mínima 18,25 dB, RMSE ≈ 11,28 %). El modelo está bajo licencia Apache-2.0 y soporta siete idiomas: inglés, chino, japonés, coreano, alemán, francés y español.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + Attention (Thinker de 64 capas) con subsistemas Talker, tokenizador de voz, adaptadores de identidad, tower de audio y tower de visión |
| Parametros totales | 29B (modelo base); no se detalla desglose de parámetros activos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, E8M0 MSE, group_size=32) en el Thinker; BF16 nativo en el resto de componentes |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con compressed-tensors y vLLM); también se menciona ONNX en los tags |
| Tamano del repo | 24,6 GB |
| Modelo base | adventists-ai/Sophon-Realtime-v2-29B |
| Pipeline | audio-to-audio |
| Libreria | vllm |

## Arquitectura y entrenamiento

El modelo base es un sistema multi-componente full-duplex de 29B parámetros. El Thinker, núcleo de razonamiento, combina 64 capas híbridas de Gated DeltaNet y atención, y es el único componente cuantizado: sus 400 matrices lineales densas se comprimen con búsqueda de exponente MSE por bloque (E8M0) a grupos de 32 elementos, con una SQNR media de 18,957 dB y mínima de 18,25 dB. El resto del paquete permanece en BF16 nativo: el Talker (3,59 GiB más 0,64 GiB de tokenizador de voz), los adaptadores de identidad (0,16 GiB), los 391 tensores `audio_tower.*` de ASR, el `multi_modal_projector.*`, los 48 parámetros de decay/conv de Gated DeltaNet, `embed_tokens`, `lm_head` y `vision/visual.safetensors` (0,86 GiB).

La cuantización se construyó desde el commit fijado `43045206a3fd0e8fc915de3f7fc37925e31009a1` del modelo base, con verificación estructural previa (`scripts/validate_artifact.py`), sumas de comprobación SHA256 bit-exactas por subdirectorio y un pipeline de cuantización de código abierto en el repositorio `IteraCompute/qwen4-35b-a3b-quant`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO en el modelo base.

## Capacidades

- Conversación speech-to-speech full-duplex: el modelo puede hablar y escuchar simultáneamente, con razonamiento intercalado ("thinks while it talks").
- Generación de voz mediante el subsistema Talker y su tokenizador de voz.
- Reconocimiento de voz (ASR) a través del `audio_tower` de 391 tensores.
- Capacidades de visión: tower de visión de 0,86 GiB y proyector multimodal.
- Razonamiento y generación de texto en el Thinker de 64 capas.
- Soporte multilingüe en siete idiomas (en, zh, ja, ko, de, fr, es) más cobertura multilingual.
- Despliegue optimizado para vLLM con kernels Marlin, Blackwell y AMD ROCm.
- No se documenta explícitamente soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Atención al cliente por voz en tiempo real: el modelo puede gestionar conversaciones habladas full-duplex en las que escucha y responde a la vez, con razonamiento intercalado, adecuado para centros de contacto con latencia baja.
- Agentes de voz para dispositivos o aplicaciones: el paquete completo de 22,80 GiB cabe en una GPU de 32 GB, lo que permite desplegar un asistente de voz de 29B en infraestructura de gama alta de una sola tarjeta.
- Transcripción y comprensión de audio multilingüe: el `audio_tower` de ASR más el Thinker permiten transcribir y razonar sobre audio en inglés, chino, japonés, coreano, alemán, francés y español.
- Asistentes multimodales con visión: la combinación de tower de visión y proyector multimodal habilita escenarios en los que el agente ve y comenta imágenes mientras conversa por voz.
- Evaluación e investigación de cuantización MXFP4: el artefacto incluye `quantization-run.json`, `SHA256SUMS` y pipeline abierto, útil para reproducir y comparar técnicas de cuantización OCP MXFP4 frente a NVFP4.
- Despliegue en AMD ROCm o en GPUs Hopper/Ampere con Marlin: permite servir el modelo en hardware no Blackwell gracias a los kernels Marlin y ROCm mencionados en la model card.
- Prototipado de voz en español: al estar el español entre los idiomas soportados, sirve para validar agentes de voz en castellano antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| SQNR media del Thinker | 18,957 dB |
| SQNR mínima | 18,25 dB |
| RMSE | ≈ 11,28 % |
| Reducción del Thinker | 50,82 GiB → 17,55 GiB (-65,5 %) |
| Reducción del paquete completo | 56,08 GiB → 22,80 GiB (-59,3 %) |
| Matrices cuantizadas | 400 capas lineales densas |

## Requisitos de hardware

- VRAM para inferencia: 17,55 GiB para el Thinker cuantizado y 22,80 GiB para el paquete completo multi-componente.
- GPU recomendadas: una RTX 5090 de 32 GB (Blackwell), A100 o L40S de 40–48 GB, o H100/A100 de 80 GB para el modelo base BF16.
- Cabe en GPU de consumo: sí, en una RTX 5090 de 32 GB con el paquete completo; el checkpoint BF16 original requiere 80 GB.
- Opciones de despliegue: vLLM (librería declarada), con kernels Marlin para Hopper/Ampere, soporte Blackwell y AMD ROCm; los tags mencionan también ONNX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Thinker | Paquete completo | SQNR media | Licencia | GPU práctica |
|---|---:|---:|---:|---|---|
| adventists-ai/Sophon-Realtime-v2-29B (BF16) | 50,82 GiB | 56,08 GiB | Referencia | Apache-2.0 | 1× 80 GB H100/A100 |
| IteraCompute/Sophon-Realtime-v2-29B-NVFP4 | 18,26 GiB | 23,51 GiB | 20,461 dB | Apache-2.0 | 1× 32 GB RTX 5090 · 1× 40–48 GB A100/L40S |
| IteraCompute/Sophon-Realtime-v2-29B-MXFP4 (este) | 17,55 GiB | 22,80 GiB | 18,957 dB | Apache-2.0 | 1× 32 GB (Blackwell · Marlin · AMD ROCm) |

La versión MXFP4 ofrece el menor consumo de memoria y la mayor portabilidad de hardware (Blackwell, Marlin, ROCm), a costa de una SQNR ligeramente inferior (18,957 dB frente a 20,461 dB de la variante NVFP4). No se dispone de comparativas frente a otros modelos de voz de la misma categoría.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión: SQNR media de 18,957 dB y RMSE ≈ 11,28 %, con un mínimo de 18,25 dB; puede degradar tareas sensibles a precisión numérica.
- Solo se cuantiza el Thinker; el resto de componentes (Talker, audio, visión) permanece en BF16, por lo que el ahorro total es menor que el del Thinker aislado.
- No se han publicado benchmarks de tareas, por lo que el impacto real de la cuantización en calidad de conversación, ASR o visión no está cuantificado.
- Riesgo de alucinación propio de modelos generativos de 29B; no hay datos específicos de mitigación en la información disponible.
- Longitud de contexto no documentada, lo que limita planificar conversaciones largas.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes incluidos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.
- El soporte de tool calling y agentes no está documentado explícitamente.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Sophon-Realtime-v2-29B-MXFP4
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B
- Variante NVFP4: https://huggingface.co/IteraCompute/Sophon-Realtime-v2-29B-NVFP4
- Colección de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pipeline de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
