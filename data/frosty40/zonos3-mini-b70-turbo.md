# Frosty40/ZONOS3-Mini-B70-Turbo

## Resumen

ZONOS3-Mini-B70-Turbo es una receta de servicio (serving recipe) publicada por el usuario Frosty40 sobre el modelo de síntesis de voz ZONOS3-Mini de Zyphra. No se trata de un modelo nuevo entrenado desde cero: los pesos son los GGUFs originales de Zyphra, sin modificar, y lo que aporta este repositorio son parches de rendimiento sobre el servidor `zonos3.cpp` (basado en ggml) junto con binarios precompilados para Vulkan, CUDA y Metal. El objetivo es aumentar el número de peticiones concurrentes que el servidor puede atender sin cortes en la reproducción y reducir el tiempo hasta el primer audio.

El modelo subyacente es un sistema de text-to-speech de aproximadamente 886 millones de parámetros en formato GGUF, orientado a síntesis de voz en streaming con control de hablante mediante embeddings. La receta Turbo está pensada para escenarios de emisión continua, como radios personales, DJ automáticos o lectura de noticias, donde importa más la estabilidad bajo carga que la calidad puntual de una sola locución.

La relevancia de esta ficha radica en que documenta una optimización práctica de inferencia TTS sobre hardware muy diverso (Intel Arc Pro B70, DGX Spark, RTX 4080, Mac mini M4 Pro), con métricas reproducibles de stalls, throughput y latencia. La licencia de los pesos es Apache 2.0, mientras que los parches, voces, estudio y servidores son MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS neuronal servido mediante `zonos3.cpp` sobre ggml (backbone GGUF + decoder `zac-keep2` + encoder de hablante) |
| Parametros totales | 886.172.520 (dato de safetensors del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos GGUF PTQ (`backbone-ptq.gguf`); niveles concretos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 para los pesos de Zyphra; MIT para parches, voces, estudio y servidores |
| Formato de pesos | GGUF (`backbone-ptq.gguf`, `zac-keep2.gguf`, `spk-encoder.gguf`, `steer.gguf`) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: redistribuye los pesos GGUF de Zyphra/ZONOS3-Mini y añade dos parches (`turbo-ggml.patch` y `turbo-runtime.patch`) aplicados en tiempo de configuración de CMake sobre el commit `a50e14117d99181ba7f28047b451ba03ba1a09a9` del repositorio Zyphra/ZONOS3-Mini. El servidor resultante se compila contra ggml con backend Vulkan, CUDA o Metal según la máquina, e incluye un estudio web y una API HTTP compatible con `/v2/generate` y `/v1/audio/speech` de OpenAI.

La pila de inferencia combina un backbone cuantizado post-entrenamiento (`backbone-ptq.gguf`), un decoder `zac-keep2`, un encoder de hablante (`spk-encoder.gguf`) y un fichero de control (`steer.gguf`). El servidor admite streaming, batching (`--batch 40` en los benchmarks) y embeddings de hablante por petición. No se detallan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO; esa información correspondería a la model card original de Zyphra. La innovación destacable de esta receta es la mejora de planificación y batching del runtime, que multiplica la concurrencia sin stalls en el hardware probado.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con salida en formato WAV y streaming de audio.
- Control de hablante mediante embedding por petición (`spk-encoder`), lo que permite fijar o variar la voz.
- API HTTP compatible con el endpoint `/v2/generate` de Zyphra y con `/v1/audio/speech` de OpenAI.
- Estudio web integrado accesible en `http://127.0.0.1:1919` para pruebas manuales.
- Batching de peticiones concurrentes (`--batch 40`) con garantía de ausencia de stalls hasta 33 peticiones simultáneas en Intel Arc Pro B70.
- Soporte de backend Vulkan (Linux x86_64 y arm64), CUDA (NVIDIA) y Metal (Apple silicon).
- Semilla configurable (`seed`) para reproducibilidad de la generación.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Radio personal o emisora automática: el servidor Turbo mantiene hasta 33 peticiones simultáneas sin cortes en una Arc Pro B70, lo que permite encadenar locuciones de DJ, cuñas y noticias en emisión continua sin que el oyente perciba pausas.
- Lectura de noticias bajo demanda: con un tiempo hasta el primer audio de 23 ms (mediana) y streaming, el modelo puede empezar a hablar casi inmediatamente tras recibir el texto, adecuado para boletines generados al vuelo.
- Asistentes de voz en local para escritorio: al ejecutarse sobre Vulkan, CUDA o Metal y caber en un Mac mini M4 Pro de 24 GB, permite integrar TTS en aplicaciones de escritorio sin depender de la nube.
- Generación de audiolibros o podcasts por lotes: el throughput de 53 segundos de audio por segundo a 16 peticiones concurrentes en la B70 permite procesar guiones largos en un tiempo muy inferior al de reproducción.
- Accesibilidad y lectores de pantalla: la baja latencia (23 ms al primer audio) y la compatibilidad con la API de OpenAI facilitan sustituir servicios TTS comerciales en herramientas de accesibilidad.
- Integración en pipelines existentes compatibles con OpenAI: al exponer `/v1/audio/speech`, se puede apuntar cualquier cliente que ya use la API de OpenAI Audio a este servidor local cambiando la URL base.
- Pruebas de voz y demos interactivas: el estudio web incluido y los embeddings de hablante por petición permiten comparar voces y semillas sin escribir código.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con `--batch 40`, streaming, decoder `zac-keep2` y embedding de hablante por petición. Stock y Turbo usan el mismo commit y los mismos ficheros de modelo.

Peticiones simultáneas sin stalls (4 rondas):

| Máquina | Backend | Stock | Turbo |
|---|---|---|---|
| Intel Arc Pro B70 | Vulkan | 8 | 33 |
| NVIDIA DGX Spark (GB10) | Vulkan | 16 | 20 |
| NVIDIA DGX Spark (GB10) | CUDA | 16 | 16 |
| NVIDIA RTX 4080 | Vulkan | 8 | 12 |
| NVIDIA RTX 4080 | CUDA | 8 | 12 |
| Mac mini Apple M4 Pro (24 GB) | Metal | 12 | 16 |
| NVIDIA RTX 3090 | — | no ejecutado en esta release | no ejecutado en esta release |

Métricas en Intel Arc Pro B70 (Mesa 26.2.6, Vulkan SDK 1.4.363.1, Linux 7.0, Ryzen 9 5950X):

| Métrica | Stock | Turbo |
|---|---|---|
| Peticiones simultáneas sin stalls en todas las rondas | 8 | 33 |
| Segundos de audio generados por segundo, 16 peticiones concurrentes (media de 4 rondas) | 18,3 | 53,0 |
| Tiempo hasta el primer audio, una petición (mediana de 10) | 43 ms | 23 ms |
| Word error rate, 48 tomas, 16 peticiones concurrentes | 0,0 % | 0,0 % |

Stalls máximos por número de peticiones concurrentes en la B70:

| Peticiones a la vez | Stock: stall máximo | Turbo: stall máximo |
|---|---|---|
| 8 | ninguno | ninguno |
| 12 | 286 ms | ninguno |
| 16 | 486 ms | ninguno |
| 24 | 878 ms | ninguno |
| 32 | 1.196 ms | ninguno |
| 33 | 1.166 ms | ninguno |
| 34 | 1.225 ms | 98 ms |
| 36 | 1.237 ms | 133 ms |
| 40 | 1.395 ms | 215 ms |

No se han publicado resultados de benchmarks estándar de TTS (MOS, WER sobre corpus públicos, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 1,3 GB y los pesos suman unos 886 M de parámetros en GGUF, por lo que la huella es moderada y cabe en GPUs de consumo con holgura.
- GPU validadas en la model card: Intel Arc Pro B70, NVIDIA DGX Spark (GB10), NVIDIA RTX 4080, Mac mini Apple M4 Pro (24 GB). RTX 3090 no se probó en esta release.
- Cabe en GPU de consumo: sí, según las pruebas con RTX 4080 y Mac mini M4 Pro.
- Backends de despliegue: Vulkan (Linux x86_64 y arm64), CUDA (NVIDIA) y Metal (macOS 14 o superior). El servidor es `zonos3.cpp` compilado desde fuente o mediante los binarios incluidos en `bin/`.
- Requisitos de sistema para los binarios Vulkan: driver Vulkan (Mesa o NVIDIA), `libvulkan1` y glibc 2.38 o superior.
- Latencia: 23 ms hasta el primer audio en la B70 (mediana), frente a 43 ms en stock.
- Throughput: 53,0 segundos de audio por segundo a 16 peticiones concurrentes en la B70.
- Arranque: la primera ejecución compila shaders de GPU (unos 40 segundos); las siguientes arrancan en unos 2 segundos.
- Despliegue alternativo: no se documenta soporte de vLLM, TGI, llama.cpp estándar ni Ollama; el servidor es específico (`zonos3-server`).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos TTS comparables (parámetros, contexto, benchmarks, licencia) para construir una tabla fiable. La comparación directa más relevante es contra la versión stock del mismo ZONOS3-Mini servida con `zonos3.cpp` sin parches, que ya se recoge en las tablas de benchmarks: el Turbo multiplica por cuatro la concurrencia sin stalls en la B70 (8 a 33), casi triplica el throughput de audio (18,3 a 53,0 s/s) y reduce a la mitad el tiempo hasta el primer audio (43 a 23 ms), con el mismo WER de 0,0 %.

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son de Zyphra y cualquier mérito o limitación del modelo base aplica igual. Los parches solo afectan al servidor.
- Los benchmarks se limitan a un conjunto reducido de máquinas y a un commit concreto; el rendimiento en otras GPUs, drivers o versiones de Mesa/Vulkan puede diferir.
- El WER de 0,0 % corresponde a 48 tomas con prompts concretos y no equivale a una evaluación exhaustiva de inteligibilidad en todos los dominios.
- No se documentan idiomas soportados; la cobertura multilingüe del modelo base no está confirmada en esta información.
- No se documentan sesgos, tasas de alucinación ni comportamiento en textos adversariales; al ser TTS, el riesgo principal es de pronunciación incorrecta o prosodia deficiente, no de alucinación de contenido.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero los parches, voces, estudio y servidores son MIT; conviene revisar `licenses/` en el repo para cumplir ambas.
- Los binarios precompilados requieren glibc 2.38 o superior en Linux y macOS 14 o superior en Apple silicon.
- El servidor no es compatible con stacks estándar como vLLM, TGI u Ollama; la integración debe hacerse vía su API HTTP.
- La primera ejecución compila shaders (unos 40 segundos), lo que puede afectar a despliegues en contenedores efímeros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Frosty40/ZONOS3-Mini-B70-Turbo
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
- Repositorio de código del servidor: https://github.com/Zyphra/ZONOS3-Mini
- Commit de referencia: https://github.com/Zyphra/ZONOS3-Mini/commit/a50e14117d99181ba7f28047b451ba03ba1a09a9
- Vídeo de demostración: https://huggingface.co/Frosty40/ZONOS3-Mini-Turbo/resolve/main/media/hi-this-is-zonos.mp4
