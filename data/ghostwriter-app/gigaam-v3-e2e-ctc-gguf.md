# ghostwriter-app/gigaam-v3-e2e-ctc-gguf

## Resumen

GigaAM-v3-e2e-ctc-gguf es una conversión al formato GGUF del modelo ai-sage/GigaAM-v3, un sistema de reconocimiento automático del habla (ASR) en ruso desarrollado por el equipo SberDevices (ai-sage). Esta ficha concreta, publicada por el usuario ghostwriter-app, empaqueta la variante `e2e_ctc` del modelo para su uso con el motor de inferencia transcribe.cpp, lo que permite ejecutar transcripción de voz en local sin dependencias de frameworks de deep learning pesados.

El modelo base es un encoder Conformer de 16 capas con aproximadamente 220,9 millones de parámetros, entrenado con el objetivo HuBERT-CTC sobre 700.000 horas de audio en ruso y afinado después para ASR con un cabezal CTC. La variante `e2e_ctc` produce directamente texto en ruso con mayúsculas, puntuación y normalización, a partir de un tokenizador SentencePiece de 256 piezas. Su relevancia radica en que ofrece un ASR específico para ruso con un rendimiento muy superior al de modelos multilingües genéricos como Whisper en dominios difíciles (habla natural, call center, habla con trastornos).

La conversión GGUF incluye seis niveles de cuantización (de F32 a Q4_K_M) con una degradación de WER mínima: el F32 obtiene un 5,50% en FLEURS ru y el Q4_K_M un 5,57%, lo que permite desplegar el modelo en CPU y en hardware de consumo con una huella de entre 182 MB y 884 MB. La licencia MIT heredada del modelo base facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder de 16 capas) con cabezal CTC Conv1d 1x1 |
| Parametros totales | 220.889.985 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; el modelo base rechaza utterances de más de 25 s sin `transcribe_longform`) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base GigaAM-v3 es un encoder Conformer de 16 capas preentrenado con el objetivo HuBERT-CTC sobre 700.000 horas de audio en ruso, y posteriormente afinado para ASR. La variante `e2e_ctc` emplea un decodificador CTC con un cabezal Conv1d 1x1 y decodificación greedy sin modelo de lenguaje externo. El tokenizador es un SentencePiece de 256 piezas que produce texto con mayúsculas, puntuación y normalización directamente, sin necesidad de postprocesado.

El entrenamiento incorpora conjuntos de datos internos nuevos respecto a generaciones anteriores: conversaciones de call center, habla con música de fondo, habla natural y habla con características atípicas. Según el autor del modelo base, esto mejora el rendimiento en esos dominios en torno a un 30% de media manteniendo la calidad en benchmarks públicos. La conversión GGUF fue portada desde el commit `cec030b` del modelo base (fijado el 2026-05-12) y validada contra el paquete de referencia del autor en el commit `0fff13f8` de transcribe.cpp el 2026-10-15.

## Capacidades

- Transcripción de voz a texto en ruso con decodificación CTC greedy.
- Salida con mayúsculas, puntuación y normalización de texto de forma nativa (variante end-to-end).
- Generación de timestamps a nivel de token (campo `timestamps: token` en la configuración de transcribe.cpp).
- Funcionamiento totalmente offline, sin llamadas a servicios externos.
- Procesamiento de audio de 16 kHz mono en formato WAV.
- No soporta streaming (`streaming: false`).
- No soporta traducción (`translate: false`).
- No soporta detección de idioma (`lang_detect: false`).
- No soporta tool calling ni function calling (es un modelo ASR, no un LLM).
- No soporta agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones y entrevistas en ruso: el modelo genera texto puntuado y con mayúsculas directamente, lo que reduce el postprocesado necesario para generar actas o resúmenes a partir de grabaciones.
- Subtitulado y accesibilidad de contenido audiovisual en ruso: con timestamps a nivel de token, se pueden alinear las transcripciones con el audio para generar subtítulos sincronizados en pipelines de vídeo.
- Análisis de llamadas de call center: el modelo base fue entrenado específicamente con conversaciones de call center (WER del 10,3% en la variante CTC), lo que lo hace adecuado para transcribir y analizar interacciones de atención al cliente a gran escala.
- Aplicaciones de notas de voz en dispositivos móviles o de escritorio: las cuantizaciones Q4_K_M (182 MB) y Q5_K_M (205 MB) caben en memoria de cualquier portátil y permiten transcripción local sin conexión.
- Investigación en lingüística y análisis del habla: la disponibilidad de timestamps por token y de texto normalizado facilita estudios de fonética, análisis de discurso y corpus lingüísticos en ruso.
- Procesamiento por lotes de archivos de audio en servidores: el rendimiento en CPU (RTF de 18,23 en Ryzen 4750U con CPU y 33,91 con Vulkan) permite transcribir grandes volúmenes de audio sin GPU dedicada.
- Integración en sistemas de dictado o asistentes de voz para ruso: al ser un modelo pequeño y con licencia MIT, se puede incrustar en aplicaciones comerciales de dictado sin coste de licencia.

## Benchmarks y rendimiento

Resultados de WER (%) en el split completo de FLEURS ru (775 utterances), decodificación greedy sin LM externo:

