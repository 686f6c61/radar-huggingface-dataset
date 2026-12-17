# loom-draft/bartowski-Qwen_Qwen3-Coder-Next-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3-Coder-Next-loom` es un paquete de despliegue en formato Loom para el checkpoint GGUF `Qwen_Qwen3-Coder-Next-Q4_K_M.gguf` de bartowski, derivado del modelo Qwen3-Coder-Next de Alibaba (familia Qwen). No es un modelo nuevo ni un fine-tune: es una reempaquetadura generada automaticamente con la herramienta `loom-port` que traduce el grafo del GGUF a programas `.loom` ejecutables sobre el runtime `hrx-loom` (ROCm/hrx-system), orientado a GPUs AMD, en particular la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

Su relevancia es de infraestructura mas que de modelado: permite servir un modelo de codigo de gran tamano en hardware AMD integrado mediante un runtime alternativo a llama.cpp, con API compatible con OpenAI (`/v1/chat/completions`). El paquete esta marcado por el propio autor como *draft runtime*: los programas se generaron contra una revision concreta de `hrx-loom` no incluida en la version publicada 0.3.0, y las mediciones de rendimiento y las puertas de correccion en Strix Halo aun no se han vuelto a medir.

El repositorio tiene 0 descargas y 0 likes, fue creado el 17 de diciembre de 2026 y su tamano declarado es de 0.0 GB, por lo que debe considerarse un artefacto experimental y no una distribucion estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen3-Coder-Next; el paquete es un grafo Loom generado desde GGUF) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite configurado en el preset del paquete) |
| Tipos de cuantizacion | Q4_K_M (unica variante incluida en este paquete) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen_Qwen3-Coder-Next-Q4_K_M.gguf`) convertido a programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Runtime | `hrx-loom` (ROCm/hrx-system), backend `amdgpu://` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen3-Coder-Next (tipo de transformer, numero de capas, atencion, datos de entrenamiento, tokens vistos, RLHF/DPO). Lo unico documentado es el proceso de empaquetado: `loom-port` (commit `c78994a957`) lee el GGUF `Qwen_Qwen3-Coder-Next-Q4_K_M.gguf` del repositorio `bartowski/Qwen_Qwen3-Coder-Next-GGUF` (revision `d32741c`) y genera programas `.loom` y un `model.json` sin intervencion de un LLM en el bucle. El paquete se construyo contra ROCm/hrx-system `4804a0259e` con backports del runtime de loom-port.

Las innovaciones tecnicas relevantes pertenecen al runtime, no al modelo: ejecucion del grafo en GPUs AMD via `amdgpu://`, opcion `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` para reservar el pool de memoria por adelantado en lugar de crecimiento elastico. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json`, `REPORT.md` y un `model.json.lock` con hashes sha256 verificados por `loom-fetch`.

## Capacidades

- Generacion de texto y codigo: hereda las capacidades del checkpoint Qwen3-Coder-Next subyacente, aunque la model card no las detalla.
- Conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Tool calling: estado "no determinado" en la tabla de caracteristicas del paquete.
- Razonamiento / modo thinking: no aplicable segun la tarjeta.
- Razonamiento con esfuerzo configurable (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente de codigo local en estaciones de trabajo AMD: servir el modelo con `loom-serve` en una APU Strix Halo para autocompletado y explicacion de codigo sin depender de la nube, aprovechando el contexto de 40.960 tokens para incluir varios ficheros en el prompt.
- Evaluacion de runtimes alternativos: comparar la salida de Loom frente a llama.cpp sobre el mismo GGUF usando las puertas `golden`, `compare` y `kl` descritas en la tarjeta, como banco de pruebas de correccion numerica.
- Integracion en Lemonade: desplegar el paquete con `lemonade pull loom-draft/bartowski-Qwen_Qwen3-Coder-Next-loom` para exponer un endpoint local compatible con OpenAI a herramientas que ya hablan ese protocolo.
- Prototipado de pipelines de generacion de codigo: consumir el endpoint `/v1/chat/completions` desde scripts o agentes que necesiten un backend local con limite de 4.096 tokens de salida por respuesta.
- Analisis de documentos largos de codigo: con 40.960 tokens de contexto, resumir o localizar defectos en repositorios pequenos o medianos en una sola peticion.
- Investigacion sobre portabilidad GGUF a Loom: usar el paquete como referencia para estudiar como `loom-port` traduce operadores de un GGUF cuantizado Q4_K_M a programas `.loom` y que puertas de correccion debe superar.
- Pruebas de rendimiento en gfx1151: medir latencia y throughput de Loom frente a llama.cpp en Ryzen AI Max+ 395 una vez que el autor publique las remediciones pendientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete esta orientado a memoria unificada de APU (Strix Halo), no a VRAM dedicada; el checkpoint es Q4_K_M, pero no se publica el tamano en bytes del repo (0.0 GB declarados) ni el consumo real.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) mediante backend `amdgpu://` de `hrx-loom`.
- GPU NVIDIA: no soportadas por este paquete, que depende de ROCm/hrx-system.
- Cabe en GPU consumer: si, en el sentido de que el objetivo declarado es una APU con memoria unificada; no hay datos para GPUs consumer AMD o NVIDIA discretas.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade como cliente. La tarjeta advierte que la version publicada `hrx-loom 0.3.0` y Lemonade aun no pueden servir estos programas: hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp estan pendientes de repetir.
- Concurrencia: 1 peticion simultanea, lo que limita el throughput agregado en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/bartowski-Qwen_Qwen3-Coder-Next-loom` | No disponible | 40.960 tokens | Loom (`.loom`) desde GGUF Q4_K_M | MIT | Paquete draft para AMD Strix Halo; sin benchmarks publicados |
| `bartowski/Qwen_Qwen3-Coder-Next-GGUF` | No disponible | No disponible | GGUF (incluye Q4_K_M) | MIT (segun este paquete) | Checkpoint de origen; ejecutable con llama.cpp |
| Qwen3-Coder-Next (modelo original de Qwen) | No disponible | No disponible | Pesos originales | No disponible | Modelo base del que deriva el GGUF |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra una revision de `hrx-loom` no incluida en la version publicada 0.3.0; Lemonade y `hrx-loom 0.3.0` no pueden servirlos sin compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: todas las puertas de correccion aparecen como "not yet re-measured"; no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo para este paquete.
- Tool calling y muestreo sin determinar: la tarjeta marca ambas capacidades como "not determined", lo que impide garantizar su funcionamiento en produccion.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por respuesta.
- Repositorio sin traccion: 0 descargas y 0 likes; creado y actualizado el mismo dia, sin historial de mantenimiento.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base Qwen3-Coder-Next no se detalla en la informacion disponible; conviene verificar los terminos del modelo original antes de uso comercial.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Dependencia de hardware AMD: el backend `amdgpu://` y la configuracion `completion_spin_ns` estan pensados para gfx1151; no hay soporte declarado para otras GPUs.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3-Coder-Next-loom
- Checkpoint GGUF de origen: https://huggingface.co/bartowski/Qwen_Qwen3-Coder-Next-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
