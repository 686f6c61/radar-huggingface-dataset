# loom-draft/LiquidAI-LFM2.5-2.6B-loom

## Resumen

LiquidAI-LFM2.5-2.6B-loom es un paquete de despliegue para la plataforma Loom (runtime de inferencia sobre ROCm/hrx-system) generado a partir del checkpoint GGUF sin modificar `LiquidAI/LFM2.5-2.6B-GGUF` en cuantizacion Q4_K_M. Lo publica el usuario loom-draft y contiene programas `.loom` junto con una tarjeta `model.json`, producidos con la herramienta loom-port sin intervencion de un LLM en el proceso.

No se trata de un modelo nuevo ni de un fine-tuning: es una empaquetadura de inferencia orientada a GPUs AMD Strix Halo (APU con memoria unificada), que expone el modelo base a traves de una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia es practica: permite servir LFM2.5-2.6B en hardware AMD con un backend alternativo a llama.cpp, con mediciones de rendimiento publicadas frente a llama.cpp ROCm y Vulkan.

El modelo subyacente, LFM2.5-2.6B de LiquidAI, es un modelo de ~2.6B parametros en formato GGUF cuantizado a Q4_K_M. La informacion disponible no detalla arquitectura, datos de entrenamiento ni capacidades del modelo base mas alla de lo que reporta esta tarjeta de paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-2.6B; no se detalla en la informacion proporcionada) |
| Parametros totales | ~2.6B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Backend | Loom sobre ROCm/hrx-system (AMD) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna del modelo base LFM2.5-2.6B (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, RLHF/DPO, etc.). Lo unico documentado es el proceso de empaquetado: loom-port genera programas `.loom` y una tarjeta `model.json` a partir del GGUF `LFM2.5-2.6B-Q4_K_M.gguf` sin modificar los pesos, y sin usar un LLM en el bucle de generacion.

El paquete se construyo con loom-port commit `c78994a957`, compilado contra ROCm/hrx-system `4804a0259e` con backports del runtime. La tarjeta advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas; hasta que una release de hrx-loom incluya esa revision, es necesario compilar `loom-serve` desde el mismo commit de loom-port. No se documentan innovaciones tecnicas del modelo base (decodificacion especulativa, atencion lineal, etc.); de hecho, la tarjeta indica que no hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Maximo de 4.096 tokens de salida configurado en el preset.
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la tarjeta del paquete.
- Razonamiento / modo thinking: no determinado en la tarjeta del paquete.
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable (sin MTP head ni drafter).
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Capacidades multilingues: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no determinadas en la informacion disponible.

## Casos de uso

- Servicio local de chat en APUs AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, lo que permite usarlo como backend de asistentes y aplicaciones de chat en equipos con memoria unificada sin GPU dedicada.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede resumir o analizar documentos extensos en una sola llamada; las mediciones de prefill muestran 4.318-4.683 tok/s en documentos de 1k-8k tokens y 2.943 tok/s en 32k, adecuado para cargas de analisis de texto.
- Evaluacion de rendimiento de backends de inferencia: la tarjeta publica comparativas frente a llama.cpp ROCm y Vulkan en el mismo GGUF y hardware, por lo que es util como referencia para decidir entre motores de inferencia en AMD.
- Desarrollo y pruebas de integraciones OpenAI: al exponer `/v1/chat/completions`, sirve para validar clientes, prompts y flujos de aplicacion contra un modelo local de ~2.6B antes de escalar a modelos mayores.
- Prototipado de asistentes conversacionales con presupuesto de hardware limitado: la cuantizacion Q4_K_M reduce el peso del modelo y el runtime Loom esta optimizado para Strix Halo a 85 W, lo que encaja en entornos de escritorio o laboratorio.
- Pipelines de generacion de texto por lotes de una sola peticion: con 1 peticion concurrente y 4.096 tokens de salida maximos, es adecuado para tareas secuenciales de generacion (resumenes, extraccion, redaccion) donde no se requiere paralelismo.

