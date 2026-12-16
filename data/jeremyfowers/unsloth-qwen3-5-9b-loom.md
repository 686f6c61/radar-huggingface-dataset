# jeremyfowers/unsloth-Qwen3.5-9B-loom

## Resumen

`jeremyfowers/unsloth-Qwen3.5-9B-loom` es un paquete de despliegue para el motor Loom (entorno de ejecución de AMD/ROCm) que empaqueta el checkpoint GGUF `Qwen3.5-9B-Q4_K_M.gguf` de `unsloth/Qwen3.5-9B-GGUF`, un modelo multimodal de 9.000 millones de parámetros con soporte de visión y una ventana de contexto de 262.144 tokens. No es un modelo nuevo ni un fine-tuning: es una distribución de programas `.loom` y una tarjeta `model.json` que permiten servir el GGUF sin modificar en GPUs AMD Radeon AI PRO R9700 (gfx1201, 32 GB).

El paquete destaca por incluir decodificación especulativa DFlash activada por defecto (profundidad 3, con el drafter `AtomicChat/Qwen3.5-9B-DFlash-GGUF`), una API compatible con OpenAI (`/v1/chat/completions`), tool calling, modo de razonamiento opcional mediante etiquetas think y entrada de imágenes a través de un proyector `mmproj-F16.gguf`. Está pensado para desarrolladores que quieran ejecutar Qwen3.5-9B en hardware AMD con latencia baja y concurrencia (4 peticiones simultáneas, 128 en cola).

