# loom-draft/aimlapi-Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-loom

## Resumen

`loom-draft/aimlapi-Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-loom` es un paquete de ejecucion en formato Loom (`.loom` + `model.json`) para el checkpoint GGUF `aimlapi/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-GGUF`, cuantizado en IQ3_S. Lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (sin LLM en el bucle) contra el runtime ROCm `hrx-system`.

El interes del paquete no es el modelo en si, sino el motor: Loom es un runtime alternativo a llama.cpp orientado a GPUs AMD, y esta ficha reporta mediciones comparativas en un AMD Strix Halo a 85 W donde Loom supera a llama.cpp ROCm en decodificacion (+7 % a +14 %) pero pierde de forma muy marcada en prefill (-86 % a -87 %). El modelo subyacente es un Qwen4 de 35B totales con 3B activos (arquitectura MoE, segun el nombre `35B-A3B`) y una variante "uncensored/abliterated".

Es relevante ahora porque documenta el estado embrionario del ecosistema Loom: el propio autor advierte que los programas son de un runtime en borrador y que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre `35B-A3B` sugiere transformer MoE, sin confirmar en la informacion) |
| Parametros totales | 35B (segun el identificador del modelo; no confirmado en la model card) |
| Parametros activos | 3B (segun el identificador del modelo; no confirmado en la model card) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom); llama.cpp configurado con `-c 65536` |
| Tipos de cuantizacion | IQ3_S (GSQ), segun el nombre del fichero `Qwen4-35B-A3B-Uncensored-1.8-IQ3_S-GSQ-head-pilot.gguf` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como `.loom` + `model.json` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO. El identificador `Qwen4-35B-A3B` indica una familia Qwen de cuarta generacion con 35.000 millones de parametros totales y 3.000 millones activos, lo que corresponde a un diseno Mixture-of-Experts, pero la model card no lo detalla. El sufijo `Uncensored-Abliterated` indica que el checkpoint ha sido modificado para eliminar mecanismos de rechazo (abliteration), y `GSQ`/`head-pilot` apuntan a una cuantizacion especifica.

