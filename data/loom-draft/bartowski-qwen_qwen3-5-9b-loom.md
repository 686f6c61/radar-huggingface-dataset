# loom-draft/bartowski-Qwen_Qwen3.5-9B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3.5-9B-loom` es un paquete de despliegue para el runtime Loom de AMD (ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen_Qwen3.5-9B-Q4_K_M.gguf` de bartowski en forma de programas `.loom` y una tarjeta `model.json`. No es un modelo nuevo ni un fine-tune: es una conversión de formato generada automáticamente por la herramienta `loom-port` (sin LLM en el bucle) a partir del GGUF original, pensada para ejecutarse en GPUs AMD con arquitectura gfx1151 (Strix Halo, Ryzen AI Max+ 395).

El modelo subyacente es Qwen3.5-9B, un transformer de 9.000 millones de parámetros de la familia Qwen, cuantizado en Q4_K_M. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), soporta 40.960 tokens de contexto por petición y 4.096 tokens de salida máxima, con una concurrencia de una sola petición. Su relevancia es de nicho: permite ejecutar Qwen3.5-9B en hardware AMD Strix Halo mediante el stack Loom en lugar de llama.cpp.

Advertencia importante: se trata de un runtime en borrador. Los programas se generaron con loom-port `40c6eb6cf9` contra ROCm/hrx-system `4804a0259e`, y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlos; es necesario compilar `loom-serve` desde ese mismo commit. Además, el repositorio ocupa 0,0 GB y no tiene descargas ni likes, y las mediciones de rendimiento y las gates de corrección aparecen como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B, segun el modelo base; detalles de arquitectura no disponibles) |
| Parametros totales | 9.000 millones (por el nombre del checkpoint; no confirmado en la informacion) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` y `weights.loom` (generados desde GGUF Q4_K_M) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD gfx1151 (Strix Halo, Ryzen AI Max+ 395) |
| Esquema de tarjeta | loom-card/3 |
| Generador | loom-port `40c6eb6cf9` (commit `40c6eb6cf9625d77c28349cc395771493739cc54`) |
| Runtime base | ROCm/hrx-system `4804a0259e` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura interna ni el entrenamiento del modelo subyacente. Lo unico conocido es que Qwen3.5-9B es un transformer de la familia Qwen y que el checkpoint de origen es la cuantizacion Q4_K_M publicada por bartowski (`bartowski/Qwen_Qwen3.5-9B-GGUF`, revision `182be2f`). No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas del modelo base.

La innovacion relevante de este repositorio es el propio proceso de conversion: `loom-port` genera programas `.loom` (kernels y grafos de ejecucion) a partir del GGUF sin modificar los pesos, junto con `tokenizer.json`, `llm_config.json`, `model.json` con hashes sha256 de los ficheros fuente y un `REPORT.md` con la metodologia de medicion. El paquete incluye opciones de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico).

## Capacidades

- Generacion de texto en chat mediante API compatible con OpenAI.
- Contexto de 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Tool calling: estado "not determined" (no determinado) en la tarjeta.
- Razonamiento / modo thinking: estado "not determined"; el campo "reasoning effort" figura como "not applicable".
- Decodificacion especulativa: "not applicable".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: "not applicable".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Multilingue: no disponible (idiomas no declarados en la tarjeta).
- Concurrencia: una unica peticion simultanea.

## Casos de uso

- Inferencia local en AMD Strix Halo: ejecutar Qwen3.5-9B cuantizado en Q4_K_M sobre un Ryzen AI Max+ 395 mediante `loom-serve`, aprovechando la memoria unificada del APU para cargar el modelo sin GPU dedicada.
- Servidor de chat compatible con OpenAI en estacion de trabajo: exponer `/v1/chat/completions` en `127.0.0.1:8080` para que clientes existentes (SDKs de OpenAI, interfaces de chat) se conecten sin cambios de codigo.
- Procesamiento de documentos largos de hasta 40.960 tokens: resumen, extraccion de datos o preguntas y respuestas sobre contratos, informes o codigo fuente en una sola peticion.
- Evaluacion comparativa de runtimes: usar las gates de correccion de loom-benchmark (`golden`, `compare`, `kl`, `sampling`, `logits`) para medir la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF, una vez re-medidas en Strix Halo.
- Prototipado de pipelines de agentes con tool calling: solo cuando las gates `agent` y `agent_think_off` se midan y confirmen el soporte, ya que actualmente el estado de tool calling es "not determined".
- Despliegue con Lemonade: una vez que una version de hrx-loom incluya el commit `40c6eb6cf9`, instalar con `lemonade pull loom-draft/bartowski-Qwen_Qwen3.5-9B-loom` como alternativa gestionada a `loom-serve` manual.
- Integracion en entornos ROCm existentes: servir el modelo con el backend hrx-system en lugar de llama.cpp cuando se requiera el stack Loom por motivos de soporte o integracion con el ecosistema AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion "Performance vs llama.cpp" indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "are not yet re-measured". Todas las gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", de modo que no hay evidencia registrada de ninguna de ellas.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se documenta soporte para otras GPU AMD ni NVIDIA.
- VRAM/memoria: no disponible en la informacion proporcionada; el checkpoint es Q4_K_M de un modelo de 9.000 millones de parametros, pero la tarjeta no publica cifras de memoria.
- Cabe en GPU consumer: no disponible (solo se menciona el APU Strix Halo, no GPUs consumer discretas).
- Despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"` o compilado desde el commit de loom-port) y Lemonade (todavia no compatible con este borrador).
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles (no re-medidos).
- Concurrencia maxima: 1 peticion; no hay datos de rendimiento bajo carga concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Runtime | Licencia | Estado |
|---|---|---|---|---|---|---|
| loom-draft/bartowski-Qwen_Qwen3.5-9B-loom | 9B (Q4_K_M) | 40.960 tokens | `.loom` | loom-serve (AMD gfx1151) | MIT | Borrador, sin mediciones |
| bartowski/Qwen_Qwen3.5-9B-GGUF | 9B (Q4_K_M) | No disponible | GGUF | llama.cpp y derivados | MIT (segun este paquete) | Publicado, base de este |
| Qwen3.5-9B (upstream) | 9B | No disponible | Safetensors (no confirmado) | Multiples | No disponible | Modelo original |

