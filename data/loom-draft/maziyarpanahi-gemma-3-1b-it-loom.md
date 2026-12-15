# loom-draft/MaziyarPanahi-gemma-3-1b-it-loom

## Resumen

`loom-draft/MaziyarPanahi-gemma-3-1b-it-loom` es un paquete de ejecución para AMD Loom (`.loom` programs y `model.json`) generado a partir del checkpoint GGUF sin modificar `MaziyarPanahi/gemma-3-1b-it-GGUF` (`gemma-3-1b-it.Q4_K_M.gguf`). No es un modelo nuevo ni un fine-tune: es una conversión de formato que permite servir el modelo base Gemma 3 1B IT (de Google) mediante el runtime Loom sobre GPUs AMD, concretamente orientado a Strix Halo (gfx1151). La generación se realizó con `loom-port` commit `40c6eb6cf9`, construido contra `ROCm/hrx-system` commit `4804a0259e`, sin LLM en el bucle.

El interés del paquete es de infraestructura más que de modelado: ofrece una vía de despliegue alternativa a llama.cpp para el checkpoint cuantizado Q4_K_M en hardware AMD, con API compatible con OpenAI (`/v1/chat/completions`), ventana de contexto de 32.768 tokens por petición y un límite de 4.096 tokens de salida. El modelo subyacente es un transformer denso de 1.000 millones de parámetros, cuantizado a Q4_K_M, con licencia MIT en el paquete Loom.

