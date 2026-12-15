# loom-draft/unsloth-gemma-3-4b-it-loom

## Resumen

`loom-draft/unsloth-gemma-3-4b-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `gemma-3-4b-it-UD-Q4_K_XL.gguf` de `unsloth/gemma-3-4b-it-GGUF`. No es un modelo nuevo ni un fine-tuning: es una portabilidad del checkpoint original de Gemma 3 4B Instruct de Google, cuantizado en Q4_K_XL, al runtime Loom de AMD (ROCm/hrx-system), pensado para ejecutarse sobre GPUs AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete lo publica el usuario `loom-draft` y lo genera con la herramienta `loom-port` (commit `40c6eb6cf9`), sin ningún LLM en el bucle de generación. Su relevancia es de infraestructura más que de modelado: permite servir Gemma 3 4B Instruct con una API compatible con OpenAI (`/v1/chat/completions`) sobre hardware AMD mediante `loom-serve` o Lemonade, con un contexto de 40.960 tokens por petición y hasta 4.096 tokens de salida.

Es importante señalar que se trata de un runtime en estado de borrador: la versión publicada de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas, y las mediciones de rendimiento y las puertas de corrección en Strix Halo figuran como "not yet re-measured". El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 4B Instruct, checkpoint original de Google) |
| Parametros totales | 4B (aproximado, segun el nombre del checkpoint `gemma-3-4b-it`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (unsloth Dynamic Quant, fichero `gemma-3-4b-it-UD-Q4_K_XL.gguf`) |
| Idiomas soportados | no disponibles (la model card no los declara) |
| Licencia | MIT (segun la model card del paquete Loom) |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Esquema de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `40c6eb6cf9`, contra ROCm/hrx-system `4804a0259e` |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 4B Instruct de Google, un transformer denso de 4.000 millones de parámetros en su variante instruct. El paquete Loom no modifica los pesos: parte del GGUF `gemma-3-4b-it-UD-Q4_K_XL.gguf` de `unsloth/gemma-3-4b-it-GGUF` (revisión `5a3566e`) y genera, mediante `loom-port`, un conjunto de programas `.loom` que implementan las operaciones del modelo sobre el runtime hrx-system de ROCm. La cuantización Q4_K_XL es una cuantización dinámica de Unsloth en formato GGUF de 4 bits.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el modelo original. Tampoco se documentan innovaciones técnicas del paquete más allá del propio proceso de generación de programas Loom y de las opciones de ejecución de `loom-serve`: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico).

## Capacidades

- Generación de texto y conversación multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, adecuado para documentos largos y conversaciones extensas.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: no aplicable según la tabla de características de la model card.
- Razonamiento / modo thinking: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo original Gemma 3 sí la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined" en la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de chat local sobre GPU AMD: desplegar Gemma 3 4B Instruct con `loom-serve` o Lemonade en un Ryzen AI Max+ 395 (Strix Halo) y exponer un endpoint compatible con OpenAI para aplicaciones internas que ya hablan el protocolo de OpenAI.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, el modelo puede resumir o extraer información de documentos extensos en una sola pasada, sin troceado agresivo.
- Asistente de desarrollo en entornos sin GPU NVIDIA: al ejecutarse sobre ROCm/gfx1151, permite ofrecer asistencia de código y explicaciones técnicas en estaciones de trabajo AMD que no tienen acceso a CUDA.
- Prototipado y evaluación de runtimes: el paquete incluye puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, entre otras) que lo convierten en un banco de pruebas para validar la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF.
- Chat de soporte con contexto medio: la ventana de 40k tokens y la API estándar permiten construir un asistente de atención al cliente con historial largo, siempre que se acepte la concurrencia de 1 petición.
- Integración en pipelines de CI con Lemonade: el comando `lemonade pull loom-draft/unsloth-gemma-3-4b-it-loom` facilita la provisión reproducible del modelo en máquinas AMD para tareas de generación de texto en pruebas automatizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecución registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Un modelo de 4B en cuantización Q4_K_XL ocupa del orden de 2,5-3 GB de pesos, pero la model card no publica cifras de memoria del runtime Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la model card.
- Compatibilidad con GPU de consumo: no disponible; el paquete está orientado a AMD vía ROCm/hrx-system y no se documenta soporte en GPUs NVIDIA ni en otras AMD.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/unsloth-gemma-3-4b-it-loom`) y `loom-fetch` para descargar el paquete. vLLM, llama.cpp, Ollama y TGI no se mencionan como opciones para este paquete.
- Aviso de versión: los programas se generaron contra ROCm/hrx-system `4804a0259e`; la versión publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía. Hasta que exista una release con esa revisión, hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles (sin mediciones registradas en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-3-4b-it-loom` | 4B | 40.960 tokens | Loom (`.loom`), runtime hrx-system | MIT | Borrador, sin mediciones |
| `unsloth/gemma-3-4b-it-GGUF` | 4B | 40.960 tokens (modelo base) | GGUF, ejecutable con llama.cpp | MIT (modelo base) | Publicado, referencia de corrección |
| Gemma 3 4B Instruct (Google) | 4B | 40.960 tokens | Safetensors / GGUF / otros | Términos de Gemma | Modelo original |

La model card utiliza `unsloth/gemma-3-4b-it-GGUF` como referencia de corrección (salidas greedy y top-5 log-probs registradas con llama.cpp sobre el mismo GGUF), pero no se han publicado comparativas de rendimiento con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Runtime en estado de borrador: hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de loom-port.
- Sin mediciones de rendimiento ni evidencia de corrección registrada en Strix Halo: todas las puertas figuran como "not yet re-measured".
- Sin soporte de entrada de imagen, pese a que el modelo Gemma 3 original sí la tiene.
- Sin tool calling, sin modo de razonamiento y sin decodificación especulativa (marcados como no aplicables).
- Concurrencia limitada a 1 petición simultánea, lo que restringe el uso en producción con múltiples usuarios.
- Salida máxima de 4.096 tokens por respuesta.
- Comportamiento del muestreo (temperature, top_k, seed, penalizaciones) sin determinar en la model card.
- Idiomas soportados no declarados en el paquete.
- Riesgo de alucinación y sesgos del modelo base: no se documentan en la información proporcionada, pero son inherentes a un modelo de 4B.
- Licencia MIT declarada en el paquete Loom; conviene verificar los términos aplicables al modelo Gemma 3 subyacente antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: sin validación de la comunidad.
- Tamaño de repo reportado como 0.0 GB, lo que sugiere metadatos incompletos o pesos no alojados en el repositorio.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-3-4b-it-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/gemma-3-4b-it-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
