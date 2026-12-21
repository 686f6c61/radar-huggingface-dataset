# kenhou/Huihui-Qwen4-35B-A3B-Abliterated-JP-aarch64-i8mm

## Resumen

Huihui-Qwen4-35B-A3B-Abliterated-JP-aarch64-i8mm es una cuantizacion GGUF hibrida y un paquete de distribucion para Android del modelo Qwen4-35B-A3B, un LLM multimodal de arquitectura Mixture of Experts (MoE) con vision y 128K de contexto. El linaje es: base Qwen/Qwen4-35B-A3B de Alibaba Qwen, fine-tune abliterated de huihui-ai, version japonesa GGUF de Aikimi, y finalmente esta cuantizacion de kenhou orientada a CPUs ARM `aarch64` con extensiones `i8mm`.

El objetivo del autor es ejecutar un modelo de 35B MoE con vision y 128K de contexto exclusivamente en CPU `aarch64` generica con 16 GB de RAM, sin NPU ni GPU. Para ello combina cuantizacion hibrida (Dense en `Q4_0`, LM Head en `Q4_K`, 256 expertos MoE en `Q2_K`), offload de Per-Layer Embeddings a almacenamiento via `mmap`, un parche propio de `llama.cpp` con GEMM `i8mm`/`sdot` weight-stationary y una APK de Android con UI de chat, vision y API local compatible con OpenAI y Anthropic.

