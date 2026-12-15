# loom-draft/unsloth-gemma-3-12b-it-loom

## Resumen

`loom-draft/unsloth-gemma-3-12b-it-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `gemma-3-12b-it-UD-Q4_K_XL.gguf` de Unsloth, derivado de Gemma 3 12B Instruct de Google. No es un modelo nuevo ni un fine-tuning: es una conversión del GGUF a programas `.loom` y una tarjeta `model.json` generados automáticamente con la herramienta `loom-port`, sin intervención de un LLM en el proceso.

El objetivo es ejecutar Gemma 3 12B cuantizado en Q4_K_XL sobre aceleradores AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), a través de `loom-serve` con una API compatible con OpenAI (`/v1/chat/completions`). El paquete se publica como borrador ("draft runtime"): requiere compilar `loom-serve` desde un commit concreto de `loom-port` porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

Su relevancia es de nicho pero clara: ofrece una vía alternativa a llama.cpp para inferencia local de un modelo de 12B en hardware AMD integrado, con métricas de correctitud y rendimiento definidas por el propio ecosistema Loom. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB (los pesos no están incluidos en el repo; se obtienen vía `loom-fetch`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 12B Instruct, checkpoint GGUF de Unsloth) |
| Parametros totales | 12B (según el nombre del modelo base; no se detalla en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantización dinámica de Unsloth) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT (según metadatos del repo y model card) |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Herramientas de generación | `loom-port` commit `40c6eb6cf9`, contra ROCm/hrx-system `4804a0259e` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 12B Instruct de Google, un transformer decoder-only de 12.000 millones de parámetros. El paquete no modifica el checkpoint: toma el GGUF `gemma-3-12b-it-UD-Q4_K_XL.gguf` de `unsloth/gemma-3-12b-it-GGUF` (revisión `d15e4c7`) y lo traduce a programas `.loom` mediante `loom-port`, un generador que produce kernels y artefactos de ejecución para el runtime Loom sobre ROCm.

No se proporcionan detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; esa información pertenece a la ficha de Gemma 3 de Google, no a este paquete. La innovación técnica relevante aquí no está en el modelo sino en el runtime: Loom compila el grafo a programas específicos para AMD (gfx1151 en Strix Halo) y expone métricas de correctitud (gates `kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) frente a una referencia de llama.cpp sobre el mismo GGUF. En esta publicación todos los gates aparecen como "not yet re-measured".

## Capacidades

- Generación de texto conversacional en formato chat mediante API compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: no aplicable en este paquete.
- Razonamiento / modo thinking: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo Gemma 3 original sí la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado" en la ficha.
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles en la información proporcionada (dependen del modelo base).

## Casos de uso

- Asistente conversacional local en un equipo con APU Strix Halo: el paquete se sirve con `loom-serve` y expone `/v1/chat/completions`, de modo que cualquier cliente compatible con OpenAI puede conectarse sin adaptadores. Es adecuado para prototipos y uso personal en hardware AMD integrado.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o código de varios miles de líneas sin trocear en exceso, siempre que la salida quepa en 4.096 tokens.
- Evaluación de runtimes alternativos a llama.cpp: los gates de correctitud (`golden`, `compare`, `kl`, `consistency`) están diseñados para comparar Loom contra llama.cpp token a token sobre el mismo GGUF; útil para ingenieros que evalúan portabilidad de inferencia en ROCm.
- Integración en Lemonade: el paquete se instala con `lemonade pull loom-draft/unsloth-gemma-3-12b-it-loom`, lo que facilita probar Gemma 3 12B cuantizado dentro del gestor de modelos de Lemonade una vez que la versión de hrx-loom incluya el commit necesario.
- Generación de código y texto técnico asistido: Gemma 3 12B Instruct rinde razonablemente en tareas de código y redacción; en este paquete se usaría como backend de un IDE o CLI local, con la limitación de una sola petición concurrente.
- Benchmarking de cuantización Q4_K_XL en AMD: el paquete fija la cuantización UD-Q4_K_XL de Unsloth y permite medir latencia y throughput en gfx1151 frente a otras configuraciones, aunque las métricas de rendimiento de esta publicación aún no están re-medidas.
- Despliegue de un chatbot interno de baja concurrencia: con 1 petición concurrente y 4.096 tokens de salida, encaja en escenarios de un solo usuario o demos, no en servicios con tráfico paralelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha del paquete incluye una sección "Performance vs llama.cpp" para Strix Halo (gfx1151) pero indica explícitamente que "the results for this package are not yet re-measured", y todos los gates de correctitud figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia/throughput medidos.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia orientativa, un GGUF Q4_K_XL de 12B suele ocupar del orden de 7-8 GB de pesos, pero este dato no está confirmado en la ficha.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la model card. No se mencionan otras GPU.
- Compatibilidad con GPU de consumo: no confirmada; el runtime Loom está orientado a ROCm/AMD y no se documenta soporte para NVIDIA ni para GPU de consumo discreta.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el paquete. Requiere compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; la model card indica que las mediciones de rendimiento para este paquete aún no se han re-medido.
- Concurrencia máxima: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-3-12b-it-loom` | 12B | 40.960 tokens | `.loom` (desde GGUF Q4_K_XL) | MIT | Hugging Face, runtime Loom (borrador) |
| `unsloth/gemma-3-12b-it-GGUF` | 12B | 40.960 tokens (modelo base) | GGUF | MIT (según ficha) | Hugging Face, ampliamente usado con llama.cpp |
| Gemma 3 12B Instruct (Google) | 12B | 40.960 tokens | safetensors | Gemma Terms of Use | Hugging Face, vLLM/TGI |

La comparativa se limita al mismo modelo base en distintos empaquetados: el paquete Loom no cambia pesos ni arquitectura, solo el runtime de ejecución. Frente a `unsloth/gemma-3-12b-it-GGUF`, la diferencia es el motor (Loom sobre ROCm frente a llama.cpp) y la ausencia de soporte de imagen y tool calling en esta versión. Frente al Gemma 3 12B original, cambia el formato (safetensors frente a `.loom`/GGUF), la licencia declarada (MIT en este repo frente a los términos de Google) y las herramientas de despliegue. No se dispone de datos de rendimiento comparativos medidos.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin métricas de correctitud ni rendimiento re-medidas: todos los gates y la comparativa frente a llama.cpp figuran como "not yet re-measured", por lo que no hay evidencia publicada de que la salida coincida con la referencia.
- Sin soporte de imagen: aunque Gemma 3 12B es multimodal, Loom no soporta entrada de imagen en este paquete.
- Sin tool calling, sin modo thinking y sin decodificación especulativa: no aplicables en esta versión.
- Concurrencia limitada a 1 petición: no apto para servicios con tráfico paralelo.
- Salida máxima de 4.096 tokens: puede truncar respuestas largas o razonamientos extensos.
- Estado del muestreo "no determinado": temperature, top_k, seed y penalizaciones no están verificados.
- Licencia: el repo declara MIT, pero el modelo base Gemma 3 de Google tiene sus propios términos de uso; conviene revisar la compatibilidad antes de uso comercial.
- Idiomas soportados no documentados en esta ficha; dependen del modelo base.
- Repositorio con 0 descargas y 0 likes y tamaño de 0,0 GB: los pesos se descargan aparte con `loom-fetch`, no están incluidos en el repo.
- Riesgo de alucinación: no evaluado en esta ficha; es una característica heredada del modelo base y no hay datos de benchmarks que lo cuantifiquen aquí.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-3-12b-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-3-12b-it-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
