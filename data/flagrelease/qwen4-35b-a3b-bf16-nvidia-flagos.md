# FlagRelease/Qwen4-35B-A3B-BF16-nvidia-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo MoE (mixture of experts) nativamente multimodal desarrollado por Alibaba Qwen, publicado con pesos abiertos bajo licencia Apache 2.0. Acepta entradas de texto, imagen y vídeo, activa únicamente 3B parámetros por pasada de inferencia y soporta de forma nativa una ventana de contexto de 1M tokens. Su arquitectura es híbrida, combinando atención lineal con atención dispersa, lo que lo orienta a flujos de trabajo de agentes de largo horizonte y tareas especializadas.

La entrada de Hugging Face analizada, `FlagRelease/Qwen4-35B-A3B-BF16-nvidia-FlagOS`, no es el modelo original sino una adaptación de despliegue publicada por la comunidad Zhongzhi FlagOS. Esta build concreta es la variante BF16 para chips NVIDIA, distribuida dentro de un conjunto de 11 variantes de despliegue para 10 chips distintos (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads e Iluvatar), con cuantizaciones que van de 16 a 4 bits. El objetivo es facilitar el despliegue sobre la pila de software unificada FlagOS con contenedores listos para usar.

Es relevante ahora porque demuestra la portabilidad del modelo a hardware heterogéneo desde el día 0, con validación de rendimiento frente a la pila nativa. Según la model card, el modelo obtiene 61.8 en DeepSWE v1.1 y 57.9 en AutomationBench-AA, superando a Qwen3.8-Flash-Next y, en la mayoría de benchmarks evaluados, a Qwen3.8-27B e Inkling2 Mini. El repo pesa 113.7 GB y los safetensors declaran 56.823.261.843 parámetros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con arquitectura híbrida de atención lineal y atención dispersa (tipo `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | 3B por pasada de inferencia |
| Longitud de contexto | 1M tokens (nativo) |
| Tipos de cuantizacion | BF16 en esta build; el ecosistema FlagOS incluye variantes W4A16, W8A8 y W4A8 para otros chips |
| Idiomas soportados | Inglés (`en`) según la model card y los tags |
| Licencia | Apache 2.0 (según la model card del modelo original); no disponible en los metadatos del repo |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con un total de aproximadamente 56.800 millones de parámetros, de los cuales solo 3B se activan por token. La innovación arquitectónica principal es la combinación de atención lineal con atención dispersa, un diseño híbrido pensado para reducir el coste computacional en contextos muy largos y habilitar la ventana de 1M tokens de forma nativa. Al ser multimodal desde el entrenamiento, integra codificadores para imagen y vídeo junto con el decodificador de texto.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona que el modelo está orientado a flujos de agentes de largo horizonte y tareas especializadas, y que se publica con pesos abiertos. Esta build concreta (FlagOS) no modifica los pesos del modelo original: es una adaptación de empaquetado y despliegue sobre la pila FlagOS, validada con vLLM 0.34.0 y el plugin `vllm-plugin-FL` sobre una NVIDIA H100 de 80 GB.

## Capacidades

- Generación de texto y razonamiento de propósito general, con modo de razonamiento extendido (etiquetas think) según la orientación del modelo.
- Comprensión multimodal: acepta entradas de texto, imagen y vídeo de forma nativa.
- Razonamiento matemático: 90.98 en Math_500 según resultados del modelo original.
- Capacidades de agente y automatización de tareas: 57.9 en AutomationBench-AA.
- Ingeniería de software: 61.8 en DeepSWE v1.1.
- Comprensión visual evaluada con MMBench-en (91.8) y MMStar (78.53).
- Soporte de contexto extremadamente largo (1M tokens) para documentos y conversaciones extensas.
- Inferencia servida mediante API compatible con OpenAI (`/v1/chat/completions`, `/v1/models`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos: con 1M tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de conocimiento corporativas en una sola pasada sin fragmentación, lo que reduce la pérdida de información entre fragmentos.
- Bases de conocimiento empresariales: la combinación de multimodalidad y contexto largo permite indexar y consultar documentación con imágenes y tablas, integrándose vía API compatible con OpenAI en sistemas RAG.
- Automatización de tareas de agente: su puntuación de 57.9 en AutomationBench-AA lo hace adecuado para orquestar flujos multi-paso, como gestión de tickets o ejecución de procesos administrativos.
- Asistencia en ingeniería de software: con 61.8 en DeepSWE v1.1, puede emplearse en revisión de código, generación de parches y navegación de repositorios grandes dentro de pipelines de CI/CD.
- Análisis de vídeo e imagen: al aceptar vídeo nativamente, sirve para resumir reuniones grabadas, inspeccionar contenido audiovisual o extraer información de documentos escaneados.
- Despliegue en el borde y en hardware heterogéneo: las variantes FlagOS (incluida W4A8 para CPU ARM de Mac y W4A16 para Iluvatar MR100) permiten llevar el modelo a endpoints personales y a centros de datos con aceleradores no NVIDIA.
- Atención al cliente multi-turno: el contexto de 1M tokens permite mantener historiales de conversación muy extensos sin truncamiento, manteniendo coherencia en interacciones prolongadas.

## Benchmarks y rendimiento

Resultados de calidad (modelo original frente a la build FlagOS en NVIDIA):

| Benchmark | Qwen4-35B-A3B-Nvidia-Origin | Qwen4-35B-A3B-Nvidia-FlagOS |
|---|---|---|
| Math_500 | 90.98 | En evaluación |
| GPQA_Diamond | 82.65 | 85.86 |
| MMBench_en | 91.8 | En evaluación |
| MMStar | 78.53 | En evaluación |

Rendimiento de servicio (H100 80 GB, concurrencia de cliente 64, utilización de memoria 0.96):

| Entrada / salida | Pila | Entrada (tok/s) | Salida (tok/s) | Total (tok/s) | P95 TTFT (s) | P95 TPOT (ms) |
|---|---:|---:|---:|---:|---:|---:|
| 4K / 1K | Nativa | 6.894 | 1.724 | 8.618 | 22,53 | 31,61 |
| 4K / 1K | FlagOS | 6.823 | 1.706 | 8.529 | 23,73 | 34,28 |
| 16K / 1K | Nativa | 16.241 | 1.015 | 17.256 | 55,15 | 24,06 |
| 16K / 1K | FlagOS | 16.374 | 1.023 | 17.398 | 48,70 | 25,77 |
| 32K / 1K | Nativa | 22.373 | 699 | 23.072 | 79,89 | 18,03 |
| 32K / 1K | FlagOS | 21.235 | 664 | 21.899 | 85,68 | 19,81 |

Ejecución FlagOS con utilización de memoria 0.972 (128 peticiones por ronda):

| Entrada / salida | Peticiones activas pico | Entrada (tok/s) | Salida (tok/s) | Total (tok/s) | P95 TTFT (s) | P95 TPOT (ms) |
|---|---:|---:|---:|---:|---:|---:|
| 4K / 1K | 49 | 7.743 | 1.936 | 9.679 | 24,13 | 35,62 |
| 16K / 1K | 26 | 16.407 | 1.025 | 17.433 | 50,15 | 22,79 |
| 32K / 1K | 16 | 22.689 | 709 | 23.398 | 76,36 | 22,05 |

Petición única 4K / 1K: 162,1 tok/s de decodificación tras el primer token, TPOT medio de 6,17 ms y 160,2 tok/s de salida incluyendo prefill.

## Requisitos de hardware

- VRAM estimada: el repo en BF16 ocupa 113,7 GB, por lo que requiere al menos 120 GB de memoria de acelerador para cargar los pesos completos más el espacio de trabajo.
- GPU recomendadas: la referencia validada es 1 × NVIDIA H100 de 80 GB, aunque el tamaño en BF16 excede los 80 GB, por lo que el despliegue real necesita múltiples GPUs o una configuración con mayor memoria; conviene verificar el sharding del checkpoint.
- GPU de consumo: no cabe en GPUs de consumo en BF16; las variantes cuantizadas W4A16, W8A8 y W4A8 del ecosistema FlagOS reducen los requisitos y están orientadas a endpoints personales y CPU ARM.
- Opciones de despliegue: vLLM 0.34.0 con `vllm-plugin-FL`, contenedor FlagOS-Nvidia, y descarga de pesos vía ModelScope. Integración con AnythingLLM documentada.
- Latencia y throughput: en H100, 162,1 tok/s en decodificación de una sola petición (4K/1K) y hasta 23.398 tok/s totales con concurrencia 64 en contextos de 32K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 56,8B totales / 3B activos | 1M | DeepSWE v1.1 61,8; AutomationBench-AA 57,9; Math_500 90,98 | Apache 2.0 | Pesos abiertos en HF y ModelScope |
| Qwen3.8-Flash-Next | No disponible | No disponible | Superado por este modelo en DeepSWE v1.1 y AutomationBench-AA | No disponible | No disponible |
| Qwen3.8-27B | 27B (según nombre) | No disponible | Superado en la mayoría de benchmarks evaluados | No disponible | No disponible |
| Inkling2 Mini | No disponible | No disponible | Superado en la mayoría de benchmarks evaluados | No disponible | No disponible |

Los datos de los modelos comparables provienen únicamente de las afirmaciones de la model card; no se dispone de sus especificaciones completas en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés (`en`); el rendimiento en castellano u otros idiomas no está documentado.
- Sesgos: no se dispone de información sobre evaluación de sesgos en la documentación proporcionada.
- Alucinación: no hay datos publicados sobre tasas de alucinación; como todo modelo generativo, requiere verificación en producción.
- Licencia: la model card del modelo original indica Apache 2.0, pero los metadatos de este repo no declaran licencia; conviene confirmar los términos antes de uso comercial.
- Esta build es una adaptación de la comunidad FlagOS, no una publicación oficial de Alibaba Qwen; la responsabilidad de validación recae en quien la despliega.
- Varios benchmarks de la build FlagOS figuran como "Evaluating" (Math_500, MMBench_en, MMStar), por lo que su paridad con la pila nativa no está confirmada.
- El tamaño en BF16 (113,7 GB) impide su ejecución en una sola GPU de 80 GB sin sharding o cuantización.
- El contexto de 1M tokens incrementa el coste de memoria KV y la latencia de prefill; los TTFT observados en 32K ya superan los 76-85 segundos en las pruebas.
- La integración con AnythingLLM aparece truncada en la documentación; verificar los pasos completos antes de usarla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-BF16-nvidia-FlagOS
- Modelo original (Alibaba Qwen): no disponible en la información proporcionada
- ModelScope (descarga de pesos): referencia `FlagRelease/Qwen4-35B-A3B-BF16-nvidia-FlagOS`
- AnythingLLM: https://anythingllm.com/
- Paper, blog o demo oficiales: no disponible en la información proporcionada
