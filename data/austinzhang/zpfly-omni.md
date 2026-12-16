# AustinZhang/ZPFly-Omni

## Resumen

ZPFly-Omni es un modelo multimodal ómnibus de tipo "any-to-any" desarrollado por AustinZhang, construido sobre `inclusionAI/Realtime-Venus` (que a su vez combina Qwen3-8B, Whisper-medium, SigLIP2 y CosyVoice2). Está diseñado para diálogo en tiempo real full-duplex con entrada y salida de voz, visión, texto y llamadas a herramientas habladas de forma nativa, en inglés y chino.

Su propuesta principal es un único checkpoint congelado de clase 10B (9,77B en el núcleo, 10,36B extremo a extremo con front-ends y vocoder) que cubre streaming de audio en fragmentos de 1,0 s, gestión de interrupciones del usuario, robustez ante solapamiento de hablantes y ruido de campo lejano, y emisión de bloques estructurados de llamada a herramienta directamente desde el habla.

El modelo es relevante porque integra en un solo artefacto capacidades que habitualmente requieren pipelines separados (ASR, LLM, TTS, visión y orquestación de herramientas), con licencia Apache 2.0 y pesos publicados en safetensors y ONNX, lo que facilita su despliegue en entornos de producción con requisitos de baja latencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal ómnibus sobre Qwen3-8B + Whisper-medium + SigLIP2 + CosyVoice2 |
| Parámetros totales | 9,37B (metadatos del Hub); 9,77B núcleo / 10,36B extremo a extremo según la model card |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo incluye safetensors y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

ZPFly-Omni se construye sobre `inclusionAI/Realtime-Venus`, un ensamblaje multimodal que combina un LLM Qwen3-8B como núcleo de razonamiento, un encoder de audio Whisper-medium para ASR, un encoder visual SigLIP2 y un vocoder CosyVoice2 para síntesis de voz. El modelo añade un pipeline de streaming full-duplex con enrutamiento causal de degradación acústica y percepción de hablante audio-visual, lo que le permite gestionar solapamiento de voces, reverberación y ruido de fondo.

La model card indica que todos los resultados de benchmark provienen de un único checkpoint congelado (`8a8daef3`) y menciona una actualización de reproducibilidad de diciembre de 2026 con protocolo de decodificación greedy, `vendor_decoder`, `TALKER_TEMP=0.8` y chunking dinámico. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. Big Bench Audio no se usó en post-entrenamiento, RL ni gating según la propia model card.

## Capacidades

- Diálogo full-duplex en tiempo real con streaming de audio en fragmentos de 1,0 s y gestión de turnos de palabra.
- Manejo de interrupciones del usuario con baja latencia y resistencia a backchannels, pausas y habla de fondo.
- Llamada a herramientas hablada nativa: emite bloques estructurados de llamada a herramienta desde el habla en vivo y responde con voz tras recibir la respuesta de la herramienta.
- Robustez ante ruido, campo lejano y múltiples hablantes mediante enrutamiento causal de degradación acústica y percepción de hablante audio-visual.
- ASR multihablante y QA audio-visual (video QA) en condiciones de solapamiento y reverberación.
- Generación de texto, razonamiento y QA hablado en streaming.
- Capacidades multilingües limitadas a inglés y chino.
- Pipeline any-to-any: entrada y salida en audio, visión y texto.

## Casos de uso

- Atención al cliente por voz en tiempo real: el modelo gestiona conversaciones multi-turno con streaming de audio y detección de interrupciones, adecuado para centralitas y asistentes telefónicos donde se requiere baja latencia y resistencia a ruido de fondo.
- Asistentes de voz con ejecución de acciones: la llamada a herramientas hablada nativa permite que el usuario pida acciones en lenguaje natural y el modelo emita la llamada estructurada y responda con voz tras la ejecución, útil en domótica, reservas o soporte técnico.
- Videollamadas asistidas y transcripción multihablante: su ASR multihablante y percepción audio-visual permiten transcribir y responder preguntas sobre reuniones con varios participantes y solapamiento de voz.
- Análisis de vídeo con preguntas habladas: el pipeline audio-visual responde preguntas sobre contenido de vídeo en condiciones ruidosas, aplicable a moderación de contenido o accesibilidad.
- Sistemas de accesibilidad para usuarios con discapacidad visual: combinando entrada de cámara y salida de voz, el modelo puede describir escenas y responder preguntas en tiempo real.
- Agentes conversacionales multi-paso: la combinación de razonamiento, tool calling y salida de voz permite construir agentes que encadenan varias llamadas a herramientas manteniendo el contexto de la conversación hablada.
- Evaluación de calidad de audio y ASR en producción: el modelo puede usarse como referencia para medir CER/WER en escenarios de múltiples hablantes y ruido.

## Benchmarks y rendimiento

La model card reporta resultados agregados sobre 125 métricas de 7 suites de benchmark, con 74 primeros puestos (59,2%) y 71 primeros puestos únicos, frente a 29 del siguiente modelo (Sophon-Realtime v1.5 4B). Los datos son autoevaluación del autor, no certificados por terceros.

