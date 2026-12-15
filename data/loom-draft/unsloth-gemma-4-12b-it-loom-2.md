# loom-draft/unsloth-gemma-4-12b-it-loom

## Resumen

`loom-draft/unsloth-gemma-4-12b-it-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Contiene los programas `.loom` generados por `loom-port` a partir del checkpoint GGUF `gemma-4-12b-it-UD-Q4_K_XL.gguf` de `unsloth/gemma-4-12b-it-GGUF`, junto con el tokenizador, la configuracion y una tarjeta `model.json` con las mediciones y evidencias de correccion. El objetivo es servir el modelo Gemma 4 de 12 mil millones de parametros (variante instruct) sobre GPUs AMD, en concreto el SoC Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante una API compatible con OpenAI.

El paquete se publica bajo licencia MIT y esta pensado para entornos de evaluacion temprana: la propia model card lo etiqueta como "draft runtime", generado con el commit `40c6eb6cf9` de loom-port contra ROCm/hrx-system `4804a0259e`, y advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo sin recompilar `loom-serve`. Su relevancia actual es acotada: demuestra el flujo de portado de un GGUF cuantizado a un runtime nativo AMD, pero no aporta pesos nuevos ni mejoras de calidad sobre el modelo base.

El repositorio ocupa 0,0 GB y no registra descargas ni "likes" en el momento de la consulta. No hay informacion sobre arquitectura interna, datos de entrenamiento ni benchmarks del modelo Gemma 4 subyacente en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el paquete no describe la arquitectura de Gemma 4; solo indica que es un transformer GGUF portado) |
| Parametros totales | 12B (segun el nombre del checkpoint `gemma-4-12b-it`) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | UD-Q4_K_XL (unica variante incluida en el paquete) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`gemma-4-12b-it-UD-Q4_K_XL.gguf`) convertido a programas `.loom` y `weights.loom` |
| Modelo base | `unsloth/gemma-4-12b-it-GGUF` @ `fc034cf` |
| Runtime | AMD Loom (hrx-loom / loom-serve), draft build |
| API | OpenAI-style `/v1/chat/completions` |
| Concurrencia | 1 peticion concurrente |
| Max output tokens | 4.096 (preset `max_tokens`) |
| Tamano del repo | 0,0 GB |
| Fecha de creacion | 2026-12-15 |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna de Gemma 4 en la documentacion proporcionada: ni numero de capas, ni tipo de atencion, ni mecanismo de normalizacion, ni detalles de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico que se puede afirmar es que el paquete envuelve un checkpoint GGUF cuantizado en formato UD-Q4_K_XL de 12B parametros, y que `loom-port` genera a partir de el un conjunto de programas `.loom` y un fichero `weights.loom` que el runtime AMD Loom ejecuta sobre GPUs gfx1151.

La innovacion tecnica del paquete no esta en el modelo sino en el pipeline de portado: `loom-port` (commit `40c6eb6cf9`) genera los kernels y programas sin intervencion de un LLM en el bucle, contra ROCm/hrx-system `4804a0259e`. La model card documenta un conjunto de "gates" de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, pero para este paquete todas aparecen como "not yet re-measured", es decir, sin evidencia registrada.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con un maximo de 4.096 tokens de salida por defecto.
- Concurrencia limitada a una peticion simultanea.
- Tool calling: estado "not determined" en la tabla de features; no hay evidencia de que funcione.
- Razonamiento / thinking: estado "not determined"; el paquete no confirma soporte de etiquetas think ni de "reasoning effort" (marcado como "not applicable").
- Decodificacion especulativa: "not applicable".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo upstream si las tiene.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de rendimiento de Loom sobre Strix Halo: el paquete sirve para medir latencia y throughput de un 12B cuantizado a Q4_K_XL en gfx1151 frente a llama.cpp, aunque las mediciones de esta build aun no se han repetido.
- Prototipado de asistentes conversacionales en local: con 40.960 tokens de contexto y API OpenAI, se puede montar un chatbot de documentacion o soporte en una maquina con Ryzen AI Max+ 395 sin depender de la nube.
- Integracion en pipelines que ya hablan OpenAI: al exponer `/v1/chat/completions`, el paquete se puede enchufar en clientes y frameworks existentes cambiando solo la URL base, util para pruebas de integracion.
- Desarrollo de kernels y runtime AMD: los gates de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) permiten validar la fidelidad numerica de Loom frente a llama.cpp token a token, lo que interesa a quien trabaja en el stack ROCm/hrx-system.
- Investigacion sobre portado automatico de GGUF: el repositorio documenta el flujo `loom-port` -> `loom-fetch` -> `loom-serve`, util como referencia para portar otros checkpoints al runtime.
- Despliegue en entornos sin GPU NVIDIA: al estar orientado a AMD gfx1151, cubre escenarios donde no hay acceso a CUDA y se quiere servir un modelo de 12B cuantizado en un SoC con memoria unificada.
- Pruebas de regresion de cuantizacion: comparar la salida greedy del GGUF UD-Q4_K_XL servido por Loom con la referencia de llama.cpp para detectar divergencias introducidas por el portado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y que todos los gates de correccion figuran como "not yet re-measured". Tampoco hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion del modelo Gemma 4 subyacente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un modelo de 12B en cuantizacion Q4_K_XL ocupa del orden de 7-8 GB de pesos, pero el paquete no publica cifras de memoria del pool.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el runtime usa `--device=amdgpu://` y `--pool_backing=fixed` para reservar el pool por adelantado.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que esta generado contra ROCm/hrx-system.
- Cabe en GPU de consumo: no hay datos; el objetivo declarado es un SoC AMD con memoria unificada, no una GPU discreta de consumo.
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade (`lemonade pull loom-draft/unsloth-gemma-4-12b-it-loom`). Con la version publicada de hrx-loom 0.3.0 y Lemonade el paquete no se puede servir todavia; hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion documentados: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva el pool de memoria al inicio.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han repetido para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-4-12b-it-loom` | 12B (Q4_K_XL) | 40.960 tokens | `.loom` / loom-serve (AMD gfx1151) | MIT | Draft, sin mediciones ni gates registrados |
| `unsloth/gemma-4-12b-it-GGUF` | 12B (GGUF, incluida UD-Q4_K_XL) | No disponible | GGUF / llama.cpp | No disponible en la informacion | Checkpoint de origen, referenciado en `fc034cf` |
| `google/gemma-4-12B-it` | 12B | No disponible | Pesos originales | No disponible en la informacion | Modelo upstream citado en el ejemplo de peticion |

No se dispone de datos de rendimiento ni de contexto de los modelos comparados mas alla de lo que aparece en la model card. La comparativa se limita, por tanto, a formato, runtime y estado de publicacion.

## Limitaciones y advertencias

- Runtime en borrador: la model card advierte de que hrx-loom 0.3.0 y Lemonade no pueden servir el paquete sin recompilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured"; no hay prueba registrada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput en Strix Halo para esta build.
- Tool calling y razonamiento sin determinar: la tabla de features marca ambos como "not determined", por lo que no se deben asumir en produccion.
- Multimodalidad desactivada: Loom no soporta entrada de imagen ni audio, aunque el modelo upstream si las tiene.
- Concurrencia de una sola peticion: no apto para cargas con multiples usuarios simultaneos.
- Salida limitada a 4.096 tokens por defecto (preset `max_tokens`), muy por debajo del contexto de 40.960 tokens.
- Idiomas no disponibles: no se documenta que idiomas soporta el modelo.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la documentacion proporcionada; al tratarse de un modelo de lenguaje generativo, aplican los riesgos habituales.
- Licencia MIT en el paquete, pero la licencia del modelo base (`unsloth/gemma-4-12b-it-GGUF`) no se detalla en la informacion disponible; conviene verificar las condiciones del modelo upstream antes de un uso comercial.
- Repositorio sin actividad: 0 descargas y 0 "likes", tamano de 0,0 GB, sin pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-12b-it-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/gemma-4-12b-it-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Los resultados de busqueda web devueltos corresponden a Loom (loom.com) y Loom (loom.fr), que no guardan relacion con el runtime AMD Loom y no se incluyen como enlaces relevantes.
