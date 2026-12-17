# loom-draft/NousResearch-Hermes-2-Pro-Mistral-7B-loom

## Resumen

`loom-draft/NousResearch-Hermes-2-Pro-Mistral-7B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `NousResearch/Hermes-2-Pro-Mistral-7B-GGUF`, en concreto el fichero `Hermes-2-Pro-Mistral-7B.Q4_K_M.gguf`. Lo publica el usuario `loom-draft` dentro del ecosistema Loom, una pila de ejecucion para GPU AMD (ROCm/hrx-system) orientada a hardware como el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No es un modelo nuevo: es una reempaquetacion del Hermes-2-Pro-Mistral-7B de NousResearch, un fine-tune de Mistral-7B-v0.1 con 7.000 millones de parametros y cuantizacion Q4_K_M.

El interes practico del paquete es la portabilidad a GPU AMD mediante `loom-serve` y Lemonade, exponiendo una API compatible con OpenAI (`/v1/chat/completions`) con contexto de 32.768 tokens por peticion y 4.096 tokens maximos de salida. La publicacion se marca explicitamente como "draft runtime": los programas provienen de un commit concreto de `loom-port` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlos, por lo que requiere compilar `loom-serve` desde ese mismo commit.

El modelo base (Hermes-2-Pro-Mistral-7B) es relevante por su entrenamiento orientado a function calling y uso en agentes, con licencia MIT. Sin embargo, esta ficha debe leerse con cautela: la tarjeta del paquete no incluye mediciones de rendimiento ni resultados de las puertas de correccion, que aparecen como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral-7B-v0.1, modelo base de NousResearch) |
| Parametros totales | 7.000 millones (7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa pesos generados `weights.loom` a partir de ese GGUF |
| Idiomas soportados | no disponibles (la tarjeta del paquete no los declara) |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas `.loom` + `weights.loom` (paquete Loom) |

Otros datos de la tarjeta: concurrencia de 1 peticion simultanea, `max_tokens` de 4.096 en el preset, esquema de tarjeta `loom-card/3`, generador de tarjeta `7742274`. El checkpoint de origen es `NousResearch/Hermes-2-Pro-Mistral-7B-GGUF` en el commit `594e3e3`.

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-v0.1: un transformer decoder-only de 7.000 millones de parametros con atencion por ventana deslizante y atencion agrupada por consultas (GQA), sobre el que NousResearch aplico un fine-tune que da lugar a Hermes-2-Pro-Mistral-7B. La tarjeta del paquete Loom no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO o SFT), por lo que esos datos deben consultarse en la ficha original de NousResearch y aqui se marcan como no disponibles.

La innovacion tecnica de este repositorio no esta en el modelo sino en la capa de ejecucion: `loom-port` (commit `c78994a957`) compila el GGUF a programas `.loom` ejecutables sobre ROCm/hrx-system (commit `4804a0259e`), sin LLM en el bucle de generacion. El paquete incluye `model.json` con hashes sha256 de los ficheros de origen, `tokenizer.json`, `llm_config.json`, `info.json` con las mediciones y `REPORT.md` con el metodo de medida. La tarjeta declara que no aplican decodificacion especulativa, tool calling, modo razonamiento, entrada de imagen ni audio en esta configuracion.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida maxima de 4.096 tokens por respuesta (preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling / function calling: marcado como "not applicable" en la tarjeta del paquete Loom, aunque el modelo base Hermes-2-Pro-Mistral-7B fue entrenado especificamente para function calling; la capa Loom de este paquete no lo expone.
- Modo razonamiento / thinking: no aplicable en este paquete.
- Decodificacion especulativa: no aplicable en este paquete.
- Vision y audio: no aplicables en este paquete.
- Capacidades multilingues: no documentadas en la tarjeta del paquete.
- Muestreo (`temperature`, `top_k`, `seed`): estado "not determined" en la tarjeta.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD (Strix Halo): el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, lo que permite conectar clientes existentes sin adaptar el codigo de aplicacion.
- Procesamiento de documentos largos en local: los 32.768 tokens de contexto permiten resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos sin trocear en exceso, con la salvedad de que las puertas de correccion a 1k-32k tokens no estan re-medidas.
- Prototipado de agentes en el ecosistema Loom: aunque el paquete marca tool calling como no aplicable, el modelo base fue afinado para function calling; sirve como banco de pruebas para portar flujos de agentes a Loom cuando la capa de ejecucion lo soporte.
- Evaluacion comparativa de runtimes AMD: el paquete incluye `REPORT.md` y un conjunto de puertas (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) disenadas para comparar Loom frente a llama.cpp con el mismo GGUF, lo que lo convierte en una referencia util para medir la madurez del runtime.
- Generacion de texto en entornos sin CUDA: al ejecutarse sobre ROCm/hrx-system con `--device=amdgpu://`, cubre escenarios donde no hay GPU NVIDIA disponible y se quiere evitar la dependencia de llama.cpp.
- Chat de bajo coste y una sola sesion: con concurrencia de 1 peticion y 4.096 tokens de salida, encaja en usos personales o internos de un solo usuario (asistencia a la redaccion, resumenes, explicaciones tecnicas) mas que en servicios multiusuario.
- Base para fine-tunes y experimentos: al ser un paquete derivado de un GGUF MIT, puede servir como punto de partida para validar el flujo `loom-fetch` -> `loom-serve` antes de portar checkpoints propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del paquete indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un checkpoint de 7B en Q4_K_M ocupa aproximadamente 4-5 GB de pesos, pero la tarjeta no confirma cifras de memoria del paquete Loom.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el paquete se genera para ROCm/hrx-system.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que apunta a `amdgpu://` mediante ROCm.
- Cabe en GPU consumer: si, en el sentido de que Strix Halo es un APU consumer; no hay datos para GPUs consumer NVIDIA con este paquete.
- Opciones de despliegue: `loom-serve` (con `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), Lemonade (`lemonade pull loom-draft/NousResearch-Hermes-2-Pro-Mistral-7B-loom`), y compilacion manual de `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Opciones de ejecucion recomendadas por la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usa CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput estimados: no disponibles; la tarjeta indica que las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado en este paquete |
|---|---|---|---|---|---|
| NousResearch/Hermes-2-Pro-Mistral-7B (GGUF Q4_K_M) | 7B | 32.768 tokens (segun tarjeta del paquete) | GGUF, ejecutable con llama.cpp | MIT | Modelo de origen |
| `loom-draft/NousResearch-Hermes-2-Pro-Mistral-7B-loom` (este) | 7B | 32.768 tokens por peticion | `.loom` + `weights.loom`, runtime Loom/ROCm | MIT | Draft runtime, sin mediciones |
| Mistral-7B-v0.1 | 7B | no disponible en la informacion | safetensors / GGUF | Apache 2.0 (segun el modelo original; no verificado en esta busqueda) | No empaquetado aqui |
| Otros fine-tunes de 7B para function calling | no disponible | no disponible | no disponible | no disponible | No disponible |

La comparativa se limita a lo que consta en la informacion proporcionada. No hay datos de benchmarks que permitan comparar rendimiento entre estas opciones, y la busqueda web no devolvio informacion sobre el ecosistema Loom (los resultados corresponden a la herramienta de grabacion de video Loom y a la marca de ropa Loom, sin relacion).

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de `loom-port` `c78994a957` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas (`golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, etc.) aparecen como "not yet re-measured"; no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo para este paquete.
- Concurrencia de 1 peticion: no apto para servicios multiusuario sin cambios en el runtime.
- Tool calling, razonamiento, vision, audio y decodificacion especulativa marcados como "not applicable" en esta configuracion, pese a que el modelo base fue afinado para function calling.
- Muestreo no determinado: el comportamiento de `temperature`, `top_k` y `seed` figura como "not determined".
- Idiomas no declarados: la tarjeta del paquete no especifica que idiomas soporta; debe consultarse la ficha del modelo base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; son inherentes a un modelo de 7B y deben evaluarse en el caso de uso concreto.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes de runtime (hrx-loom, loom-port) antes de desplegar en produccion.
- Dependencia de hardware AMD: el paquete esta orientado a ROCm/hrx-system y `amdgpu://`; no hay soporte documentado para CUDA.
- Repositorio con 0 descargas y 0 likes y creado el 2026-12-17: es una publicacion reciente y sin validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/NousResearch-Hermes-2-Pro-Mistral-7B-loom
- Modelo base (GGUF): https://huggingface.co/NousResearch/Hermes-2-Pro-Mistral-7B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
