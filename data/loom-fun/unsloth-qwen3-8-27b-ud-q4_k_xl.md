# loom-fun/unsloth-Qwen3.8-27B-UD-Q4_K_XL

## Resumen

Qwen3.8-27B (UD-Q4_K_XL) es un paquete de despliegue distribuido por el usuario loom-fun para el ecosistema Loom, un runtime de inferencia orientado a GPUs de AMD. No se trata de un modelo entrenado desde cero, sino de un empaquetado del checkpoint GGUF original de Unsloth (`unsloth/Qwen3.8-27B-GGUF`, cuantización UD-Q4_K_XL) en formato `.loom`, acompañado de un fichero `model.json` con presets de ejecución optimizados para dos plataformas concretas: el SoC AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo base pertenece a la familia Qwen3.8 de 27.000 millones de parámetros y admite entrada de imagen y texto (pipeline `image-text-to-text`), lo que lo sitúa como un modelo multimodal de gran tamaño. Su interés práctico radica en que el paquete incluye presets afinados para hardware AMD de consumo y estación de trabajo, con decodificación especulativa mediante MTP (multi-token prediction) y métricas de rendimiento publicadas frente a llama.cpp (ROCm y Vulkan) y Gufo 0.35.0.

La relevancia actual es doble: por un lado ofrece una vía de despliegue de un modelo de 27B en cuantización Q4 sobre GPUs AMD sin depender de CUDA; por otro, documenta de forma inusualmente detallada el rendimiento comparado (throughput de decodificación y prefill, aceptación de tokens especulativos) en ese hardware. La licencia del paquete es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) según el modelo base Qwen3.8; detalles de capas y atención no disponibles |
| Parametros totales | 27 000 millones (según denominación del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada; los benchmarks se midieron hasta 32k tokens de contexto |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); otras cuantizaciones del modelo base no detalladas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no aporta información sobre el entrenamiento del modelo base. La model card se limita a describir el empaquetado: un checkpoint GGUF sin modificar (`Qwen3.8-27B-UD-Q4_K_XL.gguf`) procedente de Unsloth, convertido en programas `.loom` mediante el flujo de trabajo `loom-skills`. No se documentan número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO.

La innovación técnica relevante está en el runtime, no en el modelo: Loom sirve el GGUF con decodificación especulativa basada en MTP (multi-token prediction), con una profundidad de borrador de 3 tokens, y permite activar una espera activa de las finalizaciones de GPU (`completion_spin_ns=4294967295`) junto con un pool de memoria de respaldo fijo (`--pool_backing=fixed`). El modelo base admite modo de razonamiento opcional, que el paquete desactiva por defecto en el ejemplo de petición mediante `enable_thinking: false`.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imágenes junto con texto (pipeline `image-text-to-text`), lo que habilita tareas de descripción, extracción de información y respuesta sobre imágenes.
- Modo de pensamiento opcional, controlable por plantilla de chat (`enable_thinking`).
- Decodificación especulativa con MTP integrada en el preset de servicio (77 % de tokens borrador aceptados en la medición publicada).
- Servicio compatible con la API de chat completions de estilo OpenAI (`/v1/chat/completions`).
- Soporte de múltiples flujos concurrentes (se midieron 4 streams en paralelo).
- Soporte de tool calling, function calling y comportamiento agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional autoalojado en estación de trabajo AMD: el paquete permite servir un modelo de 27B en Q4 sobre una Radeon AI PRO R9700 de 32 GB con un solo comando (`loom-serve`), adecuado para equipos que trabajan íntegramente en hardware AMD sin CUDA.
- Procesamiento de documentos largos: con prefill medido de 512 a 589 tok/s hasta 32k tokens de contexto, resulta viable resumir o extraer datos de documentos extensos en una sola pasada.
- Análisis de imágenes en local: al ser un modelo image-text-to-text, puede emplearse para describir capturas, clasificar imágenes o responder preguntas sobre ellas sin enviar datos a servicios externos.
- Atención al cliente interna: la API compatible con chat completions y el soporte de 4 flujos concurrentes (46 tok/s agregados en Strix Halo) permiten atender varias conversaciones simultáneas en un único equipo.
- Prototipado de agentes con razonamiento: el modo de pensamiento activable por plantilla permite alternar entre respuestas rápidas y respuestas con cadena de razonamiento según la tarea.
- Evaluación de rendimiento en hardware AMD: los presets y las métricas publicadas sirven como referencia reproducible para comparar Loom frente a llama.cpp ROCm y Vulkan en Strix Halo o R9700.
- Inferencia en equipos compactos: en un Ryzen AI Max+ 395 se obtienen 25,8 tok/s de decodificación en contexto corto, suficiente para asistentes interactivos en un equipo de sobremesa sin GPU dedicada.

## Benchmarks y rendimiento

