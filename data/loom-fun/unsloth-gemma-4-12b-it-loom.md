# loom-fun/unsloth-gemma-4-12B-it-loom

## Resumen

Loom package para el checkpoint GGUF `gemma-4-12B-it` en cuantización Q4_K_M, empaquetado por el autor `loom-fun` para su ejecución en GPUs AMD mediante el runtime Loom. No se trata de un modelo nuevo ni de un fine-tune: el autor indica explícitamente que el checkpoint subyacente es el GGUF sin modificar de `unsloth/gemma-4-12B-it-GGUF`. El paquete contiene programas `.loom` y una tarjeta `model.json` que describen cómo servir el modelo en hardware AMD concreto: el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El interés del artefacto es de infraestructura más que de modelado: ofrece presets de despliegue optimizados, decodificación especulativa con un modelo draft DFlash y mediciones de rendimiento frente a llama.cpp (ROCm y Vulkan) sobre el mismo GGUF. Según la model card, Loom alcanza 52,4 tok/s de decodificación en prompt corto en Strix Halo, un 76 % por encima del mejor resultado de llama.cpp, y 64 % de tokens aceptados en decodificación especulativa.

La relevancia actual es acotada pero clara: para desarrolladores que despliegan modelos en GPUs AMD (un segmento tradicionalmente peor servido por el ecosistema CUDA), este paquete demuestra una vía de servir Gemma 4 12B con cuantización Q4_K_M y decodificación especulativa a través de Lemonade o `loom-serve`. La licencia MIT del paquete facilita su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del checkpoint Gemma 4 12B; detalles no disponibles en la información proporcionada) |
| Parametros totales | 12B (según nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en la configuración de llama.cpp ROCm; 36.864 tokens en la configuración Vulkan; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (único incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La arquitectura es la del checkpoint `gemma-4-12B-it` de Google, distribuido en formato GGUF por Unsloth y empaquetado sin modificaciones por `loom-fun`. No se aporta información sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) en la información disponible; esos datos corresponden a la model card de Gemma 4 12B, no a este paquete.

La innovación técnica del paquete es el runtime Loom y su integración con decodificación especulativa DFlash: se utiliza un modelo draft `gemma4-12B-it-DFlash-Q4_K_M.gguf` (autor Anbeeld) con profundidad de borrador 3 en Loom (frente a `--spec-draft-n-max 16` en llama.cpp). El paquete incluye dos presets diferenciados por GPU (`chat` para Strix Halo gfx1151, `chat-r9700` para R9700 gfx1201) y parámetros de servido como `completion_spin_ns=4294967295` (espera activa de completaciones GPU) y `pool_backing=fixed` (reserva fija del pool de memoria).

## Capacidades

- Generación de texto conversacional multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo thinking opcional, desactivable vía `chat_template_kwargs: {"enable_thinking": false}`.
- Decodificación especulativa con modelo draft DFlash (64 % de tokens aceptados en las mediciones del autor).
- Servido de múltiples streams en paralelo (medición con 4 streams concurrentes).
- Procesamiento de contextos largos: hasta 32k tokens evaluados en prefill y decodificación.
- Integración con Lemonade (`lemonade pull loom-fun/unsloth-gemma-4-12B-it-loom`).
- Capacidades específicas del modelo base (código, matemáticas, tool calling, multilingüismo) no detalladas en la información proporcionada.

## Casos de uso

- Despliegue local en AMD Strix Halo: usar el preset `chat` con `loom-serve` para servir Gemma 4 12B en un Ryzen AI Max+ 395, aprovechando los 52,4 tok/s de decodificación medidos en prompt corto.
- Inferencia en Radeon AI PRO R9700: emplear el preset `chat-r9700` para aprovechar los 32 GB de VRAM de la tarjeta y servir el modelo con contexto extendido.
- Sustitución de llama.cpp en pipelines ROCm/Vulkan: el paquete ofrece márgenes medidos de +43 % a +77 % en decodificación y +54 % a +64 % en prefill frente a llama.cpp, lo que lo hace adecuado cuando el throughput es el cuello de botella.
- Servicio conversacional multi-usuario: con 4 streams concurrentes y 107,3 tok/s agregados en Strix Halo, es viable para prototipos de atención al cliente o asistentes internos con carga moderada.
- Procesamiento de documentos largos: el prefill de 8k–32k tokens (859–1.060 tok/s) permite resumir o analizar documentos extensos en una sola pasada.
- Evaluación de decodificación especulativa: sirve como referencia práctica para medir la ganancia de DFlash en hardware AMD antes de adoptarlo en producción.
- Integración vía Lemonade: desplegar el modelo en entornos de desarrollo con un solo comando, útil para pruebas de concepto y demos.

## Benchmarks y rendimiento

Mediciones del autor en Strix Halo (gfx1151) frente a llama.cpp ROCm b1374 y Vulkan b12211, mismo GGUF y mismos prompts:

| Métrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 52,4 | +76 % | 76 % |
| Decode tok/s, contexto 2k | 40,0 | +43 % | 69 % |
| Decode tok/s, contexto 32k | 36,5 | +77 % | 58 % |
| Prefill tok/s, documento 1k | 1082,8 | +64 % | 55 % |
| Prefill tok/s, documento 2k | 1127,9 | +63 % | 59 % |
| Prefill tok/s, documento 8k | 1060,2 | +54 % | 57 % |
| Prefill tok/s, documento 16k | 994,3 | +58 % | 56 % |
| Prefill tok/s, documento 32k | 859,6 | +64 % | 52 % |
| 4 streams, decode agregado tok/s | 107,3 | +33 % | 87 % |
| Decodificación especulativa, tokens aceptados | 64 % | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son de rendimiento, no de capacidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo Q4_K_M de 12B requiere aproximadamente 7–8 GB de pesos, pero la información proporcionada no confirma la cifra exacta ni el overhead del pool de Loom.
- GPU soportadas oficialmente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer: no se confirma compatibilidad con GPUs consumer AMD o NVIDIA; el paquete está orientado a las dos plataformas AMD citadas.
- Despliegue: `loom-serve` (vía `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull`).
- Contexto configurado: 65.536 tokens en ROCm, 36.864 en Vulkan.
- Throughput medido: 52,4 tok/s decode (prompt corto), 36,5 tok/s decode a 32k, 859,6–1127,9 tok/s prefill según longitud; 107,3 tok/s agregados con 4 streams.
- Latencia: no disponible de forma desagregada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom gemma-4-12B-it (este paquete) | 12B | 65.536 (ROCm) / 36.864 (Vulkan) | 52,4 tok/s decode; +76 % vs llama.cpp | MIT | Hugging Face, Lemonade |
| Gemma 4 12B it GGUF (unsloth, base) | 12B | no disponible en la información | no disponible | MIT (según paquete) | Hugging Face |
| llama.cpp ROCm b1374 (mismo GGUF) | 12B | 65.536 | Referencia base (≈29,8 tok/s decode corto) | MIT | GitHub |
| llama.cpp Vulkan b12211 (mismo GGUF) | 12B | 36.864 | Referencia base | MIT | GitHub |

La comparación con otros modelos de 12B (p. ej. Mistral, Qwen) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El paquete no modifica el modelo: cualquier sesgo, alucinación o limitación proviene del checkpoint Gemma 4 12B original, cuyos detalles no se documentan aquí.
- Solo incluye cuantización Q4_K_M; no hay variantes Q8, Q5 o BF16 en el repositorio.
- Compatibilidad de hardware restringida a Strix Halo (gfx1151) y R9700 (gfx1201); no se garantiza funcionamiento en otras GPUs AMD ni en NVIDIA.
- Las mediciones comparativas no son estrictamente contemporáneas: llama.cpp se midió el 2026-11-13 y Loom el 2026-12-01, con runners distintos y sin barrido de tuning en ninguno de los dos motores.
- El contexto en Vulkan (36.864) es inferior al de ROCm (65.536), lo que puede afectar a cargas con prompts largos.
- El repositorio ocupa 0,0 GB según Hugging Face, lo que sugiere que los pesos se resuelven en tiempo de descarga desde el modelo base; conviene verificar la disponibilidad del checkpoint `unsloth/gemma-4-12B-it-GGUF`.
- Sin descargas ni likes significativos (125 descargas, 0 likes): proyecto joven, sin validación comunitaria amplia.
- El modo thinking está desactivado por defecto en el ejemplo de petición; verificar el comportamiento si se activa.
- Licencia MIT declarada, pero conviene confirmar que se aplica también al checkpoint base de Gemma 4 y no solo al empaquetado Loom.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/unsloth-gemma-4-12B-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-12B-it-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de medición Loom: https://github.com/loom-fun/loom-skills/actions/runs/46554609262
- Run de medición llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300399
