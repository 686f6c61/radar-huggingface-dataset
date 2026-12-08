# ghostwriter-app/granite-speech-4.1-2b-nar-gguf

## Resumen

Granite-Speech-4.1-2B-NAR es un modelo de reconocimiento automatico del habla (ASR) no autorregresivo desarrollado por IBM Research. A diferencia de los sistemas ASR clasicos que generan tokens de forma secuencial, este modelo formula la transcripcion como una tarea de edicion condicional: parte de una hipotesis CTC y la refina en una sola pasada hacia adelante mediante un LLM bidireccional. El resultado es una precision competitiva con una latencia de inferencia notablemente inferior a la de las alternativas autorregresivas.

La ficha que nos ocupa documenta la conversion GGUF publicada por el usuario ghostwriter-app para su uso con transcribe.cpp, una implementacion en C++ pensada para inferencia local y offline. El modelo base es ibm-granite/granite-speech-4.1-2b-nar, con 2.254.656.316 parametros, licencia Apache-2.0 y soporte para cinco idiomas: ingles, frances, aleman, espanol y portugues.

Su relevancia actual radica en que ofrece transcripcion multilingue de calidad en un paquete de 2B parametros que cabe en GPUs de consumo y en CPU, con cuantizaciones que van desde BF16 (4,51 GB) hasta Q4_K_M (1,56 GB), manteniendo un WER de 1,34% en LibriSpeech test-clean incluso en la cuantizacion mas agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NLE (Non-autoregressive LLM-based Editing): encoder Conformer + proyector MLP con atencion + LLM Granite-4.0-1b como editor bidireccional |
| Parametros totales | 2.254.656.316 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en, fr, de, es, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NLE (Non-autoregressive LLM-based Editing). Comparte el encoder de audio Conformer con la familia autorregresiva Granite-Speech, pero lo combina con un proyector personalizado MLP con atencion y con el LLM Granite-4.0-1b utilizado como editor bidireccional (mascara causal desactivada). El proceso es el siguiente: una unica pasada hacia adelante produce logits sobre la transcripcion completa, y la decodificacion CTC genera el texto final. No existe bucle token a token, lo que elimina la latencia secuencial tipica de los modelos autorregresivos.

La model card no proporciona detalles sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica principal es precisamente la formulacion NAR: el modelo edita una hipotesis CTC inicial en lugar de generarla desde cero, lo que reduce el coste computacional de inferencia manteniendo la precision. El modelo base fue portado desde el commit 99a4df9 de IBM (fijado el 2026-05-24) y validado contra la referencia de Transformers en el commit c53af2c de transcribe.cpp.

## Capacidades

- Transcripcion de voz a texto (ASR) offline en una sola pasada no autorregresiva.
- Soporte multilingue para ingles, frances, aleman, espanol y portugues.
- Deteccion automatica de idioma (lang_detect: true).
- Entrada de audio: WAV mono a 16 kHz.
- Decodificacion CTC sobre logits de transcripcion completa.
- No soporta traduccion (translate: false).
- No soporta streaming (streaming: false).
- No genera timestamps (timestamps: none).
- No permite seleccion explicita de idioma (explicit_language_selection: false).

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo procesa audio de 16 kHz mono y devuelve la transcripcion en una sola pasada, lo que lo hace adecuado para procesar lotes de grabaciones sin la latencia de un decodificador autorregresivo.
- Subtitulado offline de contenido audiovisual en cinco idiomas: con un WER de 4,08% en FLEURS espanol y 5,33% en FLEURS ingles, es viable para generar subtitulos en postproduccion donde no se requiere tiempo real.
- Asistentes de voz locales en dispositivos de consumo: la cuantizacion Q4_K_M ocupa 1,56 GB y mantiene un WER de 1,34% en LibriSpeech test-clean, por lo que cabe en GPUs de gama media y en CPU.
- Transcripcion de llamadas de atencion al cliente: el soporte para espanol, portugues, frances, aleman e ingles permite procesar conversaciones multilingues en centros de contacto sin depender de servicios en la nube.
- Investigacion en ASR: la naturaleza NAR del modelo y su implementacion en transcribe.cpp lo convierten en una referencia reproducible para comparar latencia y precision frente a modelos autorregresivos.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en entornos sin conectividad, gracias a la inferencia local con CPU (RTF de 5,2 en M4 y 2,15 en Ryzen 4750U).
- Procesamiento por lotes en servidores sin GPU: el modelo funciona en CPU con un rendimiento razonable (RTF 2,15 en Ryzen 4750U con Vulkan 4,0), lo que permite desplegarlo en infraestructura convencional.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LibriSpeech test-clean (BF16) | WER | 1,29% |
| LibriSpeech test-clean (F16) | WER | 1,29% |
| LibriSpeech test-clean (Q8_0) | WER | 1,29% |
| LibriSpeech test-clean (Q6_K) | WER | 1,29% |
| LibriSpeech test-clean (Q5_K_M) | WER | 1,28% |
| LibriSpeech test-clean (Q4_K_M) | WER | 1,34% |
| FLEURS aleman (Q8_0) | WER | 6,07% |
| FLEURS ingles (Q8_0) | WER | 5,33% |
| FLEURS espanol (Q8_0) | WER | 4,08% |
| FLEURS frances (Q8_0) | WER | 6,76% |
| FLEURS portugues (Q8_0) | WER | 5,57% |

