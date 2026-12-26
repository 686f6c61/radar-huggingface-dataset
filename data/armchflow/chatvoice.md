# ArmchFlow/ChatVoice

## Resumen

ChatVoice es un repositorio de artefactos offline para el mod de Minecraft ChatVoice (Fabric 26.3, Windows x64), no un modelo de lenguaje generativo al uso. El peso principal es un paquete de sintesis de voz basado en Qwen3-TTS-12Hz-1.7B-Base ajustado con RU-Stress-CF y cuantizado en Q8_0 (GGUF), acompanado de un tokenizer Q8_0 especifico para el mismo modelo. El total de parametros de pesos registrados en el Hub asciende a 1.928.677.440, y el repositorio completo ocupa 3,3 GB.

El repositorio empaqueta ademas un modelo ASR opcional (whisper.cpp small en Q8_0, formato `ggml-small-q8_0.bin`), binarios de whisper.cpp v1.9.0 para Windows x64 y tres paquetes de runtime opcionales (CPU, Vulkan y CUDA) en la version 0.1.0. El mod verifica el SHA-256 de cada archivo antes de reutilizarlo in situ, de modo que no se vuelve a descargar nada si los hashes coinciden.

Su relevancia practica es limitada fuera del ecosistema del mod: no hay model card tecnica sobre el entrenamiento, no se declara licencia ni idiomas en los metadatos del Hub (los avisos estan en `LICENSES/` dentro del repositorio) y, con fecha de creacion 26 de diciembre de 2026, registra 0 descargas y 0 likes, lo que indica un artefacto recien publicado sin validacion de la comunidad. Cualquier evaluacion tecnica debe hacerse a partir de los propios archivos y de los avisos de licencia empaquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en los metadatos; el peso principal deriva de Qwen3-TTS-12Hz-1.7B-Base (modelo de sintesis de voz, no de texto) segun la model card |
| Parametros totales | 1.928.677.440 (metadatos del Hub); el talker Q8_0 pesa 2.079.448.256 bytes |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (talker y tokenizer en GGUF); Q8_0 tambien para Whisper small (`ggml-small-q8_0.bin`) |
| Idiomas soportados | no disponible en metadatos del Hub; el subdirectorio del modelo indica un ajuste "ru-stress" de origen ruso |
| Licencia | no disponible en el Hub; los terminos figuran en `LICENSES/` del propio repositorio |
| Formato de pesos | GGUF (talker y tokenizer), ggml bin (Whisper ASR), ZIP (binarios whisper.cpp y runtimes) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo: no hay datos sobre tokens, composicion del dataset, metodos de alineacion (RLHF/DPO) ni hiperparametros de cuantizacion. Lo unico identificable es el origen de los componentes: un modelo Qwen3-TTS de 12 Hz y 1.7B parametros en su variante Base, ajustado con un paquete denominado RU-Stress-CF, y un modelo Whisper small de whisper.cpp en Q8_0 para reconocimiento automatico del habla. El runtime entregado en tres variantes (CPU, Vulkan y CUDA) sugiere que el objetivo es el despliegue local en Windows x64 dentro de Minecraft, con ejecucion en CPU o GPU segun la plataforma del usuario.

Los unicos datos tecnicos verificables son los hashes SHA-256 y los tamanos en bytes por archivo, que permiten comprobar la integridad de cada artefacto antes de su uso. El talker Q8_0 (2.079.448.256 bytes) y su tokenizer (291.150.624 bytes) concentran el grueso del modelo; el ASR de Whisper (264.464.607 bytes) es opcional; los binarios de whisper.cpp ocupan 5.410.599 bytes; y los runtimes pesan 3.787.425 bytes (CPU), 14.128.281 bytes (Vulkan) y 620.876.131 bytes (CUDA). No hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento.

## Capacidades

- Sintesis de texto a voz (TTS) offline a partir de Qwen3-TTS-12Hz-1.7B-Base con el ajuste RU-Stress-CF, orientado a la generacion de locucion con marcado de acentos.
- Reconocimiento automatico del habla (ASR) opcional mediante whisper.cpp small en Q8_0, no integrado por defecto sino suministrado como artefacto adicional.
- Ejecucion local en Windows x64 en tres backends: CPU, Vulkan y CUDA (este ultimo como paquete opcional).
- Verificacion de integridad por SHA-256 de los pesos antes de su uso, con reutilizacion in situ si los hashes coinciden.
- Integracion en entornos con mods de Minecraft sobre Fabric 26.3 mediante el JAR del mod, que embebe los runtimes de CPU y Vulkan.
- Generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, capacidades multilingues de chat o modo de pensamiento: no disponibles; el repositorio no contiene ningun modelo de lenguaje para esas tareas.

## Casos de uso

