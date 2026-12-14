# andkondev/tts-voices

## Resumen

`andkondev/tts-voices` no es un modelo de lenguaje ni un modelo de síntesis de voz entrenado por su autor, sino un repositorio de distribucion que agrupa ficheros de voz de terceros para su uso en navegador. El autor, andkondev, recopila y en algunos casos convierte a ONNX los pesos de tres familias distintas de TTS: Kitten (KittenML), Pocket (Kyutai) y Supertonic (Supertone). Cada fichero se nombra con su hash SHA-256, y el repositorio incluye un manifiesto con familia, descripcion, tamano y licencia de cada uno.

El interes practico del repositorio es que resuelve un problema de empaquetado: ofrece modelos TTS pequenos ya listos para ejecutarse en un runtime de navegador, con las voces separadas en ficheros individuales y los estados de voz convertidos a formatos consumibles (`.kv`, `.emb`, `.npy`). Esto facilita el despliegue de sintesis de voz en cliente sin depender de servidores, aunque obliga a respetar un mosaico de licencias (Apache-2.0, CC-BY-4.0 y OpenRAIL-M) que no es uniforme entre familias.

No se dispone de arquitectura, numero de parametros, contexto ni idiomas declarados en la informacion proporcionada. El tamano total del repositorio es de 0.6 GB, y el pipeline declarado en Hugging Face es `text-to-speech`. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de ficheros de modelos TTS de terceros; no se describe arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 en los grafos ONNX de Pocket; Kitten en fp32; Supertonic sin cambios (tipos no detallados) |
| Idiomas soportados | no disponible (la familia Pocket procede de un checkpoint `english_drifting_26-09`, lo que sugiere ingles para esa familia; no se declara cobertura para el resto) |
| Licencia | multiple: Apache-2.0 (Kitten), CC-BY-4.0 (Pocket), OpenRAIL-M (Supertonic); declarada como `apache-2.0-and-cc-by-4.0-and-openrail-m` |
| Formato de pesos | ONNX, NPZ, NPY, JSON, KV, EMB |
| Tamano del repositorio | 0.6 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna de ninguno de los tres sistemas. Por los nombres de los ficheros y las fuentes citadas se puede inferir lo siguiente: la familia Kitten corresponde a `kitten-tts-nano-0.8-fp32` de KittenML, con un modelo compartido de 56.77 MB y ocho voces de 0.41 MB cada una; la familia Pocket corresponde a `kyutai/pocket-tts` (checkpoint `english_drifting_26-09`), convertido a grafos ONNX para navegador con pesos INT8 por PocketTTS-RAVEN sobre PocketTTS.cpp, con cuatro ficheros ONNX de 111.86 MB, 22.62 MB, 16.39 MB y 0.00 MB, mas ficheros auxiliares; la familia Supertonic corresponde a `supertonic-3` de Supertone, con cuatro ONNX (predictor de duracion 3.70 MB, codificador de texto 36.42 MB, estimador de vectores 256.53 MB y vocoder 101.42 MB) y tres estilos de voz (M3, F2, F4).

El repositorio no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF, DPO o ajuste fino por preferencias. Las unicas transformaciones declaradas son de empaquetado y conversion: division de `voices.npz` en un fichero por voz (Kitten), conversion a ONNX con INT8 para navegador (Pocket) y conversion de embeddings de voz de Kyutai a estados `.kv` (Pocket). Supertonic se incluye sin cambios.

## Capacidades

- Sintesis de texto a voz (TTS) en tres familias distintas: Kitten, Pocket y Supertonic.
- Voces multiples por familia: ocho voces Kitten (Bruno, Luna, Jasper, Rosie, Hugo, Kiki, Leo, Bella), cuatro voces Pocket (Jane, Azelma, George, Michael) y tres estilos Supertonic (M3, F2, F4).
- Ejecucion en navegador para la familia Pocket, gracias a la conversion a grafos ONNX con pesos INT8.
- Separacion de voces en ficheros individuales, lo que permite cargar solo la voz necesaria.
- Estados de voz precalculados para Pocket (`.kv`), lo que evita recalcular el condicionamiento de voz en cada inferencia.
- No se declaran capacidades de clonacion de voz, control de emocion, multilingueismo, tool calling ni agentes; el repositorio es exclusivamente de sintesis de voz.
- No se declara soporte de streaming, marcas de tiempo ni SSML en la informacion disponible.

## Casos de uso