| Capacidad | Benchmark y métrica | ZPFly-Omni | Mejor baseline abierto |
|---|---|---:|---:|
| Diálogo full-duplex (ZH) | HumDial Chinese Overall ↑ | 78,6 | 63,7 (Sophon-Realtime v1.5 4B) |
| Diálogo full-duplex (EN) | HumDial English Overall ↑ | 77,2 | 61,2 (Realtime-Venus-Audio) |
| Solapamiento e interrupción | FDB v1.5 User Interruption Response ↑ | 86,00% | 78,50% (MiniCPM-o 4.5) |
| Backchannel | FDB v1.5 Backchannel False Response ↓ | 0,00% | 0,00% (Gander / JoyFox) |
| Llamada a herramientas hablada | FDB v3 End-to-End Pass@1 / Tool F1 ↑ | 46,0% / 0,826 | 44,0% / 0,783 (Gander) |
| QA hablado en streaming | AlpacaEval (x20) / Speech-CMMLU ↑ | 75,44 / 65,18% | 70,82 (MiniCPM-o) / 53,75% (Gander) |
| Turn-taking e interrupción | FDB v1.0 Turn-Taking TOR / Interruption Judge (0-5) ↑ | 98,32% / 4,68 | 90,76% (Venus-Audio) / 4,61 (MiniCPM-o) |
| ASR multihablante | MS-Bench ZH CER / EN WER ↓ | 34,93% / 38,43% | 43,10% (JoyFox) / 61,05% (Gander) |
| QA audio-visual ruidoso | Video-Holmes Spoken (Clean / Multi-Talker) ↑ | 55,09% / 47,73% | 50,42% (Gander) / 35,29% (MiniCPM-o) |

Big Bench Audio (n = 1.000, inglés, razonamiento hablado): la model card reporta 53,80% (IC 95%: 50,70%–56,87%) en la configuración con Whisper-1 y juez Claude Sonnet 5.5, y 51,00% con Whisper-1 + GPT-4o-2024-11-20. El propio autor advierte que son puntuaciones de autoevaluación independientes y no certificadas oficialmente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 9,37B parámetros en safetensors y un repo de 25,1 GB, una carga en fp16 requiere aproximadamente 19–20 GB de VRAM solo para pesos, más el coste de los front-ends de audio, visión y vocoder.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; por tamaño de pesos, encajaría en GPUs de 24 GB o superiores en fp16, y en GPUs de consumo menores solo con cuantización, pero no se detallan variantes cuantizadas.
- Opciones de despliegue: el repo declara soporte de `transformers`, safetensors y ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card menciona streaming de fragmentos de 1,0 s y baja latencia de interrupción, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Primeros puestos (de 125) | Disponibilidad |
|---|---|---|---|---|---|
| ZPFly-Omni | 9,37B (10,36B extremo a extremo) | No disponible | Apache 2.0 | 74 (59,2%) | Hugging Face, safetensors y ONNX |
| Sophon-Realtime v1.5 4B | 4B | No disponible | No disponible | 29 (23,2%) | Baseline abierto citado en la model card |
| Realtime-Venus-Omni | No disponible | No disponible | No disponible | 11 (8,8%) | Baseline abierto citado en la model card |
| Gander | No disponible | No disponible | No disponible | 9 (7,2%) | Baseline abierto citado en la model card |
| MiniCPM-o 4.5 | No disponible | No disponible | No disponible | 6 (4,8%) | Baseline abierto citado en la model card |
| JoyFox-OmniFlow-9B | 9B | No disponible | No disponible | 3 (2,4%) | Baseline abierto citado en la model card |

Los datos de comparativa proceden exclusivamente de la model card del autor; no se dispone de parámetros, contexto ni licencia de los baselines más allá de lo indicado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado explícitamente en la información disponible; los benchmarks de QA hablado y tool calling no miden tasa de alucinación.
- Limitaciones de idioma: solo inglés y chino; no hay soporte declarado para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `inclusionAI/Realtime-Venus` tiene su propia licencia que debe verificarse por separado.
- Los resultados de benchmark son autoevaluación del autor, no certificados por terceros; la model card advierte que Big Bench Audio no se usó en post-entrenamiento pero que sus preguntas provienen de BIG-Bench Hard y que los corpus de preentrenamiento del modelo base no son auditables.
- El repositorio tiene 52 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- El modelo requiere código personalizado (`custom_code`) y un pipeline any-to-any con front-ends de audio, visión y vocoder, lo que añade complejidad de despliegue frente a un LLM de texto estándar.
- No se detallan requisitos de hardware, latencias medidas ni opciones de cuantización, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/AustinZhang/ZPFly-Omni
- Modelo base: https://huggingface.co/inclusionAI/Realtime-Venus
- Informe técnico en inglés (PDF): `reports/FULL_DUPLEX_MODEL_COMPARISON_AND_TECH_REPORT_1111_EN.pdf` (ruta relativa dentro del repo)
- Informe técnico en chino (PDF): `reports/FULL_DUPLEX_MODEL_COMPARISON_AND_TECH_REPORT_1111.pdf` (ruta relativa dentro del repo)
- Suite de evaluación offline: `eval/README.md` (ruta relativa dentro del repo)
- Informe Big Bench Audio: `reports/big_bench_audio_v1_2_8a8daef3_summary.md` (ruta relativa dentro del repo)
- Registro de auditoría por ítem: `reports/big_bench_audio_v1_2_8a8daef3_items.jsonl` (ruta relativa dentro del repo)
