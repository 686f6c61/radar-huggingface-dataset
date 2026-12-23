# loom-draft/yasono-enpitsu-Qwen4-35B-A3B-Enpitsu-JA-loom

## Resumen

`loom-draft/yasono-enpitsu-Qwen4-35B-A3B-Enpitsu-JA-loom` es un paquete de despliegue para el runtime AMD Loom del checkpoint GGUF `Qwen4-35B-A3B-Enpitsu-JA-v2.1-Q4_K_M` (dos fragmentos), un fine-tune en japones del modelo base `yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA`. El autor, `loom-draft`, no publica pesos nuevos: genera programas `.loom` y una tarjeta `model.json` con la herramienta `loom-port` (sin LLM en el bucle) para ejecutar el GGUF sin modificar sobre GPUs AMD Strix Halo.

El interes practico esta en el runtime, no en el modelo: el paquete incluye mediciones frente a llama.cpp ROCm en runners AMD DevLab Dispatch con limite de 85 W, donde Loom logra entre un 8 % y un 15 % mas de velocidad de decodificacion (47,4 tok/s en prompt corto, 46,5 tok/s con 32k de contexto) a costa de un prefill mucho mas lento (aproximadamente un 75-76 % inferior). Es un artefacto en estado de borrador: requiere `hrx-loom` 0.3.0 o una compilacion concreta de `loom-serve`, y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) no tienen evidencia registrada.

