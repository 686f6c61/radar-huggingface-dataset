# ArifiLabs/Cohere-Transcribe-2.0-GGUF

## Resumen

Cohere Transcribe 2.0 (GGUF) es una cuantización en formato GGUF del modelo de reconocimiento automático de voz CohereLabs/cohere-transcribe-2.0, publicada por ArifiLabs para su motor nativo llama-voice.cpp. El modelo original lo desarrolla Cohere Labs y esta orientado a transcripción de audio multilingüe con marcas de tiempo a nivel de palabra y diarización de hablantes. Esta build GGUF elimina la dependencia de Python y PyTorch, permitiendo ejecutar la inferencia en C++20 sobre ggml en CPU (AVX2/AVX-512), Vulkan, Metal o CUDA.

El modelo cuenta con aproximadamente 2.147 millones de parámetros (2,147 mil millones) y cubre 14 idiomas: inglés, francés, alemán, italiano, español, portugués, griego, neerlandés, polaco, árabe, vietnamita, chino, japonés y coreano. El repositorio incluye una única cuantización Q5_0 de 1,40 GiB, pensada para dictado de máxima precisión, reuniones y fusión de términos personalizados.

Su relevancia actual reside en ofrecer reconocimiento de voz de calidad cercana a la nube de forma totalmente local y privada, con coste de API cero, marcas de tiempo de 10 ms y la posibilidad de exportar subtítulos SRT/VTT/JSON etiquetados por hablante. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR; empaquetado en GGUF sobre ggml para llama-voice.cpp) |
| Parametros totales | 2.147.056.119 (2,147 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio en fragmentos; troceado automático más alla de 35 segundos) |
| Tipos de cuantizacion | Q5_0 (única incluida en este repo); existe una variante Nano Q4_K en otro repositorio |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, ar, vi, zh, ja, ko (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cohere-transcribe-2.0-q5_0.gguf, 1,40 GiB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0 en la documentación proporcionada. Se trata de un modelo de reconocimiento automático de voz (ASR/STT) con capacidad de alineación temporal a nivel de palabra (marcas de 10 ms) y de diarización de hablantes, esta última implementada en combinación con el modelo WeSpeaker-ResNet34-LM-GGUF. Esta build concreta es una cuantización Q5_0 realizada con ggml, orientada a ejecución nativa en C++20 sin Python ni PyTorch.

Tampoco se especifican en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card sí destaca dos innovaciones de la build: el boosting de términos clave con ajuste fonético (custom keyterm boosting y phonetic snapping) para reconocer nombres propios y jerga técnica, y el troceado automático de grabaciones largas más alla de 35 segundos.

## Capacidades

- Transcripción de voz a texto (ASR/STT) en 14 idiomas.
- Marcas de tiempo a nivel de palabra con resolución de 10 ms.
- Diarización multi-hablante nativa en combinación con WeSpeaker-ResNet34-LM-GGUF.
- Exportación de transcripciones etiquetadas en formatos SRT, VTT y JSON.
- Boosting de términos clave personalizados y ajuste fonético para nombres propios, jerga técnica y dispositivos de domótica.
- Troceado automático de audio de varios minutos por encima de 35 segundos.
- Servidor local compatible con la API OpenAI (/v1/audio/transcriptions) y consola web de voz integrada.
- Ejecución nativa en C++20 sobre Vulkan, Metal, CUDA o CPU AVX2/AVX-512, sin Python ni PyTorch.

## Casos de uso

- Dictado de máxima precisión: transcripción local de notas de voz y documentos hablados con la cuantización Q5_0, adecuada para entornos donde la exactitud prima sobre el consumo de recursos.
- Actas de reuniones con diarización: combinado con WeSpeaker-ResNet34-LM-GGUF, genera transcripciones etiquetadas por hablante y exporta SRT/VTT/JSON para revisión posterior, con un rendimiento declarado de 37,3x en tiempo real.
- Generación de subtítulos para vídeo: la alineación de 10 ms por palabra permite producir subtítulos sincronizados listos para publicar en SRT o VTT.
- Asistentes de domótica 24/7: el boosting de términos clave y el ajuste fonético permiten reconocer nombres de dispositivos y comandos personalizados con una tasa de error de nombres del 3,4%.
- Transcripción de audio multilingüe: cubre 14 idiomas, útil para organizaciones con contenido en inglés, español, francés, alemán, árabe, chino, japonés, entre otros.
- Despliegue de servidor STT local compatible con OpenAI: el binario llama-voice-server expone /v1/audio/transcriptions, lo que facilita sustituir servicios en la nube manteniendo la privacidad y con coste de API cero.
- Procesamiento por lotes de grabaciones largas: el troceado automático más alla de 35 segundos permite transcribir entrevistas o podcasts sin preprocesado manual.

## Benchmarks y rendimiento

Los datos disponibles en la model card son métricas del autor (ArifiLabs), no benchmarks estandarizados de la comunidad:

| Metrica | Valor declarado |
|---|---|
| WER en uso de voz | 6,5 % |
| Tasa de error en nombres personalizados | 3,4 % |
| Resolución de marcas de tiempo | 10 ms |
| Rendimiento en tiempo real (con diarización) | 37,3x |
| Idiomas | 14 |

No se han publicado resultados de benchmarks estandarizados (como MMLU, HumanEval o GSM8K, no aplicables a un modelo ASR) en la información disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q5_0 ocupa 1,40 GiB, por lo que el modelo cabe holgadamente en GPUs de consumo; el consumo real de memoria depende del runtime y del audio procesado.
- GPU recomendadas: cualquier GPU compatible con Vulkan, Metal o CUDA; el motor soporta explícitamente AMD/NVIDIA y Apple Silicon.
- Cabe en GPU de consumo: sí, dado el tamano del archivo (1,40 GiB en Q5_0).
- Opciones de despliegue: llama-voice-cli y llama-voice-server de ArifiLabs/llama-voice.cpp (binarios nativos C++20); también existe una variante Nano Q4_K (273 MiB) para portátiles y asistentes 24/7.
- Latencia y throughput: 37,3x en tiempo real con diarización según el autor; la variante Nano alcanza 39,5x en tiempo real sobre CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 GGUF (Q5_0) | 2,147 mil millones | No disponible | 14 | Apache-2.0 | Runtime C++ nativo, diarización, marcas de 10 ms |
| Cohere Transcribe 2.0 Nano GGUF (Q4_K) | No disponible | No disponible | No disponible | Apache-2.0 | 273 MiB, 39,5x en tiempo real en CPU, orientado a portátiles |
| CohereLabs/cohere-transcribe-2.0 (original) | 2,147 mil millones | No disponible | 14 | Apache-2.0 | Modelo base sin cuantizar; requiere stack Python/PyTorch |

No se dispone de información sobre otros modelos ASR comparables en la documentación proporcionada; los datos de rendimiento de las alternativas no estan disponibles.

## Limitaciones y advertencias

- Las métricas de rendimiento (WER del 6,5 %, error de nombres del 3,4 %, 37,3x en tiempo real) proceden únicamente de la model card del autor y no han sido verificadas de forma independiente.
- Solo se incluye la cuantización Q5_0 en este repositorio; no hay variantes de menor precisión disponibles aquí (la Nano Q4_K esta en otro repositorio).
- El procesamiento de audio se realiza en fragmentos y requiere troceado automático por encima de 35 segundos; audios muy largos dependen de ese mecanismo.
- La diarización de hablantes requiere un modelo adicional (WeSpeaker-ResNet34-LM-GGUF); no esta integrada de forma autónoma en este GGUF.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación en la transcripción ni limitaciones específicas por idioma.
- El modelo esta pensado para el motor llama-voice.cpp; su uso con otros runtimes GGUF (llama.cpp, Ollama) no esta documentado en la información disponible.
- Licencia Apache-2.0, permisiva para uso comercial, pero conviene revisar los términos del modelo base CohereLabs/cohere-transcribe-2.0.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Motor llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Modelo de diarización WeSpeaker: https://huggingface.co/ArifiLabs/WeSpeaker-ResNet34-LM-GGUF
- Variante Nano: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF
- Bundle domótica todo en uno: https://huggingface.co/ArifiLabs/llama-voice-gguf
- Perfil del autor en Hugging Face: https://huggingface.co/ArifiLabs
