# gtmpsky/whisper-large-v3-gguf

## Resumen
`gtmpsky/whisper-large-v3-gguf` es una conversión a formato GGUF del modelo `openai/whisper-large-v3` de OpenAI, realizada por el usuario `gtmpsky` y pensada para ejecutarse con la librería `transcribe.cpp`. Se trata de un modelo de reconocimiento automático del habla (ASR) del tipo encoder-decoder Transformer, con 1.543.516.688 parámetros, capaz de transcribir audio en más de 90 idiomas y de traducir voz de cualquiera de esos idiomas a texto en inglés.

Su relevancia práctica radica en que la cuantización GGUF reduce el peso de los pesos desde los 3,11 GB del formato F16 hasta los 997 MB del Q4_K_M con una pérdida mínima de precisión (WER de 1,86 % frente a 1,81 % en LibriSpeech test-clean), lo que permite desplegar un modelo ASR de gama alta en hardware modesta, incluidos portátiles con CPU o GPU integrada. Frente a la familia v2, la versión v3 añade cantonés (`yue`) y emplea una entrada mel de 128 bins, con ventanas de 30 segundos y decodificación por bloques para audio largo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (tipo Whisper) |
| Parámetros totales | 1.543.516.688 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de audio de 30 s con decodificación por bloques para audio largo) |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Más de 90, entre ellos `es`, `en`, `fr`, `de`, `it`, `pt`, `ca`, `gl`, `eu`, `zh`, `ja`, `ko`, `yue`, etc. (lista completa en los metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 1,7 GB; F16 ≈ 3,11 GB) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Whisper large-v3 de OpenAI: un encoder-decoder Transformer con entrada mel de 128 bins, ventanas de 30 segundos y decodificación por bloques para audio de duración arbitraria. La conversión a GGUF la realiza `transcribe.cpp` a partir del commit upstream `06f233f` de `openai/whisper-large-v3` (fijado el 2026-04-25) y se ha validado contra la referencia de `transformers` en el commit `0a26478` de `transcribe.cpp` el 2026-09-13.

No se detallan en la información disponible los datos de entrenamiento (número de horas de audio, composición del dataset) ni si se aplicaron fases de RLHF o DPO; la model card no los incluye. La innovación principal de esta ficha concreta es la cuantización: ofrece cinco niveles con degradación prácticamente despreciable (1,81 % → 1,86 % de WER en LibriSpeech test-clean entre F16 y Q4_K_M). Los metadatos también indican soporte de detección de idioma (`lang_detect: true`), traducción a inglés (`translate: true`), marcas de tiempo a nivel de segmento (`timestamps: segment`) y ausencia de modo streaming (`streaming: false`).

## Capacidades
- Transcripción de voz a texto multilingüe en más de 90 idiomas.
- Detección automática del idioma del audio (`lang_detect: true`).
- Traducción de voz a inglés desde cualquier idioma soportado (`translate: true`).
- Marcas de tiempo a nivel de segmento (`timestamps: segment`).
- Decodificación de audio largo mediante segmentación en ventanas de 30 segundos.
- Ejecución en CPU, Vulkan y Metal (con `transcribe.cpp`).
- No soporta streaming en tiempo real (`streaming: false`).
- Sin capacidades de visión, generación de código, tool calling ni agentes: es un modelo ASR puro.

## Casos de uso
- Transcripción de reuniones y entrevistas: el modelo segmenta audio largo en ventanas de 30 s y decodifica por bloques, con marcas de tiempo por segmento para indexar la conversación posterior.
- Subtitulado multilingüe de vídeo: la combinación de transcripción y marcas de tiempo permite generar SRT por segmentos; la ausencia de streaming exige procesar ficheros completos, lo que encaja en pipelines de postproducción.
- Traducción automática de audio a inglés: la opción `translate: true` convierte directamente audio en cualquier idioma soportado a texto en inglés, útil para ingestión de contenido extranjero en bases de datos en inglés.
- Despliegue en portátiles y equipos sin GPU dedicada: el fichero Q4_K_M (997 MB) con factor de tiempo real (RTF) de 0,97 en CPU Ryzen 4750U permite transcribir prácticamente en tiempo real en un ultraportátil.
- Transcripción en dispositivos Apple Silicon: con Metal se reporta un RTF de 17,25 en un M4 Max (mucho más rápido que tiempo real), adecuado para procesado por lotes local de archivos de audio.
- Atención al cliente con análisis de llamadas: transcripción de grabaciones en español (WER de 2,7 en FLEURS) para alimentar sistemas de control de calidad y búsqueda semántica sobre las conversaciones.
- Archivado y cumplimiento normativo: transcripción por lotes de grandes volúmenes de audio con cuantización Q8_0 (1,82 % WER en LibriSpeech) y huella de memoria reducida (1,67 GB).
- Aplicaciones de accesibilidad: subtitulado de material audiovisual en castellano, catalán, gallego o euskera con la misma pila cuantizada.

## Benchmarks y rendimiento
La model card incluye resultados de WER en LibriSpeech test-clean para las cinco cuantizaciones:

| Cuantización | Tamaño | WER LibriSpeech test-clean |
|---|---:|---:|
| F16 | 3,11 GB | 1,81 % |
| Q8_0 | 1,67 GB | 1,82 % |
| Q6_K | 1,30 GB | 1,83 % |
| Q5_K_M | 1,16 GB | 1,84 % |
| Q4_K_M | 997 MB | 1,86 % |

