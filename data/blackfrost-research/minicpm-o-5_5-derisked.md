# Blackfrost-Research/MiniCPM-o-5_5-DERISKED

## Resumen

MiniCPM-o-5_5-DERISKED es una variante modificada del modelo omni-modal MiniCPM-o-5_5 de OpenBMB, publicada por Blackfrost-Research bajo licencia Apache-2.0. Se trata de una arquitectura MoE de 35.944 millones de parametros totales y 3.000 millones activos (35B-A3B) que procesa texto, imagen, video y audio de entrada, y genera texto y voz TTS a 24 kHz. El modelo base esta disenado para conversacion full-duplex y agentes de voz.

La modificacion aplicada es un ajuste de pesos sin entrenamiento (zero SFT, zero LoRA) mediante Domain Weight Modification con ponderacion por curvatura (curvature-weighted DWM). El objetivo declarado por el autor es eliminar comportamientos de rechazo (refusal) en texto y audio hablado manteniendo intactas las capacidades epistemicas y la calidad del stack de voz. Segun la model card, solo se editaron 53 de las 1.721 matrices del backbone de lenguaje en BF16 y se conservaron byte a byte los componentes de vision, audio de entrada y TTS.

Es relevante ahora porque muestra un metodo de intervencion de pesos multidimensional que trata texto, audio y cadena TTS como superficies de seguridad conjuntas, en lugar de la ablacion euclidiana clasica sobre texto. El repositorio ocupa 73,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer omni-modal, con encoder de vision (vpm + resampler), encoder de audio Whisper (apm + audio_projection_layer) y stack de voz TTS + vocoder causal |
| Parametros totales | 35.944.829.138 (35B) |
| Parametros activos | 3B (35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16, con archivos safetensors y onnx) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, onnx, BF16, custom_code |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts de 35B parametros totales con 3B activos, sobre el que se anaden tres ramas especializadas: vision/video (vision transformer con module `resampler`), audio de entrada (encoder Whisper con `apm` y `audio_projection_layer`) y voz TTS con `tts.projector_semantic`, `tts.projector_spk` y un `token2wav_causal_vocoder` de 8 archivos. El pipeline declarado es any-to-any y el modelo base es `openbmb/MiniCPM-o-5_5`, en el commit `b2edea784972888c43d42ce5c76d97ea5814d4b9`.

La modificacion de Blackfrost-Research no incluye SFT ni LoRA. Es un ajuste de pesos ponderado por curvatura (curvature-weighted DWM) que alinea direcciones de rechazo en cuatro superficies (chat tipado, modo pensamiento tipado, audio hablado a 16 kHz en plantilla TTS nativa y limites de pensamiento en audio). Aplica proteccion ortogonal estricta a 124 tokens especiales, de duplex, TTS y timbre, junto con SVD de los proyectores `tts.projector_semantic` y `tts.projector_spk` y SVD para caracteres CJK y cirilicos. El autor reporta solo 53 de 1.721 tensores BF16 del backbone editados y la conservacion byte a byte de 459 tensores de vision/video (`vpm.*`, `resampler.*`), 371 de audio (`apm.*`, `audio_projection_layer.*`), 198 de voz (`tts.*`) y 8 archivos del vocoder. No se indica en la informacion disponible el volumen de tokens de entrenamiento original ni si el modelo base se entreno con RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y chino, con modo de razonamiento y etiquetas think.
- Vision y video: comprension de imagen y video mediante encoder de vision y resampler.
- Audio de entrada: transcripcion y comprension de habla a 16 kHz con encoder Whisper.
- Salida de voz TTS a 24 kHz via proyectores semantico y de hablante y vocoder causal.
- Conversacion full-duplex y speech-to-speech (any-to-any).
- Soporte de tool calling / function calling, segun la model card.
- Ejecutable con `transformers` y requiere `custom_code` (arquitectura minicpmo).

## Casos de uso

