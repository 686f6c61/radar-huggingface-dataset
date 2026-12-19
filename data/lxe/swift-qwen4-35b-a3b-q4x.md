# lxe/Swift-Qwen4-35B-A3B-q4x

## Resumen

Swift-Qwen4-35B-A3B-q4x es un checkpoint pre-cuantizado de `ukisai/Swift-Qwen4-35B-A3B` (a su vez un fine-tune de `Qwen/Qwen4-35B-A3B`) publicado por el usuario `lxe`. El modelo se distribuye en formato EXL3 Trellis a 5,20 bits por peso (bpw), calibrado con las activaciones reales de los expertos del fine-tune Swift mediante una receta de Hessiana regularizada v2 (`α=256, σ=0.5`). El repositorio ocupa 24,5 GB y está pensado para ejecutarse en configuraciones de doble RTX 3090.

El modelo es un MoE de Qwen4 con 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura `35B-A3B`. La cuantización se ha calibrado específicamente sobre Swift porque, aunque los 10.240 expertos enrutados en BF16 son idénticos bit a bit a los de Qwen4 vanilla, la atención modificada de Swift desplaza las activaciones que entran en cada experto. Según el autor, calibrar con las estadísticas de Swift mejora la concordancia con BF16 Swift (91,18 % frente a 90,77 % top-1 en 7.418 posiciones).

