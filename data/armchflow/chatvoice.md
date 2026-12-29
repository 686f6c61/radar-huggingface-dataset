# ArmchFlow/ChatVoice

## Resumen

ArmchFlow/ChatVoice es un repositorio de artefactos offline para el mod de Minecraft ChatVoice (Fabric 26.3, Windows x64), no un modelo unico en el sentido habitual. Su pieza central es una adaptacion de Qwen3-TTS-12Hz-1.7B-Base con el paquete RU-Stress-CF, cuantizada en Q8_0 y empaquetada en formato GGUF (2.079.448.256 bytes para el archivo `talker-q8_0.gguf` y 291.150.624 bytes para el tokenizer). Junto a ella se distribuyen un modelo ASR opcional (whisper.cpp small Q8_0), binarios compilados para Windows, runtimes CPU/Vulkan/CUDA y un paquete de acentuacion automatica del ruso basado en RUAccent ONNX.

El problema que resuelve es la ejecucion local sin conexion de sintesis de voz en ruso (con colocacion automatica de acentos) y reconocimiento de voz dentro de un mod de Minecraft, con verificacion de integridad SHA-256 para evitar redescargas y sin depender de servicios en la nube. Es relevante ahora por su enfoque de distribucion de IA generativa en entornos de juego de escritorio: cuantizacion Q8_0 en GGUF, backends intercambiables (CPU, Vulkan, CUDA) y un runtime acoplado al propio mod.

Los metadatos del Hub indican 1.928.677.440 parametros de pesos completos, un tamano de repositorio de 10,3 GB, 654 descargas, fecha de creacion 2026-12-26 y actualizacion 2026-12-27. Los idiomas y la licencia no estan declarados de forma estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en Qwen3-TTS-12Hz-1.7B-Base con el paquete RU-Stress-CF; ASR opcional mediante whisper.cpp (ggml-small) |
| Parametros totales | 1.928.677.440 (metadatos del Hub; modelo TTS de aproximadamente 1,7B) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) en el modelo TTS y su tokenizer; Q8_0 en el modelo Whisper small |
| Idiomas soportados | no disponibles en metadatos; la documentacion del repositorio indica soporte de ruso, con colocacion automatica de acentos |
| Licencia | no disponible en metadatos; el repositorio incluye avisos de licencia y atribucion en `LICENSES/` |
| Formato de pesos | GGUF (`talker-q8_0.gguf`, `tokenizer-q8_0.gguf`), ggml (`ggml-small-q8_0.bin`) y ONNX (RUAccent) |

## Arquitectura y entrenamiento

El modelo de voz es Qwen3-TTS-12Hz-1.7B-Base, de la familia Qwen3-TTS de Qwen, con una modificacion o paquete adicional denominado RU-Stress-CF orientado a la colocacion de acento en ruso. Se distribuye en GGUF con cuantizacion Q8_0, con un archivo de pesos `talker-q8_0.gguf` de 2.079.448.256 bytes y un tokenizer separado `tokenizer-q8_0.gguf` de 291.150.624 bytes. El repositorio no documenta detalles de arquitectura interna (tipo de transformer, atencion, decodificador de audio), numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO.

El reconocimiento de voz opcional usa whisper.cpp en version v1.9.0 para Windows x64, con los pesos `ggml-small-q8_0.bin` de 264.464.607 bytes. La acentuacion automatica del ruso se resuelve con RUAccent sobre ONNX Runtime CPU, mientras que la inferencia del mod se ejecuta con runtimes propios empaquetados (CPU, Vulkan y CUDA opcional). La integracion verifica el SHA-256 de cada artefacto y reutiliza los archivos en su sitio si ya coinciden, lo que evita descargas repetidas.

## Capacidades

- Sintesis de voz (texto a voz) local y sin conexion en ruso mediante Qwen3-TTS-12Hz-1.7B-Base cuantizado en Q8_0.
- Colocacion automatica de acentos en ruso mediante el paquete RUAccent ONNX, relevante porque el ruso escrito no marca el acento ortografico.
- Reconocimiento automatico de voz opcional con whisper.cpp small Q8_0 (entrada de audio en voz).
- Ejecucion con backends intercambiables: CPU, Vulkan y CUDA (este ultimo opcional y de mayor tamano, 621.323.279 bytes).
- Verificacion de integridad de los pesos por SHA-256 antes de su uso.
- Integracion directa en un mod de Minecraft con Fabric 26.3 sobre Windows x64.
- Capacidades de razonamiento, codigo, tool calling, agentes o modo thinking: no disponibles, al tratarse de un modelo de voz.

## Casos de uso

