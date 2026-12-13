# KINOQ/Qwen3.5-9B-XeFP4

## Resumen

Qwen3.5-9B-XeFP4 es una cuantización a 4 bits del modelo Qwen/Qwen3.5-9B, publicada por el usuario KINOQ, orientada específicamente a GPUs Intel Arc mediante el formato de pesos abierto XeFP4 y el runtime XeQ (basado en OpenCL). No se trata de una conversión genérica a GGUF o a formatos compatibles con transformers, sino de un empaquetado propietario que requiere el motor de inferencia del propio autor para ejecutarse. El repositorio ocupa 10,3 GB e incluye el modelo principal, una cabeza MTP (multi-token prediction) para decodificación especulativa y los ficheros de tokenizador heredados del modelo base.

El interés de esta ficha reside en que demuestra una vía de despliegue de un modelo de 9B en hardware Intel Arc consumer con un rendimiento medido y documentado por el autor: en una Arc A770 de 16 GB alcanza 65,7 tok/s en decodificación sin MTP y hasta 108,4 tok/s con decodificación especulativa de dos tokens por paso, con prefill de 3.129 tok/s a 2K de contexto. Son cifras que superan ampliamente a llama.cpp con cuantizaciones Q4_K_M o IQ4_XS sobre el mismo hardware, según los datos publicados en la model card.

