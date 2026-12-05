# Frosty40/ZONOS3-Mini-Turbo

## Resumen

ZONOS3-Mini Turbo es una receta de despliegue (serving recipe) para el modelo de síntesis de voz ZONOS3-Mini de Zyphra, publicada por el usuario Frosty40. No se trata de un modelo nuevo: los pesos son los GGUFs originales de Zyphra, sin modificar, y lo que aporta este repositorio son parches al runtime zonos3.cpp (basado en ggml) junto con servidores precompilados para Linux x86_64 con Vulkan, Linux ARM64 con Vulkan (DGX Spark) y macOS ARM64 con Metal. El objetivo es aumentar el número de peticiones concurrentes sin cortes en la reproducción y reducir la latencia hasta el primer audio.

El modelo base, ZONOS3-Mini, es un sistema text-to-speech de unos 886 millones de parámetros que genera audio en streaming. La receta Turbo mejora la concurrencia en todas las plataformas probadas: en una Intel Arc Pro B70 pasa de 8 a 33 peticiones simultáneas sin stalls, en una RTX 4080 de 8 a 12, en una DGX Spark (GB10) de 16 a 20 vía Vulkan y en un Mac mini M4 Pro de 12 a 16. También triplica el audio generado por segundo (de 18,3 a 53,0 segundos de audio por segundo a 16 peticiones concurrentes) y reduce el tiempo hasta el primer audio de 43 ms a 23 ms.

