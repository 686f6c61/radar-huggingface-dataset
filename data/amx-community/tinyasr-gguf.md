# amx-community/TinyASR-GGUF

## Resumen

TinyASR-GGUF es la conversión a formato GGUF del modelo de reconocimiento automático del habla TinyASR (variante en-ru-uk) de TelegramMessenger, publicada por la comunidad amx-community para su uso con la librería audio.cpp. El modelo resuelve transcripción offline de audio a texto con puntuación en inglés, ruso y ucraniano, con un tamaño muy reducido (63,6 millones de parámetros, 42,7 MB en cuantización Q4_0) que permite ejecutarlo íntegramente en CPU.

La relevancia de esta conversión radica en que habilita un pipeline de ASR local, sin dependencias de servicios en la nube, sobre hardware modesto. El modelo base emplea una arquitectura zipformer con cabeza transducer, un diseño típico de reconocedores eficientes, y los archivos GGUF incluyen además los pesos de Silero VAD para detección de actividad vocal.

Conviene señalar que se trata de un trabajo en curso: el soporte en audio.cpp es un pull request en borrador (número 1886) que aún no está en ninguna release, y los archivos pueden reemplazarse si la especificación del modelo cambia durante la revisión. Solo se ha probado en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer con cabeza transducer (reconocedor ASR) |
| Parametros totales | 63.564.959 (63,6 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de audio offline; no se especifica ventana de contexto de texto) |
| Tipos de cuantizacion | Q4_0, Q8_0, F16, F32 |
| Idiomas soportados | en, ru, uk |
| Licencia | GPL-3.0 (los pesos de Silero VAD incluidos son MIT) |
| Formato de pesos | GGUF (librería audio.cpp); el checkpoint original es float32 y el modelo publicado usa un contenedor .tzf.gz |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura zipformer con cabeza de tipo transducer, una familia de reconocedores de voz diseñada para reducir el coste computacional frente a transformers estándar mediante downsamples progresivos en la secuencia de entrada. La variante convertida corresponde al modelo en-ru-uk de TinyASR, entrenado por TelegramMessenger para reconocimiento de voz offline con puntuación.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO o algún tipo de ajuste posterior. La conversión realizada por amx-community es puramente de contenedor y tipo de almacenamiento de los tensores: no modifica el entrenamiento. Los archivos GGUF incluyen adicionalmente los pesos de Silero VAD publicados con TinyASR, y el proceso de conversión es reproducible con el script `tools/gguf/tinyasr_convert.py` del repositorio de audio.cpp (rama pr/tinyasr). Los archivos incorporan metadatos con la licencia, la revisión del código fuente (7a22af6) y los hashes de origen.

## Capacidades

- Reconocimiento automático del habla offline en inglés, ruso y ucraniano, con salida de texto puntuado.
- Detección de actividad vocal mediante Silero VAD, cuyos pesos van embebidos en cada archivo GGUF.
- Ejecución en CPU sin GPU, con backend `optimized_v1` disponible en x86-64 con GCC o Clang para mayor velocidad.
- Soporte de decodificación con haz (los resultados de precisión publicados usan 4 beams).
- No soporta tool calling, agentes, visión ni razonamiento multi-paso: es un modelo especializado exclusivamente en ASR.
- El idioma debe indicarse explícitamente en cada inferencia (`en`, `ru` o `uk`); no hay detección automática de idioma documentada.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo procesa audio en CPU con un consumo de memoria inferior a 100 MB en Q4_0, lo que permite integrarlo en aplicaciones de escritorio o servidores sin GPU para transcribir grabaciones en inglés, ruso o ucraniano con puntuación automática.
- Subtitulado offline de contenido en ruso y ucraniano: al no requerir conexión a servicios externos, encaja en flujos donde el audio no puede salir del entorno local por requisitos de privacidad o cumplimiento.
- Preprocesado de audio para pipelines de datos: combinado con el VAD incluido, puede segmentar y transcribir grandes volúmenes de grabaciones antes de pasarlas a modelos de lenguaje o sistemas de búsqueda.
- Aplicaciones de accesibilidad en dispositivos modestos: con 42,7 MB en Q4_0 cabe en equipos de gama baja y permite dictado o transcripción en tiempo casi real en CPU multinúcleo.
- Integración en herramientas de línea de comandos: el binario `audiocpp_cli` permite invocar la transcripción desde scripts y automatizaciones sin infraestructura adicional.
- Evaluación comparativa de cuantizaciones: al ofrecer Q4_0, Q8_0, F16 y F32 del mismo modelo, sirve para medir el impacto de la cuantización en WER y latencia en un entorno controlado.

## Benchmarks y rendimiento

