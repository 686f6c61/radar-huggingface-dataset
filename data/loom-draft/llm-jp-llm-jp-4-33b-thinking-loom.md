# loom-draft/llm-jp-llm-jp-4-33b-thinking-loom

## Resumen

`loom-draft/llm-jp-llm-jp-4-33b-thinking-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `llm-jp/llm-jp-4-33b-thinking-gguf` (variante Q4_K_M). Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero, sino una reempaquetado generado con la herramienta `loom-port` a partir del GGUF original de llm-jp, sin bucle de LLM en el proceso de generacion.

El objetivo del paquete es servir el modelo de 33B en GPUs AMD mediante el runtime `hrx-loom` (ecosistema Loom, ligado a ROCm/hrx-system), exponiendo una API compatible con OpenAI (`/v1/chat/completions`). Es relevante porque demuestra la portabilidad de checkpoints GGUF a runtimes alternativos a llama.cpp en hardware AMD, en concreto el SoC Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente pertenece a la familia llm-jp-4 con 33.000 millones de parametros y un modo de razonamiento ("thinking"), pero la model card del paquete no aporta detalles de arquitectura, datos de entrenamiento ni resultados de benchmarks. Se trata ademas de una publicacion en estado de borrador ("Draft runtime"): las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base llm-jp-4-33b-thinking) |
| Parametros totales | 33B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas Loom (`.loom`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Runtime objetivo | hrx-loom / loom-serve sobre AMD ROCm (gfx1151) |
| API | OpenAI-style `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo base en la documentacion proporcionada: no se indica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o mecanismo de atencion. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

Lo que si se describe es la capa de despliegue: el paquete contiene programas `.loom` generados por `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`), junto con `weights.loom`, `tokenizer.json`, `llm_config.json`, `model.json` (con hashes sha256 de los ficheros fuente) e `info.json`. El checkpoint GGUF de origen esta fijado al commit `5cc3036` de `llm-jp/llm-jp-4-33b-thinking-gguf`, fichero `llm-jp-4-33b-thinking-Q4_K_M.gguf`. La generacion se hizo con `loom-port` en modo generador puro, sin LLM en el bucle.

El modelo base incluye un modo de razonamiento (etiquetas think), aunque la tabla de caracteristicas del paquete marca "reasoning / thinking" como "not applicable" y "reasoning effort" como "not determined". Tampoco se determina el soporte de tool calling ni de sampling.

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento del modelo base (etiquetas think), aunque el paquete no lo expone como caracteristica verificada.
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling / function calling: no determinado en la model card.
- Razonamiento multi-paso y agentes: no determinado; existe una puerta de validacion `agent` y `agent_think_off` en loom-benchmark, pero sin mediciones registradas.
- Capacidades multilingues: no disponibles.
- Vision, audio y decodificacion especulativa: marcadas como "not applicable" en el paquete.
- Sampling (temperature, top_k, seed, penalizaciones): no determinado.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Servicio de chat local en hardware AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en un Ryzen AI Max+ 395 sin depender de CUDA, usando `loom-serve` o Lemonade.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto se pueden resumir o analizar contratos, informes o codigo de varios ficheros en una sola peticion.
- Prototipado de asistentes con razonamiento: el modelo base incluye modo thinking, util para tareas de analisis que requieren cadenas de razonamiento, siempre que se valide el comportamiento del paquete en ese modo.
- Evaluacion de runtimes alternativos: sirve como banco de pruebas para comparar Loom frente a llama.cpp sobre el mismo GGUF, mediante las puertas de correccion `golden`, `compare` y `kl`.
- Integracion en pipelines de desarrollo con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar cualquier cliente compatible (SDK de OpenAI, herramientas de IDE) al servidor local.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su inclusion en productos internos o distribuidos.
- Inferencia de un solo usuario en estacion de trabajo: con concurrencia 1 y Q4_K_M, encaja en escenarios de uso individual mas que en servicios multiusuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin medicion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 33B parametros en Q4_K_M el peso ronda los 18-20 GB, aunque la model card no lo confirma.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que depende de ROCm/hrx-system y del backend `amdgpu://`.
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade (`lemonade pull loom-draft/llm-jp-llm-jp-4-33b-thinking-loom`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Parametros de ejecucion recomendados en la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Runtime | Licencia | Estado |
|---|---|---|---|---|---|---|
| loom-draft/llm-jp-llm-jp-4-33b-thinking-loom | 33B | 40.960 | Loom + GGUF Q4_K_M | hrx-loom / Lemonade (AMD) | MIT | Borrador, sin mediciones |
| llm-jp/llm-jp-4-33b-thinking-gguf | 33B | no disponible | GGUF | llama.cpp y compatibles | no disponible | Checkpoint base |
| Alternativas de 33B en GGUF (p. ej. familias Qwen o Llama) | ~30-34B | no disponible | GGUF | llama.cpp, Ollama, vLLM | variable | No disponible en la informacion proporcionada |

La comparativa se limita al checkpoint base, del que este paquete es una reempaquetado directa: mismo modelo, mismo Q4_K_M, distinto runtime. No se dispone de datos de rendimiento para comparar frente a llama.cpp.

## Limitaciones y advertencias

- Estado de borrador: los programas generados requieren un `loom-serve` compilado desde un commit concreto de loom-port; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no los sirven.
- Sin evidencia de correccion: ninguna de las puertas de loom-benchmark tiene mediciones registradas en Strix Halo, por lo que no hay garantia verificada de equivalencia con llama.cpp.
- Concurrencia limitada a 1 peticion, lo que descarta su uso como servicio multiusuario.
- Salida maxima de 4.096 tokens por respuesta, insuficiente para generaciones muy largas.
- Tool calling, sampling y esfuerzo de razonamiento sin determinar; no conviene asumir su funcionamiento en produccion sin pruebas propias.
- Sin datos de sesgos, alucinacion ni cobertura idiomatica del modelo base en la documentacion disponible.
- Licencia MIT en el paquete, pero la licencia y condiciones del checkpoint base llm-jp no se detallan en la informacion proporcionada; conviene verificar la del modelo original antes de uso comercial.
- Dependencia de hardware AMD ROCm (gfx1151); no es portable a GPUs NVIDIA sin otro empaquetado.
- Repositorio de 0.0 GB segun Hugging Face, lo que sugiere que los pesos no estan alojados en el repo y se obtienen via `loom-fetch` desde el checkpoint de origen.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/llm-jp-llm-jp-4-33b-thinking-loom
- Checkpoint base: https://huggingface.co/llm-jp/llm-jp-4-33b-thinking-gguf
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
