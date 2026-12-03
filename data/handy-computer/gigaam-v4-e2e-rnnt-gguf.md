# handy-computer/gigaam-v4-e2e-rnnt-gguf

## Resumen

GigaAM-v4-e2e-rnnt-gguf es la conversión a formato GGUF del modelo de reconocimiento automático del habla ai-sage/GigaAM-v4, publicada por handy-computer para su uso con el runtime transcribe.cpp. Se trata de un modelo ASR de tipo Zapformer con cabecera dual RNN-T, entrenado específicamente para transcribir ruso e inglés con puntuación y mayúsculas. Con 239 millones de parámetros, es un modelo compacto que cabe holgadamente en cualquier GPU de consumo e incluso funciona en CPU.

La relevancia de esta ficha radica en que el modelo original solo se distribuye en PyTorch, mientras que esta conversión permite ejecutarlo en entornos C++ ligeros sin dependencias de Python ni de frameworks de deep learning. Según la model card, en el conjunto de test FLEURS en ruso comete menos errores que el resto de modelos disponibles en transcribe.cpp, y en LibriSpeech test-clean alcanza un WER del 2,05 % en F32, prácticamente idéntico al 2,04 % del modelo original en PyTorch.

El modelo base fue desarrollado por ai-sage (Sber) y se publica bajo licencia MIT. Esta conversión hereda la licencia y añade metadatos específicos del runtime, incluyendo métricas de WER por cuantización y tasas de tiempo real (RTF) medidas en distintos hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zapformer con cabecera dual RNN-T (encoder compartido) |
| Parámetros totales | 239.090.433 (238M según model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (acepta audio de cualquier duración) |
| Tipos de cuantización | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo base GigaAM-v4 es un modelo fundacional de habla basado en Zapformer, preentrenado con 7 millones de horas de audio sin etiquetar y entrenado con 58.000 horas de habla supervisada. La variante RNN-T incorpora una cabecera dual de reconocimiento automático con encoder compartido, lo que permite generar transcripciones tanto en modo de contexto completo como en streaming (con ventanas de 160 ms, 320 ms y 640 ms). Incluye tokenizadores SentencePiece emparejados para los modos raw y end-to-end.

La conversión a GGUF mantiene las capacidades de transcripción de contexto completo con puntuación y mayúsculas. La model card indica que esta implementación ha sido validada contra el `modeling_gigaam.py` de referencia del repositorio original, fijado en el commit 180301a (2026-11-29) y verificado en transcribe.cpp en el commit 67a5bc43 (2026-12-03). No se especifican detalles sobre RLHF, DPO ni composición exacta del dataset supervisado más allá del volumen total de horas.

## Capacidades

- Transcripción de voz a texto en ruso e inglés con mayúsculas y puntuación.
- Manejo de grabaciones de cualquier duración (no limitado a ventanas cortas).
- Salida end-to-end (e2e) con cabecera RNN-T.
- Soporte de timestamps a nivel de token (según metadatos `timestamps: token`).
- No soporta streaming en esta conversión (`streaming: false`).
- No soporta traducción (`translate: false`).
- No soporta detección automática de idioma (`lang_detect: false`); requiere indicar el idioma mediante hint (`en` o `ru`).
- No incluye capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones y entrevistas en ruso: el modelo acepta audio de cualquier duración y genera texto con puntuación, lo que permite procesar grabaciones completas sin segmentación manual previa.
- Subtitulado de contenido audiovisual en inglés: con un WER del 2,05 % en LibriSpeech test-clean y timestamps a nivel de token, es adecuado para generar subtítulos sincronizados en pipelines de postproducción.
- Atención al cliente y análisis de llamadas: la model card reporta un WER del 6,71 % en el conjunto interno de callcenter en ruso, lo que lo hace viable para transcribir conversaciones telefónicas y alimentar sistemas de análisis de calidad.
- Dictado y accesibilidad: al ejecutarse en CPU con un RTF de 26,84 en un Ryzen 4750U, puede integrarse en aplicaciones de escritorio para dictado en tiempo casi real sin GPU dedicada.
- Procesamiento por lotes en servidores sin GPU: la cuantización Q4_K_M ocupa solo 144 MB, lo que permite desplegar el modelo en contenedores ligeros o entornos edge con memoria limitada.
- Investigación en ASR para ruso: al ser un modelo MIT con métricas publicadas en Golos, Common Voice y conjuntos internos, sirve como baseline reproducible para experimentos académicos.
- Transcripción de habla con dificultades (disordered speech): el modelo reporta un WER del 12,88 % en este conjunto interno, muy por debajo de Whisper large-v3 (33,69 %), lo que lo hace útil en aplicaciones clínicas o de accesibilidad.

## Benchmarks y rendimiento

WER en LibriSpeech test-clean (2.620 enunciados, batch 8, hint `en`, decodificado en CUDA):

| Cuantización | Tamaño | WER LibriSpeech test-clean |
|---|---:|---:|
| F32 | 956 MB | 2,05 % |
| F16 | 479 MB | 2,05 % |
| Q8_0 | 255 MB | 2,05 % |
| Q6_K | 198 MB | 2,04 % |
| Q5_K_M | 172 MB | 2,06 % |
| Q4_K_M | 144 MB | 2,10 % |

WER en FLEURS con Q8_0: 4,36 % en ruso y 4,92 % en inglés.

Comparativa de WER en ruso del modelo base (RNN-T, contexto completo) frente a alternativas, según la model card original:

| Conjunto | GigaAM-v4 RNN-T | GigaAM-v3 RNN-T | Whisper large-v3 | Nemotron 30B-A4B | Parakeet Ultra | Qwen3-ASR 1.7B |
|---|---:|---:|---:|---:|---:|---:|
| Golos Crowd | 4,56 | 7,43 | 12,22 | 4,36 | 2,86 | 13,14 |
| Golos Farfield | 3,62 | 4,97 | 16,11 | 8,25 | 6,47 | 20,22 |
| Russian LibriSpeech | 3,69 | 5,77 | 8,61 | 9,16 | 9,19 | 15,16 |
| Common Voice 27 | 2,29 | 2,24 | 5,88 | 4,81 | 5,41 | 7,55 |
| Disordered Speech | 12,88 | 18,68 | 33,69 | 35,45 | 32,13 | 44,29 |
| Callcenter | 6,71 | 11,04 | 25,96 | 26,70 | 20,77 | 23,95 |
| Natural Speech | 8,32 | 10,37 | 16,22 | 14,26 | 13,99 | 17,53 |
| Synth IT Terms | 5,07 | 15,27 | 9,63 | 14,63 | 12,57 | 15,31 |
| Education | 6,80 | 9,83 | 15,72 | 12,71 | 12,19 | 15,65 |
| Media | 5,99 | 9,51 | 16,01 | 14,48 | 12,84 | 19,20 |

Rendimiento de velocidad (RTF, menor es mejor):

| Hardware | Backend | RTF |
|---|---|---:|
| Apple M1 | CPU | 29,58 |
| Apple M1 | Metal | 124,09 |
| Apple M4 Max | CPU | 102,46 |
| Apple M4 Max | Metal | 489,51 |
| Ryzen 4750U | CPU | 26,84 |
| Ryzen 4750U | Vulkan | 34,06 |

## Requisitos de hardware

- VRAM estimada: entre 144 MB (Q4_K_M) y 956 MB (F32), por lo que cabe en cualquier GPU de consumo con al menos 1 GB de memoria libre.
- GPU recomendadas: cualquier GPU moderna; funciona incluso en CPU. En Apple Silicon se beneficia de Metal (RTF 489,51 en M4 Max frente a 102,46 en CPU).
- Cabe en GPU de consumo: sí, en todas las RTX, GTX y GPUs integradas con soporte de Vulkan o Metal.
- Opciones de despliegue: transcribe.cpp (runtime principal), compilado desde fuente con CMake. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF medidos entre 26,84 (Ryzen 4750U CPU) y 489,51 (M4 Max Metal). El RTF se expresa como múltiplo del tiempo real; valores más altos indican mayor velocidad de procesamiento. No se proporcionan cifras de latencia absoluta.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER ruso (media) | Licencia | Formato |
|---|---:|---|---:|---|---|
| GigaAM-v4 RNN-T (este) | 238M | ru, en | 5,99 % | MIT | GGUF |
| GigaAM-v3 RNN-T | 222M | ru | 9,51 % | no disponible en la información | PyTorch |
| Whisper large-v3 | 1,5B | multilingüe | 16,01 % | MIT | múltiples |
| Parakeet Ultra | 627M | ru | 12,84 % | no disponible en la información | no disponible |
| Qwen3-ASR 1.7B | 2B | multilingüe | 19,20 % | no disponible en la información | no disponible |
| Nemotron 30B-A4B | 34B (4,3B activos) | multilingüe | 14,48 % | no disponible en la información | no disponible |

El modelo destaca por ofrecer el mejor promedio de WER en ruso entre los modelos comparados, con un tamaño muy inferior al resto. Parakeet Ultra obtiene mejor resultado en Golos Crowd (2,86 % frente a 4,56 %), pero GigaAM-v4 lidera en Golos Farfield, Russian LibriSpeech, Disordered Speech, Callcenter, Natural Speech, Synth IT Terms y Education.

## Limitaciones y advertencias

- Solo soporta ruso e inglés; no es multilingüe.
- No soporta streaming en esta conversión (`streaming: false`), aunque el modelo base sí lo contempla en PyTorch.
- No realiza traducción ni detección automática de idioma; requiere indicar el idioma manualmente.
- El WER en grabaciones de más de 25 segundos es ligeramente superior: la model card indica que la conversión comete 6 errores más que el original sobre unas 53.000 palabras, casi todos en grabaciones largas.
- La cuantización Q4_K_M degrada ligeramente el WER (2,10 % frente a 2,05 % en F32).
- No se han publicado datos sobre sesgos demográficos, acentos o variedades dialectales del ruso o inglés.
- Riesgo de alucinación inherente a modelos ASR, especialmente en audio con ruido o solapamiento de hablantes; no se documenta mitigación específica.
- Licencia MIT permite uso comercial, pero se recomienda revisar la model card original para condiciones adicionales de los datos de entrenamiento.
- El runtime transcribe.cpp debe compilarse desde fuente; no hay paquetes precompilados mencionados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/handy-computer/gigaam-v4-e2e-rnnt-gguf
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Commit del modelo base: https://huggingface.co/ai-sage/GigaAM-v4/commit/180301a
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación: https://github.com/handy-computer/transcribe.cpp/tree/67a5bc43
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/gigaam-v4-e2e-rnnt.md
