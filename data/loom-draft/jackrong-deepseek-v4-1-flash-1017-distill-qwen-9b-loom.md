# loom-draft/Jackrong-DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-loom

## Resumen

`loom-draft/Jackrong-DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-loom` es un paquete de despliegue para AMD Loom (formato `.loom`) generado a partir del checkpoint GGUF sin modificar `Jackrong/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-GGUF` en cuantizacion Q4_K_M. El paquete lo publica la cuenta `loom-draft` y contiene programas Loom generados con la herramienta `loom-port` a partir de ese GGUF, junto con un `model.json`, el tokenizador y la configuracion del modelo. No es un modelo nuevo: es un artefacto de compilacion y empaquetado para el runtime Loom/HRX de ROCm.

El modelo subyacente es un destilado de 9B parametros con arquitectura de la familia Qwen (etiquetado como Qwen-9B, con referencia a Qwen3.5 en la peticion de ejemplo) que hereda la linea DeepSeek-V4.1-Flash-1017 segun la nomenclatura del checkpoint. El valor de esta ficha esta en que demuestra como llevar un GGUF ya cuantizado a un runtime alternativo de ROCm con un servidor compatible con la API de OpenAI (`/v1/chat/completions`), algo relevante para hardware AMD como el Ryzen AI Max+ 395 ("Strix Halo", gfx1151).

Es importante senalar que el paquete esta marcado explicitamente como **draft runtime**: los programas provienen de un commit concreto de `loom-port` (`85a695125d`) construido contra una revision de `ROCm/hrx-system` (`cffb8e5e85`) que no esta incluida en las versiones publicadas de `hrx-loom` 0.3.0 ni en Lemonade, por lo que hoy requiere compilar `loom-serve` manualmente desde ese commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de la familia Qwen, destilada (sin especificaciones detalladas en la informacion disponible) |
| Parametros totales | 9B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M en el GGUF de origen; empaquetado en formato Loom (`weights.loom`) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF en el checkpoint de origen; `.loom` (`weights.loom`, `program/*.loom`) en este paquete |
| Tamano del repo | 0,0 GB (segun Hugging Face; datos no consistentes con un modelo de 9B) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Backend | AMD Loom / ROCm `hrx-system`, orientado a gfx1151 (Strix Halo) |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Modelo base | Jackrong/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-GGUF |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-25 |

## Arquitectura y entrenamiento

No se publican detalles de la arquitectura interna ni de los datos de entrenamiento en la informacion disponible. El nombre del checkpoint indica que se trata de un destilado de la familia DeepSeek-V4.1-Flash-1017 hacia una base Qwen de 9B parametros, pero el paquete Loom no contiene informacion sobre numero de tokens de entrenamiento, composicion del corpus, tecnicas de alineamiento (RLHF, DPO) ni innovaciones de atencion. El checkpoint de origen esta en formato GGUF con cuantizacion Q4_K_M, lo que confirma una arquitectura transformer estandar compatible con llama.cpp.

El trabajo tecnico anadido en este repositorio es la generacion de kernels y programas Loom: `loom-port` (en su modo generador sin un LLM en el bucle) produce `program/*.loom` y `weights.loom` a partir del GGUF, junto a un `.json` de configuracion y el tokenizador. El paquete se acompaña de un sistema de gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida y las probabilidades de Loom frente a llama.cpp ejecutando el mismo GGUF. Para Strix Halo, todos esos gates figuran como "not yet re-measured" en la fecha de la model card.

## Capacidades

- Generacion de texto en chat conversacional mediante un endpoint compatible con la API de OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos o historiales extensos.
- Salida limitada a 4.096 tokens por peticion segun el preset `max_tokens`.
- Concurrencia de una sola peticion a la vez.
- Tool calling: estado "not determined" (no verificado).
- Razonamiento / modo thinking: estado "not determined" (no verificado). El soporte de "reasoning effort" figura como no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream la soporta segun la model card.
- Audio: no aplicable.
- Soporte de agentes multi-paso (`agent` gate definido, pero sin medicion registrada).
- Idiomas: no disponibles (la model card no lista idiomas).

## Casos de uso