La revisión 2 (20 de noviembre de 2026) reencodó el modelo principal con un encoder con compensación de error y datos de calibración multilingües, reduciendo la pérdida de perplejidad frente a BF16 del +4,9 % al +2,0 %. El modelo base Qwen3.5-9B se distribuye bajo licencia Apache 2.0 y esta cuantización conserva esa licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B); cuantización XeFP4 sobre capas lineales, embedding y cabeza MTP |
| Parametros totales | 9B (según nomenclatura del modelo base; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 32.768 tokens en el runtime XeQ (`--ctx 32768`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | XeFP4-8: valores E2M1, bloque de 32, factor de bloque de 3 bits, escala de fila FP16 (4,097 bits/peso); lm_head en INT8 con escala FP32 por fila; normas, gates, conv, A_log y dt_bias en FP32 |
| Idiomas soportados | no disponible de forma oficial; la calibración cubre inglés, coreano, código en 12 lenguajes, Markdown y chat multilingüe en 15 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` + `.json` propietario XeFP4 (no compatible con safetensors, GGUF ni transformers) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-9B, un transformer de 9.000 millones de parámetros del que esta ficha no dispone de detalles de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) más allá de lo que declara la model card de la cuantización. La contribución técnica de este repositorio es el proceso de cuantización: todas las capas lineales y el embedding se codifican en XeFP4-8, un formato de 4 bits con valores E2M1, bloques de 32 pesos, factor de bloque de 3 bits y escala de fila en FP16, lo que resulta en 4,097 bits por peso. La `lm_head` se mantiene en INT8 con escala FP32 por fila, y los componentes sensibles (normas, gates, convoluciones, A_log, dt_bias) se conservan en FP32.

Las capas lineales se codifican con un encoder con compensación de error de estilo GPTQ: las columnas se procesan en orden y el error de redondeo de cada una se propaga a las columnas pendientes, ponderado por las estadísticas de entrada de la capa. La calibración emplea 128 secuencias de 512 tokens, ninguna de los conjuntos de evaluación: texto web en inglés (FineWeb, 28 secuencias), coreano (Wikipedia, noticias, chat; 33), código en 12 lenguajes y Markdown (Stack-Edu, 28) y chat multilingüe en 15 idiomas (OpenAssistant oasst2, 39). La revisión 2 incorpora este encoder compensado y los datos multilingües, lo que reduce la pérdida de perplejidad frente a BF16 de +4,9 % a +2,0 %. El repositorio incluye además una cabeza MTP opcional (124,7 MB) que habilita decodificación especulativa, con un fichero `vocab_order.npy` que define el orden de tokens del paso de borrador.

## Capacidades

- Generación de texto y conversación multi-turno, con plantilla de chat (`chat_template.jinja`) heredada del modelo base.
- Razonamiento y matemáticas: el autor reporta pruebas con prompts de matemáticas y explicaciones en inglés, coreano y código.
- Generación de código en múltiples lenguajes, respaldada por la calibración con Stack-Edu en 12 lenguajes.
- Capacidad multilingüe: la calibración cubre 15 idiomas de chat y coreano específicamente; el conjunto exacto de idiomas soportados por el modelo base no se detalla.
- Decodificación especulativa mediante cabeza MTP, con dos tokens de borrador por paso y una tasa de aceptación reportada de 0,91 en la primera versión.
- Caché de prompt para turnos de chat: reutiliza el prefijo de la conversación anterior (5K tokens prellenados en 0,32 s en A770).
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible; el repositorio contiene únicamente el modelo de texto.

## Casos de uso

- Despliegue local en GPUs Intel Arc: el caso principal es ejecutar un modelo de 9B en una Arc A770 de 16 GB con 65,7 tok/s sin MTP y más de 100 tok/s con MTP, usando el runtime XeQ. Es adecuado porque el formato está optimizado para el hardware y supera a llama.cpp SYCL en el mismo equipo.
- Asistentes conversacionales de baja latencia: la caché de prompt permite reutilizar el prefijo de conversaciones largas (5K tokens prellenados en 0,32 s), lo que hace viable un chat multi-turno con contexto de hasta 32K tokens sin penalización severa por turno.
- Procesamiento de documentos largos en coreano o multilingües: con 32K de contexto y un prefill de 2.509 tok/s a esa longitud, el modelo puede resumir o extraer información de documentos extensos en los idiomas cubiertos por la calibración.
- Generación de código en estaciones de trabajo con iGPU Intel: la calibración con Stack-Edu y el soporte de código en 12 lenguajes lo hacen apto para autocompletado y generación en entornos con Core Ultra y Arc 140T, donde alcanza 21,6 tok/s con MTP en prompts de código.
- Inferencia en equipos con iGPU (Core Ultra, Arc 140T): con 13,8 tok/s sin MTP y 23,0 tok/s con MTP en prompts cortos, es una opción para prototipos y demos en portátiles sin GPU dedicada.
- Evaluación de formatos de cuantización: investigadores que estudien el impacto de cuantizaciones de 4 bits con compensación de error pueden usar este repositorio como referencia reproducible, con pérdida de perplejidad documentada del +2,0 % frente a BF16.
- Servicio HTTP local: el runtime incluye un modo `serve` en el puerto 8080 con contexto configurable, útil para integrar el modelo en aplicaciones locales mediante API.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (Arc A770 16 GB, driver 32.0.101.9150, batch 1, decodificación greedy, benchmark con script):

| Configuración | Decode (tok/s) | Prefill (tok/s) |
|---|---|---|
| XeFP4, MTP off | 65,7 | 2.499 (2K tokens) |
| XeFP4, MTP on (aceptación 0,91) | 94,2 | — |
| XeQ Runtime 2026-11-21, MTP on (2 borradores) | 108,4 | 3.129 / 3.017 / 2.827 / 2.509 (2K/8K/16K/32K) |
| llama.cpp b11053 SYCL, Q4_K_M (6,2 GB) | 37,9 | 836 (512) |
| llama.cpp b11053 SYCL, IQ4_XS (5,5 GB) | 35,5 | 834 (512) |
| OpenVINO 2026.4.1 GenAI INT4, MTP off / on | 46,0 / 56,7 | 2.448 |

Contexto largo (texto en coreano, primera versión):

| Contexto | Prefill (tok/s) | Decode MTP off | Decode MTP on |
|---|---|---|---|
| 2K | 2.499 | 63,6 | 86,2 |
| 8K | 2.362 | 56,5 | 84,8 |
| 16K | 2.107 | 49,7 | 76,0 |
| 32K | 1.738 | 39,7 | 62,7 |

En Arc 140T (iGPU Xe-LPG+, Core Ultra): 13,8 tok/s con MTP off y 23,0 tok/s con MTP on en prompt corto; 7,1 tok/s a 32K con MTP off; prefill de 2K en 2,9 s. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo principal ocupa 5,09 GB y la cabeza MTP 124,7 MB; el repositorio completo son 10,3 GB. Con caché KV en FP16 y contexto de 32K, el consumo adicional depende del runtime, pero una GPU de 16 GB es suficiente según las pruebas del autor.
- GPU recomendadas: Intel Arc A770 16 GB (referencia de rendimiento) e iGPU Arc 140T (Xe-LPG+, Core Ultra). No se documenta soporte para GPUs NVIDIA o AMD.
- Cabe en GPU consumer: sí, en Arc A770 y en iGPU Arc integradas en Core Ultra; no se indica compatibilidad con RTX 4090 ni otras consumer de NVIDIA.
- Opciones de despliegue: exclusivamente XeQ Runtime (OpenCL), instalado desde el repositorio github.com/kinoqdev/XeFP4. Los ficheros no cargan en transformers, llama.cpp ni vLLM.
- Latencia y throughput: 65,7-108,4 tok/s en A770 según MTP; 13,8-23,0 tok/s en Arc 140T; prefill de 2K a 3.129 tok/s y de 32K a 2.509 tok/s con la actualización del 21 de noviembre de 2026.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decode en A770 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-XeFP4 (este) | 9B | 32K (runtime) | 65,7-108,4 tok/s | Apache 2.0 | Hugging Face + runtime XeQ |
| llama.cpp Q4_K_M del mismo base | 9B | según runtime | 37,9 tok/s | Apache 2.0 | llama.cpp SYCL |
| llama.cpp IQ4_XS del mismo base | 9B | según runtime | 35,5 tok/s | Apache 2.0 | llama.cpp SYCL |
| OpenVINO GenAI INT4 del mismo base | 9B | no disponible | 46,0-56,7 tok/s | Apache 2.0 | OpenVINO 2026.4.1 |

La comparación se limita a distintas cuantizaciones del mismo modelo base sobre el mismo hardware, ya que la información disponible no incluye modelos de otros fabricantes con los que contrastar.

## Limitaciones y advertencias

- Los ficheros solo funcionan con XeQ Runtime; no son compatibles con transformers, llama.cpp, vLLM, Ollama ni TGI, lo que limita su integración en infraestructuras existentes.
- El soporte de hardware se circunscribe a GPUs Intel Arc; no hay evidencia de funcionamiento en NVIDIA, AMD ni CPU.
- La cuantización introduce una pérdida de perplejidad del +2,0 % frente a BF16 (revisión 2); la primera versión perdía un +4,9 %.
- La velocidad con MTP depende de la tasa de aceptación del borrador, que varía según el texto; las cifras de contexto largo se midieron sobre prosa en coreano y pueden no reproducirse en otros idiomas.
- El conjunto exacto de idiomas soportados no está documentado; la calibración cubre 15 idiomas de chat, pero no se garantiza un rendimiento uniforme.
- No se han publicado benchmarks académicos (MMLU, HumanEval, GSM8K) que permitan evaluar la calidad más allá de la perplejidad.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; son heredados del modelo base Qwen3.5-9B.
- La licencia Apache 2.0 permite uso comercial, pero el runtime XeQ y el formato XeFP4 son proyectos del autor cuya madurez y soporte a largo plazo no están garantizados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KINOQ/Qwen3.5-9B-XeFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Runtime XeQ y formato XeFP4: https://github.com/kinoqdev/XeFP4
- Especificación del formato: https://github.com/kinoqdev/XeFP4/blob/main/spec/XEFP4_SPEC.md
