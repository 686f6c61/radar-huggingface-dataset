# ghostwriter-app/Qwen3-ASR-0.6B-gguf

## Resumen

Qwen3-ASR-0.6B-gguf es la conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) Qwen3-ASR-0.6B, desarrollado originalmente por el equipo Qwen de Alibaba. Esta versión la publica el usuario ghostwriter-app y está pensada para ejecutarse con transcribe.cpp, una implementación en C++ orientada a inferencia local eficiente. El modelo resuelve el problema de la transcripción multilingüe offline: recibe audio WAV mono a 16 kHz y produce la transcripción en el idioma detectado automáticamente entre 30 idiomas.

Arquitectónicamente combina un codificador de audio bidireccional de 18 capas con un modelo de lenguaje causal Qwen3 de 28 capas, mediante inyección de tokens de audio en una secuencia fusionada audio+texto, sin atención cruzada. Cuenta con 782.452.240 parámetros totales, lo que lo sitúa en la categoría de modelos ligeros aptos para hardware de consumo.

Su relevancia actual radica en que ofrece transcripción multilingüe de calidad razonable (WER del 2,12 % en LibriSpeech test-clean en inglés) en un paquete de menos de 1 GB en cuantización Q8_0, ejecutable en CPU y GPU de consumo mediante transcribe.cpp. La licencia Apache-2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio bidireccional de 18 capas + LM causal Qwen3 de 28 capas con inyección de tokens de audio (sin atención cruzada) |
| Parametros totales | 782.452.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 30: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, ro, hu, mk |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Libreria de inferencia | transcribe.cpp |
| Entrada de audio | WAV mono a 16 kHz |
| Deteccion de idioma | Sí (automática) |
| Timestamps | No soportados |
| Streaming | No soportado |
| Traducción | No soportada |

## Arquitectura y entrenamiento

El modelo sigue un diseño de fusión audio-texto: un codificador de audio bidireccional de 18 capas procesa la señal acústica y proyecta sus representaciones como tokens de audio que se inyectan directamente en la secuencia de entrada del modelo de lenguaje causal Qwen3 de 28 capas. No emplea atención cruzada, sino una secuencia fusionada única. Esta arquitectura se apoya en la capacidad de comprensión de audio del modelo fundacional Qwen3-Omni, según indica la model card original.

Los detalles sobre el volumen de datos de entrenamiento, la composición del corpus o el uso de RLHF/DPO no están disponibles en la información proporcionada. La model card original menciona que el modelo se apoya en datos de habla a gran escala, pero no cuantifica tokens ni composición. La conversión GGUF se realizó desde el commit 5eb1441 del modelo original (fijado el 2026-04-19) y se validó contra la referencia qwen_asr 0.0.6 en el commit 3f61df7 de transcribe.cpp el 2026-04-20.

## Capacidades

- Reconocimiento automático del habla multilingüe en 30 idiomas, con detección automática del idioma del audio.
- Transcripción en el mismo idioma detectado (no traduce).
- Manejo de variedades dialectales como cantonés (yue) y chino mandarín (zh).
- Idiomas con sistema de escritura no latino: árabe, coreano, japonés, tailandés, hindi, ruso, griego, farsi, entre otros.
- Detección de idioma integrada (lang_detect: true).
- Procesamiento offline: no requiere conexión a servicios externos.
- No soporta streaming, timestamps ni traducción.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; es un modelo puramente ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo procesa archivos WAV mono a 16 kHz y genera la transcripción en el idioma detectado, adecuado para herramientas de productividad que necesitan funcionar sin conexión y con latencia baja en hardware de consumo.
- Subtitulado automático de contenido audiovisual: para vídeos en cualquiera de los 30 idiomas soportados, se extrae el audio, se convierte a WAV 16 kHz mono con ffmpeg y se transcribe; la ausencia de timestamps obliga a un post-procesado de alineación si se requieren subtítulos sincronizados.
- Transcripción en centros de contacto: con 782 millones de parámetros y cuantización Q4_K_M de 590 MB, puede desplegarse en servidores modestos o incluso en estaciones de trabajo para transcribir llamadas grabadas en múltiples idiomas sin enviar datos a la nube.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones de conferencias, clases o eventos en tiempo no real (procesamiento por lotes), con cobertura de idiomas europeos y asiáticos.
- Análisis de entrevistas de investigación: investigadores que trabajan con corpus multilingües pueden transcribir entrevistas en español, francés, alemán, portugués, etc., con un único modelo y sin depender de APIs externas.
- Integración en aplicaciones de escritorio y móviles: al ejecutarse con transcribe.cpp en CPU (RTF 18,66 en M4 Max) y con aceleración Metal (RTF 69,26) o Vulkan (RTF 9,71 en Ryzen 4750U), es viable en aplicaciones nativas que requieran transcripción local.
- Archivado y búsqueda de audio histórico: transcripción por lotes de archivos de audio en 30 idiomas para hacerlos buscables, con la ventaja de la licencia Apache-2.0 para uso comercial sin restricciones.

## Benchmarks y rendimiento

Resultados de WER (word error rate) y CER (character error rate) publicados en la model card, medidos con cuantización Q8_0 salvo donde se indica:

