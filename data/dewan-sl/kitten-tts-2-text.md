# dewan-sl/kitten-tts-2-text

## Resumen

`dewan-sl/kitten-tts-2-text` no es un modelo de lenguaje generativo, sino un paquete de datos de procesamiento de texto publicado en Hugging Face para el SDK de React Native de KittenTTS. Su funcion es permitir que el SDK de React Native realice la fonemizacion del texto de forma identica al paquete Python `kittenml`, descargando los recursos linguisticos necesarios (lexicones, diccionarios de pronunciacion, tokenizadores y datos de espeak-ng) para los modelos de sintesis de voz Kitten TTS 2 Nano, Pico y Mini.

El repositorio contiene ficheros de datos auxiliares (JSON, binarios y versiones comprimidas con gzip) generados por el script `tools/kitten-tts-2-tiny/build_text_pack.py`, junto con un `manifest.json` que lista cada fichero con su tamano y hash SHA-256. Los recursos provienen de proyectos open source consolidados como misaki, CMUdict, spaCy, espeak-ng, unidic-lite y cutlet.

Su relevancia radica en que resuelve un problema de paridad de inferencia entre plataformas: garantiza que la conversion texto-a-fonemas en React Native coincida exactamente con la del entorno Python, algo critico para la calidad y consistencia de la sintesis de voz. Conviene senalar que el repositorio aparece con 0.0 GB de tamano y sin descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de datos linguisticos para fonemizacion, no un modelo neuronal entrenado) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica; los pesos ONNX de spaCy se distribuyen como float16 |
| Idiomas soportados | Ingles (misaki US, CMUdict, spaCy), japones (unidic-lite, cutlet) y datos de espeak-ng para otros idiomas |
| Licencia | other (licencia compuesta por los recursos incluidos: Apache-2.0, BSD, MIT, GPL-3.0-or-later, LGPL-2.1) |
| Formato de pesos | JSON, binarios y ficheros `.gz`; ONNX para el tokenizador/etiquetador de spaCy |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado con una arquitectura transformer o similar, sino de un conjunto de datos y recursos de procesamiento de lenguaje natural empaquetados para su descarga en tiempo de ejecucion. El contenido incluye lexicones de misaki 0.9.4 para ingles americano, CMUdict en el alfabeto de misaki, reglas del tokenizador y etiquetador morfologico de spaCy `en_core_web_sm` 3.8.0 (red como ONNX con pesos float16), datos compilados de espeak-ng 1.52.0, entradas y matriz de conexion de unidic-lite 1.0.8 para japones, y tablas de cutlet y de Unicode 15.0.

El proceso de generacion es reproducible mediante el script `build_text_pack.py`, y el `manifest.json` documenta tamano y SHA-256 de cada fichero para verificacion de integridad. Los ficheros que comprimen bien se almacenan con extension `.gz`. No hay informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones tecnicas de inferencia, ya que el repositorio no entrena ningun modelo.

## Capacidades

- Fonemizacion de texto en ingles americano mediante lexicones de misaki y CMUdict, replicando el comportamiento del paquete Python `kittenml`.
- Tokenizacion y etiquetado morfologico (part-of-speech) en ingles mediante spaCy `en_core_web_sm` en formato ONNX.
- Soporte de datos de espeak-ng para fonemizacion en multiples idiomas.
- Procesamiento de texto en japones mediante unidic-lite y tablas de cutlet.
- Verificacion de integridad de ficheros mediante `manifest.json` con tamano y SHA-256.
- Integracion con el SDK de React Native de KittenTTS para los modelos Nano, Pico y Mini.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Sintesis de voz en aplicaciones React Native: el SDK descarga este paquete para fonemizar texto en el dispositivo antes de pasarlo a los modelos Kitten TTS 2 Nano, Pico o Mini, garantizando resultados identicos al paquete Python.
- Paridad entre plataformas en produccion: equipos que despliegan TTS tanto en backend Python como en apps moviles usan estos datos para que la pronunciacion sea consistente entre ambos entornos.
- Aplicaciones de lectura en voz alta offline: al empaquetar los recursos linguisticos, la app puede funcionar sin conexion una vez descargado el paquete.
- Asistentes de voz embebidos en movil: la fonemizacion local con spaCy ONNX y misaki reduce la dependencia de servicios remotos y la latencia de red.
- Soporte multilingue en TTS: los datos de espeak-ng y unidic-lite permiten fonemizar texto en idiomas distintos del ingles dentro de la misma app.
- Verificacion de integridad en pipelines de distribucion: el `manifest.json` con SHA-256 permite validar que los recursos descargados no se han corrompido en CDN o mirror.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un paquete de datos linguisticos, no un modelo neuronal de gran tamano. El unico componente con pesos es el tokenizador/etiquetador de spaCy en ONNX float16, de tamano reducido.
- GPU recomendadas: no aplica; el procesamiento de texto y la fonemizacion se ejecutan en CPU.
- Cabe en consumer GPU: no aplica; el paquete esta pensado para ejecutarse en dispositivos moviles y CPU.
- Opciones de despliegue: descarga directa desde Hugging Face por parte del SDK de React Native de KittenTTS; el componente spaCy ONNX puede ejecutarse con ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje comparable con otros modelos de la misma categoria; es un paquete de datos auxiliares especifico del SDK de KittenTTS.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no debe evaluarse con benchmarks de LLM.
- La licencia es "other" y agrega componentes con licencias dispares (Apache-2.0, BSD, MIT, GPL-3.0-or-later, LGPL-2.1); el uso comercial debe revisarse componente a componente, especialmente por la presencia de espeak-ng bajo GPL-3.0-or-later.
- El repositorio aparece con 0.0 GB de tamano y sin descargas ni likes, lo que sugiere que los ficheros pueden no estar subidos o que el paquete esta incompleto en el momento de la consulta.
- La cobertura linguistica depende de los recursos incluidos: ingles americano y japones estan bien soportados, pero otros idiomas dependen de espeak-ng y su calidad puede variar.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de contexto porque no aplica a un paquete de datos.
- Depende de la version concreta de los recursos (misaki 0.9.4, spaCy 3.8.0, espeak-ng 1.52.0, unidic-lite 1.0.8); cambios de version en el SDK pueden requerir actualizar el paquete.

## Enlaces

- Hugging Face: https://huggingface.co/dewan-sl/kitten-tts-2-text
- SDK React Native de KittenTTS: https://github.com/KittenML/KittenTTS-react-native
- misaki: https://github.com/hexgrad/misaki
- spaCy models: https://github.com/explosion/spacy-models
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- unidic-lite: https://github.com/polm/unidic-lite
- cutlet: https://github.com/polm/cutlet
