# aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF

## Resumen
Cherry-Qwen4-35B-A3B-GPU-GGUF es una cuantizacion GGUF de la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) publicado por el equipo aidevgen y optimizado para inferencia local acelerada por GPU mediante llama.cpp y su motor propietario aidevgen engine (v1.2.4 recomendada). Resuelve el problema de ejecutar un modelo MoE de gran tamano en hardware de consumo o estaciones de trabajo con GPU NVIDIA, priorizando velocidad maxima en perfil GPU.

El paquete no es solo un GGUF: incluye un drafter head auxiliar (`mtphead-Qwen4-35B-A3B-Q5_K.gguf`, 1,69 GB) para decodificacion especulativa (draft-mtp combinado con ngram-mod), con lo que el modelo verifica cada token propuesto. Aviso importante: la cuantizacion es pérdida y esta "quality-gated" contra un presupuesto declarado de 1-2 puntos de exactitud, no contra un umbral exacto. El repo pesa 32,8 GB y esta etiquetado solo para ingles (`en`).

Es relevante ahora porque las recetas de ejecucion estan muy afinadas (flags de `-cmoe`, cache de expertos de 7056 MiB, offload selectivo de expertos al bloque 40) y porque el autor documenta un incremento medido de +9,1% de throughput con la decodificacion especulativa en Cherry, diferenciandolo explicitamente de otro modelo de su catalogo (Durian) donde la misma palanca perjudica.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags: `moe`, `qwen4`); detalles de capas y dimensiones no disponibles |
| Parametros totales | No disponible (el alcance del recuento de parametros esta sin verificar; el nombre comercial indica 35B) |
| Parametros activos | No disponible (el nombre comercial indica A3B, ~3B activos) |
| Longitud de contexto | 8192 tokens en la receta de ejecucion publicada; contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion con pérdida; el drafter head se publica en Q5_K; nivel de cuantizacion del cuerpo principal no especificado en la card |
| Idiomas soportados | Ingles (`en`) |
| Licencia | aidevgen-community-license-1.0 (etiquetada `other` en Hugging Face) |
| Formato de pesos | GGUF (compatible con llama.cpp / ik_llama.cpp; `--mtp-override` es exclusivo de aidevgen engine) |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura transformer con mezcla de expertos según las etiquetas del repositorio. Esta ficha corresponde a una cuantizacion derivada (`base_model_relation: quantized`), no a un entrenamiento desde cero: no se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, RLHF/DPO ni innovaciones de preentrenamiento del modelo original.

La innovacion tecnica destacable a nivel de este paquete es la receta de inferencia: decodificacion especulativa con un head MTP (multi-token prediction) incluido como sidecar, gestion de cache de expertos con `--moe-cache-mib 7056` y `--moe-cache-cpu-share 0`, offload de la matriz de embeddings por token (`per_layer_token_embd.weight=CPU`) y de los expertos del bloque 40 a CUDA0, y `--lazy-mode on` para permitir ejecucion cuando el modelo no cabe completo en memoria. Hay un bug historico documentado y corregido: el nombre antiguo del sidecar (`mtp-Qwen4-35B-A3B-Q5_K.gguf`) colisionaba con la autodeteccion de llama.cpp y provocaba cierres inesperados al arrancar; se renombro a `mtphead-...` y se corrigio en aidevgen engine v1.2.2+.

## Capacidades
- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Inferencia local en GPU con offload parcial a CPU y a RAM, por lo que la memoria disponible determina la velocidad y no la viabilidad.
- Decodificacion especulativa mediante drafter head MTP combinado con ngram-mod, con verificacion de cada token por parte del modelo.
- Servidor HTTP compatible con la API de llama-server (`--jinja`, CORS restringido a localhost en la receta), lo que permite integracion tipo endpoint.
- Razonamiento y codigo: no se documentan evaluaciones especificas ni modo de pensamiento; las etiquetas no mencionan tool calling ni function calling.
- Capacidades multimodales (vision, audio) y soporte de agentes: no disponibles segun la informacion proporcionada.
- Multilingues: limitado a ingles segun la etiqueta de idioma.

