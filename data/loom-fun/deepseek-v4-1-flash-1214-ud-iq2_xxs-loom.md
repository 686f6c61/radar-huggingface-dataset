# loom-fun/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-loom

## Resumen

DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-loom es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) publicado por el usuario loom-fun, que empaqueta el checkpoint GGUF sin modificar `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` en su variante de cuantizacion `UD-IQ2_XXS`. No es un modelo entrenado desde cero ni un fine-tuning: es una redistribucion optimizada para ejecutar el modelo base DeepSeek-V4.1-Flash-1214 sobre hardware AMD, concretamente el Ryzen AI Max+ 495 con arquitectura grafica `gfx1151` y 192 GB de memoria unificada.

El objetivo del paquete es habilitar la generacion de texto autorregresiva con una ventana de contexto de 262.144 tokens (256K) en un equipo de escritorio con memoria unificada, mediante el runtime `hrx-loom 0.3.0` y el preset `igpu-dt140`. La relevancia practica reside en que demuestra la viabilidad de servir un modelo de gran tamano cuantizado a 2 bits sobre una iGPU AMD, con una tasa de decodificacion medida de aproximadamente 20 tokens por segundo y una tasa de prefill cercana a 950 tokens por segundo en prompts de 2K-6K tokens.

La ficha se centra en lo que la informacion disponible permite afirmar. Los datos de arquitectura interna, numero de parametros, composicion del dataset de entrenamiento y resultados de benchmarks del modelo base no aparecen en la model card ni en los resultados de busqueda, por lo que se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de DeepSeek-V4.1-Flash-1214; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) en el preset `igpu-dt140`; la model card anuncia 1M de contexto en actualizaciones posteriores |
| Tipos de cuantizacion | `UD-IQ2_XXS` (formato GGUF, 6 shards); KV cache oficial en FP4/FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards) empaquetado en formato Loom (`.loom` + `model.json`) |
| Modelo base | `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` |
| Runtime requerido | `hrx-loom 0.3.0` (build desde fuente) |
| Hardware objetivo | AMD Ryzen AI Max+ 495 (`gfx1151`), 192 GB de memoria unificada |
| Memoria residente del backbone | 153,29 GiB (requiere >=170 GiB libres antes del arranque) |
| Preset incluido | `igpu-dt140` (generacion de texto AR) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base DeepSeek-V4.1-Flash-1214, ni el numero de tokens de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO. Lo unico documentado es que el paquete redistribuye el checkpoint GGUF de Unsloth en cuantizacion `UD-IQ2_XXS` (2 bits, esquema Unsloth Dynamic) y lo envuelve en un formato Loom con un preset de ejecucion (`igpu-dt140`) que activa cache KV en FP4/FP8 y una capacidad de contexto de 262.144 tokens con `prefill_capacity=2048`.

El componente tecnico diferencial es el runtime `hrx-loom 0.3.0`, que ejecuta el modelo sobre la iGPU AMD `gfx1151` usando memoria unificada. La model card menciona que la decodificacion especulativa y el contexto de 1M se incluiran en actualizaciones posteriores, lo que indica que en esta release el modo de decodificacion es autorregresivo puro (`draft_depth=0`). No se proporcionan detalles sobre innovaciones de atencion, capas lineales ni mecanismos de mezcla de expertos.

## Capacidades

- Generacion de texto autorregresiva (AR) verificada funcionalmente con un smoke test a 262.144 tokens de contexto.
- Ventana de contexto larga: 262.144 tokens en el preset `igpu-dt140`.
- Cache KV configurable en FP4/FP8 (cache oficial del preset).
- Soporte de prompts de hasta 6.148 tokens medidos en las pruebas de prefill.
- Capacidades multimodales (entrada de imagen): anunciadas para una actualizacion posterior mediante el preset `igpu-vision`, no disponibles en esta release.
- Decodificacion especulativa: anunciada para una actualizacion posterior, no disponible en esta release.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos en local: con 262.144 tokens de contexto, el modelo puede ingerir contratos, informes tecnicos o libros completos en un solo prompt para tareas de resumen y extraccion de informacion, sin depender de servicios en la nube.
- Asistente de codigo sobre repositorios completos: la ventana de 256K permite cargar varios ficheros de un proyecto en el contexto y realizar preguntas de analisis o refactorizacion, siempre que el modelo base tenga capacidad de codigo (no confirmada en la informacion disponible).
- Analisis de logs y trazas de sistemas: prompts de varios miles de tokens (las pruebas cubren 2.052 y 6.148 tokens) con una tasa de prefill de ~915-958 tok/s permiten procesar volcados de logs en un par de segundos antes de generar la respuesta.
- Inferencia privada en escritorio: al ejecutarse sobre un Ryzen AI Max+ 495 con memoria unificada, el paquete es adecuado para entornos donde los datos no pueden salir del equipo, como analisis legal, medico o financiero interno.
- Prototipado de aplicaciones con contexto largo: desarrolladores que necesiten validar tecnicas de RAG o de ventana extendida (hasta 256K) pueden usar este paquete como banco de pruebas local antes de desplegar en infraestructura mayor.
- Evaluacion de cuantizacion a 2 bits: investigadores interesados en el impacto de `UD-IQ2_XXS` sobre la calidad de generacion pueden usar este paquete para comparar contra cuantizaciones mayores del mismo checkpoint base en el mismo hardware.
- Servicio de generacion de texto en un equipo AMD: con ~20 tok/s de decodificacion, es viable para tareas interactivas de baja concurrencia (un usuario, respuestas de párrafo corto) mediante `loom-serve`.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento del runtime (no de calidad del modelo) sobre AMD Ryzen AI Max+ 495 (`gfx1151`, 192 GB de memoria unificada), con `hrx-loom 0.3.0`, preset `igpu-dt140`, `context_capacity=262144`, `prefill_capacity=2048`, condiciones C1 (`rows=1`), greedy, sin drafter (`draft_depth=0`), mediana de 3 ejecuciones (min-max) y prefill en frio (caches de prefijo y sesion desactivadas, `cached_tokens=0`).