- Servir el modelo en hardware AMD Strix Halo (Ryzen AI Max+ 395, gfx1151): el paquete esta pensado especificamente para este iGPU, con `loom-serve` y `--device=amdgpu://`, lo que permite ejecutar un 9B Q4_K_M sobre memoria unificada sin GPU dedicada.
- Prototipado sobre runtime Loom: util para evaluar el rendimiento de Loom frente a llama.cpp sobre el mismo GGUF y la misma cuantizacion (los gates de correctitud sirven para verificar token a token la equivalencia de salida).
- Chat de contexto largo: con 40.960 tokens de ventana por peticion, se puede usar para resumir documentos extensos, analizar historiales largos o responder con multiples documentos de entrada en un servicio local de un unico usuario.
- Validacion de cifras y logits: la gate `logits` y la `kl` estan disenadas para comparar probabilidades frente a llama.cpp y frente a una ejecucion en f32 del mismo GGUF; util para equipos que necesitan auditar la precision numerica de un backend alternativo.
- Integracion en Lemonade: el paquete se instala con `lemonade pull` y expone endpoints locales compatibles con OpenAI, lo que permite conectarlo a clientes habituales (UI de chat, frameworks de agentes con cliente OpenAI, scripts de prueba) en un portatil o mini-PC con GPU AMD.
- Experimentos con agentes multi-turno: aunque la gate `agent` no tiene medicion registrada en este paquete, el servidor tiene un endpoint compatible y el pack incluye un caso de prueba de tool calling; es util para quien quiera comprobar el estado actual del soporte de herramientas en Loom.
- Reproduccion de la comparativa contra llama.cpp: al incluir `REPORT.md`, `info.json` y la configuracion de origen, sirve como banco de pruebas reproducible para quien evalua runtimes de inferencia en ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones para Strix Halo no se han vuelto a realizar y que todos los gates de correctitud figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un 9B en Q4_K_M ocupa aproximadamente 5-6 GB de pesos mas overhead del runtime y del KV cache de 40.960 tokens (variable segun implementacion); la model card no publica la cifra.
- GPU objetivo: AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151), con memoria unificada; las mediciones de rendimiento para este chip estan pendientes.
- GPU recomendadas adicionales: no disponibles; el paquete solo referencia ROCm y gfx1151.
- Cabe en GPU de consumo: previsiblemente si en iGPUs de memoria unificada como Strix Halo con 128 GB; el paquete no confirma compatibilidad con RTX 4090 ni otras GPUs de consumo NVIDIA.
- Opciones de despliegue: `lemonade pull ` (via Lemonade), `loom-fetch` + `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`. Para los programas de este paquete (draft runtime) hay que compilar `loom-serve` desde `loom-port` commit `85a695125d`; ni `hrx-loom` 0.3.0 ni Lemonade en sus versiones publicadas pueden servirlos todavia.
- Latencia y throughput estimados: no disponibles (mediciones sin rehacer en Strix Halo). La opcion `completion_spin_ns=4294967295` activa espera activa en CPU mientras la GPU completa trabajo, y es la configuracion usada en las mediciones de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M) | 9B | 40.960 | `.loom` sobre GGUF Q4_K_M | MIT | Solo runtime Loom/ROCm gfx1151; draft; sin mediciones registradas |
| Jackrong/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-GGUF | 9B | no disponible en la info | GGUF | MIT (heredada en este repo) | Checkpoint de origen; ejecutable en llama.cpp/Ollama |
| llama.cpp como runtime de referencia | no aplica | segun config | GGUF | MIT | Los gates de correctitud comparan Loom contra llama.cpp sobre el mismo GGUF |
| DeepSeek-V4.1-Flash-1017 (sin destilar) | no disponible | no disponible | no disponible | no disponible | El nombre sugiere el modelo original del que proviene la destilacion; datos no disponibles |

Otros modelos de 9B equivalente (por ejemplo, la familia Qwen 9B original) no aparecen en la informacion proporcionada y no se puede afirmar su comparativa sin datos.

## Limitaciones y advertencias

- Paquete en estado draft: los programas se generaron contra una revision de `hrx-system` (`cffb8e5e85`) no incluida en `hrx-loom` 0.3.0 ni en Lemonade. Para usarlo hay que compilar `loom-serve` manualmente desde el commit de `loom-port` indicado.
- Sin mediciones de correctitud: los gates de kernel, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits` y `decision` figuran como "not yet re-measured" para Strix Halo. No hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Tool calling, razonamiento/thinking y muestreo figuran como "not determined": no se puede asumir su funcionamiento.
- Sin soporte de imagen en Loom aunque el modelo upstream la soporta: la entrada multimodal no esta disponible en este paquete.
- Concurrencia limitada a 1 peticion: no es adecuado como servicio multiusuario con carga paralela sin comprobar el rendimiento.
- Tamano de contexto limitado a 40.960 tokens y salida maxima de 4.096 tokens por peticion: por debajo de otros modelos de la misma familia.
- Riesgo de alucinacion y sesgos: no hay evaluacion publicada en la informacion disponible; al ser un modelo destilado, pueden aparecer regresiones respecto al modelo original.
- Idioma: no disponibles los idiomas soportados; no se puede asumir buen rendimiento en castellano.
- Licencia MIT declarada en este repositorio, pero la licencia real del checkpoint subyacente y de los pesos destilados deberia verificarse en el repositorio de origen (`Jackrong/...`) antes de un uso comercial.
- Tamano del repo 0,0 GB en Hugging Face: inconsistente con un modelo de 9B en Q4_K_M; conviene comprobar la integridad de los ficheros antes de descargar.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Jackrong-DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-loom
- Checkpoint base en Hugging Face: https://huggingface.co/Jackrong/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-GGUF
- Repositorio ROCm/hrx-system (Loom): https://github.com/ROCm/hrx-system
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web de Loom ecosystem: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