La innovacion tecnica documentada no esta en el modelo sino en el runtime: el paquete incluye programas `.loom` generados por `loom-port` (commit `85a695125d`) contra `ROCm/hrx-system` (commit `cffb8e5e85`), con backports de runtime propios. El autor indica explicitamente que no hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto. Las mediciones emplean espera activa de completions en GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos en una sola pasada.
- Salida limitada a 4.096 tokens por peticion en el preset.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Reasoning effort: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Multilingue: no disponible.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Evaluacion de motores de inferencia en AMD: el paquete sirve para reproducir la comparativa Loom frente a llama.cpp ROCm sobre el mismo GGUF y el mismo runner Strix Halo, con los comandos documentados en la model card.
- Despliegue local en equipos con GPU AMD Strix Halo: con 35B totales y 3B activos en IQ3_S, el modelo cabe en la memoria unificada de estos sistemas y Loom ofrece decodificacion de 52-53,5 tok/s a 85 W.
- Generacion de texto de baja latencia en un solo usuario: el regimen de decodificacion (52-53,5 tok/s con prompts de hasta 32k) es adecuado para asistentes interactivos de un unico usuario, no para servidores multiusuario.
- Procesamiento de documentos largos: los 40.960 tokens de contexto permiten resumir o analizar documentos extensos, aunque el prefill de ~147 tok/s implica unos 220 segundos para llenar 32k tokens.
- Experimentacion con modelos sin censura: al ser una variante abliterated, se usa en investigacion sobre comportamiento de modelos y en tareas donde los filtros de rechazo estorban, con las advertencias legales y de seguridad correspondientes.
- Integracion via API OpenAI-like: cualquier cliente compatible con `/v1/chat/completions` puede apuntar a `127.0.0.1:8080` y usar el modelo con el nombre `Qwen/Qwen4-35B-A3B`.
- Pruebas de portabilidad de kernels: util para desarrolladores que quieran validar los kernels generados por `loom-port` frente a las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`), que en esta publicacion figuran sin evidencia.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, runner y prompts (mediana de 3 sesiones; margen dentro de +-3 % se considera empate):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 53,5 | +7 % |
| Decode tok/s, contexto 2k | 52,8 | +8 % |
| Decode tok/s, contexto 32k | 52,1 | +14 % |
| Prefill tok/s, documento 1k | 147,6 | -86 % |
| Prefill tok/s, documento 2k | 147,4 | -86 % |
| Prefill tok/s, documento 8k | 146,7 | -87 % |
| Prefill tok/s, documento 16k | 146,3 | -86 % |
| Prefill tok/s, documento 32k | 145,8 | -86 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con el preset del paquete y espera activa; sin barrido de ajuste en ninguno de los dos motores; sin drafting en las filas de un stream; Loom cronometrado por el cliente y llama.cpp por su servidor; roofline no calculado. Medicion del 2026-12-19 en el runner X2-LA03-S04-D04, Linux, `hrx-loom` `loom-serve` del commit `85a695125d` de loom-port sobre hrx-system `cffb8e5`.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita. Con 35B parametros en IQ3_S (aproximadamente 3,1-3,5 bits por peso) el peso ronda los 14-16 GB, mas overhead de contexto; el autor lo ejecuta en Strix Halo con memoria unificada y limite de 85 W.
- GPU objetivo documentada: AMD Strix Halo (DevLab Dispatch runner X2-LA03-S04-D04). No hay datos para NVIDIA ni para otras AMD.
- Cabe en GPU de consumo: no confirmado; el runtime Loom es especifico de AMD (`--device=amdgpu://`) y no se documenta soporte para RTX 4090 u otras tarjetas NVIDIA.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull ...`), o compilacion manual de `loom-serve` desde el commit `85a695125d` de loom-port con Bazel. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: decode 52,1-53,5 tok/s (hasta 32k de contexto); prefill 145,8-147,6 tok/s; concurrencia de 1 peticion. No hay datos de latencia por token ni de 4 streams.
- Advertencia de despliegue: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hace falta compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B IQ3_S en Loom) | 35B totales / 3B activos (segun nombre) | 40.960 tokens (preset Loom) | Decode 52,1-53,5 tok/s; prefill ~146 tok/s en Strix Halo | MIT | Hugging Face, runtime en borrador |
| Mismo GGUF en llama.cpp ROCm b1412 | 35B totales / 3B activos | 65.536 tokens (configurado) | Decode ~7-14 % inferior; prefill ~86-87 % superior | MIT (del paquete) | Runtime estable |
| `aimlapi/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-GGUF` (checkpoint base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre alternativas de la misma categoria fuera de la comparativa Loom frente a llama.cpp incluida en la model card.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `85a695125d` y requieren compilar `loom-serve` desde ese commit; ni hrx-loom 0.3.0 ni Lemonade publicados los sirven todavia.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Prefill muy lento: ~146 tok/s frente a llama.cpp implica penalizaciones severas en cargas con prompts largos (un prompt de 32k tarda del orden de 220 s en procesarse).
- Concurrencia limitada a 1 peticion: no apto para servidores multiusuario sin escalado horizontal.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tiene.
- Tool calling y modo thinking no determinados: no asumir su disponibilidad en produccion.
- Modelo "uncensored/abliterated": la eliminacion de mecanismos de rechazo aumenta el riesgo de generar contenido danino, ilegal o sesgado; requiere filtros y politicas de uso propias.
- Riesgo de alucinacion: no hay benchmarks de calidad publicados que permitan acotarlo.
- Licencia MIT declarada en el paquete, pero la licencia y condiciones del checkpoint base `aimlapi/...` no se detallan en la informacion disponible; conviene verificarlas antes de uso comercial.
- Mediciones en un unico tipo de hardware (Strix Halo, 85 W) y con runners que varian entre sesiones; no extrapolables a otras GPUs.
- Idiomas soportados no disponibles.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/aimlapi-Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-loom
- Checkpoint base GGUF: https://huggingface.co/aimlapi/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50524680117