Su relevancia es acotada: el repositorio tiene 0 descargas y 0 likes, y la model card publica las tablas de rendimiento y de correctitud con todos los valores sin rellenar (`—`), por lo que no existen mediciones verificables en la información disponible. Se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B; el paquete es un artefacto de despliegue Loom) |
| Parametros totales | 9B (según el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector de visión en F16 (`mmproj-F16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) + programas `.loom` + `model.json` |
| Max output tokens | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones concurrentes, 128 pendientes |
| Decodificacion especulativa | DFlash, profundidad 3, activada por defecto |
| Hardware objetivo | AMD Radeon AI PRO R9700 (gfx1201, 32 GB, 2,35 GHz) |
| Modelo base | unsloth/Qwen3.5-9B-GGUF |
| Drafter | AtomicChat/Qwen3.5-9B-DFlash-GGUF |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Qwen3.5-9B (tipo de transformer, composición del dataset, número de tokens de entrenamiento ni si hubo RLHF/DPO). Lo que sí documenta la model card es la arquitectura del paquete de despliegue: un conjunto de programas `.loom` generados con el flujo `loom-skills` sobre el GGUF sin modificar, servidos por `loom-serve` (versión `hrx-loom[hf]==0.3.0`).

Los elementos técnicos destacables del paquete son tres. Primero, la decodificación especulativa DFlash con profundidad 3, activada por defecto en las pruebas de un solo stream y desactivada en las de 4 streams. Segundo, el ajuste de ejecución `--device=amdgpu://?completion_spin_ns=4294967295`, que activa espera activa para las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo); las mediciones de rendimiento de la tarjeta usan esta configuración. Tercero, `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de crecer de forma elástica. El preset `chat-r9700` es el predeterminado con `rows` 64 para los 32 GB de la R9700.

## Capacidades

- Generación de texto y conversación multi-turno mediante API compatible con OpenAI.
- Razonamiento opcional: el modo thinking está desactivado por defecto y se activa con `chat_template_kwargs: {"enable_thinking": true}` (etiquetas think).
- Tool calling y function calling con el formato OpenAI (`tools` y `tool_calls`).
- Entrada de imágenes (pipeline `image-text-to-text`) mediante partes `image_url` al estilo OpenAI, con proyector `mmproj-F16.gguf`.
- Contexto de 262.144 tokens por petición, adecuado para documentos largos.
- Concurrencia de 4 peticiones simultáneas con 128 en cola.
- Decodificación especulativa DFlash para acelerar la generación en un solo stream.
- No soporta entrada ni salida de audio (marcado como no aplicable).
- No aplica "reasoning effort" (no disponible en este paquete).
- El muestreo (sampling) figura como no determinado.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite arrastrar historiales largos y documentación de producto sin truncar; la API OpenAI simplifica la integración con frameworks existentes.
- Procesamiento de documentos largos con preguntas y respuestas: con 262.144 tokens de ventana se pueden pasar contratos, informes o expedientes completos y hacer preguntas sobre ellos en una sola petición.
- Análisis de imágenes en flujo de trabajo: la entrada de imágenes vía `image_url` permite extraer texto de capturas, clasificar imágenes o responder preguntas sobre diagramas dentro de la misma conversación.
- Agentes con tool calling: el soporte de `tools` y `tool_calls` al estilo OpenAI permite construir agentes que consulten APIs, bases de datos o sistemas internos, con el modo thinking activable para tareas de varios pasos.
- Generación de código asistida: el modelo base de la familia Qwen3.5 está orientado a tareas de código y razonamiento; el paquete lo expone con decodificación especulativa para reducir latencia en un solo stream, útil en asistentes de autocompletado o revisión.
- Despliegue en infraestructura AMD: para equipos con Radeon AI PRO R9700 que quieran servir un modelo de 9B cuantizado en Q4_K_M con 32 GB de VRAM y concurrencia moderada, el paquete ofrece un arranque reproducible con `lemonade pull` o `loom-fetch` + `loom-serve`.
- Evaluación de motores de inferencia: el paquete incluye una metodología de comparación frente a llama.cpp ROCm (mismo GGUF, mismas peticiones, mismo runner), útil para quien quiera reproducir la comparativa en su propio hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tabla de rendimiento frente a llama.cpp de la model card aparece con todos los valores sin rellenar (`—`): decode tok/s en prompt corto, 2k y 32k; prefill tok/s para documentos de 1k, 2k, 8k, 16k y 32k; agregado de 4 streams; y tokens aceptados por el drafter. La tabla de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figura con resultado "sin evidencia" en las filas visibles.

La metodología sí está documentada: comparación de Loom contra llama.cpp ROCm con el mismo GGUF, mismo runner y mismas peticiones; Loom servido con espera activa; sin barrido de ajuste en ninguno de los dos motores; DFlash profundidad 3 en Loom y sin drafting en llama.cpp para las filas de un stream; 4 streams sin drafting en ambos; margen de ±3 % considerado empate; mediciones en runners AMD DevLab Dispatch R9700. Los techos de roofline citados para la R9700S (gfx1201, 32 GB, 2,35 GHz) son 613 GB/s y 214 TFLOP/s.

## Requisitos de hardware

- VRAM estimada: el preset `chat-r9700` está dimensionado para 32 GB (Radeon AI PRO R9700). Un GGUF Q4_K_M de 9B ocupa del orden de 5-6 GB de pesos, más el proyector de visión F16 y las cachés KV para contexto largo; no se publican cifras exactas de consumo.
- GPU objetivo documentada: AMD Radeon AI PRO R9700 (gfx1201, 32 GB). Las mediciones se hicieron en runners AMD DevLab Dispatch R9700.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; el paquete está generado específicamente para el preset `chat-r9700`.
- Opciones de despliegue: `loom-serve` (vía `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull jeremyfowers/unsloth-Qwen3.5-9B-loom`). El checkpoint base es GGUF, por lo que en teoría es utilizable por otros motores GGUF, aunque este paquete no los documenta.
- Latencia y throughput: no disponibles; las celdas de rendimiento de la model card están vacías.
- Ajustes de ejecución relevantes: `completion_spin_ns=4294967295` (espera activa, consume CPU) y `--pool_backing=fixed` (reserva de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jeremyfowers/unsloth-Qwen3.5-9B-loom | 9B | 262.144 | Sí | MIT | Paquete Loom para R9700; 0 descargas |
| unsloth/Qwen3.5-9B-GGUF (base) | 9B | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| AtomicChat/Qwen3.5-9B-DFlash-GGUF (drafter) | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| llama.cpp ROCm (motor, no modelo) | n/a | n/a | n/a | MIT (proyecto) | Referencia de comparación en la model card |

La comparativa relevante no es entre modelos sino entre motores de inferencia: la model card compara Loom con llama.cpp ROCm sobre el mismo GGUF, pero sin valores publicados. No hay datos de benchmarks que permitan comparar el rendimiento de Qwen3.5-9B frente a alternativas de tamaño similar.

## Limitaciones y advertencias

- Las tablas de rendimiento y correctitud de la model card están vacías o marcadas como "sin evidencia"; no hay ninguna medición verificable publicada.
- El repositorio tiene 0 descargas y 0 likes y se creó y actualizó el mismo día (16 de diciembre de 2026), por lo que no hay historial de uso ni validación comunitaria.
- El paquete está generado para un hardware concreto (Radeon AI PRO R9700, gfx1201, 32 GB); el preset `chat-r9700` asume esa VRAM y no se documenta comportamiento en otras GPU.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en servidores compartidos puede ser problemático.
- El modo thinking está desactivado por defecto; sin activarlo, el razonamiento multi-paso puede ser inferior.
- El límite de salida del preset es de 4.096 tokens, muy inferior a la ventana de contexto de 262.144 tokens.
- La cuantización Q4_K_M introduce pérdida de precisión frente al modelo en punto flotante; no se publican evaluaciones de esa pérdida.
- El muestreo figura como "no determinado" en la model card.
- Los idiomas soportados no están documentados.
- Licencia MIT en el paquete, pero la licencia del modelo base Qwen3.5-9B no aparece en la información disponible; conviene verificarla antes de uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jeremyfowers/unsloth-Qwen3.5-9B-loom
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Drafter DFlash: https://huggingface.co/AtomicChat/Qwen3.5-9B-DFlash-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- `info.json` (throughput y roofline): https://huggingface.co/jeremyfowers/unsloth-Qwen3.5-9B-loom/blob/main/info.json
