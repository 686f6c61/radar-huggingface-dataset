# eniga/muse-glimmer-1.5-30b-dyn8-i8

## Resumen

Muse Glimmer 1.5 30B dyn8-i8 es una distribución cuantizada del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario eniga en Hugging Face. Se trata de un contenedor en formato Radiance (`.rad`) que empaqueta el tronco del modelo en int8 dinámico (esquema IQ8R) junto con un drafter DFlash-2 de 5 capas para decodificación especulativa, pensado para ejecutarse en dos GPU de 32 GB con tensor parallel 2 (probado sobre 2x AMD R9700).

El modelo resuelve el problema de servir un LLM de 30 000 millones de parámetros con ventana de contexto de 262 144 tokens en hardware de gama alta para consumidores o estaciones de trabajo, manteniendo una fidelidad muy alta respecto a la versión en bf16 (KL de 0,001996 y 98,81 % de acuerdo top-1). La cuantización selectiva mantiene en bf16 los bloques que un análisis de sensibilidad identificó como más dañados a int8, y conserva en bf16 el embedding, las normas y la torre de visión.

Es relevante porque combina tres técnicas poco habituales en un mismo artefacto: cuantización int8 con rotación Hadamard de 128 columnas, decodificación especulativa con drafter DFlash-2 y soporte multimodal (visión y vídeo comprimido) en un único fichero de 37 GB con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con decodificación especulativa (drafter DFlash-2 de 5 capas); detalles del tronco no disponibles |
| Parámetros totales | 30B (según el nombre del modelo; desglose no disponible) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262 144 tokens (max-model-len en la configuración de servicio) |
| Tipos de cuantización | int8 dinámico IQ8R (códigos int8 tras rotación Hadamard de 128 columnas, escala u8 por fila y 256 columnas bajo escala de fila bf16); bloques seleccionados en bf16; KV cache bf16; HEAD int8; drafter en int8 rotado con cabeza de draft de 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (incluye LICENSE y USAGE_POLICY.md) |
| Formato de pesos | Radiance (`.rad`), fichero `muse-glimmer-1.5-30b-dyn8-i8-df2.rad` de 37 GB con sha256 |

## Arquitectura y entrenamiento

El artefacto es una conversión cuantizada, no un entrenamiento nuevo. El tronco procede de meta-models/Muse-Glimmer-1.5-30B y su variante assistant. La cuantización aplica una rotación Hadamard de 128 columnas antes de codificar en int8, con una escala u8 por cada bloque de (fila, 256 columnas) bajo una escala de fila en bf16, y se sirve como int8 x int8 contra activaciones int8 rotadas. Un pase de sensibilidad determinó qué bloques debían permanecer en bf16: a0, a1, a2, a4, a3, a6, a5, a8, m1, m0, m3 y m5, con un coste adicional de 2,25 GB y una suma de incrementos de 0,014101. Las proyecciones k/v y el lm_head (HEAD) se mantienen en int8, mientras que el embedding, las normas y la torre de visión quedan en bf16.

El drafter DFlash-2 consta de 5 capas cuantizadas en IQ8R con una cabeza de draft de 2 bits, y se utiliza para decodificación especulativa con hasta 15 drafts por paso. La plantilla de chat 1.5 acepta el parámetro `reasoning_effort` con valores low, medium, high y xhigh (por defecto xhigh) y no ofrece interruptor para desactivar el razonamiento. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (low, medium, high, xhigh).
- Generación de código: el autor reporta 152/164 en HumanEval+ (pass@1, greedy, reasoning_effort low).
- Capacidades multimodales: torre de visión en bf16 y soporte de vídeo comprimido (mm-max-patches de 16384 en la configuración de servicio).
- Decodificación especulativa integrada mediante drafter DFlash-2, con hasta 15 tokens especulativos por paso.
- Ventana de contexto larga de 262 144 tokens, con caché de prefijo de 4096 MiB configurable.
- Soporte de plantilla de chat con canales de chat propios de Muse Glimmer 1.5.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio de chat de largo contexto en estaciones de trabajo con dos GPU de 32 GB: la ventana de 262 144 tokens permite mantener conversaciones o documentos extensos sin truncar, y el tensor parallel 2 reparte el tronco entre ambas GPU.
- Análisis de documentos largos y código de repositorio completo: la combinación de contexto de 262k y torre de visión permite procesar informes, contratos o capturas de pantalla junto con texto en una sola pasada.
- Asistente de programación con razonamiento graduado: el parámetro `reasoning_effort` permite bajar a low para autocompletado rápido y subir a xhigh para depuración de problemas complejos, con 152/164 en HumanEval+ como referencia de calidad en modo low.
- Procesamiento de vídeo comprimido y material visual: la configuración admite hasta 16384 parches multimodales, adecuada para resúmenes de reuniones grabadas o inspección de contenido visual.
- Despliegue en hardware AMD de gama alta: el artefacto está probado sobre 2x AMD R9700 con Radiance 2.11.0 y PR #1433, lo que lo hace utilizable en entornos con GPU AMD donde las pilas CUDA habituales no están disponibles.
- Evaluación comparativa de cuantizaciones: el fichero incluye métricas de fidelidad frente a bf16 (KL 0,001996, perplejidad 4,1196 frente a 4,1155), útil para decidir si la pérdida de precisión es aceptable en una aplicación concreta.
- Inferencia de baja latencia con decodificación especulativa: el drafter DFlash-2 integrado alcanza 67,6 t/s en decodificación de un solo flujo con 15 drafts, adecuado para aplicaciones interactivas.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| KL frente a la versión bf16 (media, top-1024 + cola, 415 documentos, 24 de ellos a ~10k tokens) | 0,0019962652713980634 |
| Acuerdo top-1 frente a bf16 | 98,81 % |
| Perplejidad frente a bf16 | 4,1196 frente a 4,1155 |
| Mismo harness: tronco completo int8 por 128 | 0,004097513591314688 |
| Mismo harness: tronco completo IQ8R | 0,002333899220219756 |
| KV cache en i8 en lugar de bf16 (sobre este fichero) | 0,005958820941466059 |
| HumanEval+ (pass@1, greedy, reasoning_effort low) | 152/164 |
| Decodificación de un solo flujo, 15 drafts | 67,6 t/s |

