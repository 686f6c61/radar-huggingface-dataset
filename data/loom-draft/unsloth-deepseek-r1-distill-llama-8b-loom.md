# loom-draft/unsloth-DeepSeek-R1-Distill-Llama-8B-loom

## Resumen

`loom-draft/unsloth-DeepSeek-R1-Distill-Llama-8B-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `unsloth/DeepSeek-R1-Distill-Llama-8B-GGUF`, en su variante cuantizada `UD-Q4_K_XL`. El modelo subyacente es DeepSeek-R1-Distill-Llama-8B: un Llama-3.1-8B ajustado por destilacion de DeepSeek-R1 para razonamiento paso a paso. El autor del paquete es `loom-draft`, y la generacion la realiza la herramienta `loom-port` (sin intervencion de un LLM en el bucle), compilando los programas Loom contra ROCm/hrx-system.

La relevancia de esta ficha es acotada: no es un modelo nuevo, sino un empaquetado para el runtime Loom orientado a GPU AMD (en particular Strix Halo, gfx1151). El paquete expone un servidor compatible con la API de OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por peticion, 4.096 tokens maximos de salida y una sola peticion concurrente. Es un **draft runtime**: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia, y las mediciones de rendimiento y las puertas de correccion no estan re-medidas.

El repositorio tiene 0.0 GB y 0 descargas, lo que indica que es un artefacto de borrador recien publicado, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama-3.1-8B, destilado de DeepSeek-R1); no disponible el detalle de capas y dimensiones |
| Parametros totales | 8B (segun el nombre del checkpoint base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unsloth Dynamic Quant) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado en programas `.loom` y `weights.loom` |
| Tamano del repo | 0.0 GB |
| Pipeline | no disponible |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Tool calling | no aplicable (segun la model card) |
| Decodificacion especulativa | no aplicable |
| Entrada de imagen / audio | no aplicable |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-R1-Distill-Llama-8B, un Llama-3.1-8B de 8.000 millones de parametros ajustado mediante destilacion a partir de DeepSeek-R1. La model card del paquete no aporta datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo original y no esta incluida en la informacion disponible.

El paquete Loom no modifica los pesos: la model card indica explicitamente "unmodified GGUF checkpoint" respecto a `unsloth/DeepSeek-R1-Distill-Llama-8B-GGUF` (`DeepSeek-R1-Distill-Llama-8B-UD-Q4_K_XL.gguf`, revision `615f893`). La innovacion tecnica del paquete es el propio runtime: `loom-port` genera programas `.loom` a partir del GGUF y los compila contra ROCm/hrx-system. El paquete se sirve con `loom-serve` y `loom-fetch`, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). Es un artefacto de borrador: las puertas de correccion (kernel_tests, golden, compare, kl, consistency, sampling, logits, decision) aparecen como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto y razonamiento paso a paso, heredados del ajuste por destilacion de DeepSeek-R1 (la model card marca "reasoning / thinking" como "not determined").
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por peticion (preset).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: no aplicable segun la model card.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen y audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de runtimes AMD: el paquete sirve para probar el runtime Loom sobre GPU AMD (Strix Halo, gfx1151) con un modelo de 8B cuantizado en Q4_K_XL, comparando comportamiento frente a llama.cpp cuando se re-midan las puertas de correccion.
- Prototipado de razonamiento en local: con 40.960 tokens de contexto se pueden plantear problemas de razonamiento y matematicas de varios pasos en una sola peticion, aunque la salida esta limitada a 4.096 tokens.
- Servidor local compatible con OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente (por ejemplo, un script con `curl` o un cliente OpenAI) a `http://127.0.0.1:8080` sin adaptar el codigo de la aplicacion.
- Pruebas de integracion con Lemonade: el paquete se puede traer con `lemonade pull loom-draft/unsloth-DeepSeek-R1-Distill-Llama-8B-loom`, util para validar el flujo de distribucion de paquetes Loom (con la advertencia de que la version publicada de Lemonade no lo sirve todavia).
- Investigacion de cuantizacion UD-Q4_K_XL: permite medir el comportamiento de la cuantizacion dinamica de unsloth sobre el checkpoint destilado en un runtime distinto de llama.cpp.
- Banco de pruebas de correccion: el paquete incluye un conjunto de puertas (`gates.sh`) pensado para validar kernels generados frente a implementaciones de referencia, util para quien desarrolle o audite el runtime Loom.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de rendimiento en Strix Halo (gfx1151) "not yet re-measured" y que las puertas de correccion aparecen sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, un modelo de 8B en Q4_K_XL suele ocupar del orden de 5-6 GB de pesos, pero la model card no publica cifras.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- GPU recomendadas: no disponible; el paquete esta orientado a GPU AMD via ROCm/hrx-system, no a NVIDIA.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` o compilando `loom-serve` desde el commit `c78994a957` de loom-port con Bazel), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull`), aunque la version publicada de Lemonade no puede servirlo todavia.
- Latencia y throughput: no disponibles; la model card indica que las mediciones no estan re-medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `loom-draft/unsloth-DeepSeek-R1-Distill-Llama-8B-loom` | 8B | 40.960 tokens por peticion | MIT | Paquete Loom (borrador), 0 descargas |
| `unsloth/DeepSeek-R1-Distill-Llama-8B-GGUF` | 8B | no disponible en esta ficha | MIT (segun el paquete) | GGUF en Hugging Face |
| DeepSeek-R1-Distill-Llama-8B (original) | 8B | no disponible en esta ficha | MIT | Pesos en Hugging Face |

La comparativa se limita a variantes del mismo checkpoint: el paquete Loom no cambia pesos, solo el formato de despliegue. No hay datos de benchmarks en la informacion disponible para comparar rendimiento.

## Limitaciones y advertencias

- Es un **draft runtime**: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo: no hay evidencia registrada de correccion.
- No hay mediciones de rendimiento en Strix Halo.
- Concurrencia de 1 peticion: no es adecuado para cargas con multiples usuarios simultaneos.
- Salida maxima de 4.096 tokens: puede truncar cadenas de razonamiento largas.
- Tool calling, decodificacion especulativa, vision y audio no estan soportados.
- El estado de "reasoning / thinking" y de "sampling" figura como "not determined".
- El repositorio tiene 0 descargas y 0.0 GB, lo que sugiere un artefacto sin uso ni validacion comunitaria.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del checkpoint base antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-DeepSeek-R1-Distill-Llama-8B-loom
- Checkpoint base: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Llama-8B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