## Casos de uso
- Asistente conversacional local en estacion de trabajo con GPU NVIDIA: el modelo se sirve via llama-server con contexto de 8192 tokens y la receta GPU max-speed, adecuado para chat multi-turno en ingles donde la latencia importa mas que la precision maxima.
- Prototipado de aplicaciones que necesitan inferencia privada sin salida de datos: al ejecutarse 100% local con pesos GGUF y servidor en 127.0.0.1, encaja en entornos con requisitos de confidencialidad.
- Evaluacion comparativa de cuantizaciones: util para ingenieros que quieren medir el impacto de una cuantizacion con pérdida con presupuesto de 1-2 puntos de exactitud frente al modelo base Qwen4-35B-A3B.
- Backend de generacion de texto para herramientas internas de desarrollo: el endpoint HTTP con plantilla Jinja permite conectar editores o CLIs que hablen la API de llama-server.
- Laboratorio de investigacion sobre decodificacion especulativa: el par cuerpo + drafter MTP publicado y los flags documentados permiten reproducir el +9,1% medido y estudiar por que otras configuraciones (como forzar `AIDEV_SPEC_PMIN_NEXT`) reducen el throughput.
- Despliegue en entornos con memoria insuficiente para el modelo completo: gracias a `--lazy-mode on` y al offload selectivo de expertos, se puede ejecutar en tarjetas con menos VRAM que la necesaria para cargar los 32,8 GB del repo, aceptando menor velocidad.
- Comparacion entre motores (engine propio frente a llama.cpp estandar): el archivo es GGUF estandar y carga en llama.cpp o ik_llama.cpp si se elimina el flag `--mtp-override`, lo que facilita pruebas de compatibilidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La card solo reporta un dato de rendimiento relativo: un incremento del +9,1% de throughput al activar la decodificacion especulativa en Cherry, frente a un comportamiento distinto en el modelo Durian del mismo autor, donde forzar la configuracion adicional mejora la velocidad de Cherry pero perjudica a Durian. No se especifica la GPU, el contexto exacto ni tokens por segundo absolutos de esa medicion.

## Requisitos de hardware
- Tamano del repositorio: 32,8 GB en total, incluyendo el drafter head de 1,69 GB.
- VRAM estimada: no disponible; la card no publica cifras de VRAM por cuantizacion y el recuento de parametros esta sin verificar, por lo que no se debe derivar el consumo de pesos del nombre del modelo.
- GPU recomendadas: NVIDIA con CUDA (la receta usa `-dev CUDA0`), AMD o Intel via Vulkan segun la guia de uso del motor. No se nombran modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Consumer GPU: no confirmado. El motor esta disenado para ejecutar aunque el modelo no quepa completo en memoria, usando offload a CPU y cache de expertos en GPU (`--moe-cache-mib 7056`, `--moe-cache-cpu-share 0`), lo que sugiere viabilidad en tarjetas por debajo del tamano total del modelo a cambio de velocidad.
- Opciones de despliegue: aidevgen engine v1.2.4 (recomendada, Windows y Linux), `llama-server` con plantilla Jinja, llama.cpp estandar y ik_llama.cpp (sin `--mtp-override`). Compatible con endpoints (`endpoints_compatible`).
- Revision de motor: se recomienda v1.2.3+ porque v1.2.1 y anteriores fallan o son mas lentas; ademas, v1.2.3prod o anteriores deben actualizarse.
- Latencia y throughput estimados: no disponibles en terminos absolutos; solo el +9,1% relativo por decodificacion especulativa.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cherry-Qwen4-35B-A3B-GPU-GGUF (esta ficha) | No disponible (nombre comercial: 35B totales, A3B activos) | 8192 en la receta publicada | +9,1% de throughput con spec decoding (sin datos absolutos) | aidevgen-community-license-1.0 | Hugging Face, 5379 descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | No disponible en la informacion | No disponible | No disponible | No disponible | Hugging Face (referenciado como base_model) |
| Durian (modelo del mismo autor) | No disponible | No disponible | Su receta GPU mejora con `AIDEV_SPEC_PMIN_NEXT`, al contrario que Cherry | No disponible | Catalogo de aidevgen |
| Alternativas externas de tamano o tarea equivalente | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Cuantizacion con pérdida: el autor la admite dentro de un presupuesto de 1-2 puntos de exactitud, no de una puerta exacta; puede no ser adecuada para tareas que exijan fidelidad estricta al modelo base.
- Solo ingles: la etiqueta de idioma es `en`; no hay soporte multilingue declarado.
- Contexto limitado a 8192 tokens en la receta publicada; el maximo del modelo base no se documenta.
- Licencia no estandar: aidevgen-community-license-1.0 (`other`); hay que revisar el archivo LICENSE antes de uso comercial, ya que no se detallan terminos en la informacion disponible.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni evals publicados.
- Dependencia del motor: `--mtp-override` solo existe en aidevgen engine; en llama.cpp o ik_llama.cpp hay que eliminar el flag y perder la decodificacion especulativa.
- Bug conocido de arranque con versiones antiguas del drafter head (colision de nombre `mtp-...` con la autodeteccion de llama.cpp); requiere v1.2.2+ o borrar el archivo cacheado antiguo del directorio de Hugging Face.
- Sin verificar: el recuento de parametros y la correspondencia con el nombre comercial 35B/A3B; no se deben inferir consumos de VRAM a partir de el.
- Receta afinada a NVIDIA: `-t 1` es intencional y las lineas `-ot` deben ir antes de `-cmoe`; orden o flags incorrectos degradan el rendimiento.
- Sin soporte documentado de tool calling, agentes o vision.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor aidevgen (ultima release): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Guia de uso, seccion Vulkan para AMD/Intel: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md#amd-or-intel-gpu-vulkan
- Web del autor: https://aidevgen.org
- Licencia: archivo LICENSE del repositorio en Hugging Face