Las mediciones se realizaron con Radiance 2.11.0 + PR #1433, TP2 sobre 2x AMD R9700. La model card menciona una tabla BetterBench con niveles ok/req, throughput agregado, TTFT p50 y p99 y decodificación por petición, pero los valores numéricos no están incluidos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 37 GB; la configuración de servicio reserva 31 232 MiB por GPU en TP2 (dos GPU de 32 GB), con colocación `all_vram`.
- GPU recomendadas: 2x AMD R9700 (probado por el autor); no se han publicado pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en una única GPU de consumo de 24 GB; requiere al menos dos GPU de 32 GB o una GPU profesional con 40 GB o más.
- Opciones de despliegue: Radiance 2.11.0 con PR #1433 y el pull request 1545 de StillDeadcode; sin esos parches hay que fijar `num-speculative-tokens: 7` y aportar una plantilla Jinja aceptada por Radiance. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.rad`.
- Latencia y throughput: 67,6 t/s en decodificación de un solo flujo con 15 drafts; TTFT y throughput agregado no disponibles con valores numéricos.
- Configuración de servicio destacada: `max-model-len: 262144`, `max-num-seqs: 8`, `max-num-batched-tokens: 2048`, `prefix-cache-mib: 4096`, `checkpoint-slots: 32`, `draft-coupling: "on"`, `temp: 1.0`, `top-p: 0.95`, `top-k: 64`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B dyn8-i8 (este) | 30B | 262 144 | Radiance `.rad` | Apache 2.0 | Hugging Face, 0 descargas |
| meta-models/Muse-Glimmer-1.5-30B (bf16) | 30B | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| meta-models/Muse-Glimmer-1.5-30B-assistant | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks de los modelos base ni de alternativas de otros fabricantes en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento con modelos de la misma categoría.

## Limitaciones y advertencias

- El artefacto depende de una versión concreta de Radiance (2.11.0) y de dos pull requests (PR #1433 y el 1545); sin ellos el modelo no arranca correctamente o requiere ajustes manuales de plantilla y tokens especulativos.
- La cuantización int8 introduce una pérdida medible frente a bf16 (KL 0,001996, perplejidad 4,1196 frente a 4,1155); en tareas de alta precisión numérica o código crítico conviene validar con la versión bf16.
- El formato `.rad` no es estándar: no hay soporte conocido en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad del despliegue.
- La plantilla de chat 1.5 no permite desactivar el razonamiento; el nivel mínimo es low, lo que añade tokens de salida y latencia en tareas simples.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-20), por lo que no hay validación comunitaria ni informes independientes.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor incluye un USAGE_POLICY.md cuyo contenido no está disponible en la información proporcionada; conviene revisarlo antes de producción.
- El rendimiento reportado se midió exclusivamente sobre 2x AMD R9700; no hay datos de latencia o throughput en GPU NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/eniga/muse-glimmer-1.5-30b-dyn8-i8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Pull request de Radiance: https://codeberg.org/StillDeadcode/radiance/pulls/1545