- Mod de voz para Minecraft: dar voz hablada en ruso a NPCs, mobs o mensajes del chat del juego, ejecutandose en local con el runtime CPU o Vulkan incluido en el JAR del mod y sin conexion a Internet.
- Interaccion por voz con personajes del juego: combinar el ASR whisper.cpp small con la sintesis TTS para sostener un bucle de voz a texto a voz dentro de la partida, con los binarios x64 ya provistos.
- Narracion local de texto en ruso: cualquier aplicacion de escritorio que necesite TTS en ruso con acentuacion correcta puede cargar `talker-q8_0.gguf` y `tokenizer-q8_0.gguf` en un motor GGUF compatible, con un footprint de unos 2,4 GB para pesos y tokenizer.
- Distribucion de contenido de mods sin descargas repetidas: el mod comprueba las sumas SHA-256 y reutiliza los archivos existentes, util para launchers o instaladores que deben minimizar el ancho de banda de actualizacion.
- Pipelines de voz en entornos sin red: al empaquetar nombre de modelo, tokenizer, ASR, runtimes y diccionarios de acento, sirve para despliegues air-gapped en Windows x64 donde no se puede depender de APIs en la nube.
- Evaluacion e integracion en modding: desarrolladores de mods pueden sustituir o ampliar el backend (CPU frente a Vulkan frente a CUDA) segun el hardware del jugador manteniendo la misma interfaz de runtime del mod.
- Entrada por dictado para usuarios de Minecraft: transcripcion en local con whisper.cpp small para comandos o mensajes de chat de voz, sin envio de audio a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Se dispone unicamente de metadatos de tamano y descarga: `talker-q8_0.gguf` 2.079.448.256 bytes, `tokenizer-q8_0.gguf` 291.150.624 bytes, `ggml-small-q8_0.bin` 264.464.607 bytes, runtime CUDA 621.323.279 bytes, paquete de acento 490.961.015 bytes y un repositorio de 10,3 GB en total. No se proporcionan metricas de WER, MOS ni latencias.

## Requisitos de hardware

- VRAM/RAM: no hay cifras oficiales; a partir de los tamanos de archivo se estima que el modelo TTS Q8_0 necesita en torno a 2,4 GB para pesos y tokenizer, y el ASR opcional alrededor de 0,3 GB, mas el overhead del runtime y de la cache KV (no cuantificada en la documentacion).
- GPU recomendadas: no se listan. El repositorio oferta backend CUDA, backend Vulkan y backend CPU; el CUDA es un paquete opcional y de mayor tamano (unos 621 MB comprimidos), lo que sugiere aceleracion NVIDIA para el. No se detalla compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: el backend Vulkan brinda potada a GPUs de escritorio compatibles; el backend CPU permite ejecucion sin GPU. No se especifican modelos concretos ni requisitos minimos.
- Opciones de despliegue: runtimes propios `chatvoice-runtime-cpu-0.1.0.zip`, `chatvoice-runtime-vulkan-0.1.0.zip` y `chatvoice-runtime-cuda-0.1.0.zip`; para el ASR, binarios whisper.cpp v1.9.0 Windows x64; para el acento, ONNX Runtime CPU. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArmchFlow/ChatVoice | 1.928.677.440 (Hub) | no disponible | Ruso (segun documentacion) | no disponible | Hugging Face, 654 descargas |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7B aprox. | no disponible | Multilingue (no detallado aqui) | no disponible | Familia Qwen3-TTS (modelo base del que deriva) |
| whisper.cpp small Q8_0 | small (73M aprox. en el original de Whisper, no confirmado aqui) | no disponible | Multilingue (no detallado aqui) | no disponible | Repositorio Whisper/whisper.cpp (componente ASR incluido) |

No se dispone de datos de rendimiento ni de otras alternativas equivalentes en la informacion proporcionada. La comparativa se limita a las piezas de las que este repositorio declara derivar.

## Limitaciones y advertencias

- Alcance restringido: es un paquete de artefactos para un mod concreto (Minecraft Fabric 26.3 en Windows x64), no un modelo generico listo para otras plataformas; en Linux o macOS los runtimes incluidos no sirven sin adaptacion.
- Licencia sin declarar en los metadatos del Hub: los terminos estan en `LICENSES/` del repositorio y no se han detallado aqui, por lo que el uso comercial no puede confirmarse sin revisarlos.
- Idiomas sin declarar en los metadatos: la sintesis se orienta al ruso (acentuacion incluida), pero no hay documentacion sobre cobertura de otros idiomas.
- Riesgo de alucinacion: como modelo TTS/ASR no genera texto libre, pero la salida de voz puede presentar errores de pronunciacion, acento incorrecto o transcripciones erroneas del ASR, y no hay datos de calidad (MOS/WER).
- Sin informacion sobre sesgos, datos de entrenamiento, rendimiento medido ni requisitos minimos de hardware: no se pueden evaluar riesgos de produccion en esos aspectos.
- Dependencias de plataforma: el backend CUDA es opcional y pesa unos 621 MB; el paquete de acento pesa unos 491 MB, lo que incrementa considerablemente el tamano de despliegue.
- Componentes de terceros: al integrar whisper.cpp, Qwen3-TTS y RUAccent, las obligaciones de atribucion y licencia recaen sobre cada componente por separado.

## Enlaces

- Hugging Face: https://huggingface.co/ArmchFlow/ChatVoice
- Repositorio de licencias y atribuciones: carpeta `LICENSES/` dentro del repositorio de Hugging Face
- Documentacion de Qwen3-TTS: no disponible en la informacion proporcionada
- Paper, blog, repositorio del mod o demo: no disponible en la informacion proporcionada
