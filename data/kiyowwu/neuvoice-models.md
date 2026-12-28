# Kiyowwu/neuvoice-models

## Resumen

NeuVoice model packs (public mirror) es un repositorio de espejo publicado por el usuario Kiyowwu que agrupa los paquetes de modelos descargables de la aplicacion Android NeuVoice, pensada para sintesis de voz (TTS) y reconocimiento de voz (ASR) en el dispositivo. El nucleo es NeuTTS Mini 1 de Neuphonic Limited, redistribuido bajo la NeuTTS Open License v1.1, acompanado de Whisper base (MIT) y Moonshine Voice (MIT) para las funciones de reconocimiento, ademas de diccionarios de japones (Open JTalk) y chino para la conversion grafema-fonema.

El repositorio no contiene un unico modelo monolingo, sino una coleccion de 78 archivos y 327,8 MiB organizada en paquetes (`core/`, `encoder/`, `whisper/`, `moonshine/`, `japanese/`, `chinese/`, `voices/`, `data/` y `licenses/`). Su relevancia reside en que permite descargar sin token ni cuenta los pesos en formato GGUF cuantizado q8_0 y los binarios ggml/`.ort`, lo que facilita la replicacion del pipeline de voz offline en dispositivos moviles o entornos sin GPU dedicada.