Rendimiento de inferencia (RTF, menor es mejor):

| Hardware | Backend | RTF |
|---|---|---|
| Apple M4 | CPU | 5,2 |
| Apple M4 | Metal | 19,33 |
| Apple M4 (max) | CPU | 6,81 |
| Apple M4 (max) | Metal | 74,78 |
| Ryzen 4750U | CPU | 2,15 |
| Ryzen 4750U | Vulkan | 4,0 |

Los resultados de LibriSpeech se midieron sobre el split completo test-clean (2.620 utterances), batch size 1, sin timestamps. El normalizador de texto empleado es el `EnglishTextNormalizer` de Whisper, el mismo que usa Open ASR Leaderboard. La referencia BF16 con Transformers en MPS dio 1,28%, coincidiendo con el 1,29% de la model card original dentro del ruido de muestreo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para Q8_0, 2 GB para Q6_K, 1,8 GB para Q5_K_M y 1,6 GB para Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 3 GB de VRAM para las cuantizaciones mas pequenas; A100, H100 o RTX 4090 para BF16/F16.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, etc.) usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: transcribe.cpp (unica libreria soportada oficialmente para estos GGUF); el modelo base puede ejecutarse con Transformers.
- Latencia y throughput: RTF de 2,15 en CPU Ryzen 4750U y 5,2 en CPU M4; con aceleracion Metal en M4 el RTF sube a 19,33 (valor mayor indica menor velocidad relativa en esta metrica). En M4 max con Metal alcanza 74,78.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | WER LibriSpeech test-clean |
|---|---|---|---|---|---|
| Granite-Speech-4.1-2B-NAR (este) | 2,25B | en, fr, de, es, pt | Apache-2.0 | GGUF, safetensors | 1,29% (BF16) |
| Whisper large-v3 | no disponible | multilingue | MIT | safetensors, GGUF | no disponible en la informacion |
| Granite-Speech AR (familia) | no disponible | no disponible | Apache-2.0 | safetensors | no disponible en la informacion |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la informacion proporcionada. La comparativa se limita a la licencia y el formato; para Whisper y la variante autorregresiva de Granite-Speech no se han publicado resultados de WER en la informacion disponible.

## Limitaciones y advertencias

- No soporta traduccion: solo transcribe en el idioma detectado, no traduce entre idiomas.
- No soporta streaming: requiere el audio completo antes de procesar.
- No genera timestamps: no es posible alinear la transcripcion con marcas temporales.
- No permite seleccion explicita de idioma: la deteccion es automatica, lo que puede fallar en audios con cambios de idioma o ruido.
- Entrada restringida a WAV mono a 16 kHz; es necesario convertir otros formatos previamente con ffmpeg.
- Riesgo de alucinacion en audio con ruido, musica o habla solapada, comun en modelos ASR.
- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse presumiblemente con datos mayoritarios de ciertos registros, puede tener peor rendimiento en acentos no representados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar el NOTICE del repositorio y la model card original de IBM para terminos adicionales.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-08; es una conversion reciente sin validacion comunitaria amplia.
- La implementacion depende de transcribe.cpp; no hay soporte oficial en otras librerias para estos GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/granite-speech-4.1-2b-nar-gguf
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-speech-4.1-2b-nar
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Documentacion del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/granite-speech-4.1-2b-nar.md
- Commit del modelo base: https://huggingface.co/ibm-granite/granite-speech-4.1-2b-nar/commit/99a4df9
- Commit de validacion en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/c53af2c
- Licencia: https://huggingface.co/handy-computer/granite-speech-4.1-2b-nar-gguf/blob/main/LICENSE
- NOTICE: https://huggingface.co/handy-computer/granite-speech-4.1-2b-nar-gguf/blob/main/NOTICE