OpenAI reporta 2,01 % en el mismo conjunto, por lo que las cifras del autor son coherentes con la referencia (la nota indica que la medición se hizo sin marcas de tiempo y con batch size 1). Se publica además WER en FLEURS por idioma con Q8_0; los valores más relevantes en castellano y lenguas del Estado: `es` 2,70 %, `ca` 4,97 %, `gl` 13,27 %, `eu` no aparece en la lista de FLEURS. En idiomas con abecedario no latino se reporta CER: `ja` 4,81 %, `ko` 4,89 %, `zh` 7,98 %, `yue` 22,06 %. Para idiomas de bajos recursos los números son muy altos: `am` 132,7 %, `sd` 184,2 %, `sn` 115,38 %, `my` CER 143,39 %. Rendimiento medido (RTF, menor es mejor): CPU Ryzen 4750U con CPU 0,97 y Vulkan 1,99; M4 Max con CPU 3,67 y Metal 17,25.

## Requisitos de hardware
- VRAM/RAM durante la inferencia según cuantización: aproximadamente 3,1 GB en F16, 1,67 GB en Q8_0, 1,30 GB en Q6_K, 1,16 GB en Q5_K_M y 997 MB en Q4_K_M (más overhead de contexto).
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de memoria para Q8_0 o 1,5 GB para Q4_K_M; no se publican pruebas específicas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, incluso en GPU integradas o en la iGPU de un Ryzen 4750U con Vulkan (RTF 1,99); el Mac M4 Max reporta RTF 17,25 con Metal.
- Opciones de despliegue: `transcribe.cpp` (librería principal, soporta CPU, Vulkan y Metal); no se ofrecen conversiones a llama.cpp, Ollama, vLLM ni TGI para este formato.
- Latencia y throughput: RTF 0,97 en CPU Ryzen 4750U (aproximadamente tiempo real), 1,99 con Vulkan en el mismo equipo, 3,67 en CPU del M4 Max y 17,25 con Metal en el M4 Max; no hay datos de throughput en GPU de servidor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gtmpsky/whisper-large-v3-gguf | 1,54 B | Ventanas de 30 s (bloques) | WER LibriSpeech test-clean 1,81–1,86 % según cuantización; WER FLEURS es 2,7 % | Apache 2.0 | GGUF para transcribe.cpp |
| openai/whisper-large-v3 (original) | 1,54 B | Ventanas de 30 s (bloques) | WER reportado 2,01 % en LibriSpeech test-clean; pesos F16 safetensors | Apache 2.0 | Transformers, Whisper |
| whisper-large-v2 | ~1,55 B | Ventanas de 30 s (bloques) | Sin datos en la información disponible | Apache 2.0 | Transformers, Whisper |
| whisper-large-v3-turbo | No disponible en la información | Ventanas de 30 s | No disponible | Apache 2.0 | Transformers, Whisper |

No se dispone en la información proporcionada de otras conversiones GGUF de terceros ni de cifras oficiales comparativas con `whisper-large-v3-turbo`.

## Limitaciones y advertencias
- Riesgo de alucinación: como todo modelo Whisper, puede inventar texto en silencios o música; la model card no describe mitigaciones y no se han publicado datos sobre tasa de alucinación.
- Idiomas con bajos recursos: WER superior al 50 % en `am`, `sd`, `sn`, `ml`, `pa`, `ne`, `yo`, `so`, `tg`, `mn`, `uz`, `ka`, `km`, `lo` y CER elevado en tailandés (8,78 %), cantonés (22,06 %), etc.; no son fiables para producción.
- Sin streaming: `streaming: false`, por lo que no sirve para transcripción en vivo con baja latencia; hay que procesar ficheros completos o segmentos cerrados.
- El modelo solo reconoce voz y la traduce a inglés; no realiza traducción entre dos idiomas distintos del inglés.
- No es un modelo de texto generativo: no responde preguntas ni genera contenido, por lo que no debe emplearse para razonamiento o agentes.
- Licencia Apache 2.0, permisiva para uso comercial, aunque conviene revisar las condiciones del modelo base de OpenAI.
- Repositorio con 0 descargas y 0 «likes»; es una conversión de la comunidad, no oficial, y la model card indica que la validación se hizo en el commit el 2026-09-13 frente a la referencia de Transformers, lo que conviene verificar en producción.
- El autor original de la conversión (`handy-computer/whisper-large-v3-gguf`) aparece en los enlaces de descarga; el repositorio `gtmpsky` tiene una fecha de creación muy reciente (2026-12-26) y es posible que sea un espejo de aquel.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/gtmpsky/whisper-large-v3-gguf
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Librería `transcribe.cpp`: https://github.com/handy-computer/transcribe.cpp
- Commit de `transcribe.cpp` usado en la validación: https://github.com/handy-computer/transcribe.cpp/tree/0a26478
- Commit upstream de openai/whisper-large-v3: https://huggingface.co/openai/whisper-large-v3/commit/06f233f
- Repositorio de conversiones original (según los enlaces de descarga): https://huggingface.co/handy-computer/whisper-large-v3-gguf
- Paper de Whisper: arXiv:2212.04356 (https://arxiv.org/abs/2212.04356)
- Ficheros GGUF citados en la model card: `whisper-large-v3-F16.gguf`, `whisper-large-v3-Q8_0.gguf`, `whisper-large-v3-Q6_K.gguf`, `whisper-large-v3-Q5_K_M.gguf` y `whisper-large-v3-Q4_K_M.gguf`
