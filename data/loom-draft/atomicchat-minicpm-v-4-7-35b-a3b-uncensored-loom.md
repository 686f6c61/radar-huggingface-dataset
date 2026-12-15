# loom-draft/AtomicChat-MiniCPM-V-4.7-35B-A3B-Uncensored-loom

## Resumen

`loom-draft/AtomicChat-MiniCPM-V-4.7-35B-A3B-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `AtomicChat/MiniCPM-V-4.7-35B-A3B-Uncensored-GGUF` (variante `AD-Q6_K`). No es un modelo entrenado desde cero ni un ajuste fino nuevo: es un artefacto de portabilidad que traduce los pesos GGUF a un runtime propio orientado a GPU AMD ROCm (gfx1151, "Strix Halo").

El modelo subyacente pertenece a la familia MiniCPM-V de OpenBMB en su variante 4.7, con 35.000 millones de parametros totales y 3.000 millones activos (arquitectura MoE, segun la nomenclatura `35B-A3B`). La variante "Uncensored" procede de AtomicChat y elimina las capas de rechazo del ajuste original. El paquete Loom expone una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por peticion.

Su relevancia es acotada pero tecnica: muestra el estado incipiente del ecosistema Loom/hrx-loom para servir modelos MoE grandes en hardware AMD integrado. Es un runtime en borrador, sin mediciones publicadas en esta tarjeta y con la entrada de imagen deshabilitada, por lo que no es apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia MiniCPM-V 4.7; detalles internos no disponibles) |
| Parametros totales | 35B (segun nomenclatura `35B-A3B`) |
| Parametros activos | 3B (segun nomenclatura `35B-A3B`) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | Q6_K (checkpoint `AD-Q6_K.gguf`); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`.loom`, `weights.loom`) generado desde GGUF; tokenizer en `tokenizer.json` |
| Max output tokens | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Runtime | hrx-loom / loom-serve (build de borrador, commit `40c6eb6cf9`) |
| Hardware objetivo | AMD gfx1151 (Ryzen AI Max+ 395 "Strix Halo") |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture-of-Experts de la familia MiniCPM-V 4.7, con 35B parametros totales y 3B activos por token, lo que permite inferencia con un coste computacional cercano al de un modelo de 3B pese a almacenar 35B. La tarjeta no documenta la arquitectura interna (numero de capas, dimensiones, atencion), la composicion del dataset ni si hubo RLHF o DPO; tampoco el proceso de "uncensoring" aplicado por AtomicChat.

El paquete Loom no modifica el checkpoint: `loom-port` genera programas `.loom` a partir del GGUF original y los empaqueta con `model.json`, `tokenizer.json` y `llm_config.json`. El runtime usa espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria fijo (`--pool_backing=fixed`). No hay decodificacion especulativa (marcada como no aplicable) ni razonamiento con esfuerzo configurable.

## Capacidades

- Generacion de texto y conversacion multi-turno via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos.
- Capacidad multimodal de imagen: el modelo original la soporta, pero Loom la marca explicitamente como no soportada (`image input: not supported by Loom`).
- Tool calling: estado "not determined" (sin verificar).
- Razonamiento / thinking: estado "not determined"; las etiquetas think del modelo original no estan confirmadas en este runtime.
- Sampling: estado "not determined" (temperatura, top_k, seed sin verificar).
- Multilingue: no disponible.
- Audio: no aplicable.
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Prototipado de inferencia local en AMD Strix Halo: desarrolladores que quieren probar un MoE de 35B/3B activos en un Ryzen AI Max+ 395 sin depender de CUDA ni de llama.cpp, usando `loom-serve` y la API OpenAI.
- Evaluacion de runtimes alternativos: comparar el comportamiento de Loom frente a llama.cpp con el mismo GGUF Q6_K, aprovechando las puertas de correccion (`golden`, `compare`, `kl`) definidas en la tarjeta.
- Integracion en Lemonade: desplegar el modelo con `lemonade pull` dentro del ecosistema Lemonade para pruebas de chat en local.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto, resumir o extraer informacion de documentos de decenas de miles de tokens en una maquina de escritorio con GPU AMD integrada.
- Generacion de texto sin filtros de rechazo: la variante Uncensored elimina las capas de rechazo del ajuste, util en investigacion sobre seguridad de modelos y analisis de contenido sensible, siempre que se cumpla la licencia MIT.
- Banco de pruebas de tool calling y agentes: aunque el estado es "not determined", las puertas `agent` y `agent_think_off` de loom-benchmark permiten validar bucles multi-turno de llamadas a herramientas cuando se midan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones para Strix Halo "not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin ejecucion registrada. Tampoco hay datos de MMLU, HumanEval, GSM8K ni comparativas con llama.cpp.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Como referencia, un MoE de 35B en Q6_K ocupa del orden de 28-30 GB de pesos; con 3B activos el coste por token es bajo, pero la memoria debe alojar el checkpoint completo.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el unico hardware mencionado.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que depende de ROCm/hrx-system.
- Consumer GPU: no hay datos; el paquete apunta a memoria unificada de Strix Halo, no a VRAM dedicada.
- Despliegue: `loom-serve` (build de borrador desde el commit `40c6eb6cf9` de loom-port) o Lemonade (`lemonade pull`). La version publicada hrx-loom 0.3.0 no puede servir estos programas todavia.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Este paquete (Loom, MiniCPM-V 4.7 35B-A3B Uncensored) | 35B totales / 3B activos | 40.960 | MIT | Loom / hrx-loom (AMD gfx1151) | Runtime en borrador, sin mediciones |
| AtomicChat/MiniCPM-V-4.7-35B-A3B-Uncensored-GGUF | 35B / 3B | no disponible | MIT | GGUF / llama.cpp | Checkpoint base; soporta imagen |
| MiniCPM-V 4.7 35B-A3B (OpenBMB, original) | 35B / 3B | no disponible | no disponible | no disponible | Version con filtros de rechazo; datos de la tarjeta no disponibles |

No se dispone de datos de rendimiento para comparar numericamente con alternativas; la unica diferencia documentada es el runtime (Loom frente a llama.cpp) y la perdida de la entrada de imagen en Loom.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `40c6eb6cf9` y requieren compilar `loom-serve` desde ese commit; hrx-loom 0.3.0 y Lemonade no los sirven todavia.
- Sin evidencia de correccion: ninguna puerta de loom-benchmark tiene ejecucion registrada, por lo que no hay garantia de que la salida coincida con llama.cpp.
- Entrada de imagen deshabilitada: el modelo original es multimodal, pero Loom no la soporta; se pierde la capacidad de vision.
- Tool calling, razonamiento y sampling sin verificar ("not determined").
- Concurrencia limitada a 1 peticion simultanea, lo que impide servir cargas de trabajo multi-usuario.
- Licencia MIT: permite uso comercial, pero la variante "Uncensored" elimina filtros de rechazo, con el riesgo asociado de generar contenido inapropiado o danino; el despliegue en produccion exige moderacion externa.
- Riesgo de alucinacion y sesgos: no documentados en la tarjeta; al ser un ajuste sin censura, los sesgos del modelo base pueden amplificarse.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento en castellano.
- Sin datos de latencia ni throughput; el uso de espera activa en GPU (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en vuelo.
- Repositorio vacio en el momento de la consulta (0,0 GB, 0 descargas, 0 likes), lo que sugiere un artefacto recien publicado y no validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/AtomicChat-MiniCPM-V-4.7-35B-A3B-Uncensored-loom
- Checkpoint base GGUF: https://huggingface.co/AtomicChat/MiniCPM-V-4.7-35B-A3B-Uncensored-GGUF
- Repositorio loom-port (commit de generacion): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