## Benchmarks y rendimiento

La tarjeta publica mediciones del runtime Loom frente a llama.cpp (`llamacpp-rocm/b1411`) sobre AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. Valores medianos de 6 sesiones; margen frente al mejor llama.cpp (ROCm o Vulkan):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 111,6 | +0 % |
| Decode, contexto 2k | 107,3 | +2 % |
| Decode, contexto 32k | 72,8 | -14 % |
| Prefill, documento 1k | 4.318,2 | +31 % |
| Prefill, documento 2k | 4.366,2 | +31 % |
| Prefill, documento 8k | 4.683,2 | +42 % |
| Prefill, documento 16k | 3.866,6 | +24 % |
| Prefill, documento 32k | 2.943,3 | +7 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Notas de metodologia: llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`; sin barrido de ajuste en ninguno de los dos motores; un margen dentro de +-3 % se considera empate. Medicion del 2026-12-17 en runner DevLab Dispatch X2-LA03-S04-D08.

No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el modelo base es de ~2.6B parametros en Q4_K_M y el paquete esta orientado a memoria unificada de AMD Strix Halo.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada); las mediciones se hicieron en runners AMD DevLab Dispatch Strix Halo a 85 W.
- Compatibilidad con GPU consumer: no se documenta soporte para GPUs NVIDIA u otras; el runtime es ROCm/hrx-system sobre AMD.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `c78994a957` de loom-port), Lemonade (`lemonade pull loom-draft/LiquidAI-LFM2.5-2.6B-loom`), y `loom-fetch` para descargar el paquete. llama.cpp se usa solo como referencia de comparacion, no como backend del paquete.
- Latencia y throughput: decode de 72,8-111,6 tok/s segun contexto; prefill de 2.943-4.683 tok/s segun tamano de documento (Strix Halo, 85 W, espera activa).
- Advertencia de despliegue: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LiquidAI-LFM2.5-2.6B-loom (este paquete) | ~2.6B | 40.960 tokens | `.loom` + `model.json` (GGUF Q4_K_M base) | MIT | Runtime Loom sobre ROCm; 1 peticion concurrente; draft runtime |
| LiquidAI/LFM2.5-2.6B-GGUF | ~2.6B | no disponible | GGUF | MIT (segun este paquete) | Checkpoint base sin modificar; sirve en llama.cpp y otros motores GGUF |
| llama.cpp ROCm (motor, no modelo) | n/a | configurable (`-c 65536` en la comparativa) | GGUF | MIT | Referencia de rendimiento en la tarjeta: decode hasta +14 % en 32k, prefill hasta -42 % frente a Loom |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete en estado de draft: las releases publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo; requiere compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Solo 1 peticion concurrente: no apto para cargas con paralelismo alto sin desplegar varias instancias.
- Maximo de 4.096 tokens de salida por peticion (preset `max_tokens`).
- Rendimiento inferior a llama.cpp en decode con contexto de 32k (-14 %).
- Tool calling, razonamiento/thinking y muestreo: no determinados en la tarjeta; no asumir su funcionamiento en produccion.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la tarjeta, por lo que no hay verificacion publicada de que los kernels generados coincidan con las implementaciones de referencia.
- Sin decodificacion especulativa: no hay MTP head en el GGUF ni drafter publicado para este modelo.
- Sin soporte de imagen ni audio.
- Idiomas soportados no disponibles; riesgo de alucinacion y sesgos del modelo base no documentados en la informacion proporcionada.
- Licencia MIT segun los metadatos del paquete; verificar las condiciones del modelo base LiquidAI/LFM2.5-2.6B-GGUF antes de uso comercial.
- El repositorio figura con 0.0 GB de tamano y 56 descargas, lo que sugiere un paquete pequeno y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-2.6B-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50128242355
- `info.json` del paquete: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-2.6B-loom/blob/main/info.json