- Locucion de personajes en Minecraft: el mod carga el talker Q8_0 y el tokenizer para sintetizar voz sin conexion, adecuado porque toda la inferencia queda en la maquina del jugador en Windows x64.
- Mods de cooperacion en servidores cerrados: la ausencia de requisitos de red permite desplegar voz en entornos sin acceso a internet, siempre que los archivos se distribuyan en el propio paquete del mod.
- Accesibilidad en experiencias de juego: convertir mensajes de chat o avisos del juego en voz con el componente TTS, complementado opcionalmente con ASR de Whisper para entrada por voz.
- Investigacion sobre ajustes de acento y estres en sintesis de voz: el ajuste RU-Stress-CF y la publicacion de hashes por fichero facilitan reproducir exactamente el modelo evaluado.
- Prototipado de asistentes por voz 100% locales: componer ASR (Whisper small Q8_0) y TTS (Qwen3-TTS Q8_0) dentro de un runtime comun, sin dependencias de servicios externos.
- Validacion de cadena de suministro de artefactos: los hashes documentados permiten auditar cada byte descargado antes de incrustarlo en una distribucion del mod.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial; a partir de los tamanos, el talker Q8_0 ocupa 2,08 GB y el tokenizer 291 MB, con lo que seccionar el modelo en memoria exige aproximadamente 2,4 GB, mas el overhead del runtime.
- El paquete CUDA del runtime ocupa 620.876.131 bytes, lo que indica dependencias de CUDA empaquetadas; el paquete Vulkan ocupa 14.128.281 bytes y el de CPU 3.787.425 bytes.
- GPU recomendadas: no disponibles en la informacion proporcionada; las variantes publicadas permiten ejecucion en CPU, Vulkan y CUDA, sin que se enumeren modelos concretos como A100, H100 o RTX 4090.
- Encaje en GPU de consumo: no se detalla; la disponibilidad de una variante CPU y de un paquete CUDA convierte al conjunto en candidato razonable para equipos Windows x64 de consumo, pero sin confirmacion del autor.
- Opciones de despliegue: runtime propio del mod ChatVoice 0.1.0 (CPU, Vulkan y CUDA); carga de GGUF via whisper.cpp para el ASR; no se menciona soporte de vLLM, TGI, Ollama ni llama.cpp para la parte TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de fichas comparables en la informacion proporcionada. Las unicas referencias esbozadas son los componentes base: Qwen3-TTS-12Hz-1.7B-Base (origen del talker) y Whisper small de OpenAI en whisper.cpp (origen del ASR); no hay cifras propias del paquete ChatVoice para contrastarlas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ChatVoice (talker Q8_0) | 1.928.677.440 en totales del Hub | no disponible | no disponible en el Hub; ver `LICENSES/` | repo Hugging Face (0 descargas, 0 likes) |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7B aprox. | no disponible | no disponible | no disponible en esta busqueda |
| Whisper small (via whisper.cpp) | no disponible | no disponible | no disponible | empaquetado en `whisper/ggml-small-q8_0.bin` |

## Limitaciones y advertencias

- Alcance restringido: no es un modelo de chat ni de generacion de texto; solo cubre TTS (y ASR opcional mediante Whisper). La etiqueta "ChatVoice" del Hub puede inducir a error.
- Plataforma fijada: los artefactos apuntan a Fabric 26.3 y Windows x64; no hay binarios para Linux ni macOS.
- Licencia sin declarar en Hugging Face: los terminos reales estan en `LICENSES/` del repositorio; hay que revisarlos antes de cualquier uso comercial o redistribucion.
- Idiomas y calidad de voz sin especificar: el subdirectorio "ru-stress" sugiere un ajuste orientado al ruso, pero no se documenta soporte multilingue ni evaluacion perceptual.
- Sin benchmarks ni informes de evaluacion: no hay mediciones de inteligibilidad, fidelidad al texto ni latencia.
- Repositorio sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Riesgo de reproduccion erronea en TTS: como en todo sistema de voz, la salida puede no corresponder al texto de entrada o presentar artefactos, sin que exista informacion sobre mecanismos de mitigacion.
- Los binarios ejecutables (`asr/whisper/whisper-bin-x64.zip` y los runtimes) se distribuyen sin firmas verificables salvo los hashes SHA-256; conviene comprobarlos antes de ejecutarlos en una maquina personal.
- No hay garantia de mantenimiento: version 0.1.0 y creado y actualizado el mismo dia (26 de diciembre de 2026).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArmchFlow/ChatVoice
- Artefactos citados en la model card (rutas relativas dentro del repo):
  - `qwen3-tts-1.7b-ru-stress/talker-q8_0.gguf`
  - `qwen3-tts-1.7b-ru-stress/tokenizer-q8_0.gguf`
  - `whisper/ggml-small-q8_0.bin`
  - `asr/whisper/whisper-bin-x64.zip`
  - `runtime/chatvoice-runtime-cpu-0.1.0.zip`
  - `runtime/chatvoice-runtime-vulkan-0.1.0.zip`
  - `runtime/chatvoice-runtime-cuda-0.1.0.zip`
  - `LICENSES/`
- Repositorio de whisper.cpp (proyecto del ASR empaquetado): https://github.com/ggerganov/whisper.cpp (no enlazado directamente en la ficha original del autor)
- Paper, blog, demo o repositorio del mod ChatVoice: no disponibles en la informacion proporcionada.