Rendimiento del paquete Loom frente a llama.cpp (ROCm b1374 y Vulkan b12211) y Gufo 0.35.0 en Strix Halo (gfx1151), medido el 2026-12-02 con hrx-loom 0.3.0:

| Métrica | Loom | Margen vs mejor llama.cpp | % de roofline | Margen vs Gufo 0.35.0 |
|---|---|---|---|---|
| Decode tok/s, prompt corto | 25,8 | +21 % | 81 % | +1 % |
| Decode tok/s, contexto 2k | 26,3 | +21 % | 78 % | +17 % |
| Decode tok/s, contexto 32k | 22,6 | +13 % | 74 % | +14 % |
| Prefill tok/s, documento 1k | 573,7 | +74 % | 65 % | +28 % |
| Prefill tok/s, documento 2k | 583,6 | +72 % | 67 % | +25 % |
| Prefill tok/s, documento 8k | 589,1 | +74 % | 69 % | +19 % |
| Prefill tok/s, documento 16k | 563,1 | +74 % | 68 % | +13 % |
| Prefill tok/s, documento 32k | 512,2 | +76 % | 65 % | +10 % |
| 4 streams, decode agregado tok/s | 46,0 | +16 % | 86 % | +8 % |
| Decodificación especulativa, tokens aceptados | 77 % | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son exclusivamente de throughput y latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el preset `chat-r9700` está pensado para una GPU de 32 GB y el preset `chat` para el SoC Strix Halo con memoria unificada.
- GPU soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se documenta soporte para GPUs de consumo tipo Radeon RX o GeForce; el paquete está dirigido a las dos plataformas AMD citadas.
- Despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0`, instalable con pipx) o Lemonade mediante `lemonade pull loom-fun/unsloth-Qwen3.8-27B-UD-Q4_K_XL`. También puede servirse el GGUF original con llama.cpp ROCm o Vulkan y con Gufo 0.35.0, según la comparativa.
- Throughput medido en Strix Halo: 25,8 tok/s de decodificación en contexto corto, 22,6 tok/s a 32k de contexto, 46,0 tok/s agregados con 4 flujos y 512-589 tok/s de prefill.
- Latencia: no disponible.
- En R9700 no se publican métricas de rendimiento en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B UD-Q4_K_XL (este paquete, Loom) | 27B | hasta 32k medidos | Referencia de la comparativa | MIT | Hugging Face (loom-fun) |
| Mismo GGUF en llama.cpp ROCm b1374 | 27B | 65 536 configurado | Hasta un 21 % inferior en decode y 74-76 % inferior en prefill | MIT (del paquete) | llama.cpp |
| Mismo GGUF en llama.cpp Vulkan b12211 | 27B | 36 864 (1 stream) / 147 456 (4 streams) | Incluido en el "mejor llama.cpp" de la comparativa | MIT (del paquete) | llama.cpp |
| Mismo GGUF en Gufo 0.35.0 | 27B | no disponible | Entre 1 % y 28 % inferior según métrica | MIT (del paquete) | Gufo |

No se dispone de datos para comparar con otros modelos de 27B de la misma categoría (por ejemplo, alternativas multimodales de tamaño similar), ya que la información proporcionada solo cubre comparativas del mismo checkpoint entre runtimes.

## Limitaciones y advertencias

- El paquete no entrena ni modifica el modelo: cualquier sesgo, riesgo de alucinación o limitación de idioma del Qwen3.8-27B base se hereda sin cambios, y la model card no documenta ninguno de estos aspectos.
- La información sobre idiomas soportados no está disponible, por lo que no puede garantizarse un rendimiento adecuado en castellano sin evaluarlo previamente.
- El soporte de tool calling, function calling y flujos agente no se menciona en la documentación; conviene verificarlo antes de diseñar arquitecturas que dependan de ello.
- Las métricas publicadas corresponden únicamente a Strix Halo y a un conjunto concreto de prompts y runners de AMD DevLab; no deben extrapolarse a otras cargas ni a la R9700.
- El preset usa espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en la GPU; en entornos con CPU limitada puede ser contraproducente.
- El pool de memoria fijo (`--pool_backing=fixed`) reserva la memoria por adelantado, lo que reduce la flexibilidad frente a picos de contexto.
- Aunque la licencia del paquete es MIT, conviene verificar los términos del modelo base Qwen3.8 antes de un uso comercial en producción.
- El ecosistema Loom (`hrx-loom` 0.3.0) es específico de AMD y no ofrece soporte para CUDA; la portabilidad a otras plataformas pasa por usar el GGUF original con otro runtime.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/unsloth-Qwen3.8-27B-UD-Q4_K_XL
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (run 46961473301): https://github.com/loom-fun/loom-skills/actions/runs/46961473301/job/143750521131
- Ejecución de referencia de decodificación especulativa (run 46589197144): https://github.com/loom-fun/loom-skills/actions/runs/46589197144
