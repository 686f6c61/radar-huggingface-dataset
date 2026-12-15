# editrig/whisper

## Resumen

`editrig/whisper` es un repositorio de Hugging Face que redistribuye dos conversiones a formato ggml del modelo Whisper de OpenAI, empaquetadas para su uso con whisper.cpp. El autor, Editrig (editrig.app), no ha entrenado ni modificado los pesos: se trata de copias sin cambios de archivos del repositorio `ggerganov/whisper.cpp` en la revisión `5359861c739e955e79d9a303bcbc70fb988958b1`, publicadas para que su aplicación de subtitulado y entrada de voz pueda descargarlas de forma reproducible.

El repositorio contiene dos variantes: `ggml-base.bin` (Whisper Base multilingüe, unos 148 MB) y `ggml-large-v3-turbo-q5_0.bin` (Whisper Large v3 Turbo multilingüe cuantizado en q5_0, unos 574 MB). La relevancia de este repo es logística más que técnica: fija versiones concretas con hashes SHA-256 verificables y licencia MIT, lo que facilita la integración en pipelines de reconocimiento automático del habla (ASR) sin depender de descargas externas.

No es un modelo nuevo ni un fine-tuning: es un espejo versionado de pesos Whisper en formato ggml, orientado a inferencia local con whisper.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) en formato ggml para whisper.cpp |
| Parametros totales | No disponible de forma explícita; según variante: Whisper Base (~74 M) y Whisper Large v3 Turbo (~809 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | Base sin cuantizar (ggml) y Large v3 Turbo en q5_0 |
| Idiomas soportados | Multilingüe (sin listado explícito en la información disponible) |
| Licencia | MIT (pesos: OpenAI, MIT; conversiones ggml: whisper.cpp, MIT) |
| Formato de pesos | ggml (`.bin`) |
| Libreria | whisper.cpp |
| Tamano del repo | 0.7 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

Los archivos son conversiones a ggml de los modelos Whisper de OpenAI: un encoder-decoder transformer diseñado para reconocimiento automático del habla, con entrada de audio muestreada a 16 kHz y procesamiento en ventanas de 30 segundos. La variante `base` corresponde al modelo Whisper Base multilingüe y la variante `large-v3-turbo` a Whisper Large v3 Turbo multilingüe, una versión destilada del decoder que reduce el número de capas para acelerar la inferencia.

No hay entrenamiento adicional ni ajuste por parte de Editrig: el autor indica explícitamente que los archivos son copias sin cambios de `ggerganov/whisper.cpp@5359861c739e955e79d9a303bcbc70fb988958b1`. La única transformación respecto a los pesos originales de OpenAI es la conversión a ggml y, en el caso de `large-v3-turbo`, la cuantización q5_0 (5 bits con cuantización de punto cero).

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en modo multilingüe.
- Dos tamaños disponibles: Base (ligero, rápido) y Large v3 Turbo (mayor precisión con coste reducido frente a Large v3).
- Ejecución local con whisper.cpp, sin necesidad de GPU dedicada en las variantes pequeñas.
- Detección de idioma y transcripción multilingüe (según las capacidades estándar de Whisper; el repo no detalla lista de idiomas).
- Integración en aplicaciones de subtitulado y dictado por voz (caso de uso declarado por el autor).
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento extendido: no aplica a un modelo ASR.

## Casos de uso

- Subtitulado automático de vídeo en local: `ggml-large-v3-turbo-q5_0.bin` permite generar subtítulos multilingües con buena precisión ocupando menos de 600 MB en disco, adecuado para aplicaciones de escritorio.
- Dictado por voz en aplicaciones de productividad: `ggml-base.bin` (148 MB) ofrece transcripción rápida en CPU para entrada de texto por voz sin depender de servicios en la nube.
- Transcripción de reuniones y notas de voz: el modelo Large v3 Turbo maneja audio en ventanas de 30 s y puede encadenarse para grabaciones largas mediante whisper.cpp.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de un archivo de grabaciones para construir un índice de texto buscable.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos propios, con licencia MIT que permite uso comercial.
- Pipelines reproducibles en CI/CD: los hashes SHA-256 fijados permiten verificar la integridad de los pesos descargados en entornos automatizados.
- Prototipado de asistentes de voz: combinación con un LLM local para construir un asistente por voz completamente offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- `ggml-base.bin` (148 MB): inferencia viable en CPU; VRAM estimada por debajo de 1 GB si se usa GPU. Cabe en cualquier GPU consumer, incluida una GTX 1060 o superior.
- `ggml-large-v3-turbo-q5_0.bin` (574 MB): VRAM estimada de aproximadamente 1-2 GB en GPU; también ejecutable en CPU con mayor latencia. Cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: whisper.cpp (librería principal), con bindings para Python, Node, Rust y otros; también puede integrarse en servidores locales mediante las utilidades de whisper.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `editrig/whisper` (este repo) | Base (~74 M) y Large v3 Turbo (~809 M) | Ventanas de 30 s | MIT | Hugging Face, formato ggml | Copia versionada de whisper.cpp |
| `ggerganov/whisper.cpp` | Mismas variantes | Ventanas de 30 s | MIT | GitHub | Origen de los archivos; incluye más cuantizaciones y scripts de conversión |
| `openai/whisper-large-v3-turbo` | ~809 M | Ventanas de 30 s | MIT | Hugging Face, formato PyTorch/safetensors | Pesos originales; requiere transformers o faster-whisper |
| `Systran/faster-whisper-large-v3` | ~809 M | Ventanas de 30 s | MIT | Hugging Face, formato CTranslate2 | Optimizado para GPU con mayor throughput |

La diferencia principal de `editrig/whisper` frente a las alternativas es la fijación de versión y los hashes verificables; en capacidades es equivalente a whisper.cpp.

## Limitaciones y advertencias

- No es un modelo propio de Editrig: cualquier limitación de Whisper (alucinaciones en silencios o audio con ruido, errores en acentos poco representados, dependencia de ventanas de 30 s) aplica igualmente.
- No se ha publicado información sobre idiomas soportados ni evaluación de calidad en este repositorio concreto.
- La cuantización q5_0 de Large v3 Turbo introduce una pérdida de precisión menor frente a los pesos originales en float16; para usos sensibles conviene validar la tasa de error de palabras (WER).
- El repositorio no incluye scripts de conversión ni documentación de uso más allá de la tabla de archivos; hay que consultar whisper.cpp para instrucciones.
- Aunque la licencia es MIT, conviene conservar los avisos de copyright de OpenAI y whisper.cpp al redistribuir los archivos.
- No hay garantía de mantenimiento: el repositorio tiene 0 descargas y 0 likes, y no se indica política de actualizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/editrig/whisper
- Origen de los archivos: https://github.com/ggerganov/whisper.cpp (revisión `5359861c739e955e79d9a303bcbc70fb988958b1`)
- Pesos originales de Whisper (OpenAI): https://huggingface.co/openai/whisper-large-v3-turbo
- Aplicación del autor: https://editrig.app