Es relevante ahora porque el autor lo publica como **draft runtime**: los programas requieren una revisión concreta de `hrx-loom` que todavía no está en la versión publicada 0.3.0 ni en Lemonade, por lo que el paquete no es directamente servible con las herramientas estables actuales. Además, las mediciones de rendimiento y las puertas de corrección para Strix Halo están marcadas como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3 1B IT, checkpoint GGUF Q4_K_M) |
| Parametros totales | 1.000 millones (1B, segun el nombre del checkpoint base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT (paquete Loom); el checkpoint base es Gemma 3 1B IT de Google |
| Formato de pesos | GGUF de origen, convertido a programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 1B IT, un transformer denso de 1.000 millones de parámetros de Google, en su variante instruction-tuned. El paquete Loom no modifica los pesos: toma el GGUF `gemma-3-1b-it.Q4_K_M.gguf` del repositorio `MaziyarPanahi/gemma-3-1b-it-GGUF` (revision `9aea24a`) y lo compila a programas `.loom` mediante `loom-port`, una herramienta de generación de kernels y programas de ejecución para el runtime Loom de AMD. No hay información en la model card sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; esos detalles corresponden al modelo base de Google y no se reproducen aquí.

La innovación técnica del paquete es de despliegue, no de modelado: genera kernels y programas específicos para el runtime `hrx-system` y expone el modelo mediante `loom-serve`. La tarjeta advierte de que los programas se construyeron con backports de runtime de `loom-port` y que la versión publicada `hrx-loom 0.3.0` y Lemonade todavía no pueden servirlos; hasta que exista una release con esa revisión, hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 32.768 tokens por petición, suficiente para documentos largos y conversaciones multi-turno.
- Límite de 4.096 tokens de salida por petición (preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: no aplicable según la tarjeta.
- Modo razonamiento / thinking: no aplicable según la tarjeta.
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "not determined" en la tarjeta.

## Casos de uso

- Asistente conversacional local en GPU AMD: el paquete expone una API compatible con OpenAI en `http://127.0.0.1:8080/v1/chat/completions`, de modo que se puede conectar a clientes que hablen ese protocolo sin adaptar el código. Es adecuado para entornos donde se quiere evitar la dependencia de llama.cpp y aprovechar el runtime Loom.
- Procesamiento de documentos de hasta 32.768 tokens: la ventana de contexto permite resumir, extraer información o responder preguntas sobre documentos largos en una sola petición, sin troceado.
- Prototipado de aplicaciones de chat sobre Strix Halo: con 1 petición concurrente y un modelo de 1B en Q4_K_M, encaja en un equipo con Ryzen AI Max+ 395 para desarrollo y pruebas locales.
- Evaluación de la pila Loom frente a llama.cpp: el paquete incluye puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) pensadas para comparar la salida de Loom con la referencia de llama.cpp; es útil para quien quiera validar el runtime antes de adoptarlo.
- Integración en pipelines de CI con Lemonade: la tarjeta documenta `lemonade pull loom-draft/MaziyarPanahi-gemma-3-1b-it-loom`, aunque advierte de que Lemonade todavía no puede servir estos programas hasta que se publique una release de `hrx-loom` con la revisión necesaria.
- Servicio de chat de baja concurrencia en entornos internos: con 1 petición concurrente y 4.096 tokens de salida, es apto para herramientas internas de un solo usuario o para tareas por lotes secuenciales, no para atención al cliente con muchos usuarios simultáneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones para Strix Halo (gfx1151) "not yet re-measured" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecución registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El checkpoint es Q4_K_M de 1B parámetros, pero la tarjeta no publica cifras de memoria.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado en la tarjeta; no se mencionan otras GPU.
- Cabe en consumer GPU: no confirmado en la información disponible; el paquete está orientado a AMD Loom y a `amdgpu://`.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`), `loom-fetch` para descargar el paquete, y Lemonade (documentado pero no funcional con estos programas hasta nueva release de `hrx-loom`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput estimados: no disponibles; las mediciones de rendimiento frente a llama.cpp en Strix Halo están pendientes de repetir.
- Compilación manual de `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` como alternativa mientras no haya release.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/MaziyarPanahi-gemma-3-1b-it-loom` | 1B (Q4_K_M) | 32.768 tokens | `.loom` / Loom (`loom-serve`) | MIT (paquete) | Draft runtime, sin mediciones |
| `MaziyarPanahi/gemma-3-1b-it-GGUF` | 1B (Q4_K_M) | No disponible en la fuente | GGUF / llama.cpp | Segun modelo base | Checkpoint de origen |
| Gemma 3 1B IT (Google) | 1B | No disponible en la fuente | Pesos originales | Gemma Terms of Use | Modelo base oficial |

La comparativa se limita a estos tres elementos porque la información proporcionada no incluye otros modelos de la misma categoría ni datos de rendimiento que permitan contrastarlos. No se dispone de cifras de benchmarks para ninguno de ellos en la información disponible.

## Limitaciones y advertencias

- **Draft runtime**: los programas se generaron con una revisión de `hrx-loom` que no está en la versión publicada 0.3.0 ni en Lemonade; hay que compilar `loom-serve` desde el commit indicado o esperar a una release que incluya esa revisión.
- **Sin mediciones**: todas las puertas de corrección y las mediciones de rendimiento en Strix Halo figuran como "not yet re-measured"; no hay evidencia publicada de corrección ni de velocidad.
- **Concurrencia de 1**: solo admite una petición concurrente, lo que descarta cargas de trabajo con múltiples usuarios simultáneos.
- **Sin tool calling, sin thinking, sin visión ni audio**: la tarjeta marca estas capacidades como "not applicable".
- **Muestreo no determinado**: el estado de `sampling` es "not determined", por lo que no hay garantía documentada sobre el comportamiento de temperature, top_k y seed.
- **Licencia**: el paquete declara MIT, pero el checkpoint base es Gemma 3 1B IT de Google; conviene revisar los términos del modelo base para uso comercial.
- **Idiomas**: no disponibles en la información proporcionada; no se puede confirmar el soporte multilingüe del paquete.
- **Riesgo de alucinación y sesgos**: no hay información específica en la tarjeta; son los propios de un modelo de 1B instruction-tuned.
- **Formato propietario del runtime**: los pesos en `.loom` no son portables a otros runtimes sin volver al GGUF de origen.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/loom-draft/MaziyarPanahi-gemma-3-1b-it-loom
- Checkpoint GGUF de origen: https://huggingface.co/MaziyarPanahi/gemma-3-1b-it-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