Su relevancia práctica radica en que permite ejecutar un MoE de 35B con decodificación especulativa MTP, torre de visión y contexto de hasta 524.288 tokens en hardware de consumo (dos RTX 3090 con límite de 230 W), con resultados medidos en tareas de agentes reales (12/14 en un gauntlet de 7 tareas con herramientas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con atención modificada (fine-tune Swift) |
| Parametros totales | ~35B (nomenclatura `35B`) |
| Parametros activos | ~3B (nomenclatura `A3B`) |
| Longitud de contexto | Hasta 524.288 tokens (`--ctx 524288`) |
| Tipos de cuantizacion | EXL3 Trellis a 5,20 bpw; KV cache int8; MTP drafter int4-q8d; PLE q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.q4x` (EXL3 Trellis, motor `lxe/q4x`); no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, un transformer con mezcla de expertos de 35B totales y 3B activos. El fine-tune `ukisai/Swift-Qwen4-35B-A3B` modifica la atención respecto al modelo vanilla, lo que altera las activaciones de entrada a los expertos (los 10.240 expertos enrutados en BF16 permanecen idénticos bit a bit al original). Sobre esa base, `lxe` ha aplicado una cuantización EXL3 Trellis a 5,20 bpw calibrada con una receta de Hessiana regularizada v2 (`α=256, σ=0.5`) usando las activaciones propias de Swift.

El repositorio incluye un ranking de expertos calientes/fríos por capa (`swift-expert-rank.json`) para balancear la carga entre dos GPU, un vocabulario de borrador de 40.960 tokens para drafting MTP rápido (`draft_vocab_ids.json`) y ficheros auxiliares compartidos con el checkpoint base: tabla N-gram PLE, drafter MTP 1207 en int4-q8d y torre de visión. El motor `q4x` activa por defecto enrutamiento MoE calibrado top-16 (`--moe-top-k 16`), que activa 16 expertos por token manteniendo la escala de normalización original top-8 (`token_alpha`, sin reentrenamiento).

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo ajustable (`reasoning_effort`, incluye `xhigh`).
- Programación y tareas de sistema de ficheros/OS: el gauntlet evaluado cubre 6 tareas de código/OS/FS con 11/12 aciertos.
- Uso de herramientas reales y agentes multi-paso (7 tareas de agente con herramientas reales, 12/14 aciertos).
- Capacidades de visión mediante la torre de visión compartida (`qwen4-vision.q4x`).
- Decodificación especulativa MTP con vocabulario de borrador de 40.960 tokens.
- Contexto largo de hasta 524.288 tokens con KV cache int8.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no se detalla explícitamente en la model card, aunque las evaluaciones de agente implican uso de herramientas reales.

## Casos de uso

- Agentes de programación autónomos: el modelo resuelve tareas de edición de código y manipulación de sistema de ficheros con 11/12 aciertos en el conjunto evaluado, usando `reasoning_effort: "xhigh"` y enrutamiento top-16 calibrado. Adecuado para pipelines de agentes que requieren ejecución de herramientas reales sin bucles de sobrepensamiento.
- Asistente de terminal y depuración de sistemas: el modelo completó una verificación PTY de 44×20 (Buckyball) en 94,8 s con una sola edición, lo que lo hace viable para tareas de diagnóstico interactivo en entornos de consola.
- Servidor local de inferencia con API compatible OpenAI/Anthropic: `q4x serve` expone endpoints y WebUI en el puerto 8090, permitiendo integrar el modelo en herramientas existentes sin modificar clientes.
- Procesamiento de documentos largos: con contexto de 524.288 tokens y KV cache int8, puede analizar repositorios completos o expedientes extensos en una sola pasada.
- Aplicaciones multimodales ligeras: la torre de visión compartida permite incorporar entrada de imagen a flujos de agente (capturas de pantalla, diagramas) sin cargar un modelo de visión separado.
- Despliegue en estaciones de trabajo con doble GPU de consumo: el reparto de expertos por ranking (`--gpu0-expert-frac 0.42`) y el límite de 230 W lo hacen apto para equipos con 2× RTX 3090 y 128 GB o más de RAM.
- Evaluación comparativa de fine-tunes: el overlay compacto de 1,36 GB (`lxe/Swift-Qwen4-35B-A3B-q4x-overlay`) permite intercambiar los expertos calibrados de Swift sobre un servidor multi-overlay base sin duplicar el backbone.

## Benchmarks y rendimiento

Matched 88-Trial Pi Agent Gauntlet (2× RTX 3090, límite 230 W):

| Configuración | Esfuerzo | 7 tareas | 6 código/OS/FS | Bucles/timeouts | Tiempo medio | Tokens medios | Decode en vivo | Buckyball (PTY) |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Swift + 16 cal (por defecto) | xhigh | 12/14 (85,7 %) | 11/12 (91,7 %) | 0 | 30,6 s | 5.690 | 220 tok/s | Pass (94,8 s, 1 edición) |
| Swift + 8 | xhigh | 12/14 (85,7 %) | 11/12 (91,7 %) | 0 | 46,4 s | 9.261 | 251 tok/s | Fail (pantalla en blanco) |
| Vanilla + 16 cal | xhigh | 11/14 (78,6 %) | 10/12 (83,3 %) | 1 (bucle 24,5K) | 41,7 s | 8.052 | 222 tok/s | — |
| Vanilla + 8 | high | 11/14 (78,6 %) | 11/12 (91,7 %) | 1 (timeout 180 s) | 37,3 s | 6.894 | 254 tok/s | — |
| Vanilla + 8 | xhigh | 5/7 (71,4 %) | 5/6 (83,3 %) | 1 (bucle 24,5K) | 44,8 s | 10.618 | 261 tok/s | — |

Concordancia con BF16 Swift: 91,18 % top-1 (frente a 90,77 % de la calibración vanilla) en 7.418 posiciones. Reducción del 39 % en tokens de pensamiento `xhigh`; Swift + 16 cal termina las tareas un 34 % más rápido que Swift con 8 expertos y un 18 % más rápido que Vanilla + 8 en esfuerzo `high`.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el backbone ocupa 24,51 GB en disco (5,20 bpw); con reparto entre dos GPU, aproximadamente 12-13 GB por tarjeta para los pesos, más KV cache int8 y drafter MTP.
- GPU recomendadas: 2× RTX 3090 (configuración objetivo del autor, con límite de 230 W). No se documenta soporte en A100, H100 u otras GPU profesionales.
- Cabe en GPU de consumo: sí, en dos RTX 3090 mediante `--topology expert-split --gpu0-expert-frac 0.42`. No se indica que quepa en una sola GPU de consumo.
- RAM: el autor indica que máquinas con 128 GB o más de RAM pueden apuntar `--ple` al directorio BF16 original en lugar del fichero q8.
- Opciones de despliegue: motor propio `lxe/q4x` (Rust + CUDA), con `q4x serve` exponiendo endpoints OpenAI/Anthropic y WebUI en el puerto 8090. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode en vivo de 220 tok/s con Swift + 16 cal (251-261 tok/s con 8 expertos). Tiempo medio por tarea de agente: 30,6 s con Swift + 16 cal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el gauntlet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-q4x (este) | 35B totales / 3B activos | 524.288 | 12/14 (85,7 %) en 7 tareas | Apache 2.0 | Hugging Face (formato q4x) |
| Vanilla Qwen4-35B-A3B-q4x | 35B / 3B activos | 524.288 | 11/14 (78,6 %) con 16 cal; 5/7 (71,4 %) con 8 en xhigh | Apache 2.0 | Hugging Face (`lxe/Qwen4-35B-A3B-q4x`) |
| Swift-Qwen4-35B-A3B (BF16) | 35B / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (`ukisai/Swift-Qwen4-35B-A3B`) |
| Qwen4-35B-A3B (BF16) | 35B / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (`Qwen/Qwen4-35B-A3B`) |

## Limitaciones y advertencias

- El despliegue depende exclusivamente del motor `lxe/q4x`; no hay conversión a GGUF ni soporte en vLLM, llama.cpp u Ollama documentado.
- La calibración está optimizada para el fine-tune Swift; usar el checkpoint con otros fine-tunes de Qwen4 puede degradar la concordancia respecto a BF16.
- El enrutamiento top-16 por defecto cambia el comportamiento respecto al top-8 original (aunque conserva la escala `token_alpha`); es necesario pasar `--moe-top-k 8` para enrutamiento estándar.
- La evaluación se limita a un gauntlet propio de 7 tareas de agente y una prueba PTY; no hay benchmarks estándar públicos (MMLU, HumanEval, GSM8K) que permitan comparación independiente.
- Idiomas soportados no documentados en la información disponible; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos para este checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria amplia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/lxe/Swift-Qwen4-35B-A3B-q4x
- Fine-tune Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint q4x base y ficheros auxiliares: https://huggingface.co/lxe/Qwen4-35B-A3B-q4x
- Overlay compacto de Swift (1,36 GB): https://huggingface.co/lxe/Swift-Qwen4-35B-A3B-q4x-overlay
- Motor de inferencia q4x: https://github.com/lxe/q4x
- Guía de evaluación Pi: https://github.com/lxe/q4x/blob/main/docs/PI.md