| Benchmark | Metrica | Resultado |
|---|---|---|
| LibriSpeech test-clean (BF16) | WER | 2,12 % |
| LibriSpeech test-clean (F16) | WER | 2,12 % |
| LibriSpeech test-clean (Q8_0) | WER | 2,11 % |
| LibriSpeech test-clean (Q6_K) | WER | 2,11 % |
| LibriSpeech test-clean (Q5_K_M) | WER | 2,21 % |
| LibriSpeech test-clean (Q4_K_M) | WER | 2,26 % |
| FLEURS en | WER | 4,23 % |
| FLEURS es | WER | 4,88 % |
| FLEURS it | WER | 5,19 % |
| FLEURS pt | WER | 6,57 % |
| FLEURS de | WER | 6,80 % |
| FLEURS fr | WER | 7,76 % |
| FLEURS id | WER | 8,49 % |
| FLEURS vi | WER | 9,32 % |
| FLEURS ru | WER | 10,30 % |
| FLEURS hi | WER | 12,68 % |
| FLEURS nl | WER | 13,90 % |
| FLEURS tr | WER | 16,74 % |
| FLEURS ms | WER | 17,18 % |
| FLEURS ar | WER | 24,51 % |
| FLEURS pl | WER | 25,06 % |
| FLEURS mk | WER | 35,09 % |
| FLEURS fil | WER | 35,43 % |
| FLEURS sv | WER | 35,72 % |
| FLEURS da | WER | 36,07 % |
| FLEURS ro | WER | 40,65 % |
| FLEURS cs | WER | 44,50 % |
| FLEURS fi | WER | 46,49 % |
| FLEURS el | WER | 49,12 % |
| FLEURS fa | WER | 50,30 % |
| FLEURS hu | WER | 56,24 % |
| FLEURS zh | CER | 7,57 % |
| FLEURS ja | CER | 8,61 % |
| FLEURS ko | CER | 5,82 % |
| FLEURS th | CER | 8,81 % |
| FLEURS yue | CER | 7,91 % |

Rendimiento de velocidad (RTF, real-time factor; mayor es mejor):

| Plataforma | Aceleración | RTF |
|---|---|---|
| Apple M4 Max | CPU | 18,66 |
| Apple M4 Max | Metal | 69,26 |
| AMD Ryzen 4750U | CPU | 5,29 |
| AMD Ryzen 4750U | Vulkan | 9,71 |

Los resultados de LibriSpeech se midieron con normalizador de texto estilo Whisper y jiwer 3.x sobre las 2.620 utterances del split test-clean, batch size 1. BF16, F16, Q8_0 y Q6_K están dentro del intervalo de confianza bootstrap entre sí; Q5_K_M y Q4_K_M muestran una regresión pequeña pero real atribuida al embedding de tokens y cabeza atados.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~590 MB (Q4_K_M) hasta ~1,58 GB (F16/BF16); Q8_0 ocupa 850 MB y Q6_K 690 MB.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o Vulkan (AMD, Intel) para aceleración; en el Ryzen 4750U con Vulkan se alcanza RTF 9,71 frente a 5,29 en CPU.
- Cabe en cualquier GPU de consumo: con menos de 2 GB en todas las cuantizaciones, funciona en tarjetas integradas y en GPUs de gama baja.
- Opciones de despliegue: transcribe.cpp (librería principal, con CLI `transcribe-cli`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: RTF de 18,66 (CPU M4 Max), 69,26 (Metal M4 Max), 5,29 (CPU Ryzen 4750U) y 9,71 (Vulkan Ryzen 4750U); un RTF superior a 1 indica procesamiento más rápido que tiempo real.
- Requiere audio de entrada en WAV mono a 16 kHz; para otros formatos es necesario convertir con ffmpeg.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B (este, GGUF) | 782 M | 30 | Apache-2.0 | GGUF | Detección de idioma, sin timestamps ni streaming |
| Qwen3-ASR-1.7B | No disponible en la información | 52 (según model card upstream) | Apache-2.0 | No disponible | Versión mayor de la misma familia; la model card original lo describe como state-of-the-art |
| Whisper (variantes de OpenAI) | No disponible en la información | No disponible | No disponible | No disponible | Referencia habitual en ASR; no se aportan datos comparativos en la información |

No se dispone de datos de benchmarks comparativos directos con otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- No soporta streaming: el procesamiento es offline por archivo completo, lo que impide su uso en transcripción en tiempo real.
- No genera timestamps: no es adecuado para subtitulado sincronizado sin un post-procesado de alineación.
- No traduce: transcribe en el idioma detectado, no genera traducciones.
- Calidad muy desigual entre idiomas: el WER en FLEURS varía desde 4,23 % (inglés) hasta 56,24 % (húngaro), pasando por 44,50 % (checo) o 49,12 % (griego); los idiomas con escritura no latina se miden en CER y oscilan entre 5,82 % (coreano) y 8,81 % (tailandés).
- Riesgo de alucinación en pasajes de audio con ruido, silencios largos o habla solapada; no se documentan mecanismos específicos de mitigación.
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado con datos a gran escala, es previsible que herede sesgos acústicos y dialectales del corpus.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar el NOTICE y la model card original para condiciones de atribución.
- Solo acepta WAV mono a 16 kHz; requiere preprocesado para otros formatos.
- Dependencia de transcribe.cpp: no se documenta compatibilidad con otros runners (llama.cpp, vLLM), lo que limita las opciones de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/Qwen3-ASR-0.6B-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B/commit/5eb1441
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/3f61df7
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/qwen3-asr-0.6b.md
- Conversión GGUF de referencia (handy-computer): https://huggingface.co/handy-computer/Qwen3-ASR-0.6B-gguf
- Paper (arXiv): https://arxiv.org/abs/2601.21337
