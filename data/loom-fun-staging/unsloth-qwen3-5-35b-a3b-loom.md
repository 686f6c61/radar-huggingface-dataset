# loom-fun-staging/unsloth-Qwen3.5-35B-A3B-loom

## Resumen

Qwen3.5-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba), distribuido en formato GGUF por Unsloth. Esta ficha concreta, `loom-fun-staging/unsloth-Qwen3.5-35B-A3B-loom`, no es un modelo nuevo ni un fine-tune de pesos: es un paquete de despliegue para el runtime Loom de AMD, que empaqueta el checkpoint sin modificar `Qwen3.5-35B-A3B-Q4_K_M.gguf` junto con programas `.loom` y una tarjeta `model.json` para servirlo en las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB).

El interés de este paquete es el rendimiento en hardware AMD consumer y de estación de trabajo: según la model card, Loom supera a llama.cpp ROCm entre un 10 % y un 56 % en decodificación y entre un 78 % y un 101 % en prefill sobre Strix Halo, con decodificación especulativa DFlash y una tasa de aceptación de tokens redactados del 73 %. El modelo subyacente es multimodal (pipeline `image-text-to-text`), con 35 000 millones de parámetros totales y 3000 millones activos por token, y un contexto nativo de 262 144 tokens.

La relevancia actual es doble: por un lado, ofrece una vía práctica de servir un MoE de 35B con visión en GPU AMD sin CUDA; por otro, documenta con metodología reproducible (runs de DevLab, argumentos exactos de servidor) cuánto se gana frente a llama.cpp en el mismo GGUF. La licencia del paquete es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); modelo base Qwen3.5-35B-A3B |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3000 millones (3B) por token |
| Longitud de contexto | 262 144 tokens nativos; el preset para R9700 sirve hasta 56 320 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) en este paquete; el repositorio base de Unsloth ofrece otras variantes GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3.5-35B-A3B-Q4_K_M.gguf), empaquetado como programas `.loom` + `model.json` |
| Modalidad | Texto e imagen (image-text-to-text) |
| Runtime objetivo | Loom (hrx-loom 0.3.0) sobre ROCm; gfx1151 y gfx1201 |
| Decodificacion especulativa | DFlash (Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF, Q4_K_M), profundidad 3 en Loom |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 35B parámetros totales con 3B activos por token, lo que reduce el coste computacional por token a la altura de un modelo denso pequeño mientras mantiene la capacidad de representación de un 35B. Incorpora capacidad de visión (pipeline `image-text-to-text`). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de este paquete no está en los pesos, que son el checkpoint GGUF sin modificar, sino en el runtime: Loom sirve el modelo con decodificación especulativa DFlash (un modelo borrador que propone tokens y el modelo principal los valida), con profundidad de borrador 3, y con opciones de servidor como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria del preset en lugar de crecimiento elástico). El preset para R9700 dimensiona ese pool para servir hasta 56 320 tokens por petición.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo (hasta 262 144 tokens nativos).
- Comprensión de imágenes y texto combinados (image-text-to-text).
- Modo de razonamiento opcional: la plantilla de chat acepta `enable_thinking`; en el ejemplo de la model card se desactiva explícitamente.
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`).
- Decodificación especulativa con modelo borrador DFlash para acelerar la generación.
- Soporte de múltiples peticiones concurrentes (el benchmark mide 4 streams en paralelo).
- Capacidades de código, matemáticas y tool calling: no disponibles en la información proporcionada para esta variante concreta.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional autoalojado en estación de trabajo AMD: con 262 144 tokens de contexto nativo y el preset de R9700 sirviendo 56 320 tokens por petición, permite mantener conversaciones largas o adjuntar documentación extensa sin truncar, en una GPU de 32 GB.
- Análisis de documentos con imágenes: al ser image-text-to-text, se puede usar para extraer información de capturas, diagramas o documentos escaneados combinados con texto en la misma petición.
- Procesamiento por lotes de prompts largos: el prefill de Loom alcanza 2738 tok/s en documentos de 8k tokens y 2115 tok/s en 32k sobre Strix Halo, lo que lo hace adecuado para tareas de resumen o clasificación de documentos largos en lote.
- Servicio multiusuario ligero: con 4 streams agregados a 163,2 tok/s en Strix Halo, puede atender a un equipo pequeño en local sin depender de la nube.
- Prototipado e investigación en hardware AMD: el paquete incluye comandos reproducibles (`loom-fetch`, `loom-serve`) y presets por GPU, útil para evaluar MoE de 35B en ROCm frente a llama.cpp con el mismo GGUF.
- Evaluación de decodificación especulativa: al documentar la tasa de aceptación (73 %) y la profundidad de borrador, sirve como banco de pruebas para medir el impacto de DFlash en cargas reales.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su integración en productos comerciales, sujeto a la licencia del modelo base.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mismo GGUF, medianas de 3 sesiones (4 streams: mediana de 2):

| Metrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | Loom % roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 53,2 | 83,1 | +56 % | 117,9 | 71 % | 46,4 |
| Decode tok/s, contexto 2k | 53,5 | 72,2 | +35 % | 117,9 | 61 % | 41,1 |
| Decode tok/s, contexto 32k | 44,5 | 48,7 | +10 % | 69,8 | 70 % | 32,4 |
| Prefill tok/s, documento 1k | 1268,7 | 2256,3 | +78 % | 8835,7 | 26 % | 949,0 |
| Prefill tok/s, documento 2k | 1359,0 | 2465,1 | +81 % | 8692,1 | 28 % | 1048,8 |
| Prefill tok/s, documento 8k | 1365,1 | 2738,3 | +101 % | 7919,6 | 35 % | 1065,0 |
| Prefill tok/s, documento 16k | 1256,3 | 2434,7 | +94 % | 7080,6 | 34 % | 983,7 |
| Prefill tok/s, documento 32k | 1072,2 | 2115,4 | +97 % | 5842,6 | 36 % | 850,2 |
| 4 streams, decode agregado tok/s | 127,1 | 163,2 | +28 % | 346,8 | 47 % | 123,4 |
| Decodificacion especulativa, tokens aceptados | — | 73 % | — | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores son exclusivamente de rendimiento de inferencia. Metodología: llama.cpp ROCm b1374 y Vulkan b12211 medidos el 2026-11-13; Loom medido el 2026-12-01; mismo tipo de runner, trabajos distintos; sin barrido de ajustes en ninguno de los dos motores; borrador DFlash en ambos con profundidad 3 (Loom) y `--spec-draft-n-max 7` (llama.cpp).

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- El preset de R9700 dimensiona el pool de memoria para servir hasta 56 320 tokens por petición; el contexto nativo es 262 144, por lo que contextos mayores requieren ajustar el preset.
- Cuantización Q4_K_M: el peso del modelo ronda los 20 GB, lo que encaja en los 32 GB de la R9700 y en la memoria unificada de Strix Halo.
- VRAM estimada exacta para inferencia: no disponible.
- Despliegue: runtime Loom (`pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch`, `loom-serve`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este paquete; los pesos GGUF subyacentes sí pueden usarse con llama.cpp según la model card.
- Throughput medido en Strix Halo: 83,1 tok/s en decodificación con prompt corto y 2256-2738 tok/s de prefill según longitud del documento.
- Opciones de servidor relevantes: `completion_spin_ns=4294967295` (espera activa, usa CPU) y `--pool_backing=fixed` (reserva de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-35B-A3B (este paquete, Loom) | 35B | 3B | 262 144 nativo; 56 320 por peticion en R9700 | MIT | GGUF Q4_K_M + Loom | Optimizado para AMD gfx1151/gfx1201 |
| Qwen3.5-35B-A3B (llama.cpp ROCm, mismo GGUF) | 35B | 3B | 65 536 configurado en el benchmark | MIT | GGUF + llama.cpp | 53,2 tok/s decode y 1268,7 tok/s prefill en Strix Halo |
| Qwen3.5-35B-A3B-DFlash (modelo borrador) | no disponible | no disponible | no disponible | no disponible | GGUF Q4_K_M | Borrador de decodificacion especulativa, no un modelo de chat autonomo |

No se dispone en la información proporcionada de comparaciones con otros modelos de la misma categoría (por ejemplo, otros MoE de 30-40B con 3B activos) en parámetros, contexto o calidad.

## Limitaciones y advertencias

- Este repositorio es un paquete de despliegue, no un modelo entrenado: no aporta mejoras de calidad sobre el checkpoint base de Unsloth.
- Los benchmarks de rendimiento se midieron con espera activa (`completion_spin_ns=4294967295`), que consume CPU; en entornos con CPU limitada el rendimiento será menor.
- Las mediciones de llama.cpp y Loom son de fechas distintas y trabajos distintos, sin barrido de ajustes en ninguno de los dos motores; los márgenes deben interpretarse con esa cautela.
- El preset de R9700 limita el servicio a 56 320 tokens por petición pese al contexto nativo de 262 144; contextos mayores requieren reconfiguración no documentada.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano sin evaluación propia.
- Riesgo de alucinación y sesgos: no documentados en la información disponible para esta variante; son los del modelo base Qwen3.5-35B-A3B.
- Compatibilidad limitada a GPU AMD gfx1151 y gfx1201 con el runtime Loom 0.3.0; no hay soporte documentado para CUDA ni para otras GPU AMD.
- La licencia MIT del paquete no sustituye a la licencia del modelo base; conviene verificar las condiciones de uso comercial del checkpoint Qwen3.5-35B-A3B de origen.
- Repositorio de staging (`loom-fun-staging`) con 0 descargas y 0 likes: sin validación comunitaria ni garantía de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun-staging/unsloth-Qwen3.5-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-35B-A3B-GGUF
- Modelo borrador DFlash: https://huggingface.co/Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Run de benchmark Loom: https://github.com/loom-fun/loom-skills/actions/runs/46582596531
- Run de benchmark llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300587
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