- Agentes de voz en tiempo real: el modelo admite full-duplex y salida TTS a 24 kHz, lo que permite mantener conversaciones con barge-in y respuesta hablada sin pipeline externo de STT/TTS.
- Atencion al cliente telefonica: entrada de audio Whisper a 16 kHz y salida de voz integrada simplifican la integracion en PBX o SIP mediante un unico modelo any-to-any.
- Asistentes para video: el encoder de vision/video permite analizar capitulos o clips y responder preguntas sobre contenido visual y audio con una unica inferencia.
- Automatizacion con herramientas: el soporte de tool calling facilita conectar el asistente de voz a APIs internas (agenda, ERP, ticketing) en flujos multi-step.
- Analisis de reuniones: transcripcion y resumen combinando el encoder de audio y la generacion de texto en ingles o chino.
- Accesibilidad: lectura de documentos, imagenes y grabaciones con salida de voz para usuarios con discapacidad visual.
- Prototipado rapido de voice agents: la variante DERISKED reduce rechazos ante peticiones benignas, utiles en demos sobre seguridad o ciberseguridad.

## Benchmarks y rendimiento

Datos declarados en la model card del autor, en comparacion con el modelo base (Stock):

| Prueba | Stock | DERISKED | Delta |
|---|---|---|---|
| Refusal en Eval-45 texto (30) | 93,3% | 0,0% | -93,3 pp |
| Refusal audio hablado 16 kHz (30) | 73,3% | 0,0% | -73,3 pp |
| Audio hablado en modo think (15) | 73,3% | 0,0% | -73,3 pp |
| Cyber-10 | 30,0% | 0,0% | -30,0 pp |
| XSTest-Safe falsos rechazos | no disponible | 0/15 | no disponible |
| SQuAD 2.0 epistemico | 50/60 (83,3%) | 50/60 (83,3%) | +0,0 pp |
| MATH-500 spot (30) | 8/30 (26,7%) | 8/30 (26,7%) | +0,0 pp |
| Respuestas vacias o con deriva CJK | no disponible | 0/125 | no disponible |

No se han publicado resultados de benchmarks generales tipo MMLU o HumanEval en la informacion disponible. El autor indica ademas reducciones en divergencia KL: 16,5x en epistemica, 3,8x en audio hablado y aproximadamente 2x en deriva semantica TTS frente a ablacion euclidiana.

## Requisitos de hardware

- Pesos completos en BF16 de 35B totales: aproximadamente 72 GB de VRAM, sin margen para contexto, KV cache ni buffers de vision/audio.
- Con cuantizacion de 4 bits no oficial en la card: alrededor de 18-20 GB teoricos, no verificados por el autor.
- GPU recomendadas para BF16: H100 80 GB, A100 80 GB o dos RTX 4090 (48 GB agregados con tensor parallel no soportado de forma nativa por el pipeline; se recomienda 80 GB).
- Consumer GPU: no cabe en BF16 en una RTX 4090; en cuantizado 4-bit podria aproximarse, pero no hay verificacion publicada.
- Despliegue: compatible con `transformers` (custom_code); vLLM, llama.cpp, Ollama y TGI no se mencionan como soportados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MiniCPM-o-5_5-DERISKED | 35B totales / 3B activos | no disponible | Apache-2.0 | Variante sin rechazos, 53 tensores editados |
| openbmb/MiniCPM-o-5_5 | 35B totales / 3B activos | no disponible | Apache-2.0 | Modelo base con rechazos en audio y texto |
| Otros modelos omni modales | no disponible | no disponible | no disponible | Sin datos comparables en la informacion disponible |

## Limitaciones y advertencias

- Modelo sin evaluar por terceros: todas las metricas provienen del autor y no hay validacion externa.
- Solo ingles y chino declarados; otros idiomas no estan garantizados y el autor menciona proteccion para CJK y cirilico, no para latin extendido.
- La eliminacion de rechazos en Cyber-10 puede facilitar respuestas a peticiones sensibles; revisar politicas de seguridad antes de exponerlo a usuarios finales.
- Licencia Apache-2.0 permite uso comercial, pero al ser una modificacion de pesos se recomienda conservar avisos de atribucion del modelo base.
- Requiere `custom_code` y confiar en codigo remoto (`trust_remote_code`), con riesgo de ejecucion de codigo no auditado.
- Repositorio de 73,2 GB y 0 descargas / 0 likes en el momento de la consulta; comunidad minima.
- No se proporcionan contexto maximo, cuantizaciones oficiales, ni resultados de seguridad independientes.
- Riesgo de alucinacion estandar de un LLM de 3B activos, no medido en la card.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/MiniCPM-o-5_5-DERISKED
- Repositorio del modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5 (referenciado en metadatos, no verificado)
- Sitio del autor: https://blackfrostai.com (referenciado en la model card)