| Metrica (tokens reales del prompt) | Loom `igpu-dt140` (mediana, min-max) | TTFT mediano | Estado de cache | Roofline | % del roofline |
|---|---:|---:|---|---:|---:|
| Carga del modelo (contexto 262.144) | 10,2 s | — | frio | — | — |
| Decodificacion tok/s (prompt de 2.052 tokens, AR) | 19,94 (19,91-19,98) | — | frio (`cached_tokens=0`) | 23,2 | 85,9% |
| Prefill tok/s (prompt de 2.052 tokens, frio) | 915,5 (909,6-916,8) | 2,24 s | frio (`cached_tokens=0`) | 2650,0 | 34,5% |
| Prefill tok/s (prompt de 6.148 tokens, frio) | 957,8 (956,6-958,3) | 6,42 s | frio (`cached_tokens=0`) | — | — |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 192 GB en el AMD Ryzen AI Max+ 495; el backbone residente ocupa 153,29 GiB y se exigen >=170 GiB libres antes del arranque.
- GPU objetivo: iGPU AMD `gfx1151` (Ryzen AI Max+ 495). No hay soporte documentado para NVIDIA, Apple Silicon ni otras GPUs en esta release.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) por el tamano del backbone (153,29 GiB) y la dependencia de memoria unificada.
- Despliegue: exclusivamente mediante el runtime Loom (`loom-fetch` y `loom-serve` de `hrx-loom 0.3.0`, build desde fuente). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Carga del modelo: 10,2 s con contexto de 262.144 tokens.
- Rendimiento medido: ~19,94 tok/s de decodificacion (85,9% del roofline) y ~915-958 tok/s de prefill en frio.
- Dispositivo de ejecucion: `--device=amdgpu://?completion_spin_ns=4294967295`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-loom | no disponible | 262.144 tokens | ~19,94 tok/s decodificacion en Ryzen AI Max+ 495 | MIT | Hugging Face (loom-fun) |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (Unsloth) |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa posible es con el checkpoint base de Unsloth, del que este paquete deriva. No se dispone de datos de terceros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete solo funciona en el hardware objetivo (AMD Ryzen AI Max+ 495, `gfx1151`, 192 GB de memoria unificada) y con el runtime `hrx-loom 0.3.0`; no es portable a otras plataformas.
- La cuantizacion `UD-IQ2_XXS` (2 bits) puede degradar la calidad de generacion respecto al checkpoint original; no hay datos de evaluacion de calidad en la informacion disponible.
- La entrada de imagen (preset `igpu-vision`), la decodificacion especulativa y el contexto de 1M estan anunciados pero no disponibles en esta release.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion ni idiomas soportados del modelo base.
- La licencia MIT del paquete cubre el empaquetado; conviene verificar la licencia del checkpoint base y del modelo DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- El runtime requerido es un build desde fuente (`hrx-loom 0.3.0`); la release `hrx-loom[hf]==0.3.0` aun no estaba publicada segun la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que el paquete no ha sido validado por la comunidad.
- Las mediciones de rendimiento corresponden a un unico usuario (`rows=1`) y a condiciones de cache en frio; el rendimiento con concurrencia no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-fun/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-loom
- Checkpoint base (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Documentacion de Loom: https://loom-fun.github.io/loom-dev/
- Repositorio loom-skills: https://github.com/loom-fun/loom-skills
- Resultados de busqueda web: los enlaces devueltos corresponden a Loom (loom.com, herramienta de grabacion de video) y Loom (loom.fr, marca de ropa), sin relacion con el modelo; no se han encontrado enlaces adicionales relevantes.