| Cuantizacion | Tamano | WER FLEURS ru |
|---|---:|---:|
| F32 | 884 MB | 5,50% |
| F16 | 449 MB | 5,50% |
| Q8_0 | 272 MB | 5,53% |
| Q6_K | 226 MB | 5,56% |
| Q5_K_M | 205 MB | 5,58% |
| Q4_K_M | 182 MB | 5,57% |

Comparativa del modelo base (WER %, variantes CTC y RNN-T frente a T-One + LM y Whisper):

| Conjunto | V3_CTC | V3_RNNT | T-One + LM | Whisper |
|:---|---:|---:|---:|---:|
| Open Datasets | 3,0 | 2,6 | 5,7 | 12,0 |
| Golos Farfield | 4,5 | 3,9 | 12,2 | 16,7 |
| Natural Speech | 7,8 | 6,9 | 14,5 | 13,6 |
| Disordered Speech | 20,6 | 19,2 | 51,0 | 59,3 |
| Callcenter | 10,3 | 9,5 | 13,5 | 23,9 |
| **Media** | **9,2** | **8,4** | **19,4** | **25,1** |

Nota: el paquete de referencia del autor del modelo base midió 6,93% en el mismo manifiesto de FLEURS ru; la diferencia de 1,4 puntos porcentuales se debe a que el paquete upstream rechaza 5 utterances largas (más de 25 s) y las cuenta como errores de deleción al 100%. En el subconjunto de 770 utterances que ambos decodifican, transcribe.cpp coincide exactamente con el paquete upstream. ai-sage no publica un WER de FLEURS ru para este modelo; la cifra está medida por el autor de la conversión.

Rendimiento en tiempo real (RTF, mayor es mejor):

| Plataforma | CPU | GPU/acelerador |
|---|---:|---:|
| Apple M4 Max | 29,52 | 465,63 (Metal) |
| AMD Ryzen 4750U | 18,23 | 33,91 (Vulkan) |

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo de 220,9 M de parámetros, la huella de memoria es mínima. En F16 ocupa unos 449 MB de pesos; en Q8_0, 272 MB; en Q4_K_M, 182 MB. La memoria total necesaria (pesos más buffers de activación) es del orden de unos pocos cientos de MB.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o Vulkan (AMD, Intel, NVIDIA) puede acelerar la inferencia; no requiere GPU de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con más de 1 GB de memoria libre, e incluso en CPU sin GPU.
- Opciones de despliegue: transcribe.cpp (motor nativo para el que está empaquetado), con binario `transcribe-cli`. No está pensado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: RTF de 29,52 en CPU de Apple M4 Max y 465,63 con Metal; RTF de 18,23 en CPU de Ryzen 4750U y 33,91 con Vulkan. Un RTF superior a 1 indica procesamiento más rápido que el tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | WER ruso (media dominios) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| GigaAM-v3 e2e_ctc (este) | 220,9 M | ventana limitada, sin streaming | 9,2 (CTC) | MIT | GGUF en HF, transcribe.cpp |
| Whisper (large) | 1.550 M | 30 s por ventana | 25,1 | MIT | múltiples formatos, amplia adopción |
| T-One + LM | no disponible | no disponible | 19,4 | no disponible | no disponible |

El modelo base GigaAM-v3 también ofrece variantes `ctc`, `rnnt`, `e2e_rnnt` y `ssl` con rendimiento ligeramente superior en RNN-T (8,4% de media frente a 9,2% de CTC), pero esta conversión GGUF solo cubre la variante `e2e_ctc`.

## Limitaciones y advertencias

- Solo soporta ruso: no traduce ni detecta idioma, por lo que audio en otros idiomas producirá transcripciones incorrectas o vacías.
- No soporta streaming: requiere el audio completo (o segmentos) antes de transcribir.
- El modelo base rechaza utterances de más de 25 segundos con el error `Too long wav file, use 'transcribe_longform' method`; es necesario segmentar el audio o usar el método de formato largo.
- Riesgo de alucinación y errores en audio con ruido extremo, habla solapada o acentos muy marcados; el WER en habla con trastornos es del 20,6% (CTC), notablemente superior a la media.
- El modelo no incluye un modelo de lenguaje externo, lo que limita la corrección contextual de errores.
- Requiere audio de 16 kHz mono en WAV; es necesario convertir otros formatos con ffmpeg antes de la inferencia.
- Aunque la licencia es MIT, conviene revisar el modelo base ai-sage/GigaAM-v3 para confirmar los términos completos y las obligaciones de atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-08; es una conversión reciente y poco validada por la comunidad.
- La fecha de creación del repositorio (2026-12-08) es posterior a la fecha de validación indicada en la model card (2026-10-15), lo que conviene tener en cuenta al evaluar la trazabilidad.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/ghostwriter-app/gigaam-v3-e2e-ctc-gguf
- Modelo base ai-sage/GigaAM-v3: https://huggingface.co/ai-sage/GigaAM-v3
- Commit del modelo base usado: https://huggingface.co/ai-sage/GigaAM-v3/commit/cec030b
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/0fff13f8
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/gigaam-v3-e2e-ctc.md
- Paper de referencia (arXiv:2506.01192): https://arxiv.org/abs/2506.01192
- Licencia de esta conversión: https://huggingface.co/handy-computer/gigaam-v3-e2e-ctc-gguf/blob/main/LICENSE
- NOTICE de derivación: https://huggingface.co/handy-computer/gigaam-v3-e2e-ctc-gguf/blob/main/NOTICE
