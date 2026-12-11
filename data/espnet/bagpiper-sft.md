# espnet/bagpiper-sft

## Resumen

Bagpiper es un modelo fundacional de audio de 8B parámetros desarrollado por el grupo ESPnet, diseñado para tareas abiertas de comprensión y generación de audio a través de "rich captions" (descripciones densas). Acepta entradas de texto y audio, y puede devolver texto o generar voz, música, sonidos ambientales y mezclas de ellos. Este repositorio contiene el checkpoint de ajuste supervisado (SFT) general derivado del modelo base preentrenado `espnet/bagpiper`.

El modelo aborda el problema de unificar tareas de audio tradicionalmente separadas (reconocimiento de voz, captioning de audio, respuesta a preguntas sobre audio, text-to-audio) bajo un único paradigma de captioning enriquecido. En lugar de arquitecturas específicas por tarea, Bagpiper genera una caption detallada, razona sobre ella y produce la respuesta final, lo que le permite cubrir comprensión y generación con el mismo backbone.

Es relevante porque propone una alternativa open source (vía ESPnet) a modelos de audio propietarios, con resultados reportados en benchmarks como MMAU (73.1), MMAR (57.0) y LibriSpeech test-clean (WER 2.5). El checkpoint se distribuye en formato nativo de ESPnet, no en formato Transformers, lo que condiciona su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal audio-texto (backbone tipo Qwen3, según nombre del checkpoint); detalles exactos no disponibles |
| Parametros totales | 8B (según model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 8192 tokens de texto (`text.max_step`); contexto de audio no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en BF16 nativo; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` nativo de ESPnet (weight-only, dict `{"module": state_dict}`), 1.382 tensores BF16 + buffer FP32 `vocab_weight`; no es un directorio `from_pretrained` de Transformers |

## Arquitectura y entrenamiento

Bagpiper se construye sobre un backbone transformer de tipo Qwen3 (según la nomenclatura del checkpoint `opuslm_v2_stage3_sft_qwen3_combine_v2_3node`) con capacidades de entrada y salida de audio, configurado como modelo "any-to-any". El pipeline de entrenamiento consta de al menos tres etapas: un preentrenamiento (stage-2, checkpoint `espnet/bagpiper` en el step 260000) y un ajuste supervisado (stage-3 SFT) del que deriva este repositorio, en el step 272500. La model card menciona un "SFT data simulation pipeline" para tareas de audio abiertas, descrito en el paper asociado.

El formato de salida del SFT sigue un esquema caption → razonamiento → respuesta: el modelo primero genera una caption detallada del audio, después una traza de razonamiento (etiquetas think) y finalmente la respuesta. La model card advierte que el razonamiento suele superar los 2048 tokens, de ahí el límite de 8192. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. El checkpoint se validó con FlashAttention-3 sobre NVIDIA GH200 con PyTorch 2.7.0 y Transformers 4.57.1.

## Capacidades

- Comprensión de audio: captioning detallado de clips de voz, música y sonidos ambientales.
- Respuesta a preguntas sobre audio en formato de elección múltiple (estilo MMAU), con traza de razonamiento previa a la respuesta.
- Generación de audio: texto a voz, música, sonidos ambientales y mezclas de ellos.
- Generación de texto a partir de audio (transcripción y descripción).
- Razonamiento multi-paso explícito mediante etiquetas think antes de la respuesta final.
- Procesamiento multimodal any-to-any (texto + audio como entrada; texto o audio como salida).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no documentadas.
- Multilingüismo: limitado a inglés según los metadatos del modelo.

## Casos de uso

- Transcripción y descripción de audio en pipelines de accesibilidad: el modelo puede generar captions densas de contenido hablado, música y sonido ambiente, útiles para subtitulado enriquecido o audiodescripción automatizada.
- Evaluación automática de contenido audiovisual: dado un clip, el modelo produce una caption y responde preguntas de detalle (estilo MMAU), lo que permite construir verificadores automáticos de calidad de audio o de consistencia entre pista de audio y metadatos.
- Generación de efectos de sonido y música para producción creativa: a partir de una descripción textual, el modelo sintetiza audio, lo que encaja en flujos de diseño sonoro para vídeo, videojuegos o prototipado.
- Síntesis de voz (TTS) para asistentes: con un WER reportado de 2.7 en TTS de modelo general, es adecuado para prototipos de locución en inglés dentro de aplicaciones de voz.
- Análisis de llamadas y reuniones: combinando comprensión de habla y razonamiento, puede resumir o responder preguntas sobre grabaciones, siempre que se gestione el contexto de audio dentro de los límites del modelo.
- Investigación en modelos de audio unificados: al ser open source vía ESPnet, sirve como base para experimentación académica en captioning, QA de audio y generación, con checkpoints y configuraciones reproducibles.
- Moderación y clasificación de audio: la caption detallada más el razonamiento permiten derivar etiquetas semánticas de contenido sonoro para sistemas de filtrado.

## Benchmarks y rendimiento

Resultados reportados en el paper (no reejecutados en la subida al Hub):

| Evaluacion | Resultado |
|---|---:|
| LibriSpeech test-clean WER | 2.5 |
| MMAU-Mini | 74.5 |
| MMAU | 73.1 |
| MMAR | 57.0 |
| AIR-Bench chat | 6.57 |
| AudioBench aggregate | 70.39 |
| General-model TTS WER | 2.7 |

Advertencia del autor: el paper reporta solapamiento de huellas de audio entre el pool de SFT y el 12,8% de los clips de evaluación de AudioBench y el 3,2% de AIR-Bench, por lo que esos resultados deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada: con 8B parámetros en BF16, el peso del modelo ocupa aproximadamente 16 GB; el buffer FP32 adicional y el runtime de ESPnet elevan el requisito práctico por encima de 20-24 GB en FP16/BF16.
- GPU recomendadas: NVIDIA GH200 (validado oficialmente), A100 40/80 GB, H100; FlashAttention-3 requiere arquitectura Hopper para su ruta optimizada.
- GPU de consumo: no se documenta soporte en GPUs consumer; el formato nativo ESPnet y la dependencia de FlashAttention-3 dificultan su uso en RTX 4090 sin adaptaciones no oficiales.
- Opciones de despliegue: exclusivamente el runtime de ESPnet (PR #6503, commit `1992821...`), con `espnet2/speechlm/bin/inference.py` y los YAML de inferencia incluidos. No hay compatibilidad declarada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generación incluye trazas de razonamiento que a menudo superan 2048 tokens, lo que incrementa el coste de decodificación en tareas de QA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fortalezas | Licencia | Formato |
|---|---|---|---|---|---|
| Bagpiper SFT | 8B | 8192 tokens texto | Audio any-to-any, captioning + QA + generación | no disponible | ESPnet nativo |
| Qwen2-Audio | ~7-8B | no disponible | Comprensión de audio y voz, QA | no disponible | Transformers |
| SALMONN | ~7-13B | no disponible | Comprensión de audio general | no disponible | Transformers |
| Audio Flamingo | ~2-7B | no disponible | QA de audio, captioning | no disponible | Transformers |

No se dispone de datos comparativos de rendimiento homogéneos en la información proporcionada; la comparación se limita a categoría y disponibilidad. Los detalles de los modelos alternativos no están verificados en esta búsqueda.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Solo inglés: no hay soporte multilingüe declarado.
- No es compatible con `from_pretrained` de Transformers ni con vLLM; requiere el fork/PR específico de ESPnet y FlashAttention-3 en Hopper.
- Riesgo de alucinación inherente a modelos generativos de audio y texto; las captions pueden describir eventos no presentes.
- Contaminación de benchmarks declarada por el autor (12,8% AudioBench, 3,2% AIR-Bench), lo que infla potencialmente los resultados publicados.
- El razonamiento largo (más de 2048 tokens habituales) aumenta latencia y coste; el límite de 8192 tokens de texto puede truncar razonamientos complejos.
- Erratum relevante: antes del 2026-11-30, `model.pt` contenía por error un checkpoint de preentrenamiento stage-2; si se descargó antes de esa fecha, debe volverse a descargar y verificar el SHA-256.
- El contexto de audio máximo no está documentado, lo que dificulta planificar cargas de audio largas.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/espnet/bagpiper-sft
- Modelo base: https://huggingface.co/espnet/bagpiper
- Paper (OpenReview): https://openreview.net/forum?id=FuHs64E3X6
- Paper (arXiv HTML): https://arxiv.org/html/2602.05220v4
- ESPnet PR #6503: https://github.com/espnet/espnet/pull/6503
- Fork ESPnet con soporte: https://github.com/jctian98/espnet
- FlashAttention: https://github.com/Dao-AILab/flash-attention
