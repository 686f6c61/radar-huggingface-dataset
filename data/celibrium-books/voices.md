# celibrium-books/voices

## Resumen

Celibrium Books voices es un repositorio de paquetes de voces offline (voice packs) que la aplicación Celibrium Books descarga bajo demanda para leer libros en voz alta en el móvil sin conexión a internet. No es un modelo entrenado por el autor del repositorio, sino una redistribución empaquetada de modelos TTS abiertos de terceros: Kokoro-82M v1.0 (inglés y español) y Vosk TTS Russian 0.9 multi (ruso), organizados en carpetas `<pack>/<version>/` con un `manifest.json` que lista cada fichero con su tamaño y su MD5 para que la aplicación verifique integridad antes de usar el paquete.

El paquete `kokoro/1` ocupa 367 MB e incluye Kokoro-82M v1.0 en precisión completa en formato sherpa-onnx, los léxicos ingleses y la parte de los datos de eSpeak NG que necesitan inglés y español (comprimida). El paquete `vosk-ru/1` ocupa 417 MB e incluye `vosk-model-tts-ru-0.9-multi` sin modificar, el BERT ruso con pesos de 8 bits y el diccionario de pronunciación en formato binario compacto. El repositorio completo pesa 0,8 GB.

Su relevancia es práctica: ofrece un formato reproducible y verificable (manifiesto con MD5) para distribuir TTS multilingüe en dispositivos sin red, con licencias permisivas (Apache 2.0 en los modelos; GPL v3 en los datos de eSpeak NG), y scripts de empaquetado publicados en el código fuente de la aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: paquetes de modelos TTS de terceros. Kokoro-82M (modelo neuronal TTS de 82 M de parámetros) y Vosk TTS Russian 0.9 multi (modelo acústico Vosk más BERT ruso `ruBert-base` con pesos de 8 bits) |
| Parametros totales | Kokoro-82M: 82 M. Vosk ruso: no disponible (el BERT auxiliar es `ruBert-base` con pesos de 8 bits) |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No disponible (modelos TTS, no modelos de lenguaje) |
| Tipos de cuantizacion | Kokoro: precisión completa en sherpa-onnx. Vosk ruso: BERT con pesos de 8 bits; el modelo de voz se incluye sin modificar |
| Idiomas soportados | Inglés y español (pack `kokoro/1`); ruso (pack `vosk-ru/1`) |
| Licencia | Apache 2.0 (repositorio, Kokoro-82M, Vosk TTS Russian 0.9 multi y ruBert-base); los datos de eSpeak NG incluidos están bajo GNU GPL v3 |
| Formato de pesos | ONNX vía sherpa-onnx (Kokoro); formato Vosk con diccionario de pronunciación binario (ruso); manifiestos JSON con tamaños y MD5 |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: agrupa y versiona artefactos de inferencia. El pack `kokoro/1` se construye a partir de Kokoro-82M v1.0 de hexgrad, convertido a sherpa-onnx por el proyecto k2-fsa (`csukuangfj/kokoro-multi-lang-v1_0`), junto con los léxicos de inglés y los datos de eSpeak NG (tablas de fonemas, diccionarios y reglas de idioma) que Kokoro usa para pronunciar palabras fuera de su léxico. El pack `vosk-ru/1` contiene el modelo `vosk-model-tts-ru-0.9-multi` de Alpha Cephei sin cambios, el modelo BERT ruso `ruBert-base` de ai-forever cuantizado a 8 bits y el diccionario de pronunciación en formato binario compacto.

Los scripts de construcción (`tools/voices/pack_kokoro.py`, `pack_vosk.py` y `manifest.py`) están en el código fuente de Celibrium Books. Cada carpeta de versión (`<pack>/<version>/`) incluye un `manifest.json` con el tamaño y el MD5 de cada fichero, y la aplicación comprueba ambos antes de usar el paquete. La información disponible no detalla los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO en los modelos originales.

## Capacidades

- Síntesis de voz (text-to-speech) offline para lectura en voz alta de libros en inglés, español y ruso.
- Verificación de integridad de los paquetes mediante `manifest.json` con tamaño y MD5 por fichero.
- Control de versiones por paquete (`<pack>/<version>/`), lo que permite actualizaciones o rollback de voces.
- Descarga bajo demanda desde la aplicación, sin necesidad de conexión permanente.
- Conversión de texto a fonemas y pronunciación de palabras fuera de léxico mediante eSpeak NG en el caso de Kokoro.
- Procesamiento de texto en ruso con normalización/entonación asistida por BERT en el modelo Vosk.
- No incluye generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente.

## Casos de uso