No se ha realizado entrenamiento adicional: es un release de cuantizacion y reempaquetado. La relevancia actual reside en demostrar inferencia de un modelo frontera MoE multimodal en moviles Android de gama alta sin acelerador dedicado, con mejoras medidas de hasta 3,27x en prefill frente a `UD-IQ2_XS` estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con encoder de vision separado (`mmproj-F16.gguf`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B nominales segun nombre del modelo |
| Parametros activos | ~3B (A3B en el nombre del modelo; no se detalla desglose) |
| Longitud de contexto | 128K (131072 tokens, verificado con `-c 131072`) |
| Tipos de cuantizacion | Hibrida: Dense `Q4_0` (KleidiAI), LM Head `Q4_K` (`q4_K_8x8`), MoE 256 expertos `Q2_K` (`q2_K_8x8` + imatrix BF16 de Unsloth), PLE `IQ4_NL`; KV cache `q8_0`; vision encoder `F16` |
| Idiomas soportados | Japones (ja), ingles (en), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards: ~11,7 GiB + ~10,7 GiB), `mmproj-F16.gguf` (~858 MiB), APK Android (~25 MiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer Mixture of Experts de Qwen (Qwen4-35B-A3B) con 256 expertos y aproximadamente 3B de parametros activos, mas un encoder de vision independiente en formato GGUF `F16` tomado de `unsloth/Qwen4-35B-A3B-GGUF`. Sobre esta base se aplico un fine-tune abliterated de huihui-ai (eliminacion de direcciones de rechazo) y una adaptacion al japones por parte de Aikimi. Este repositorio no anade entrenamiento: solo cuantiza y reempaqueta.

Las innovaciones tecnicas de este release son de inferencia, no de entrenamiento. El parche de `llama.cpp` (`llama-cpp-aarch64-i8mm-q2k.patch`, ~36 KiB) implementa un GEMM weight-stationary en `i8mm`/`sdot` para `q2_K_8x8`, prefill MoE con paralelismo entre expertos y `GGML_REPACK_MMAP_FILE`. Ademas, los Per-Layer Embeddings se separan en un segundo shard (`IQ4_NL`) para offload bajo demanda via `mmap`, reduciendo el RSS en memoria. La APK incluye `GGML_CPU_ALL_VARIANTS` (desde `android_armv8.0_1` hasta `android_armv9.2_2`) con seleccion dinamica del backend en tiempo de ejecucion, de modo que dispositivos con `dotprod + i8mm` usan la ruta rapida y los ARMv8.0/8.2 antiguos hacen fallback sin `SIGILL`. La cuantizacion de los expertos MoE emplea una imatrix BF16 de Unsloth.

## Capacidades

- Generacion de texto conversacional en japones, ingles y multilingue.
- Razonamiento y modo de pensamiento (etiquetas think, activables desde la UI con el boton `Think`).
- Generacion de codigo (se menciona codigo Python limpio y codigo en japones en las pruebas verificadas).
- Vision multimodal: descripcion de imagenes en japones con precision (pipeline `image-text-to-text`).
- Contexto largo de 128K tokens, verificado con vision activada.
- Servidor local compatible con OpenAI Chat/Completions API (`/v1/chat/completions`, `/v1/completions`) y con Anthropic Messages API (`/v1/messages`), lo que permite conectar arneses como Claude Code.
- Ejecucion en segundo plano como Foreground Service en Android, con UI de chat y adjunto de imagenes.
- Fijado manual o automatico de nucleos CPU (Big+Mid), ajuste de contexto, batch size, cuantizacion KV y flags CLI adicionales.
- Compatibilidad con `llama.cpp` mediante el parche incluido.

## Casos de uso

- Asistente local en movil Android sin conexion: la APK permite ejecutar el modelo como servicio en segundo plano y exponer una API OpenAI-compatible en `127.0.0.1:18080`, util para aplicaciones de asistencia personal que no pueden depender de la nube.
- Analisis de imagenes en el dispositivo: con `mmproj-F16.gguf` el modelo describe imagenes en japones (verificado con 5,41 tok/s en turno de imagen), adecuado para apps de accesibilidad o catalogacion fotografica sin subir datos a terceros.
- Automatizacion de agentes con Claude Code u otros arneses: al exponer la API Anthropic Messages, herramientas que hablan ese protocolo pueden conectar directamente al servidor local, permitiendo flujos multi-paso de edicion de codigo o consultas tecnicas.
- Procesamiento de documentos largos en japones: los 128K de contexto permiten resumir contratos, manuales o transcripciones extensas en un dispositivo portatil, sin fragmentar el texto.
- Desarrollo y depuracion de pipelines de codigo en japones: el modelo genera codigo Python y japones con calidad verificada, util para entornos educativos o prototipado de scripts en ese idioma.
- Servidor LAN para pequenos equipos: con `-b 512 -ub 512` y bind a `0.0.0.0`, el movil puede actuar como backend de inferencia para otros dispositivos de la red local en tareas de chat y vision.
- Evaluacion de cuantizacion en ARM: el repositorio incluye el parche y las fuentes, lo que permite a investigadores cuantizar sus propios pesos base con la misma receta `i8mm` y comparar rendimiento.

## Benchmarks y rendimiento

Mediciones verificadas en Pixel 9 Pro Fold (Tensor G4, 16 GB RAM, 1x Cortex-X4 + 3x Cortex-A720 + 4x Cortex-A520, UFS 4.0), solo CPU, 4 hilos Big+Mid (`cpu 4-7`), `-b 512 -ub 512`, KV `q8_0`, PLE offload:

| Configuracion | Prefill (PP) | Decode (TG) | RSS / Swap | Notas |
|---|---|---|---|---|
| Baseline `UD-IQ2_XS` (llama.cpp upstream) | 9,92 tok/s (1,2K) | 3,53–5,07 tok/s | 7,52 GiB / bajo | IQ2_XS escalar/NEON estandar |
| Este release (`ARMv9 i8mm + WS + EP + imatrix`) | 20,22–32,43 tok/s | 6,15–7,30 tok/s | 9,6–10,9 GiB / 2,0–2,5G | Hasta 3,27x mas rapido en PP |
| + 128K contexto (`-c 131072`) + vision (`mmproj-F16`) | Verificado | 5,41 tok/s (turno de imagen) | 9,73–10,41 GiB / 2,1G | Carga en caliente 18 s |

Tiempos de arranque: primera ejecucion ~50 s para generar `repack_cache.bin` (~10,3 GB); ejecuciones posteriores ~15–18 s via `mmap`.

## Requisitos de hardware

- VRAM/RAM estimada: ~23,3 GB de almacenamiento para los pesos; RSS en ejecucion de 9,6–10,9 GiB con swap de 2,0–2,5 GB; se recomienda dispositivo con 16 GB de RAM y 35 GB libres de almacenamiento.
- GPU recomendadas: no aplica; el release esta disenado para CPU `aarch64` sin GPU ni NPU.
- Cabe en consumer GPU: no esta planteado para GPU; para GPU se usarian los GGUF base de Aikimi o Unsloth.
- Opciones de despliegue: APK incluida con `llama.cpp aarch64 i8mm`; tambien ejecutable con `llama.cpp` parcheado en dispositivos `aarch64` con `dotprod + i8mm` (Snapdragon 8 Gen 2/3/Elite, Dimensity 9200/9300/9400, Tensor G4/G5, AWS Graviton3/4, Apple Silicon bajo Linux).
- Latencia y throughput: prefill 20,22–32,43 tok/s y decode 6,15–7,30 tok/s en Pixel 9 Pro Fold; decode de 5,41 tok/s con contexto de 128K y vision activa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Pixel 9 Pro Fold, CPU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este release (Huihui-Qwen4-35B-A3B-Abliterated-JP-aarch64-i8mm) | ~35B MoE (~3B activos), 56,4B en metadatos | 128K | PP 20,22–32,43 tok/s; TG 6,15–7,30 tok/s | Apache-2.0 | GGUF + APK en HF |
| Baseline `UD-IQ2_XS` upstream llama.cpp | ~35B MoE | 128K | PP 9,92 tok/s; TG 3,53–5,07 tok/s | Apache-2.0 (heredada) | GGUF en HF |
| Aikimi/Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF | ~35B MoE | no disponible | no disponible | Apache-2.0 | GGUF en HF |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | ~35B MoE | no disponible | no disponible | no disponible | HF |

La comparativa se limita al linaje directo, ya que no se han publicado datos de otros modelos MoE comparables en la informacion disponible.

## Limitaciones y advertencias

- Modelo abliterated: el fine-tune elimina direcciones de rechazo, por lo que puede generar contenido que otros modelos rechazarian; no es adecuado para despliegues sin filtros de seguridad adicionales.
- Cuantizacion agresiva en los expertos MoE (`Q2_K`): aunque se usa imatrix BF16 para mitigar la perdida, cabe esperar degradacion de calidad frente a pesos BF16 o Q4 en tareas de razonamiento complejo.
- El modelo esta orientado al japones; el rendimiento en castellano no ha sido evaluado y puede ser inferior.
- Requiere 16 GB de RAM y 35 GB de almacenamiento libre; en dispositivos con menos memoria el offload a swap puede degradar gravemente la latencia.
- La primera ejecucion necesita generar `repack_cache.bin` (~10,3 GB) durante ~50 s.
- La ruta rapida `i8mm` solo se activa en dispositivos con `dotprod + i8mm`; en ARMv8.0/8.2 se usa fallback mas lento.
- El encoder de vision procede de `unsloth/Qwen4-35B-A3B-GGUF` y no es parte del modelo base; su combinacion con los pesos abliterated esta verificada pero no es un entrenamiento conjunto.
- Licencia Apache-2.0, pero el uso comercial debe respetar tambien las condiciones del modelo base y del fine-tune abliterated.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/kenhou/Huihui-Qwen4-35B-A3B-Abliterated-JP-aarch64-i8mm
- Modelo base (GGUF padre): https://huggingface.co/Aikimi/Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF
- Fine-tune abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Vision encoder: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