Es relevante para quienes necesitan desplegar TTS open source en producción sobre hardware variado, incluido hardware consumer e Intel Arc, con API compatible con OpenAI (`/v1/audio/speech`) y soporte de streaming. La licencia de los pesos es Apache 2.0 (los parches, voces, estudio y servidores son MIT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS neuronal (backbone GGUF, decoder zac-keep2, encoder de hablante); detalles internos no disponibles |
| Parametros totales | 886.172.520 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (backbone-ptq.gguf, zac-keep2.gguf, spk-encoder.gguf, steer.gguf); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); parches, voces, estudio y servidores MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ZONOS3-Mini mas alla de que se ejecuta mediante zonos3.cpp sobre ggml, con un backbone cuantizado (`backbone-ptq.gguf`), un decoder (`zac-keep2.gguf`), un encoder de hablante (`spk-encoder.gguf`) y un fichero de control (`steer.gguf`). El pipeline es text-to-speech con generacion en streaming y soporte de embeddings de hablante por peticion. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de esta publicacion no esta en el modelo sino en el runtime: dos parches (`turbo-ggml.patch`, aplicado por CMake en tiempo de configuracion, y `turbo-runtime.patch`) que mejoran el batching y la planificacion del servidor para sostener muchas peticiones concurrentes sin interrupciones en la reproduccion. Los servidores precompilados cubren Vulkan (Intel Arc y NVIDIA en Linux x86_64, DGX Spark en ARM64) y Metal (Apple silicon). El servidor habla la API HTTP de Zyphra, incluidos streaming y el endpoint compatible con OpenAI `/v1/audio/speech`.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con salida en formato WAV y streaming de audio.
- Generacion concurrente de multiples peticiones: hasta 33 simultaneas sin stalls en una Intel Arc Pro B70 con `--batch 40`.
- Embeddings de hablante por peticion, lo que permite control de voz por solicitud.
- Endpoint compatible con OpenAI `/v1/audio/speech`, ademas de la API nativa `/v2/generate`.
- Estudio web incluido (interfaz en http://127.0.0.1:1919) para probar el modelo.
- Ejecucion en multiples backends: Vulkan (Intel Arc, NVIDIA), CUDA (NVIDIA) y Metal (Apple silicon).
- Capacidades multilingues: no disponible.
- No se documentan capacidades de vision, audio de entrada, tool calling ni razonamiento multi-paso; es un modelo exclusivamente TTS.

## Casos de uso

- Radio personal y locucion automatizada: el autor lo plantea explicitamente para "personal radio station, DJ and news"; el modelo puede generar locuciones continuas en streaming con baja latencia (23 ms hasta el primer audio), adecuado para emisiones en directo.
- Atencion al cliente con voz sintetica: con 33 peticiones concurrentes sin cortes en una Arc Pro B70, un unico servidor puede atender a decenas de conversaciones telefonicas o de chat con voz simultaneas sin degradar la reproduccion.
- Lectura de noticias y boletines: el streaming de audio y el control por semilla (`seed`) permiten generar boletines reproducibles y encadenar fragmentos sin esperas.
- Integracion en pipelines existentes compatibles con OpenAI: al exponer `/v1/audio/speech`, se puede sustituir un proveedor de TTS de pago por este servidor local sin cambiar el codigo cliente.
- Despliegue en hardware Intel Arc: es uno de los pocos stacks TTS documentados que aprovecha Vulkan sobre Arc Pro B70, util para equipos con GPUs Intel en lugar de NVIDIA.
- Prototipado en estaciones de trabajo Apple: el binario Metal para macOS 14 o superior y el Mac mini M4 Pro (24 GB) permiten ejecutar TTS local con 16 peticiones concurrentes sin stalls.
- Generacion de voces para videojuegos o contenido audiovisual: los embeddings de hablante por peticion facilitan asignar voces distintas a personajes en un mismo servidor.

## Benchmarks y rendimiento

Datos publicados por el autor (misma revision de zonos3.cpp, mismos ficheros de modelo, mismas prompts, `--batch 40`, ejecucion alterna stock/turbo):

| Maquina | Backend | Peticiones simultaneas sin stalls (stock → turbo) |
|---|---|---|
| Intel Arc Pro B70 | Vulkan | 8 → 33 |
| NVIDIA DGX Spark (GB10) | Vulkan | 16 → 20 |
| NVIDIA DGX Spark (GB10) | CUDA | 16 → 16 |
| NVIDIA RTX 4080 | Vulkan | 8 → 12 |
| NVIDIA RTX 4080 | CUDA | 8 → 12 |
| Mac mini, Apple M4 Pro (24 GB) | Metal | 12 → 16 |
| NVIDIA RTX 3090 | no ejecutado en esta release | no disponible |

Resultados detallados en Intel Arc Pro B70 (Ryzen 9 5950X, Mesa 26.2.6, Vulkan SDK 1.4.363.1, Linux 7.0):

| Metrica | Stock | Turbo |
|---|---|---|
| Peticiones simultaneas sin stalls en todas las rondas | 8 | 33 |
| Segundos de audio por segundo, 16 peticiones concurrentes (media de 4 rondas) | 18,3 | 53,0 |
| Tiempo hasta el primer audio, una peticion (mediana de 10) | 43 ms | 23 ms |
| Word error rate, 48 tomas, 16 peticiones concurrentes | 0,0 % | 0,0 % |

Stalls maximos por numero de peticiones en la Arc Pro B70: con 32 peticiones, stock 1.196 ms frente a ninguno en turbo; con 40 peticiones, stock 1.395 ms frente a 215 ms en turbo. El word error rate fue 0,0 % en stock y turbo en todas las maquinas probadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo completo ocupa 1,3 GB y el modelo base ronda los 886 millones de parametros en GGUF, por lo que el peso de los pesos es de aproximadamente 1 GB segun cuantizacion.
- GPU documentadas: Intel Arc Pro B70, NVIDIA DGX Spark (GB10), NVIDIA RTX 4080, NVIDIA RTX 3090 (no probada en esta release) y Apple M4 Pro (24 GB). No se documentan pruebas en A100 ni H100.
- Cabe en GPU consumer: si, segun las pruebas con RTX 4080 y Mac mini M4 Pro; el tamano del modelo lo hace viable en GPUs de gama media-alta.
- Opciones de despliegue: servidores precompilados `bin/linux-x86_64-vulkan`, `bin/linux-arm64-vulkan` y `bin/macos-arm64-metal`; compilacion desde fuente con CMake y ggml (`-DGGML_VULKAN=ON`, `-DGGML_CUDA=ON` o Metal por defecto). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisitos del sistema: glibc 2.38 o superior en Linux, driver Vulkan (Mesa o NVIDIA) y `libvulkan1`; macOS 14 o superior.
- Latencia y throughput: 23 ms hasta el primer audio en Arc Pro B70 y 53,0 segundos de audio por segundo a 16 peticiones concurrentes; la primera ejecucion compila shaders de GPU (unos 40 segundos), las siguientes arrancan en unos 2 segundos.

## Comparativa con modelos similares

La informacion disponible solo permite comparar la receta Turbo con la version stock del mismo runtime sobre el mismo modelo base. No se proporcionan datos de otros modelos TTS.

| Modelo | Parametros | Contexto | Concurrencia sin stalls (Arc Pro B70) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZONOS3-Mini Turbo (esta ficha) | 886 M | no disponible | 33 peticiones | Apache 2.0 (pesos) / MIT (parches) | Hugging Face |
| ZONOS3-Mini stock (zonos3.cpp) | 886 M | no disponible | 8 peticiones | Apache 2.0 | Hugging Face / GitHub Zyphra |
| Otros modelos TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una receta de serving, no un modelo nuevo: cualquier mejora o limitacion del modelo base ZONOS3-Mini se hereda sin cambios.
- Los benchmarks son del autor y se limitan a las maquinas listadas; no hay resultados en A100, H100 ni en la RTX 3090 para esta release.
- En la DGX Spark con backend CUDA no hay mejora de concurrencia (16 → 16); el beneficio depende del backend y la GPU.
- A partir de 34 peticiones concurrentes en la Arc Pro B70 aparecen stalls en turbo (98 ms a 34, 215 ms a 40), por lo que el margen sin cortes tiene limite.
- No se dispone de informacion sobre sesgos, idiomas soportados ni calidad en lenguas distintas del ingles; el ejemplo de la model card esta en ingles.
- Riesgo de alucinacion no aplica en el sentido habitual de texto, pero no hay datos sobre fidelidad de pronunciacion en textos complejos (siglas, numeros, nombres propios).
- Licencia: los pesos son Apache 2.0, pero los parches, voces, estudio y servidores son MIT; conviene revisar `licenses/` antes de uso comercial.
- La primera ejecucion compila shaders (unos 40 segundos), lo que afecta al arranque en frio en entornos efimeros.
- Requiere glibc 2.38 o superior en Linux y macOS 14 o superior, lo que excluye distribuciones antiguas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Frosty40/ZONOS3-Mini-Turbo
- Modelo base ZONOS3-Mini: https://huggingface.co/Zyphra/ZONOS3-Mini
- Repositorio de codigo de Zyphra: https://github.com/Zyphra/ZONOS3-Mini
- Demo en video incluida en la model card: https://huggingface.co/Frosty40/ZONOS3-Mini-Turbo/resolve/main/media/hi-this-is-zonos.mp4