Resultados de WER (en porcentaje) sobre los conjuntos de test de FLEURS, con 4 beams y normalización de texto de Whisper (con `ё` contado como `е`):

| Modelo | en (647 clips) | ru (775 clips) | uk (750 clips) |
|---|---:|---:|---:|
| TinyASR recognizer publicado | 7,54 | 5,89 | 6,64 |
| audio.cpp, `q4_0` | 7,42 | 5,95 | 6,65 |

Los intervalos de confianza del 95 % de la diferencia incluyen el cero en los tres idiomas, es decir, no hay diferencia estadísticamente significativa entre la versión publicada y la conversión Q4_0. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo es exclusivamente de ASR.

## Requisitos de hardware

- VRAM: no requiere GPU. En CPU, el consumo de memoria viene determinado por el archivo: 42,7 MB (Q4_0), 71,8 MB (Q8_0), 129,8 MB (F16) y 254,4 MB (F32), más el audio y los buffers de inferencia.
- GPU recomendadas: no aplica; el autor solo ha probado en CPU y solicita resultados de CUDA, Vulkan y Metal en el pull request.
- Cabe en cualquier equipo consumer: incluso en Raspberry Pi y portátiles antiguos, al operar en CPU con menos de 100 MB en Q4_0.
- Opciones de despliegue: audio.cpp (rama `pr/tinyasr`), compilando con `-DAUDIOCPP_MODEL_SET=custom -DAUDIOCPP_MODELS=tinyasr` y usando el binario `audiocpp_cli`. No hay soporte documentado en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no se publican cifras concretas. El autor indica que Q8_0 es el archivo más rápido en un Xeon con AMX y backend `optimized_v1`, y que `optimized_v1` en x86-64 con GCC o Clang es más rápido que el backend por defecto con cambios mínimos de WER.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Contexto / formato | Notas |
|---|---|---|---|---|---|
| TinyASR-GGUF (este) | 63,6 M | en, ru, uk | GPL-3.0 | GGUF, audio.cpp | WER 7,42 / 5,95 / 6,65 en FLEURS (Q4_0); 42,7 MB en Q4_0 |
| TinyASR original (TelegramMessenger) | 63,6 M | en, ru, uk | GPL-3.0-or-later | float32, contenedor .tzf.gz | WER 7,54 / 5,89 / 6,64; referencia del modelo convertido |
| Whisper de OpenAI (tamaños comparables) | 39 M (tiny) a 244 M (base) | multilingüe (incluye en, ru, uk) | MIT | safetensors, GGUF vía terceros | No se dispone de cifras de WER comparables en la información proporcionada |
| Vosk / Kaldi (modelos pequeños) | no disponible | multilingüe | Apache 2.0 / MIT según modelo | formatos propios | No se dispone de cifras en la información proporcionada |

La comparativa con Whisper y Vosk se incluye como referencia de categoría (ASR offline de pequeño tamaño); no se han encontrado en la información proporcionada datos de WER que permitan una comparación numérica directa.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial es posible, pero impone obligaciones de copyleft sobre obras derivadas; los pesos de Silero VAD incluidos son MIT. Conviene revisar el impacto de la GPL-3.0 antes de integrarlo en productos propietarios.
- El soporte en audio.cpp es un pull request en borrador (número 1886) sin release: la API, el formato de archivo y los nombres pueden cambiar, y los archivos podrían reemplazarse si la especificación del modelo se modifica durante la revisión.
- Solo se ha probado en CPU; no hay validación publicada de comportamiento en CUDA, Vulkan ni Metal.
- El idioma debe indicarse manualmente en cada inferencia; no hay detección automática de idioma.
- Cobertura lingüística limitada a inglés, ruso y ucraniano; no se ha documentado rendimiento en otros idiomas.
- Es un modelo de ASR puro: no genera texto libre, no razona y no admite tool calling, agentes ni visión.
- Los WER publicados proceden de FLEURS con texto normalizado (con `ё` contado como `е`); los resultados en audio de dominio real, con ruido o acentos, pueden diferir.
- Conversión no oficial: no está realizada ni respaldada por los autores de TinyASR.
- Riesgo de errores en transcripción con puntuación automática, especialmente en nombres propios, cifras y términos técnicos; no hay datos publicados sobre este tipo de errores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/amx-community/TinyASR-GGUF
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Revisión del modelo base usada en la conversión: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- Librería audio.cpp: https://github.com/0xShug0/audio.cpp
- Pull request de soporte TinyASR en audio.cpp: https://github.com/0xShug0/audio.cpp/pull/1886
- Rama de conversión de amx-community: https://github.com/amx-community/audio.cpp/tree/pr/tinyasr
- Script de conversión: https://github.com/amx-community/audio.cpp/blob/pr/tinyasr/tools/gguf/tinyasr_convert.py