- Lectura por voz en aplicaciones web: la familia Pocket, convertida a ONNX INT8, puede ejecutarse en el navegador del cliente y leer contenido sin enviar texto a un servidor, lo que reduce latencia y mejora la privacidad.
- Accesibilidad para personas con discapacidad visual: las voces Kitten (ficheros de 0.41 MB) permiten anadir narracion a interfaces web con una huella de descarga minima.
- Asistentes de voz embebidos en dispositivos de bajos recursos: Kitten Nano, con un modelo compartido de 56.77 MB en fp32, encaja en entornos con poca memoria y sin GPU dedicada.
- Prototipado rapido de productos de voz: el repositorio ofrece varias familias y voces en un unico lugar, lo que permite comparar timbres y calidades antes de comprometerse con una integracion.
- Generacion de audio para contenido educativo o podcasts automatizados: Supertonic incluye estilos de voz (M3, F2, F4) y un vocoder de 101.42 MB, adecuado para sintesis por lotes en servidor.
- Pruebas de regresion de pipelines TTS: al estar cada fichero nombrado por su hash SHA-256, se puede verificar la integridad y fijar versiones exactas de voces y modelos en un pipeline de CI.
- Demos interactivas en navegador sin backend: Pocket con estados `.kv` precalculados permite cambiar de voz sin recomputar el condicionamiento, util para demos de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Los tamanos de fichero sugieren que las familias Kitten y Supertonic caben en memoria de CPU, pero no se documenta el consumo en inferencia.
- GPU recomendadas: no disponibles. No se indica soporte de CUDA ni de aceleradores concretos.
- Cabe en GPU de consumo: probablemente si para Kitten (modelo de 56.77 MB) y Supertonic (suma de ONNX de unos 398 MB), pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime para los ficheros `.onnx`; PocketTTS.cpp (repositorio de VolgaGerm) como runtime de referencia para Pocket; PocketTTS-RAVEN para la conversion a navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Familia | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| andkondev/tts-voices (este repo) | Kitten, Pocket, Supertonic | no disponible | no disponible | Apache-2.0 + CC-BY-4.0 + OpenRAIL-M | ONNX, NPZ, KV, EMB | Hugging Face |
| KittenML/kitten-tts-nano-0.8-fp32 | Kitten | no disponible | no disponible | Apache-2.0 | fp32 (original) | Hugging Face |
| kyutai/pocket-tts | Pocket | no disponible | no disponible | CC-BY-4.0 | no disponible | Hugging Face |
| supertone-oss-archive/supertonic-3 | Supertonic | no disponible | no disponible | OpenRAIL-M | ONNX | Hugging Face |

La comparativa se limita a los modelos de origen, ya que no se dispone de datos de rendimiento ni de parametros para contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo unico: es un repositorio de ficheros de terceros con tres licencias distintas. Cualquier uso comercial debe verificar la licencia de la familia concreta que se utilice.
- La licencia OpenRAIL-M de Supertonic impone restricciones de uso recogidas en el Anexo A de `LICENSE-SUPERTONIC-OPENRAIL-M.txt`, y obliga a transmitir esas restricciones a terceros.
- La familia Pocket esta sujeta a los terminos de Kyutai recogidos en los ficheros `LICENSE-KYUTAI-*`.
- El checkpoint de Pocket procede de `english_drifting_26-09`, lo que sugiere que su cobertura linguistica se limita al ingles; no se declara soporte de otros idiomas.
- No se documentan sesgos, tasas de alucinacion ni calidad subjetiva de las voces.
- Al ser conversiones y copias, la calidad final depende de las herramientas de conversion (PocketTTS-RAVEN, PocketTTS.cpp) y no del autor del repositorio.
- No se declaran garantias de mantenimiento ni actualizaciones; el repositorio registra 0 descargas y 0 likes, lo que indica poca validacion por parte de la comunidad.
- Algunos ficheros tienen tamano 0.00 MB en el manifiesto (`.npy` y `.emb`), lo que puede indicar ficheros vacios o redondeo; conviene verificar su contenido antes de usarlos en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/andkondev/tts-voices
- Fichero de licencias: https://huggingface.co/andkondev/tts-voices/blob/main/LICENSES.md
- KittenML/kitten-tts-nano-0.8-fp32: https://huggingface.co/KittenML/kitten-tts-nano-0.8-fp32
- kyutai/pocket-tts: https://huggingface.co/kyutai/pocket-tts
- kyutai/pocket-tts-without-voice-cloning: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- supertone-oss-archive/supertonic-3: https://huggingface.co/supertone-oss-archive/supertonic-3
- PocketTTS.cpp: https://github.com/VolgaGerm/PocketTTS.cpp