- Lectura de libros en voz alta sin conexión: la aplicación descarga el pack correspondiente al idioma del libro y sintetiza el texto en el dispositivo, lo que permite escuchar en avión, metro o zonas sin cobertura.
- Audiolibros on-device en inglés y español: con `kokoro/1` (367 MB) se obtiene TTS de 82 M de parámetros en precisión completa, adecuado para móviles de gama media sin depender de servicios en la nube.
- Audiolibros en ruso: `vosk-ru/1` (417 MB) cubre la síntesis en ruso con el modelo Vosk y un BERT de 8 bits que reduce el peso del módulo de normalización.
- Distribución verificable de activos de voz: los `manifest.json` con tamaño y MD5 permiten a la app validar cada descarga antes de usarla y detectar paquetes corruptos o incompletos.
- Control de versiones de voces en producción: la estructura `<pack>/<version>/` permite mantener varias versiones, actualizar una voz sin romper instalaciones existentes y volver a la anterior.
- Integración en aplicaciones de accesibilidad: lectura de libros y documentos para usuarios con discapacidad visual en dispositivos sin red, con un consumo de almacenamiento conocido por idioma (367 MB o 417 MB).
- Reproducibilidad de builds: los scripts `pack_kokoro.py`, `pack_vosk.py` y `manifest.py` permiten regenerar los paquetes y auditar su contenido y procedencia (fuente y licencia de cada componente).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 367 MB para el pack `kokoro/1` y 417 MB para `vosk-ru/1`; el repositorio completo ocupa 0,8 GB.
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, Kokoro tiene 82 M de parámetros y el BERT ruso de Vosk se distribuye con pesos de 8 bits.
- GPU recomendadas: no disponible. Los datos de la model card no especifican requisitos de GPU; el objetivo declarado es la ejecución en teléfonos.
- Ejecución en GPU de consumo: no disponible. Por tamaño de modelo (Kokoro-82M en precisión completa) es esperable que quepa en GPU de consumo, pero la información no lo confirma.
- Opciones de despliegue: runtime sherpa-onnx (Kokoro) y runtime Vosk (ruso), integrados en la aplicación Celibrium Books. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Celibrium Books voices (`kokoro/1`) | 82 M (Kokoro-82M) | Inglés, español | No aplica (TTS) | Apache 2.0; datos eSpeak NG bajo GPL v3 | Hugging Face, paquete sherpa-onnx |
| Celibrium Books voices (`vosk-ru/1`) | No disponible (Vosk TTS 0.9 multi + ruBert-base 8 bits) | Ruso | No aplica (TTS) | Apache 2.0 | Hugging Face, formato Vosk |
| Kokoro-82M v1.0 (hexgrad) | 82 M | Multilingüe (incluye inglés y español) | No aplica (TTS) | Apache 2.0 | Hugging Face |
| Vosk TTS Russian 0.9 multi (Alpha Cephei) | No disponible | Ruso | No aplica (TTS) | Apache 2.0 | alphacephei.com/vosk/models |

La diferencia del repositorio de Celibrium Books no está en los modelos (que son los originales redistribuidos) sino en el empaquetado offline con manifiestos MD5 y en la agregación de dependencias (léxicos, datos de eSpeak NG, diccionario binario) en un único artefacto listo para móvil.

## Limitaciones y advertencias

- Licencias mezcladas: aunque el repositorio y los modelos son Apache 2.0, el pack `kokoro/1` incluye datos de eSpeak NG bajo GNU GPL v3. Si se redistribuyen los paquetes o se incorporan a un producto propio, hay que evaluar el cumplimiento de la GPL v3 sobre esa parte.
- No es un modelo propio: el autor solo redistribuye; las limitaciones y sesgos de idioma, acento y prosodia son las de Kokoro-82M y Vosk TTS 0.9 multi.
- Cobertura lingüística limitada a inglés, español y ruso; no hay soporte de otros idiomas.
- Los modelos TTS pueden degradarse en textos con abreviaturas, números, nombres propios o siglas fuera de léxico o diccionario; en Kokoro esto se mitiga con eSpeak NG, pero puede producir pronunciaciones incorrectas.
- Obsolescencia o deriva de calidad: al fijar versiones concretas (Kokoro v1.0, Vosk 0.9) no se incorporan mejoras posteriores de los modelos originales salvo que se publique un pack nuevo.
- Verificación de integridad limitada a MD5: no hay firma criptográfica en el manifiesto, por lo que no hay garantía de autenticidad frente a manipulación maliciosa del canal de descarga.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de uso ni de pruebas en producción por parte de la comunidad.
- No se dispone de benchmarks de naturalidad (MOS) ni de latencia; no se deben asumir métricas de calidad sin evaluarlas en el dispositivo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/celibrium-books/voices
- Kokoro-82M v1.0 (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M
- Kokoro multilingüe para sherpa-onnx (k2-fsa): https://huggingface.co/csukuangfj/kokoro-multi-lang-v1_0
- Vosk models (Alpha Cephei): https://alphacephei.com/vosk/models
- eSpeak NG: https://github.com/espeak-ng/espeak-ng
