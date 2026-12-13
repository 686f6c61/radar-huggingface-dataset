# loom-draft/ggml-org-Qwen3-Coder-30B-A3B-Instruct-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf` de `ggml-org`. El paquete lo publica el usuario `loom-draft` y está generado con el flujo de trabajo `loom-skills`, orientado al ecosistema Loom de AMD. Su propósito es servir el modelo Qwen3-Coder-30B-A3B-Instruct de forma optimizada sobre dos aceleradores concretos: la APU AMD Ryzen AI Max+ 395 («Strix Halo», gfx1151) y la GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 30 000 millones de parámetros totales y 3 000 millones activos por token, especializado en generación de código e instrucciones, con una ventana de contexto nativa de 262 144 tokens. El paquete Loom añade decodificación especulativa mediante un modelo borrador DFlash (`Anbeeld/Qwen3-Coder-30B-A3B-DFlash-GGUF`) y presets de memoria ajustados por GPU; en la R9700 el preset limita el servicio a 94 208 tokens por petición.

La relevancia es doble: por un lado, ofrece una vía de despliegue de un modelo de código de 30B en hardware AMD de consumo y estación de trabajo; por otro, publica mediciones comparativas frente a llama.cpp (ROCm y Vulkan) con cifras de decodificación y prefill. La licencia del paquete es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3-Coder-30B-A3B-Instruct); paquete de despliegue Loom sobre GGUF |
| Parametros totales | 30 000 millones (30B) |
| Parametros activos | 3 000 millones (3B) por token |
| Longitud de contexto | 262 144 tokens nativos; 94 208 tokens por petición en el preset de la R9700 |
| Tipos de cuantizacion | Q4_K_M (checkpoint incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M); empaquetado como programas `.loom` y `model.json` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Decodificacion especulativa | DFlash, modelo borrador `Anbeeld/Qwen3-Coder-30B-A3B-DFlash-GGUF` (Q4_K_M) |
| Software | `hrx-loom[hf]==0.2.0` (`loom-fetch`, `loom-serve`) |
| API servida | Compatible con OpenAI (`/v1/chat/completions`) en `127.0.0.1:8080` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 30B parámetros totales con 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. Está especializado en código e instrucciones y declara 262 144 tokens de contexto nativo. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base.

La aportación del paquete es de infraestructura, no de pesos: incluye presets de memoria por GPU (`--pool_backing=fixed` reserva el pool por adelantado), carga de parámetros en modo `preload`, espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y decodificación especulativa con un borrador DFlash. En las pruebas, la profundidad de borrador usada por Loom es 1, frente a `--spec-draft-n-max 15` en llama.cpp; cada motor usa su propia configuración.

## Capacidades

