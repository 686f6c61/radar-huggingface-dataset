# loom-draft/Qwen-Qwen3-14B-loom

## Resumen

`loom-draft/Qwen-Qwen3-14B-loom` es un paquete de inferencia para AMD Loom que empaqueta el checkpoint GGUF sin modificar `Qwen/Qwen3-14B-GGUF` (concretamente la cuantizacion Q4_K_M) como programas `.loom` y una tarjeta `model.json`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle) contra ROCm/hrx-system. No es un modelo nuevo ni un fine-tuning: es una distribucion de artefactos de ejecucion derivada del Qwen3-14B base.

Su relevancia es acotada y muy especifica: permite servir Qwen3-14B en GPUs AMD (objetivo declarado: Strix Halo, gfx1151) a traves de un servidor compatible con la API de OpenAI (`/v1/chat/completions`), con un preset de 40.960 tokens de contexto, 1 peticion concurrente y 4.096 tokens maximos de salida. La propia tarjeta advierte de que se trata de un runtime en estado de borrador: la release publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos, y las mediciones de rendimiento y las puertas de correccion en Strix Halo aparecen como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base Qwen3-14B; la tarjeta no la detalla) |
| Parametros totales | 14B (segun el nombre del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Version de tarjeta | `loom-card/3`, generador `7742274` |
| Checkpoint fuente | `Qwen/Qwen3-14B-GGUF` @ `530227a`, fichero `Qwen3-14B-Q4_K_M.gguf` |

## Arquitectura y entrenamiento

La tarjeta no describe arquitectura ni entrenamiento propios: el paquete envuelve el checkpoint Qwen3-14B-GGUF sin modificarlo. Lo que si detalla es el proceso de generacion: `loom-port` (commit `c78994a957`) compila los programas `.loom` contra ROCm/hrx-system (`4804a0259e`) con backports de runtime propios, y `loom-fetch` verifica por sha256 los ficheros fuente fijados en `model.json.lock`. El paquete incluye `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`.

Las innovaciones declaradas son de runtime, no de modelado: espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), pool de memoria de respaldo fijo (`--pool_backing=fixed`) y un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) definidas en `loom-benchmark` (`gates.sh`). Ninguna de esas puertas tiene ejecucion registrada en Strix Halo en el momento de publicar la tarjeta.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Soporte de tool calling: marcado como "not determined" (sin determinar).
- Razonamiento / modo thinking: marcado como "not determined"; reasoning effort no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen y de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): marcado como "not determined".
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Servicio local de chat sobre GPU AMD: desplegar Qwen3-14B en un equipo con Strix Halo (gfx1151) y exponer un endpoint compatible con OpenAI para clientes existentes, aprovechando el contexto de 40.960 tokens.
- Integracion via Lemonade: `lemonade pull loom-draft/Qwen-Qwen3-14B-loom` para incorporar el paquete al flujo de Lemonade, aunque la tarjeta advierte de que la version publicada todavia no puede servirlo.
- Evaluacion de runtime alternativo a llama.cpp: usar las puertas de correccion (`golden`, `compare`, `kl`) para comparar token a token la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF.
- Prototipado de asistentes con documentos largos: el preset de 40.960 tokens permite cargar documentos extensos (la tarjeta cita pruebas de referencia con documentos de 1k a 32k) en un unico turno.
- Entornos de desarrollo en Linux con ROCm: servir el modelo con `loom-serve` y consumirlo con `curl` o cualquier cliente OpenAI, sin dependencias de CUDA.
- Reproducibilidad de artefactos: `loom-fetch` valida por sha256 los ficheros fijados en `model.json.lock`, util para auditar exactamente que checkpoint y versiones de runtime se estan usando.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados en Strix Halo (gfx1151) "not yet re-measured" y que todas las puertas de correccion figuran sin ejecucion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Como referencia del checkpoint, Q4_K_M de un modelo de 14B suele situarse en el entorno de 8-9 GB de pesos, pero la informacion proporcionada no lo confirma.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- Compatibilidad con GPU consumer: no disponible; el paquete esta generado contra ROCm/hrx-system y no se mencionan otras GPU.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han vuelto a medir.
- Nota de ejecucion: la tarjeta recomienda `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed` para reproducir sus ajustes de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/Qwen-Qwen3-14B-loom` | 14B | 40.960 tokens | `.loom` + GGUF Q4_K_M | MIT | Runtime en borrador, solo AMD/ROCm, 1 peticion concurrente |
| `Qwen/Qwen3-14B-GGUF` | 14B | no disponible en la informacion | GGUF | no disponible en la informacion | Checkpoint base sin modificar del que deriva este paquete |
| llama.cpp (referencia citada) | no aplica | no disponible | GGUF | no disponible | Se usa como referencia de correccion (`golden`, `compare`, `kl`) en la tarjeta |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision concreta de ROCm/hrx-system (`4804a0259e`) con backports de loom-port; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo.
- Tool calling, modo thinking y muestreo figuran como "not determined": no se debe asumir su funcionamiento en produccion.
- Concurrencia limitada a 1 peticion simultanea.
- Salida maxima de 4.096 tokens, lo que puede truncar respuestas largas aunque el contexto de entrada sea de 40.960 tokens.
- Sin soporte de imagen ni audio.
- Idiomas soportados no disponibles; la tarjeta no los declara.
- Licencia MIT declarada en la tarjeta, pero la licencia del checkpoint base no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- El repositorio aparece con tamano 0.0 GB y 44 descargas, sin likes: no hay senales de adopcion ni de validacion por parte de la comunidad.
- Los resultados de busqueda web encontrados corresponden a productos no relacionados (Loom de grabacion de pantalla y la marca de ropa Loom), no al runtime AMD Loom.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-14B-loom
- Checkpoint base: https://huggingface.co/Qwen/Qwen3-14B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
