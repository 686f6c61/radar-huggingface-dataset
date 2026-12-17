# loom-draft/unsloth-flint-loom

## Resumen

`loom-draft/unsloth-flint-loom` es un paquete Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `unsloth/flint-GGUF`, concretamente el fichero `flint-UD-Q4_K_XL.gguf`. El autor del paquete es `loom-draft` y la generacion se ha realizado con la herramienta `loom-port` (commit `c78994a957`), sin ningun LLM en el bucle, compilada contra ROCm/hrx-system `4804a0259e` con backports de runtime.

El paquete esta orientado a ejecutar el modelo sobre GPUs AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), a traves del servidor `loom-serve` y de una API compatible con OpenAI (`/v1/chat/completions`). No es un finetune ni un modelo nuevo: es una reempaquetado del GGUF original de Unsloth para el ecosistema Loom.

Su relevancia es experimental: se trata de un runtime en estado de borrador (draft), no servible con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade, y sin mediciones de rendimiento ni evidencia de gates de correccion registradas para Strix Halo. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del checkpoint `unsloth/flint-GGUF`, no detallada en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (unsloth dynamic quant, Q4_K_XL) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`flint-UD-Q4_K_XL.gguf`) empaquetado como programas `.loom` y `weights.loom` |

Otros datos del paquete: esquema de tarjeta `loom-card/3`, generador de tarjeta `7742274`, checkpoint fuente `unsloth/flint-GGUF` en revision `20468ed`. Tamano del repo en Hugging Face: 0,0 GB (sin pesos publicados en el propio repo; se obtienen via `loom-fetch`). Maximo de tokens de salida: 4.096 (preset `max_tokens`). Concurrencia: 1 peticion simultanea.

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo subyacente (tipo de transformer, numero de capas, dimensiones, atencion, etc.), ni sobre el dataset de entrenamiento, numero de tokens, composicion o si hubo RLHF/DPO. Todo lo anterior corresponde al checkpoint `unsloth/flint-GGUF`, que esta fuera del alcance de la informacion proporcionada.

Lo que si se documenta es la capa de empaquetado: `loom-port` genera kernels y programas Loom a partir del GGUF sin modificar el checkpoint. El paquete incluye `model.json` y `model.json.lock` (con hashes sha256 verificados por `loom-fetch`), `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. La generacion se hizo con el commit `c78994a957` de loom-port contra ROCm/hrx-system `4804a0259e`, con backports de runtime propios. El servidor expone una API estilo OpenAI y soporta opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, con consumo de CPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Capacidades

- Generacion de texto conversacional mediante API `/v1/chat/completions` compatible con OpenAI.
- Contexto de 40.960 tokens por peticion.
- Maximo de 4.096 tokens de salida por peticion.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "no determinado" en la informacion proporcionada.
- Razonamiento / thinking: estado "no determinado".
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, etc.): estado "no determinado".
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de runtimes AMD: el paquete sirve para probar `loom-serve` sobre Strix Halo (gfx1151) con un GGUF real y comparar la salida frente a llama.cpp. Es adecuado porque el propio paquete define gates de correccion (`golden`, `compare`, `kl`, `sampling`, etc.) pensados para esa comparacion, aunque aun no hay mediciones registradas.
- Desarrollo de kernels y backends Loom: los programas `.loom` generados permiten a desarrolladores de hrx-system validar la generacion de codigo de `loom-port` sobre un checkpoint cuantizado en Q4_K_XL.
- Chat local en un equipo con Ryzen AI Max+ 395: con 40.960 tokens de contexto y una API OpenAI, se puede usar como asistente local en una estacion de trabajo con GPU integrada AMD, siempre que se compile `loom-serve` desde el commit indicado.
- Pruebas de integracion con clientes OpenAI: al exponer `/v1/chat/completions`, se puede apuntar cualquier cliente compatible (SDKs, frameworks de agentes) al endpoint `http://127.0.0.1:8080` para validar compatibilidad de protocolo.
- Banco de pruebas de cuantizacion: al fijar el fichero `flint-UD-Q4_K_XL.gguf` y sus hashes, sirve para reproducir mediciones de calidad (KL frente a la matematica exacta en f32, divergencias greedy frente a llama.cpp) en un entorno controlado.
- Validacion de despliegue con Lemonade: el flujo `lemonade pull loom-draft/unsloth-flint-loom` permite probar la integracion del paquete en el gestor de modelos de Lemonade, aunque con la advertencia de que las versiones publicadas aun no pueden servirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La seccion de rendimiento del paquete indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir". Todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete esta orientado a Strix Halo (gfx1151), que usa memoria unificada, pero no se publican cifras de consumo.
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- Otras GPU: no disponible.
- Compatibilidad con GPU consumer: no disponible; el runtime es especifico de AMD (ROCm/hrx-system) y no se menciona soporte para NVIDIA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque las versiones publicadas no sirven este paquete y hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con Bazel) y Lemonade (`lemonade pull loom-draft/unsloth-flint-loom`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponible. El paquete menciona el ajuste `completion_spin_ns=4294967295` como el usado en las mediciones de rendimiento de la tarjeta, pero no se incluyen valores.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparacion cuantitativa. Como referencia estructural, el paquete se apoya en el mismo checkpoint que `unsloth/flint-GGUF` (formato GGUF, cuantizacion UD-Q4_K_XL), pero no se ofrecen cifras de parametros, contexto ni calidad para comparar.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de loom-port `c78994a957` con backports de runtime; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit.
- Sin mediciones de rendimiento ni de correccion: todos los gates aparecen como "not yet re-measured" para Strix Halo, por lo que no hay evidencia publicada de que la salida coincida con llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo figuran como "not determined"; no deben asumirse en produccion.
- Concurrencia de 1 peticion: el servidor no escala a cargas concurrentes.
- Limite de salida de 4.096 tokens por peticion, aunque el contexto de entrada sea de 40.960.
- Dependencia de hardware AMD: el despliegue documentado es exclusivamente sobre ROCm/hrx-system y gfx1151; no hay soporte declarado para otras plataformas.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Riesgo de alucinacion y sesgos: no disponible; no hay informacion sobre evaluaciones de seguridad, sesgos ni tasas de alucinacion del checkpoint subyacente.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes (hrx-loom, loom-port, ROCm) cuyas condiciones no se detallan en la informacion proporcionada.
- Repo sin pesos: el tamano del repositorio es 0,0 GB; los pesos se descargan desde el checkpoint fuente mediante `loom-fetch`, lo que anade una dependencia de red y de verificacion de hashes.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-flint-loom
- Checkpoint base: https://huggingface.co/unsloth/flint-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
