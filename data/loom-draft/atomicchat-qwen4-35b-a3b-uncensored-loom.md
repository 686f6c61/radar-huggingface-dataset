# loom-draft/AtomicChat-Qwen4-35B-A3B-Uncensored-loom

## Resumen

`loom-draft/AtomicChat-Qwen4-35B-A3B-Uncensored-loom` es un paquete de ejecucion en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` (variante `Q4_K_M`, sin modificar). Lo publica el usuario `loom-draft` con licencia MIT y esta orientado a GPUs AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No es un modelo nuevo: es una reempaquetado de un GGUF de terceros para el runtime Loom de ROCm/hrx-system.

El modelo subyacente es un Qwen de 35B de parametros totales con arquitectura MoE de 3B de parametros activos (segun la nomenclatura `35B-A3B`), en una variante "Uncensored" derivada de la familia Qwen4. El paquete anade una API compatible con OpenAI (`/v1/chat/completions`), contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.

Su relevancia es acotada y experimental: el propio autor lo marca como "draft runtime", generado con `loom-port` (`c78994a957`) contra ROCm/hrx-system (`4804a0259e`), y advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo sin compilar `loom-serve` desde ese commit. Ademas, la model card indica que las mediciones de rendimiento y las puertas de correccion sobre Strix Halo "no se han vuelto a medir todavia", por lo que no hay evidencia publicada de calidad ni de velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del checkpoint sugiere MoE; no se detalla en la informacion proporcionada) |
| Parametros totales | 35B (segun nomenclatura `35B-A3B` del checkpoint base) |
| Parametros activos | 3B (segun nomenclatura `35B-A3B` del checkpoint base) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (checkpoint `Qwen4-35B-A3B-Uncensored-AD-Q4_K_M-00001-of-00002.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en `.loom` y `weights.loom` para el runtime Loom) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no hay datos sobre numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. El nombre `35B-A3B` indica un modelo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, pero no se confirma en la model card.

Lo que si se detalla es el empaquetado: `loom-port` (`c78994a957`) genera programas `.loom` a partir del GGUF sin modificar, sin LLM en el bucle. Se incluyen `model.json` y `model.json.lock` (con hashes sha256 verificados por `loom-fetch`), `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. El checkpoint fuente es `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` en el commit `4facfd4`.

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / thinking: estado "no determinado"; no se confirma soporte de etiquetas think ni de reasoning effort.
- Entrada de imagen: no soportada en Loom (la model card indica que el modelo upstream si la tiene).
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en AMD Strix Halo: el paquete esta pensado para ejecutarse en Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve`, lo que permite servir un MoE de 35B en cuantizacion Q4_K_M en un equipo de escritorio con memoria unificada.
- Integracion con Lemonade: una vez que el runtime incluya el commit necesario, `lemonade pull` simplifica el despliegue del paquete en entornos de desarrollo local.
- Chat conversacional con contexto largo: los 40.960 tokens por peticion permiten mantener conversaciones multi-turno extensas o procesar documentos largos en una sola llamada.
- Evaluacion de runtimes alternativos: sirve como banco de pruebas para comparar el runtime Loom frente a llama.cpp sobre el mismo GGUF, aunque las puertas de correccion aun no tienen mediciones registradas.
- Prototipado de agentes: la API compatible con OpenAI facilita conectar clientes existentes, si bien el soporte de tool calling y de bucles multi-turno no esta verificado.
- Experimentacion con modelos "uncensored": para investigadores que quieran evaluar el comportamiento de una variante sin filtros de seguridad en un entorno controlado y local.
- Generacion de texto general en un nodo unico: con 1 peticion concurrente y 4.096 tokens de salida, es adecuado para uso interactivo individual mas que para servicios de alta concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo "no se han vuelto a medir todavia", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured".

## Requisitos de hardware

- VRAM/memoria: no disponible de forma explicita; el checkpoint Q4_K_M de 35B se sirve en memoria unificada de Strix Halo (Ryzen AI Max+ 395).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- GPU consumer: el paquete esta orientado a Strix Halo; no se indica compatibilidad con otras GPUs consumer (NVIDIA, RDNA de escritorio).
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` o compilado desde el commit `c78994a957` de `loom-port`) y Lemonade (`lemonade pull`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; las mediciones no se han vuelto a realizar.
- Ajustes recomendados en la model card: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/AtomicChat-Qwen4-35B-A3B-Uncensored-loom | 35B / 3B activos | 40.960 tokens | MIT | Loom (`.loom`, `model.json`) | Hugging Face, runtime draft |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B / 3B activos | no disponible | MIT | GGUF | Hugging Face |
| Qwen4-35B-A3B (familia base) | 35B / 3B activos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de contexto de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Runtime en borrador: la model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion: todas las puertas de correccion aparecen como no medidas; no hay garantia publicada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput sobre Strix Halo.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de produccion con trafico paralelo.
- Capacidades no verificadas: tool calling, razonamiento, sampling y penalizaciones figuran como "no determinado".
- Vision no soportada en Loom aunque el modelo upstream la tenga.
- Variante "Uncensored": el modelo base ha sido modificado para eliminar filtros de seguridad; no es adecuado para aplicaciones orientadas al publico sin controles adicionales.
- Idiomas soportados no disponibles.
- Licencia MIT declarada, pero sin informacion sobre las condiciones del modelo base ni sobre el origen del dataset de entrenamiento.
- Modelo con 0 descargas y 0 likes en Hugging Face: sin comunidad ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/AtomicChat-Qwen4-35B-A3B-Uncensored-loom
- Checkpoint base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (herramienta de grabacion de video) y a una marca de ropa, y no guardan relacion con este modelo.
