# azaeldrm/siren-models

## Resumen

Siren models es un repositorio de modelos empaquetados para **siren**, un motor de texto a voz (TTS) que se ejecuta íntegramente en dispositivos Android. Lo publica el usuario azaeldrm y agrupa dos modelos compactos en formato GGUF: una variante inglesa de Kokoro 82M (con 28 voces de inglés estadounidense y británico a 24 kHz) y Soprano 1.1 80M (una sola voz de inglés estadounidense a 32 kHz). El repositorio suma 84.897.720 parámetros de pesos completos y ocupa 0,4 GB.

No es un lanzamiento generalista: el autor lo describe explícitamente como un reempaquetado independiente destinado a la app siren, no afiliado ni respaldado por los autores originales (hexgrad y ekwek). Se mantienen los valores de los pesos y se añaden léxicos y modelos de fonemización para resolver la conversión de texto a fonemas en local.

Su relevancia radica en que demuestra cómo dos modelos TTS de menos de 90 M de parámetros, con decodificación WAV a 24/32 kHz, pueden caber en memoria de un móvil y ejecutarse sin conexión. Los tags incluyen `on-device`, `android`, `endpoints_compatible` y `gguf`, lo que apunta a integración mediante herramientas del ecosistema GGML/llama.cpp.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se detalla en la model card; los modelos base Kokoro y Soprano son TTS neuronales de pequeño tamaño) |
| Parametros totales | 84.897.720 (metadatos del Hub); Kokoro 82M y Soprano 1.1 80M |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (Kokoro), Q8_0 y F16 mmproj (Soprano); no se listan otras cuantizaciones |
| Idiomas soportados | Inglés (en-US y en-GB en Kokoro; en-US en Soprano) |
| Licencia | Apache-2.0-and-MIT (texto completo en LICENSES.md) |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni los datos de entrenamiento de los modelos base; solo indica el origen y las modificaciones aplicadas en el reempaquetado. En el caso de Kokoro 82M se fusionaron dos ficheros GGUF upstream en uno, se redujeron los metadatos y se conservaron únicamente las 28 voces inglesas; los valores de los pesos no cambiaron. Los léxicos (`lexicon_full.json`) y los modelos de fonemización (`phonemizer_*.bin`, Protophone de software-mansion-labs/Phonemis v0.4.0) son copias sin modificar.

Soprano 1.1 80M se incluye tal cual: los dos ficheros son copias sin modificar de la conversión GGUF de ggml-org (`Soprano-1.1-80M-Q8_0.gguf` y el proyector `mmproj-Soprano-1.1-80M-F16.gguf`). No hay datos de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en la información disponible.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto.
- Kokoro 82M: 28 voces, con variantes de inglés de EE. UU. y Reino Unido, con salida a 24 kHz.
- Soprano 1.1 80M: una única voz de inglés estadounidense, con salida a 32 kHz.
- Fonemización y lexiconado integrados para inglés (en-US y en-GB) mediante modelos Protophone y léxicos de Misaki.
- Ejecución en el dispositivo (`on-device`) sin necesidad de servidor, orientada a Android.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el formato GGUF.
- No se documentan capacidades de tool calling, agentes, visión o audio de entrada.

## Casos de uso

- Lectura en voz alta de notificaciones y mensajes en Android: Kokoro 82M permite elegir entre voces en-US y en-GB para adaptar la locución al usuario, con salida a 24 kHz directamente en el dispositivo.
- Accesibilidad para personas con discapacidad visual: lectura de pantallas y contenido de aplicaciones sin conexión, aprovechando que los modelos ocupan menos de 0,4 GB en total.
- Asistentes de voz sin conexión: Soprano 1.1 80M, con una sola voz y salida a 32 kHz, encaja en escenarios donde se prioriza la calidad de la señal por encima de la variedad de voces.
- Narración de contenido breve (artículos, subtítulos, avisos): la fonemización local con léxicos en-US/en-GB reduce errores de pronunciación de palabras frecuentes sin depender de servicios en la nube.
- Sistemas embebidos y dispositivos con recursos limitados: los pesos en GGUF (F16/Q8_0) permiten integrarlos en pipelines basados en GGML.
- Pruebas y evaluación de motores TTS en desarrollo: el repositorio sirve como referencia reproducible con ficheros acompañados de `SHA256SUMS.txt` y `NOTICE` para verificación e integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de fichero, Kokoro 82M en F16 ocupa unos 218 MB y Soprano 1.1 80M en Q8_0 unos 85 MB, más 61 MB del proyector F16. El conjunto completo ronda los 0,4 GB del repositorio.
- GPU recomendadas: no disponible.
- Caben en GPU de consumo (los pesos suman menos de 0,4 GB); el destino principal declarado es Android on-device, no GPU de escritorio.
- Opciones de despliegue: formato GGUF compatible con el ecosistema GGML/llama.cpp; la model card no menciona vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| Siren models (Kokoro 82M + Soprano 1.1 80M) | 84.897.720 en total | Inglés (en-US, en-GB) | 24 kHz / 32 kHz | Apache-2.0-and-MIT | Reempaquetado GGUF para Android |
| hexgrad/Kokoro-82M | 82M | Inglés y otros (no detallado) | 24 kHz | Apache-2.0 (según la model card) | Modelo base upstream |
| ekwek/Soprano-1.1-80M | 80M | Inglés (en-US) | 32 kHz | Apache-2.0 (según la model card) | Modelo base upstream |
| Otras alternativas TTS de pequeño tamaño | No disponible | No disponible | No disponible | No disponible | No hay datos en la información disponible |

## Limitaciones y advertencias

- El repositorio se declara como reempaquetado para la app siren y no como lanzamiento de propósito general; el autor no está afiliado ni respaldado por hexgrad ni ekwek.
- Soporte lingüístico restringido al inglés (en-US y en-GB); no se documentan otros idiomas.
- Soprano 1.1 80M solo ofrece una voz; la variedad de voces (28) está únicamente en Kokoro.
- No hay información sobre sesgos, alucinaciones, latencia o calidad subjetiva de la voz.
- La licencia combinada Apache-2.0-and-MIT exige revisar `LICENSES.md` y `NOTICE` antes de redistribuir; las obligaciones de atribución aplican a léxicos y modelos de fonemización.
- No se documentan benchmarks ni validaciones de calidad frente a los modelos upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/azaeldrm/siren-models
- Modelo base Kokoro: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo base Soprano 1.1: https://huggingface.co/ekwek/Soprano-1.1-80M
- Licencias combinadas: https://huggingface.co/azaeldrm/siren-models/blob/main/LICENSES.md
- Conversión GGUF de Kokoro: ggml-org/Kokoro-82M-GGUF (commit `ed4a98eab163`)
- Conversión GGUF de Soprano: ggml-org/Soprano-1.1-80M-GGUF (commit `29f9f7b18710`)
- Léxicos: hexgrad/misaki, vía software-mansion-labs/Phonemis v0.4.0
- Modelos de fonemización: software-mansion-labs/Phonemis v0.4.0 (Protophone)
- Ficheros de verificación: `SHA256SUMS.txt` y `NOTICE` en el repositorio
