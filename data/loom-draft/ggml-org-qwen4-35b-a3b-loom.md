# loom-draft/ggml-org-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/ggml-org-Qwen4-35B-A3B-loom` es un paquete de despliegue para el runtime AMD Loom (ecosistema hrx-system/ROCm) que empaqueta el checkpoint GGUF cuantizado `Qwen4-35B-A3B-Q4_K_M-00001-of-00003.gguf` del repositorio `ggml-org/Qwen4-35B-A3B-GGUF`. No es un modelo nuevo ni un fine-tuning: es una traduccion del grafo del modelo a programas `.loom` y una tarjeta `model.json`, generadas con la herramienta `loom-port` (commit `c78994a957`) sin intervencion de un LLM en el bucle.

El objetivo es ejecutar un modelo de arquitectura Mixture-of-Experts de 35.000 millones de parametros totales (con aproximadamente 3.000 millones activos, segun la nomenclatura A3B) sobre GPUs AMD, en concreto el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), ofreciendo una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia es de nicho pero tecnica: demuestra la viabilidad de servir modelos MoE grandes en hardware AMD de consumo mediante un stack propio distinto de llama.cpp.

El paquete se publica bajo licencia MIT, con fecha de creacion 17 de diciembre de 2026, 0 descargas y 0 likes, y se marca explicitamente como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (inferida de la nomenclatura A3B del checkpoint base; detalles internos no disponibles) |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | ~3B (segun la nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (limite configurado en el preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF, shard `00001-of-00003`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` + `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Runtime | Loom (hrx-system / ROCm), `loom-serve` 0.3.0 o build desde `loom-port` `c78994a957` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo original: solo se conoce la nomenclatura `Qwen4-35B-A3B`, que por convencion indica una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. No se dispone de datos sobre numero de capas, dimension de atencion, numero de expertos, funcion de activacion ni mecanismos de atencion especiales (linear attention, decodificacion especulativa, etc.). La tarjeta del paquete indica explicitamente que la decodificacion especulativa "no aplica" en esta integracion.

Tampoco hay informacion sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento. Lo que si documenta la tarjeta es el proceso de port: `loom-port` genera programas `.loom` a partir del grafo GGUF sin modificar los pesos, verificando los ficheros fuente por sha256. La tarjeta incluye una bateria de "gates" de correccion (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, sampling, logits, decision) frente a llama.cpp como referencia, pero todas aparecen como "not yet re-measured" en Strix Halo, por lo que no hay evidencia publicada de correccion numerica en este momento.

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling / function calling: estado "not determined" en la tarjeta; no hay evidencia de que funcione.
- Modo de razonamiento / thinking: estado "not determined"; la tarjeta menciona gates `agent_think_off` y "reasoning effort", pero sin resultados registrados.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene (segun la propia tarjeta).
- Entrada/salida de audio: no aplica.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Concurrencia: 1 peticion simultanea; no apto para cargas con paralelismo real.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta disenado para ejecutar un MoE de 35B en un Ryzen AI Max+ 395 con memoria unificada, aprovechando el backend ROCm/gfx1151 de Loom como alternativa a llama.cpp en ese hardware.
- Evaluacion de la madurez del stack Loom: investigadores de sistemas pueden medir el rendimiento y la correccion de Loom frente a llama.cpp usando los gates documentados en la tarjeta (kernel_tests, golden, compare, kl), aunque hoy no hay resultados publicados.
- Prototipado de asistentes conversacionales con contexto largo: los 40.960 tokens permiten mantener conversaciones multi-turno o analizar documentos extensos en una unica peticion, siempre que la carga sea de un solo usuario.
- Integracion en Lemonade: el paquete se puede descargar con `lemonade pull loom-draft/ggml-org-Qwen4-35B-A3B-loom`, lo que facilita su uso desde una interfaz de servidor local de modelos.
- Comparacion de backends de inferencia: sirve como banco de pruebas para contrastar la salida de Loom con la de llama.cpp sobre el mismo GGUF (gates `golden` y `compare`), util para validar portabilidad de kernels.
- Despliegue en entornos de desarrollo sin GPU NVIDIA: al no requerir CUDA, permite servir un modelo de 35B cuantizado a Q4_K_M en equipos AMD con memoria unificada, algo relevante para laboratorios con hardware no NVIDIA.
- Experimentacion con cuantizacion Q4_K_M: el paquete fija esa cuantizacion concreta, por lo que es adecuado para estudiar el equilibrio calidad/memoria de Q4_K_M en un MoE de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones de rendimiento en Strix Halo (gfx1151) "not yet re-measured" y que todos los gates de correccion carecen de ejecucion registrada. No hay datos de MMLU, HumanEval, GSM8K ni de throughput/latencia.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible en la informacion proporcionada. Con 35B parametros en Q4_K_M (aproximadamente 4,5 bits por peso), el checkpoint ronda los 20 GB de pesos, pero la tarjeta no publica la cifra exacta ni el consumo del runtime.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU NVIDIA: no aplica; el paquete esta generado contra ROCm/hrx-system.
- Compatibilidad con GPU de consumo: el hardware de referencia es un APU de consumo (Strix Halo), pero no hay confirmacion de funcionamiento en otras GPUs AMD.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`) o Lemonade (`lemonade pull`). Se requiere compilar `loom-serve` desde `loom-port` commit `c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque hrx-loom 0.3.0 y Lemonade publicados no pueden servirlo todavia.
- Latencia y throughput: no disponibles; las mediciones estan pendientes de repetir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-Qwen4-35B-A3B-loom` | 35B totales / ~3B activos (MoE) | 40.960 tokens | MIT | Paquete Loom (draft runtime) | Requiere build especifico de `loom-serve`; sin benchmarks ni gates medidos |
| `ggml-org/Qwen4-35B-A3B-GGUF` (modelo base) | 35B totales / ~3B activos (MoE) | no disponible | no disponible | GGUF estandar | Checkpoint de origen; ejecutable con llama.cpp y otros runtimes GGUF |
| llama.cpp (runtime de referencia) | no aplica | no disponible | MIT (proyecto) | Ampliamente disponible | Se usa como referencia de correccion en los gates de la tarjeta |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correccion: todos los gates (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, sampling, logits, decision) aparecen como "not yet re-measured" en Strix Halo.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput en el hardware objetivo.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de produccion con paralelismo.
- Salida maxima de 4.096 tokens por respuesta, inferior a lo que muchos flujos de generacion larga requieren.
- Tool calling, modo thinking y muestreo avanzado sin determinar: no se deben asumir en produccion.
- Entrada de imagen no soportada por Loom aunque el modelo original la tenga.
- Idiomas soportados no declarados; no hay garantia de calidad multilingue.
- Sesgos y riesgo de alucinacion del modelo base: no documentados en la informacion disponible; al ser un modelo de lenguaje generativo, el riesgo de alucinacion existe y debe mitigarse con verificacion externa.
- Licencia MIT en el paquete, pero la licencia del checkpoint base `ggml-org/Qwen4-35B-A3B-GGUF` no aparece en la informacion disponible; conviene verificarla antes de uso comercial.
- 0 descargas y 0 likes: paquete sin validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen4-35B-A3B-loom
- Checkpoint base: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local de modelos): https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (herramienta de grabacion de video) y a la marca de ropa Loom, y no guardan relacion con el runtime Loom para modelos de IA; se han descartado por no ser relevantes.
