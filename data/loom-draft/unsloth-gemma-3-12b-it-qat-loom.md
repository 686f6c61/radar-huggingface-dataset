# loom-draft/unsloth-gemma-3-12b-it-qat-loom

## Resumen

`loom-draft/unsloth-gemma-3-12b-it-qat-loom` es un paquete de despliegue para el runtime AMD Loom (parte del ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `gemma-3-12b-it-qat-UD-Q4_K_XL.gguf` de Unsloth, derivado a su vez de Gemma 3 12B instruct con quantisation-aware training (QAT) de Google. No es un modelo nuevo ni un fine-tuning: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json` generados automáticamente con la herramienta `loom-port`, sin intervención de un LLM en el proceso.

El interés del paquete es de infraestructura más que de modelado: permite servir Gemma 3 12B cuantizado en Q4_K_XL sobre GPUs AMD mediante `loom-serve`, con una API compatible con OpenAI (`/v1/chat/completions`), una ventana de contexto de 40.960 tokens por petición y un máximo de 4.096 tokens de salida. Está orientado a hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), un APU con memoria unificada que permite cargar modelos de 12B en cuantización de 4 bits sin GPU discreta.

La relevancia actual es limitada pero concreta: es un paquete en estado de borrador ("draft runtime") que requiere compilar `loom-serve` desde un commit específico de `loom-port`, y cuyas mediciones de rendimiento y puertas de correctitud todavía no se han vuelto a medir en Strix Halo. Sirve como referencia para quien quiera evaluar el stack Loom sobre hardware AMD con un modelo conocido y bien documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 12B instruct, checkpoint original de Google; empaquetado como programas Loom) |
| Parametros totales | 12B (según el nombre del checkpoint base `gemma-3-12b-it-qat`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL del checkpoint `gemma-3-12b-it-qat-UD-Q4_K_XL.gguf`) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT (según la model card del paquete; el checkpoint base de Gemma 3 tiene su propia licencia de Google) |
| Formato de pesos | GGUF de origen, convertido a programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 12B instruct en su variante QAT (quantisation-aware training), publicada por Google y redistribuida por Unsloth como GGUF. La cuantización QAT implica que el modelo fue entrenado teniendo en cuenta la cuantización a 4 bits, de modo que la pérdida de calidad respecto al modelo en precisión completa es menor que en una cuantización post-entrenamiento estándar. El paquete Loom no modifica los pesos: toma el GGUF `gemma-3-12b-it-qat-UD-Q4_K_XL.gguf` (commit `858acec` de `unsloth/gemma-3-12b-it-qat-GGUF`) y lo traduce a programas `.loom` mediante `loom-port` (commit `40c6eb6cf9`), construido contra ROCm/hrx-system `4804a0259e`.

La innovación técnica del paquete no está en el modelo sino en el runtime: Loom genera kernels específicos para la GPU AMD objetivo y expone el modelo a través de una API compatible con OpenAI. El paquete incluye un `model.json` con los archivos fuente fijados por sha256, un `tokenizer.json`, un `llm_config.json` con la configuración usada para generar los programas, un `info.json` con mediciones y evidencias de puertas de correctitud, y un `REPORT.md` con la metodología de medición. No se proporcionan datos sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO en el checkpoint original.

## Capacidades

- Generación de texto conversacional en formato chat, con API OpenAI-style (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Máximo de 4.096 tokens de salida por petición (preset `max_tokens`).
- Concurrencia de 1 petición simultánea (sin paralelismo).
- Tool calling: no aplicable según la model card del paquete.
- Razonamiento / thinking: no aplicable según la model card del paquete.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream Gemma 3 sí la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): estado no determinado ("?" en la tabla de features).

## Casos de uso

- Asistente conversacional local sobre Strix Halo: el paquete está diseñado para ejecutarse en un APU AMD Ryzen AI Max+ 395 con memoria unificada, lo que permite tener un modelo de 12B en Q4_K_XL sin GPU discreta. Se usaría con `loom-serve` exponiendo la API en `127.0.0.1:8080` y un cliente compatible con OpenAI.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, el modelo puede resumir, extraer información o responder preguntas sobre documentos extensos en una sola pasada, sin trocear el texto.
- Evaluación del stack Loom frente a llama.cpp: el paquete incluye puertas de correctitud (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) pensadas para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF. Es un caso de uso de ingeniería de runtime, no de aplicación final.
- Integración en Lemonade: el paquete se puede instalar con `lemonade pull loom-draft/unsloth-gemma-3-12b-it-qat-loom`, lo que facilita su uso en entornos que ya gestionan modelos locales con Lemonade.
- Prototipado de aplicaciones de chat en local: la API compatible con OpenAI permite sustituir llamadas a un proveedor externo por un endpoint local durante desarrollo, sin cambiar el código del cliente.
- Benchmarking de hardware AMD: el paquete está orientado a medir rendimiento en gfx1151 (Strix Halo) frente a llama.cpp; aunque las mediciones aún no se han vuelto a medir, el `REPORT.md` documenta cómo se miden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones de rendimiento y las puertas de correctitud para Strix Halo (gfx1151) "no se han vuelto a medir" (`not yet re-measured`), y que las puertas sin ejecución registrada no muestran evidencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint es Q4_K_XL de 12B, lo que en la práctica ronda los 7-8 GB de pesos, pero el paquete no publica una cifra de memoria.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado del paquete. No se mencionan otras GPU.
- Cabe en consumer GPU: no disponible; el paquete está orientado a APU AMD con memoria unificada, no a GPU discretas de consumo.
- Opciones de despliegue: `loom-serve` (requiere compilarlo desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade con `lemonade pull`. La versión publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía.
- Latencia y throughput estimados: no disponibles; las mediciones en Strix Halo no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-3-12b-it-qat-loom` | 12B | 40.960 tokens (preset Loom) | `.loom` + `weights.loom` (desde GGUF Q4_K_XL) | MIT (paquete); checkpoint base con licencia de Google | Borrador, requiere `loom-serve` compilado desde commit específico |
| `unsloth/gemma-3-12b-it-qat-GGUF` | 12B | No disponible en la información proporcionada | GGUF | Según el checkpoint base de Gemma 3 | Público en Hugging Face |
| Gemma 3 12B instruct (Google) | 12B | No disponible en la información proporcionada | Safetensors / GGUF | Licencia de Gemma 3 de Google | Público |

La comparativa se limita al mismo modelo en distintos empaquetados, porque la información proporcionada no incluye datos de benchmarks ni de otros modelos de la misma categoría. No se dispone de cifras de rendimiento para comparar.

## Limitaciones y advertencias

- Estado de borrador: el paquete proviene de un runtime draft (`loom-port` commit `40c6eb6cf9`, hrx-system `4804a0259e`) y la versión publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlo; hay que compilar `loom-serve` desde el commit indicado.
- Sin mediciones: las puertas de correctitud y el rendimiento en Strix Halo no se han vuelto a medir; no hay evidencia registrada de que el paquete funcione correctamente en el hardware objetivo.
- Concurrencia limitada a 1 petición simultánea, lo que impide usarlo en escenarios de producción con múltiples usuarios concurrentes.
- Sin tool calling ni modo de razonamiento según la model card del paquete.
- Sin entrada de imagen, aunque el modelo upstream Gemma 3 sí la soporta.
- Sampling no determinado: no se sabe si temperature, top_k, seed y penalizaciones funcionan como se especifica.
- Licencia: el paquete declara MIT, pero el checkpoint base de Gemma 3 tiene su propia licencia de Google; conviene verificar las condiciones de uso comercial del modelo subyacente antes de desplegarlo en producción.
- Idiomas soportados no disponibles en la información proporcionada.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; son los propios de Gemma 3 12B instruct.
- Tamaño del repositorio: 0.0 GB según los metadatos de Hugging Face, lo que sugiere que los pesos no están incluidos en el repo y se descargan mediante `loom-fetch` desde el checkpoint fuente.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-3-12b-it-qat-loom
- Checkpoint base: https://huggingface.co/unsloth/gemma-3-12b-it-qat-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de búsqueda web proporcionados corresponden a Loom (la herramienta de grabación de vídeo) y a la marca de ropa Loom, y no guardan relación con el runtime AMD Loom; se han descartado por no ser relevantes.
