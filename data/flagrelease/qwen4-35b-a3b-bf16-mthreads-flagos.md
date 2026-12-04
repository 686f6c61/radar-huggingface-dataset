# FlagRelease/Qwen4-35B-A3B-BF16-mthreads-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo MoE multimodal nativo desarrollado por Alibaba Qwen que acepta entradas de texto, imagen y vídeo, activa aproximadamente 3.000 millones de parámetros por inferencia y soporta de forma nativa una ventana de contexto de 1 millón de tokens. Emplea una arquitectura híbrida que combina atención lineal y atención dispersa, orientada a flujos de trabajo de agentes de largo horizonte y tareas especializadas. Se distribuye bajo licencia Apache 2.0 con pesos abiertos.

La ficha corresponde a la variante `FlagRelease/Qwen4-35B-A3B-BF16-mthreads-FlagOS`, una adaptación cross-chip publicada por la comunidad Zhongzhi FlagOS el 3 de diciembre de 2026. Esta build concreta está empaquetada para aceleradores Moore Threads mediante la pila FlagOS (runtime MUSA, SGLang con `sglang-plugin-FL` y FlagGems), y forma parte de un conjunto de 11 variantes de despliegue para 10 chips distintos, desde cuantización de 16 bits hasta 4 bits.

El interés de esta entrada es la portabilidad: permite ejecutar un MoE multimodal de 56.800 millones de parámetros totales sobre hardware no-NVIDIA (T-Head, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads, Iluvatar), con validación de consistencia frente a la pila nativa. Los benchmarks de la variante FlagOS están pendientes de evaluación; los datos disponibles corresponden a la build de referencia NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal híbrida (atención lineal + atención dispersa); familia `qwen4_moe` |
| Parametros totales | 56.823.261.843 (~56,8 B) |
| Parametros activos | ~3 B por inferencia (denominación A3B) |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | BF16 (esta build); familia FlagOS con variantes W4A16, W8A8 y W4A8 |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 (según model card); el campo de licencia del repo HF figura como no disponible |
| Formato de pesos | safetensors (repo de 113,7 GB) |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con activación dispersa de aproximadamente 3.000 millones de parámetros por token sobre un total de 56.800 millones. La innovación arquitectónica principal es la combinación de atención lineal con atención dispersa en un esquema híbrido, diseñado para sostener contextos de hasta 1 millón de tokens con coste computacional subcuadrático. La model card menciona además un indexador QSA agrupado durante la ejecución, lo que sugiere atención dispersa con índice aprendido.

El modelo es nativamente multimodal: procesa texto, imagen y vídeo en el mismo backbone. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; la model card no detalla el pipeline de alineamiento. La build FlagOS no modifica los pesos: es un empaquetado de despliegue con scripts de inferencia preconfigurados y validación de consistencia frente a la pila nativa (mismo hash en decodificación greedy con el mismo prompt).

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Comprensión de imagen y vídeo (entrada multimodal nativa).
- Razonamiento matemático: 90,98 en Math_500 según la build de referencia NVIDIA.
- Razonamiento científico: 82,65 en GPQA_Diamond.
- Comprensión visual: 91,8 en MMBench-en y 78,53 en MMStar.
- Ingeniería de software: 61,8 en DeepSWE v1.1.
- Automatización de tareas y agentes: 57,9 en AutomationBench-AA.
- Soporte de tool calling y function calling a través del servidor compatible con la API OpenAI (`/v1/chat/completions`).
- Flujos de agente de largo horizonte gracias a la ventana de 1M tokens y la atención híbrida.
- Capacidades multilingües limitadas: la model card solo declara inglés.

## Casos de uso

- Análisis de documentos largos: informes anuales, expedientes o libros completos de hasta 1M tokens en una sola pasada, sin chunking ni recuperación externa, aprovechando la atención lineal para mantener coste acotado.
- Bases de conocimiento empresariales: indexación y consulta sobre corpus internos extensos con preguntas que requieren cruzar información de múltiples documentos y adjuntar imágenes o capturas.
- Automatización de tareas de oficina: el modelo obtiene 57,9 en AutomationBench-AA, por lo que es adecuado para pipelines que encadenan llamadas a herramientas y APIs con estado intermedio largo.
- Asistencia en ingeniería de software: con 61,8 en DeepSWE v1.1 y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisión de parches, generación de tests y triaje de issues.
- Procesamiento de vídeo y visión documental: inspección de grabaciones, extracción de información de formularios escaneados o control de calidad visual en línea de producción.
- Despliegue en infraestructura no-NVIDIA: gracias a las variantes FlagOS para Ascend, Hygon, Kunlunxin, MetaX, Moore Threads e Iluvatar, permite servir el modelo en centros de datos con hardware nacional o en entornos donde no hay GPUs NVIDIA.
- Despliegue en el borde: la variante W4A8 para CPU ARM de Mac y las builds de 4 bits habilitan inferencia en endpoints personales con el mismo modelo que en数据中心.

## Benchmarks y rendimiento

