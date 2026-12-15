# loom-draft/empero-ai-Qwen3.8-4B-Distill-loom

## Resumen

`loom-draft/empero-ai-Qwen3.8-4B-Distill-loom` es un paquete de despliegue para el runtime Loom (AMD ROCm/hrx-system) generado a partir del checkpoint GGUF sin modificar `empero-ai/Qwen3.8-4B-Distill-GGUF`, en concreto la cuantizacion `Qwen3.8-4B-Q4_K_M.gguf`. No es un modelo nuevo: es un artefacto de portabilidad que traduce el grafo del modelo a programas `.loom` y anade una tarjeta `model.json` para que `loom-serve` o Lemonade puedan servirlo en GPUs AMD con arquitectura gfx1151 (Strix Halo).

El paquete se genero con `loom-port` (commit `40c6eb6cf9`) sin bucle de LLM en el proceso, y expone una API compatible con OpenAI en `/v1/chat/completions`. Por su tamano (4B, cuantizacion Q4_K_M) esta pensado para inferencia local en hardware AMD de consumo o estaciones compactas como el Ryzen AI Max+ 395.

Es relevante ahora porque documenta un camino alternativo a llama.cpp para ejecutar modelos GGUF en ROCm, aunque se trata de un runtime en estado draft: ni `hrx-loom` 0.3.0 ni Lemonade publicados pueden servirlo todavia, y las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-4B; detalles exactos no disponibles) |
| Parametros totales | 4B (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom); maximo de salida 4.096 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen convertido a programas `.loom` (`weights.loom`, `program/*.loom`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | Loom (`loom-serve`, `loom-fetch`), ROCm/hrx-system |
| Hardware objetivo | AMD gfx1151 (Strix Halo, Ryzen AI Max+ 395) |

## Arquitectura y entrenamiento

El modelo subyacente es `empero-ai/Qwen3.8-4B-Distill-GGUF`, un checkpoint Qwen3.8-4B destilado en formato GGUF. La informacion proporcionada no detalla la arquitectura interna (numero de capas, atencion, dimensiones), los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF/DPO. Tampoco se documenta si el modelo base usa modos de razonamiento o etiquetas think; la tarjeta del paquete Loom marca "reasoning / thinking" como "not determined".

La innovacion tecnica del artefacto no esta en el modelo sino en el runtime: `loom-port` genera kernels y programas Loom a partir del grafo GGUF, con validacion por sha256 de los ficheros de origen (`model.json.lock`). El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` con mediciones y evidencias, y `REPORT.md` con el setup y los comandos de medicion. El runtime soporta espera activa de completaciones GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`), que son los ajustes usados en las mediciones de rendimiento.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por peticion (preset `max_tokens`).
- Tool calling: estado "not determined" en la tarjeta del paquete.
- Razonamiento / thinking: estado "not determined".
- Sampling (temperatura, top_k, seed, penalizaciones): estado "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en estaciones AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y responde por API OpenAI, lo que permite integrarlo en clientes tipo chat sin depender de la nube. Es adecuado por su tamano 4B en Q4_K_M y su contexto de 40.960 tokens.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto se pueden resumir o extraer informacion de informes, contratos o codigo de hasta decenas de miles de tokens en una sola peticion.
- Prototipado de pipelines de inferencia en ROCm: util para equipos que quieren evaluar el runtime Loom frente a llama.cpp en el mismo GGUF, usando las puertas de correccion (`golden`, `compare`, `kl`, `sampling`) como criterio de aceptacion.
- Evaluacion de portabilidad GGUF a Loom: el paquete sirve como caso de prueba de `loom-port` para medir fidelidad numerica frente a la referencia de llama.cpp en prompts cortos y documentos de 1k-32k tokens.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su redistribucion en productos internos o comerciales, siempre que se respete la licencia del modelo base.
- Inferencia de un solo usuario en hardware de consumo AMD: con 1 peticion concurrente y 4B en Q4_K_M, encaja en escenarios de uso personal o de estacion de trabajo donde no se necesita throughput alto.
- Banco de pruebas de kernels generados: los tests `kernel_tests` y `logits` permiten validar los kernels Loom contra implementaciones de referencia antes de adoptar el runtime en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del paquete indica explicitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". Tampoco hay datos de MMLU, HumanEval, GSM8K ni comparativas de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 4B en Q4_K_M ocupa del orden de 2,5-3 GB de pesos, mas overhead de contexto y pool de memoria fijo.
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- Compatibilidad con GPU consumer NVIDIA: no documentada; el runtime es ROCm/hrx-system y el paquete esta orientado a AMD.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/empero-ai-Qwen3.8-4B-Distill-loom`), y descarga con `loom-fetch huggingface:loom-draft/empero-ai-Qwen3.8-4B-Distill-loom:chat`.
- Nota critica de despliegue: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles (no re-medidos en Strix Halo).
- Concurrencia maxima: 1 peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime | Notas |
|---|---|---|---|---|---|---|
| `loom-draft/empero-ai-Qwen3.8-4B-Distill-loom` | 4B | 40.960 tokens | `.loom` (desde GGUF Q4_K_M) | MIT | Loom / ROCm | Runtime draft, sin mediciones en Strix Halo |
| `empero-ai/Qwen3.8-4B-Distill-GGUF` | 4B | no disponible | GGUF | no disponible en esta ficha | llama.cpp y compatibles | Modelo base del paquete Loom |
| Alternativas Qwen3.8-4B en GGUF | 4B | no disponible | GGUF | no disponible | llama.cpp, Ollama, vLLM | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a formato, runtime y licencia.

## Limitaciones y advertencias

- Runtime en estado draft: ni `hrx-loom` 0.3.0 ni Lemonade publicados pueden servir el paquete; requiere compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correccion: todas las puertas (`golden`, `compare`, `kl`, `sampling`, `agent`, `vision`, `consistency`, `spec`, `logits`, `decision`, `kernel_tests`) estan sin re-medir en Strix Halo; no hay garantia publicada de equivalencia con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en el hardware objetivo.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking y sampling aparecen como "not determined".
- Entrada de imagen no soportada por Loom aunque el modelo upstream la tiene; si se necesita vision, este paquete no sirve.
- Concurrencia limitada a 1 peticion: no apto para cargas multiusuario o de alto throughput.
- Salida maxima de 4.096 tokens por peticion: puede truncar respuestas largas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es un riesgo general de modelos de 4B destilados.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia MIT del paquete, pero la licencia y restricciones del modelo base `empero-ai/Qwen3.8-4B-Distill-GGUF` no se detallan en la informacion proporcionada; conviene verificarlas antes de uso comercial.
- Dependencia de hardware AMD gfx1151: no hay soporte documentado para NVIDIA ni para otras arquitecturas ROCm.
- Modelo recien publicado (0 descargas, 0 likes): sin validacion de la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/empero-ai-Qwen3.8-4B-Distill-loom
- Modelo base GGUF: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