Los metadatos del Hub suman 37.043.409 parametros de pesos totales, lo que concuerda con un modelo TTS de tamano mini cuantizado a 8 bits junto con su codificador de voz. El repositorio fue creado y actualizado el 28 de diciembre de 2026 y en el momento de la consulta no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el repo combina un backbone y un decoder de NeuTTS Mini 1 (GGUF), un codificador de voz GGUF, Whisper base (ggml) y Moonshine Voice tiny-streaming-tl (`.ort` int8) |
| Parametros totales | 37.043.409 (suma de pesos segun metadatos del Hub) |
| Parametros activos | No disponible (no se documenta como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q8_0 (backbone, decoder y encoder NeuTTS), q5_1 (Whisper ggml base), int8 (Moonshine `.ort`) |
| Idiomas soportados | No disponibles como lista oficial; el repositorio incluye recursos para japones (`japanese/`), chino (`chinese/zh_g2p.bin`) y 22 voces con nombres en varios idiomas |
| Licencia | neutts-open-license-v1.1 (componentes con MIT y BSD-3-Clause) |
| Formato de pesos | GGUF (`core/`, `encoder/`), ggml bin (`whisper/ggml-base-q5_1.bin`), ONNX Runtime `.ort` (`moonshine/`), binarios de diccionario y voces `.mtv` |

## Arquitectura y entrenamiento

El repositorio es un espejo de paquetes ya integrados en la aplicacion NeuVoice, no un modelo entrenado por el publicador. El bloque de sintesis proviene de NeuTTS Mini 1 de Neuphonic Limited, del que se distribuyen el backbone (`core/neutts-backbone-q8_0.gguf`, 54.083.840 bytes), el decoder (`core/neutts-decoder-q8_0.gguf`, 24.452.704 bytes) y el codificador de voz (`encoder/neutts-voice-encoder-q8_0.gguf`, 49.207.712 bytes), todos cuantizados en q8_0 junto a un `core/config.json` de 209 bytes. El bloque de reconocimiento combina Whisper base multilingue convertido a ggml q5_1 (59.707.625 bytes) y el paquete Moonshine Voice tiny-streaming-tl int8 (8 archivos `.ort` con configuracion de streaming y tokenizer).

Para la conversion texto-a-fonemas se incluyen recursos externos: el diccionario Open JTalk 1.11 (NAIST Japanese Dictionary + UniDic, BSD-3-Clause) compuesto por `sys.dic`, `matrix.bin`, `char.bin`, `unk.dic` y `dicrc`, y `zh_g2p.bin` para chino. Las 22 voces integradas (`.mtv`, entre 80 y 100 KiB cada una) derivan de grabaciones de FLEURS (CC BY 4.0) y Mozilla Common Voice (CC0 1.0), segun los avisos de terceros de NeuTTS. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO en la informacion disponible, y tampoco se describe ninguna innovacion como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz offline (TTS) mediante NeuTTS Mini 1 en formato GGUF cuantizado q8_0, con 22 voces predefinidas en `voices/`.
- Clonacion o condicionamiento de voz a partir de un codificador dedicado (`neutts-voice-encoder-q8_0.gguf`), aunque el procedimiento exacto no esta documentado.
- Reconocimiento de voz multilingue con Whisper base q5_1 y con Moonshine Voice tiny-streaming-tl int8 en configuracion de streaming.
- Conversion grafema-fonema para japones (Open JTalk) y chino (`zh_g2p.bin`), lo que habilita TTS en esos idiomas.
- Descarga directa sin autenticacion mediante URLs `resolve/main/<path>` y verificacion de integridad con `SHA256SUMS`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision.

## Casos de uso

- Lectura de texto en voz alta en aplicaciones Android: los paquetes `core/`, `encoder/` y una voz de `voices/` permiten construir un TTS q8_0 de unos 150 MiB en total, adecuado para ejecucion en el propio movil sin conexion.
- Subtitulado y transcripcion offline: `whisper/ggml-base-q5_1.bin` (59,7 MB) permite transcribir audio pregrabado o dictado con un coste de memoria modesto.
- Asistencia por voz en tiempo real: el paquete `moonshine/` en formato `.ort` int8 con `streaming_config.json` y tokenizer esta pensado para reconocimiento continuo en streaming de baja latencia.
- Aplicaciones de accesibilidad para personas con discapacidad visual: la combinacion de TTS y ASR local permite interfaz conversacional completa sin depender de servicios en la nube.
- Localizacion de voces para japones y chino: los diccionarios de `japanese/` (103 MB solo `sys.dic`) y `chinese/zh_g2p.bin` (14,3 MB) habilitan la conversion fonetica necesaria para sintesis en esos idiomas.
- Auditoria y replicacion de builds: `SHA256SUMS` y `licenses/ATTRIBUTION.txt` permiten verificar que los paquetes descargados coinciden bit a bit con los incluidos en la aplicacion, util en entornos regulados.
- Prototipado de pipelines de voz en dispositivos de borde: al usar formatos GGUF, ggml y ORT, el repositorio sirve como referencia para integrar TTS y ASR con llama.cpp, whisper.cpp y ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay cifras de WER, MOS, latencia ni comparativas publicadas en la model card ni en los metadatos del Hub.

## Requisitos de hardware

- VRAM/RAM estimada para TTS: backbone (54,1 MB) + decoder (24,5 MB) + encoder (49,2 MB) + una voz (~90 KB) suman aproximadamente 128 MB en disco en q8_0; la huella en memoria queda en el orden de cientos de MB, aunque no se publica una cifra oficial.
- ASR con Whisper base q5_1: ~60 MB de pesos; Whisper base suele ejecutarse en CPU con unos pocos GB de RAM, pero no se aportan mediciones concretas.
- Moonshine Voice: los 8 archivos `.ort` suman unos 33 MB, disenados para inferencia int8 en dispositivos moviles.
- Cabe en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU y en telefono, dado el tamano reducido de los pesos; no hay cifras oficiales de VRAM minima.
- Opciones de despliegue: llama.cpp (por el formato GGUF de NeuTTS), whisper.cpp (por `ggml-base-q5_1.bin`) y ONNX Runtime (por los `.ort` de Moonshine). No se documenta soporte de vLLM, TGI, Ollama ni de servidores de inferencia para TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuVoice model packs (este repo) | 37.043.409 en total (metadatos Hub) | No disponible | GGUF q8_0, ggml q5_1, ORT int8 | NeuTTS Open License v1.1 + MIT/BSD-3-Clause | Publico en HF, sin token |
| NeuTTS Mini 1 (neuphonic) | No disponible en esta ficha | No disponible | Pesos originales de Neuphonic | NeuTTS Open License v1.1 | Publico en HF |
| Whisper base (OpenAI) | No disponible en esta ficha | No disponible (ventana de audio de 30 s en la familia Whisper, no confirmado aqui) | ggml / PyTorch | MIT | Publico en HF y GitHub |
| Moonshine Voice tiny-streaming-tl (Moonshine AI) | No disponible en esta ficha | No disponible | `.ort` int8 | MIT | Publico en HF y GitHub |

El repositorio no aporta mediciones comparativas de calidad; la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El repositorio es un espejo de terceros: no se documenta quien mantiene la aplicacion NeuVoice ni el proceso de actualizacion de los paquetes.
- La licencia NeuTTS Open License v1.1 es una licencia "other" no estandar; es imprescindible revisar `licenses/NeuTTS-LICENSE.txt` antes de cualquier uso comercial, ya que puede incluir restricciones de atribucion o de uso.
- Las voces integradas derivan de FLEURS (CC BY 4.0) y Mozilla Common Voice (CC0 1.0); el uso de voces derivadas de grabaciones reales exige respetar las condiciones de atribucion de FLEURS.
- No se especifican idiomas oficialmente soportados por el TTS; la presencia de diccionarios de japones y chino no garantiza cobertura completa ni calidad homogenea.
- No hay informacion sobre sesgos, riesgo de alucinacion en transcripcion (errores de Whisper base en audio ruidoso o con acentos) ni evaluaciones de calidad de la sintesis.
- El modelo no es un LLM: no genera texto, no soporta tool calling ni razonamiento multi-paso; cualquier expectativa en ese sentido es erronea.
- No se publican requisitos minimos de hardware, latencias ni benchmarks, por lo que el dimensionamiento en produccion debe hacerse mediante pruebas propias.
- El repositorio no registra descargas ni likes, lo que dificulta inferir el nivel de validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kiyowwu/neuvoice-models
- Licencia NeuTTS Open License v1.1: https://huggingface.co/Kiyowwu/neuvoice-models/blob/main/licenses/NeuTTS-LICENSE.txt
- Modelo original NeuTTS Mini 1: https://huggingface.co/neuphonic/neutts-mini-1 (revision `0d00c58515ae2063ef41a9781a64005a0bab6ed0`)
- whisper.cpp (conversion ggml de Whisper): https://github.com/ggml-org/whisper.cpp
- Moonshine Voice assets: https://huggingface.co/moonshine-ai/moonshine-voice-assets
- Repositorio Moonshine: https://github.com/moonshine-ai/moonshine
- Patron de descarga directa: https://huggingface.co/Kiyowwu/neuvoice-models/resolve/main/<path>