Resultados publicados en la model card. La columna FlagOS figura como "Evaluating" en todos los benchmarks; solo se dispone de los valores de la build de referencia NVIDIA.

| Benchmark | Qwen4-35B-A3B-Nvidia-Origin | Qwen4-35B-A3B-Mthreads-FlagOS |
|---|---|---|
| Math_500 | 90,98 | Evaluando |
| GPQA_Diamond | 82,65 | Evaluando |
| MMBench-en | 91,8 | Evaluando |
| MMStar | 78,53 | Evaluando |
| DeepSWE v1.1 | 61,8 | no disponible |
| AutomationBench-AA | 57,9 | no disponible |

Rendimiento de servicio en Moore Threads MTT S5000 (80 GB), configuración de referencia 32K/1K con concurrencia 44:

| Entrada / salida | Concurrencia | Completadas | Salida (tok/s) | Total (tok/s) | P95 TTFT (s) | P95 TPOT (ms) |
|---|---:|---:|---:|---:|---:|---:|
| 4K / 1K | 64 | Pendiente | — | — | — | — |
| 16K / 1K | 64 | Pendiente | — | — | — | — |
| 32K / 1K | 64 | Pendiente | — | — | — | — |
| 32K / 1K referencia | 44 | 44/44 | 249,0 | 8.217,0 | 97,39 | 169,12 |

Según la model card, el modelo supera a Qwen3.8-Flash-Next en DeepSWE v1.1 y AutomationBench-AA, y supera a Qwen3.8-27B e Inkling2 Mini en la mayoría de benchmarks evaluados.

## Requisitos de hardware

- VRAM en BF16: los pesos ocupan aproximadamente 113,7 GB, por lo que se necesitan al menos 2 × 80 GB o una GPU de 141 GB (H200) para inferencia sin cuantizar.
- VRAM en cuantización de 4 bits: estimación de 30-35 GB de pesos, viable en una sola GPU de 48 GB o en configuraciones de 2 × 24 GB.
- GPU validadas: Moore Threads MTT S5000 (80 GB) con runtime MUSA 5.2; la familia FlagOS cubre además T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX e Iluvatar (variante W4A16 para MR100).
- Consumer GPU: en BF16 no cabe en ninguna GPU de consumo. En W4A8/W4A16 podría caber en RTX 4090 (24 GB) solo con cuantización agresiva y contexto reducido, no validado en la documentación disponible.
- Despliegue: SGLang con `sglang-plugin-FL` y FlagGems-SGLang en el stack FlagOS; contenedor Docker con runtime `mthreads` y `--shm-size=32g`. Para otras plataformas, vLLM, TGI o llama.cpp no están documentados en esta build.
- Throughput medido: 249 tok/s de salida y 8.217 tok/s totales con 44 peticiones concurrentes a 32K/1K; TTFT P95 de 97,39 s y TPOT P95 de 169,12 ms. La latencia de primer token es alta por el tamaño del prefijo.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha) | 56,8 B | ~3 B | 1M | Apache 2.0 | Multimodal nativo, MoE híbrido |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Superado por Qwen4 en DeepSWE v1.1 y AutomationBench-AA según la model card |
| Qwen3.8-27B | 27 B (según denominación) | denso (presumible) | no disponible | no disponible | Superado por Qwen4 en la mayoría de benchmarks evaluados |
| Inkling2 Mini | no disponible | no disponible | no disponible | no disponible | Superado por Qwen4 en la mayoría de benchmarks evaluados |

No se dispone de especificaciones detalladas de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks de esta build FlagOS están pendientes de evaluación; los valores mostrados corresponden a la build de referencia NVIDIA y no garantizan paridad numérica.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está validado.
- Riesgo de alucinación inherente a modelos generativos de este tamaño; no se documentan tasas de error ni calibración.
- No se detalla el pipeline de alineamiento (RLHF/DPO) ni las evaluaciones de sesgo, por lo que no hay garantías documentadas sobre sesgos conocidos.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto recién publicado sin adopción verificable.
- La licencia Apache 2.0 figura en la model card, pero el campo de licencia del repo HF está vacío; conviene verificar antes de uso comercial en producción.
- El despliegue está atado al stack FlagOS y al runtime MUSA; fuera de Moore Threads requiere las variantes específicas por chip.
- La latencia de primer token medida (P95 de 97,39 s a 32K/1K) es elevada para aplicaciones interactivas; considerar caché de prefijos o contextos más cortos.
- El contenedor FlagOS aún no está publicado: los scripts usan la variable `QWEN_FLAGRELEASE_IMAGE` sin referencia fija, lo que impide un despliegue reproducible tal cual.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-BF16-mthreads-FlagOS
- AnythingLLM (integración mencionada en la model card): https://anythingllm.com/
- Repositorio del modelo base Qwen4-35B-A3B: no disponible en la información proporcionada
- Paper o blog oficial de Qwen4: no disponible en la información proporcionada
- Documentación de FlagOS / FlagRelease: no disponible en la información proporcionada
- ModelScope (espejo FlagRelease): no disponible en la información proporcionada
