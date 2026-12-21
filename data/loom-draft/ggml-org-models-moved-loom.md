# loom-draft/ggml-org-models-moved-loom

## Resumen

`loom-draft/ggml-org-models-moved-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF sin modificar `ggml-org/models-moved`, concretamente el fichero `phi-2/ggml-model-q8_0.gguf`. El autor del paquete es `loom-draft` y el modelo base pertenece a la organizacion `ggml-org`. No se trata de un modelo entrenado desde cero, sino de una conversión de un checkpoint existente (Phi-2 en cuantización Q8_0) a un formato de ejecución propio de Loom orientado a GPUs AMD, en particular Strix Halo (gfx1151).

El paquete se generó con la herramienta `loom-port` (commit `85a695125d`), construida contra `ROCm/hrx-system` en la revisión `cffb8e5e85`, sin intervención de un LLM en el bucle de generación. La relevancia es fundamentalmente de infraestructura: permite ejecutar un GGUF conocido mediante el runtime Loom y su API compatible con OpenAI (`/v1/chat/completions`), sirviendo como banco de pruebas para el soporte de AMD en ese ecosistema.

La model card advierte de que se trata de un runtime en estado de borrador: la versión publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavía, y es necesario compilar `loom-serve` desde el mismo commit de `loom-port`. Las mediciones de rendimiento y las puertas de corrección en Strix Halo aparecen como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (el checkpoint base es Phi-2, un transformer decoder-only, pero la ficha del paquete no lo detalla) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 2.048 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | Q8_0 (checkpoint `phi-2/ggml-model-q8_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado en formato Loom (`program/*.loom`, `weights.loom`, `model.json`) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: envuelve el checkpoint GGUF `phi-2/ggml-model-q8_0.gguf` de `ggml-org/models-moved` (revisión `499bc88`) en programas Loom generados automáticamente por `loom-port`. No se proporcionan en la información disponible datos sobre la arquitectura interna del modelo base, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica del paquete es de tipo runtime, no de modelado: `loom-port` traduce el grafo de inferencia del GGUF a programas `.loom` ejecutables sobre el runtime `hrx-system` de ROCm, con soporte para backends AMD (gfx1151, Strix Halo). El paquete incluye un `model.json` con la configuración, un `tokenizer.json`, un `llm_config.json` y un `info.json` con las mediciones y evidencias de las puertas de corrección. La model card indica que la decodificación especulativa no aplica a este paquete y que las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) no tienen todavía mediciones registradas en Strix Halo.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 2.048 tokens por petición y máximo de 2.048 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: estado "not determined" en la model card.
- Razonamiento / modo thinking: estado "not determined".
- Esfuerzo de razonamiento (reasoning effort): estado "not determined".
- Entrada de imagen: estado "not determined".
- Entrada y salida de audio: estado "not determined".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Decodificación especulativa: no aplica.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación del runtime Loom en GPUs AMD: el paquete sirve para probar el pipeline completo de `loom-fetch` + `loom-serve` sobre Strix Halo (gfx1151) con un GGUF conocido, verificando que la API compatible con OpenAI responde correctamente antes de portar modelos más grandes.
- Banco de pruebas de corrección frente a llama.cpp: las puertas `golden`, `compare` y `kl` comparan la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, por lo que el paquete es útil como caso de control en el desarrollo del runtime.
- Integración en Lemonade: una vez que una versión de `hrx-loom` incluya la revisión necesaria, el paquete se puede instalar con `lemonade pull loom-draft/ggml-org-models-moved-loom` y consumir como cualquier otro modelo local desde esa interfaz.
- Sustituto de bajo coste en pruebas de integración de API: con 2.048 tokens de contexto y una sola petición concurrente, encaja en pruebas de humo de clientes que esperan el esquema `/v1/chat/completions` sin necesidad de levantar un modelo mayor.
- Demostración de portabilidad GGUF a Loom: sirve para validar el generador `loom-port` (sin LLM en el bucle) sobre un checkpoint Q8_0 antes de aplicarlo a otros modelos.
- Experimentación académica con cuantización Q8_0 en hardware AMD: permite medir consumo de memoria y latencia del runtime Loom con un modelo de referencia y comparar con backends alternativos (llama.cpp, vLLM) en la misma GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) están "not yet re-measured" y que ninguna de las puertas de corrección tiene evidencia registrada para este paquete.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (el checkpoint es Q8_0, pero no se indica el tamaño en bytes ni el consumo medido).
- GPU recomendadas: el paquete está orientado a AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) segun la model card; no se mencionan otras GPU soportadas.
- GPU de consumo: no disponible; no se confirma compatibilidad con GPUs consumer NVIDIA o AMD distintas de Strix Halo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete y Lemonade (pendiente de que `hrx-loom` incluya la revisión necesaria). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Parámetros de ejecución recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, usada en las mediciones de la card) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput estimados: no disponibles; las mediciones en Strix Halo están pendientes de re-medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-models-moved-loom` | no disponible | 2.048 tokens | Loom (`.loom`, `model.json`) | MIT | Hugging Face, 38 descargas, 0 likes |
| `ggml-org/models-moved` (modelo base) | no disponible | no disponible | GGUF (`phi-2/ggml-model-q8_0.gguf`) | no disponible en la informacion proporcionada | Hugging Face |
| Phi-2 (checkpoint de origen) | no disponible en la informacion proporcionada | no disponible | safetensors / GGUF | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento, parametros o contexto con alternativas de la misma categoria.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `85a695125d` contra `ROCm/hrx-system` `cffb8e5e85`; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía y hay que compilar `loom-serve` desde ese commit.
- Sin evidencias de corrección: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo, por lo que no hay garantía publicada de equivalencia con llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput frente a llama.cpp para este paquete.
- Contexto muy limitado: 2.048 tokens por petición y 2.048 tokens de salida máxima, insuficiente para tareas de contexto largo.
- Concurrencia limitada a 1 petición simultánea.
- Capacidades sin determinar: tool calling, razonamiento/thinking, reasoning effort, entrada de imagen, audio y muestreo figuran como "not determined".
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- Sesgos y riesgo de alucinación: no disponibles en la informacion proporcionada; dependen del checkpoint base y no se documentan en la card.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del checkpoint base `ggml-org/models-moved` antes de uso comercial, ya que la card no las detalla.
- Dependencia de hardware específico: la card solo documenta ejecución en Strix Halo (gfx1151); no se confirma funcionamiento en otras GPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ggml-org-models-moved-loom
- Modelo base: https://huggingface.co/ggml-org/models-moved
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Repositorio `loom-port` (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