La comparativa se limita al mismo checkpoint en dos formatos: el GGUF original de bartowski, ejecutable con llama.cpp, y este paquete `.loom`, restringido al stack Loom en AMD Strix Halo. No se dispone de datos de rendimiento para comparar numericamente ninguno de los dos.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port con Bazel.
- Sin evidencia de correccion: ninguna gate de loom-benchmark tiene medicion registrada en Strix Halo; no hay prueba publicada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp.
- Tool calling y modo thinking sin determinar: no se debe asumir su funcionamiento en produccion.
- Sin soporte de imagen: Loom no soporta entrada de imagen aunque el modelo upstream si la tenga.
- Concurrencia de una sola peticion: no apto para cargas con multiples usuarios simultaneos sin escalado externo.
- Repositorio vacio en la practica: 0,0 GB de tamano, 0 descargas y 0 likes; los ficheros pueden no estar disponibles o el paquete puede estar incompleto.
- Idiomas no declarados: no se puede confirmar el soporte multilingue del modelo subyacente a partir de esta tarjeta.
- Licencia MIT declarada en la tarjeta, pero la licencia del modelo base Qwen3.5-9B no se detalla en la informacion proporcionada; conviene verificar las condiciones del modelo upstream antes de uso comercial.
- Dependencia de hardware especifico: solo se documenta gfx1151 (Strix Halo); no hay informacion de compatibilidad con otras GPU.
- Riesgo de alucinacion y sesgos: no disponible (la tarjeta no aporta informacion al respecto).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3.5-9B-loom
- Checkpoint GGUF base: https://huggingface.co/bartowski/Qwen_Qwen3.5-9B-GGUF
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