- Generación de texto y de código, con orientación a instrucciones (variante Instruct).
- Razonamiento multi-paso y resolución de tareas de programación gracias al contexto nativo de 262 144 tokens.
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`), lo que facilita la integración con clientes existentes.
- Decodificación especulativa integrada para acelerar la generación en un solo flujo.
- Servicio multi-flujo: las mediciones incluyen 4 peticiones concurrentes con agregación de tokens por segundo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en estación de trabajo AMD: servir el modelo con `loom-serve` en una Radeon AI PRO R9700 permite tener un asistente de programación local con hasta 94 208 tokens por petición, suficiente para revisar módulos completos o varios ficheros en una sola conversación.
- Autocompletado y generación en IDE: con 68 tok/s de decodificación en contexto corto sobre Strix Halo (frente a 28,9 de llama.cpp ROCm), el modelo es viable para sugerencias interactivas en un editor.
- Procesamiento de documentos largos: el prefill de 32k tokens a 961,3 tok/s en Strix Halo permite ingerir documentación técnica extensa antes de responder, útil para resumir o responder preguntas sobre repositorios.
- Revisión de código en pipelines de CI: el servicio expone una API compatible con OpenAI, de modo que un job puede enviar diffs o ficheros y recibir análisis o parches sin depender de servicios en la nube.
- Despliegue local con requisitos de privacidad: al ejecutarse íntegramente en hardware local con licencia MIT, encaja en entornos donde el código no puede salir de la infraestructura propia.
- Servicio multiusuario ligero: con 4 flujos concurrentes y 187,9 tok/s agregados en Strix Halo, puede atender a un equipo pequeño con un único nodo.
- Evaluación comparativa de motores de inferencia: el paquete incluye metodología y cifras frente a llama.cpp ROCm y Vulkan, útil para decidir el stack de inferencia en hardware AMD.

## Benchmarks y rendimiento

Mediciones del paquete en Strix Halo (gfx1151), mediana de 3 sesiones (6 para 4 flujos), comparadas con llama.cpp ROCm `llamacpp-rocm/b1374` y llama.cpp Vulkan `llamacpp-vulkan/b12211`:

| Métrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 28,9 | 68,0 | +135 % | 82,9 | 82 % |
| Decode tok/s, contexto 2k | 33,5 | 60,4 | +80 % | 88,5 | 68 % |
| Decode tok/s, contexto 32k | 18,9 | 34,5 | +83 % | 39,2 | 88 % |
| Prefill tok/s, documento 1k | 1498,6 | 2275,2 | +52 % | 10078,2 | 23 % |
| Prefill tok/s, documento 2k | 1517,0 | 2323,2 | +53 % | 9443,9 | 25 % |
| Prefill tok/s, documento 8k | 1256,0 | 2046,2 | +63 % | 6855,1 | 30 % |
| Prefill tok/s, documento 16k | 963,3 | 1525,5 | +58 % | 5020,2 | 30 % |
| Prefill tok/s, documento 32k | 648,4 | 961,3 | +48 % | 3269,8 | 29 % |
| 4 flujos, decode agregado tok/s | 131,7 | 187,9 | +37 % | 332,4 | 57 % |
| Decodificación especulativa, tokens aceptados | — | 58 % | — | n/a | n/a |

Notas metodológicas: misma GGUF y mismos prompts; llama.cpp medido el 2026-11-13 y Loom el 2026-11-17, con el mismo tipo de runner pero jobs distintos; sin barrido de ajuste en ninguno de los dos motores; decodificación DFlash activa en las filas de un flujo de ambos motores; 4 flujos sin decodificación especulativa. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU soportadas: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- VRAM estimada: no disponible de forma explícita; el preset de la R9700 reserva un pool que permite servir hasta 94 208 tokens por petición sobre 32 GB.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 ni otras GPU NVIDIA; el paquete está orientado a AMD vía `amdgpu://`.
- Despliegue: `pipx install "hrx-loom[hf]==0.2.0"`, seguido de `loom-fetch` (preset `chat` para Strix Halo, `chat-r9700` para R9700) y `loom-serve` con `--pool_backing=fixed` y `--parameter_mode=preload`.
- Motores alternativos: llama.cpp ROCm y llama.cpp Vulkan, usados como referencia comparativa en la model card.
- Latencia y throughput: 68,0 tok/s de decodificación en contexto corto y 2275,2 tok/s de prefill de 1k tokens en Strix Halo; 58 % de tokens aceptados en decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct (este paquete, GGUF Q4_K_M) | 30B totales / 3B activos | 262 144 nativos; 94 208 por petición en R9700 | MIT | Optimizado para Strix Halo y R9700; decodificación especulativa DFlash |
| Qwen3-Coder-30B-A3B-Instruct servido con llama.cpp ROCm | 30B totales / 3B activos | Según configuración del servidor | MIT | Referencia de la comparativa: 28,9 tok/s de decode en contexto corto |
| Qwen3-Coder-30B-A3B-Instruct servido con llama.cpp Vulkan | 30B totales / 3B activos | Según configuración del servidor | MIT | Referencia de la comparativa: 17,7 tok/s de decode en contexto corto |
| Modelo borrador DFlash `Anbeeld/Qwen3-Coder-30B-A3B-DFlash-GGUF` | no disponible | no disponible | no disponible | Se usa solo para decodificación especulativa, no como modelo de chat |

No se dispone en la información proporcionada de comparaciones con otros modelos de código de tamaño similar (por ejemplo, alternativas densas o MoE de otros fabricantes).

## Limitaciones y advertencias

- El paquete está atado a dos aceleradores AMD concretos (gfx1151 y gfx1201); no se documenta funcionamiento en otras GPU.
- En la R9700, el preset limita el servicio a 94 208 tokens por petición pese a que el modelo soporta 262 144; solicitudes más largas requerirán otro preset o motor.
- Las cifras de rendimiento proceden de jobs distintos para Loom y llama.cpp, sin barrido de ajuste, y con ruido declarado de ±3 % en el mismo runner.
- La decodificación especulativa usa profundidad de borrador 1 en Loom frente a 15 en llama.cpp; la comparación no es simétrica en ese parámetro.
- La cuantización disponible es Q4_K_M, con la pérdida de calidad asociada frente a pesos de mayor precisión.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información proporcionada.
- Idiomas soportados no declarados; no se puede garantizar un rendimiento multilingüe concreto.
- Soporte de tool calling no confirmado en la información disponible, pese a que la variante Instruct del modelo base suele ofrecerlo.
- Licencia MIT declarada en el paquete; conviene verificar los términos del checkpoint base y del modelo borrador antes de un uso comercial.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3-Coder-30B-A3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Modelo borrador DFlash: https://huggingface.co/Anbeeld/Qwen3-Coder-30B-A3B-DFlash-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecución de referencia llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43390795404/job/131769975653
- Ejecución de referencia Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/44088689861/job/134057909660