La ficha describe tanto el modelo subyacente (Qwen4-35B-A3B, presumiblemente una arquitectura MoE de 35B totales y 3B activos segun el nombre) como el paquete Loom que lo envuelve. La model card no aporta datos de entrenamiento, benchmarks del modelo ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE con 35B totales y 3B activos; no confirmado en la model card) |
| Parametros totales | 35B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | 3B (segun el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF se ejecuta con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (GGUF en dos fragmentos: `Qwen4-35B-A3B-Enpitsu-JA-v2.1-Q4_K_M-00001-of-00002.gguf`) |
| Idiomas soportados | no disponibles (el sufijo `-JA` sugiere especializacion en japones) |
| Licencia | MIT |
| Formato de pesos | GGUF original mas paquete Loom (`.loom` y `model.json`); no se publican safetensors en este repositorio |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento: no hay datos de numero de tokens, composicion del dataset, RLHF/DPO ni innovaciones tecnicas del checkpoint. Lo unico documentado es el empaquetado: `loom-port` (commit `85a695125d`) genera programas `.loom` a partir del GGUF `Qwen4-35B-A3B-Enpitsu-JA-v2.1-Q4_K_M` sin modificar los pesos y sin LLM en el bucle, compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports del propio `loom-port`.

El runtime Loom expone una API compatible con OpenAI (`/v1/chat/completions`), soporta una unica peticion concurrente y un maximo de 4096 tokens de salida por defecto. En la comparativa se ejecuta con `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (pool de memoria preasignado). No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en el preset Loom (65.536 en la configuracion de llama.cpp usada como referencia).
- Concurrencia limitada a 1 peticion simultanea en el preset.
- Maximo de 4096 tokens de salida por defecto (`max_tokens` del preset).
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado; no se documenta si el modelo usa etiquetas think.
- Esfuerzo de razonamiento: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene segun la model card.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete esta pensado para ejecutar el GGUF Q4_K_M en equipos con memoria unificada AMD mediante `loom-serve` o Lemonade, con un rendimiento de decodificacion de 46-47 tok/s a 85 W.
- Evaluacion de runtimes alternativos a llama.cpp: util para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts en tareas de decodificacion, donde Loom gana un 8-15 %.
- Procesamiento de documentos largos en japones: el contexto de 40.960 tokens permite resumir o consultar documentos extensos, aunque el prefill lento (aproximadamente 260-266 tok/s, un 75-76 % por debajo de llama.cpp) penaliza cargas de contexto muy grandes.
- Desarrollo de integraciones con API OpenAI: el endpoint `/v1/chat/completions` permite conectar clientes existentes sin adaptadores, con la limitacion de una sola peticion concurrente.
- Experimentacion con el ecosistema Loom: el paquete sirve como referencia para validar `loom-port` y `loom-serve` en su revision de borrador `85a695125d`, antes de que las versiones publicadas de `hrx-loom` incluyan ese commit.
- Chat conversacional de un solo usuario: con 4096 tokens de salida y 40.960 de contexto, encaja en escenarios interactivos individuales, no en servicios multiusuario de alta concurrencia.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W (mediana de 3 sesiones; medicion del 2026-12-20):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,4 | +8 % |
| Decode tok/s, contexto 2k | 46,7 | +8 % |
| Decode tok/s, contexto 32k | 46,5 | +15 % |
| Prefill tok/s, documento 1k | 261,0 | -75 % |
| Prefill tok/s, documento 2k | 262,7 | -76 % |
| Prefill tok/s, documento 8k | 260,8 | -76 % |
| Prefill tok/s, documento 16k | 266,1 | -76 % |
| Prefill tok/s, documento 32k | 266,1 | -75 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: llama.cpp se ejecuta con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con el preset del paquete y espera activa. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. La comparativa de 4 streams no tiene valor registrado. No se publican benchmarks del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; un GGUF Q4_K_M de 35B totales requiere aproximadamente 20-22 GB de memoria, aunque la model card no lo cifra.
- GPU objetivo: AMD Strix Halo (memoria unificada), medido en runners AMD DevLab Dispatch con limite de 85 W.
- Compatibilidad con GPU consumer: no disponible; el paquete esta dirigido a AMD via ROCm/hrx-system, no se menciona soporte en NVIDIA ni en GPUs consumer discretas.
- Despliegue: Lemonade (`lemonade pull loom-draft/yasono-enpitsu-Qwen4-35B-A3B-Enpitsu-JA-loom`) o `loom-serve` desde `hrx-loom[hf]==0.3.0`; para esta revision de borrador hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel.
- Throughput medido: 46,5-47,4 tok/s de decodificacion y 260-266 tok/s de prefill en Strix Halo a 85 W.
- Latencia: no disponible.
- Concurrencia: 1 peticion simultanea en el preset.

## Comparativa con modelos similares

| Aspecto | Este paquete (Qwen4-35B-A3B Enpitsu-JA en Loom) | Mismo GGUF en llama.cpp ROCm b1413 | Modelo base `yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA` |
|---|---|---|---|
| Parametros | 35B totales / 3B activos (segun nombre) | Igual | Igual |
| Contexto | 40.960 tokens por peticion | 65.536 (`-c 65536`) | no disponible |
| Decode (Strix Halo, 85 W) | 47,4 tok/s (prompt corto) | Aproximadamente 43,9 tok/s (Loom +8 %) | no disponible |
| Prefill | 260-266 tok/s | Aproximadamente 1.080-1.100 tok/s (Loom -75/-76 %) | no disponible |
| Licencia | MIT | MIT (mismo checkpoint) | MIT |
| Formato | `.loom` + `model.json` sobre GGUF | GGUF | no disponible |
| Estado | Borrador, requiere compilacion concreta | Version estable publicada | Publicado en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` `85a695125d`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card; no hay verificacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- Prefill mucho mas lento que llama.cpp: entre un 75 % y un 76 % inferior en documentos de 1k a 32k tokens, lo que penaliza tareas con prompts largos.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Concurrencia de una sola peticion: no apto para servicios multiusuario sin cambios en el runtime.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tiene.
- Tool calling, razonamiento y muestreo sin determinar en la model card.
- Idiomas no documentados; el sufijo `-JA` sugiere foco en japones, pero no se detalla cobertura multilingue.
- Riesgo de alucinacion y sesgos: no documentados; al ser un fine-tune en japones de un modelo Qwen, cabe esperar el comportamiento del modelo base, pero no hay datos publicados.
- Mediciones realizadas en runners AMD DevLab Dispatch que varian entre sesiones; los margenes dentro de +-3 % se consideran empate.
- Descargas y likes muy bajos (80 descargas, 0 likes en el momento de la consulta), lo que limita la validacion por parte de la comunidad.
- La busqueda web no devolvio informacion relevante sobre este modelo: los resultados corresponden a la herramienta de grabacion de pantalla Loom y a la marca de ropa Loom, sin relacion con el runtime AMD Loom.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/yasono-enpitsu-Qwen4-35B-A3B-Enpitsu-JA-loom
- Modelo base: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch run 50684769902): https://github.com/loom-fun/loom-port/actions/runs/50684769902
- `info.json` con throughput y techos roofline: https://huggingface.co/loom-draft/yasono-enpitsu-Qwen4-35B-A3B-Enpitsu-JA-loom/blob/main/info.json
