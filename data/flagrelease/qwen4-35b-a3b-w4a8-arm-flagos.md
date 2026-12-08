# FlagRelease/Qwen4-35B-A3B-W4A8-arm-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo MoE nativamente multimodal desarrollado por Alibaba Qwen, publicado con pesos abiertos bajo licencia Apache 2.0. Acepta entradas de texto, imagen y vídeo, activa únicamente 3B parámetros por inferencia y soporta de forma nativa una ventana de contexto de 1M tokens. Su arquitectura híbrida combina atención lineal y atención dispersa, orientada a flujos de trabajo de agentes de largo horizonte.

La ficha que nos ocupa, FlagRelease/Qwen4-35B-A3B-W4A8-arm-FlagOS, es una adaptación de despliegue publicada por la comunidad Zhongzhi FlagOS, no el modelo original. Se trata de un empaquetado cuantizado W4A8 (pesos INT4 simétricos en grupos de 32 a lo largo de la dimensión de entrada para los expertos, proyecciones de atención en INT8, activaciones cuantizadas dinámicamente a INT8 y cabeza de salida en BF16) pensado para ejecutarse en CPUs ARM, concretamente en el Apple M5 Pro con memoria unificada. El repositorio ocupa 64,9 GB y contiene 13 shards de safetensors más datos de input smoothing y un tokenizador de compatibilidad.

La relevancia de esta variante es la cobertura de despliegue en hardware de consumo y endpoints personales, no solo en centros de datos. FlagOS ha publicado 11 variantes para 10 chips distintos (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads, Iluvatar, AMD y ARM), lo que permite integrar el modelo en infraestructuras heterogéneas. El recuento real de parámetros en safetensors es de 39.795.595.155, superior a los 35B que sugiere el nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con atención híbrida (lineal + dispersa) |
| Parametros totales | 39.795.595.155 (según safetensors) |
| Parametros activos | 3B por inferencia |
| Longitud de contexto | 1M tokens (nativo) |
| Tipos de cuantizacion | W4A8 (INT4 simétrico grupos de 32 en expertos, INT8 en atención, activaciones INT8 dinámicas, cabeza BF16); también existe variante BF16 y W4A16 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13 shards) más input-smoothing.safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con atención híbrida que combina mecanismos de atención lineal con atención dispersa, diseñada para sostener contextos de hasta 1M tokens sin el coste cuadrático de la atención completa. Es nativamente multimodal: procesa texto, imagen y vídeo en el mismo modelo. Solo se activan 3B parámetros por token generado, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño total.

Esta variante concreta no es un reentrenamiento sino un empaquetado de despliegue. El checkpoint aplica cuantización W4A8 con input smoothing: los pesos de los expertos se almacenan en INT4 simétrico agrupado en bloques de 32 a lo largo de la dimensión de entrada, las proyecciones de atención en INT8, las activaciones se cuantizan dinámicamente a INT8 y la cabeza de salida permanece en BF16. El runtime FlagOS-Arm incluye Python, PyTorch, FlagGems, FlagTree-CPU/Triton CPU y OpenMP, y sirve el modelo mediante vLLM 0.24.0+cpu con el plugin vllm-plugin-FL. La comunidad declara validación de consistencia comparando los resultados del stack FlagOS contra una referencia nativa vLLM 0.32 sobre los mismos pesos. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Procesamiento multimodal nativo: entrada de texto, imagen y vídeo.
- Capacidades de agente y razonamiento multi-paso, orientadas a flujos de trabajo de largo horizonte.
- Automatización de tareas (evaluada en AutomationBench-AA con 57,9).
- Ingeniería de software y tareas de código (evaluada en DeepSWE v1.1 con 61,8).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües limitadas a chino e inglés según los metadatos.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos: con 1M tokens de contexto, el modelo puede ingerir informes completos, expedientes o bases de conocimiento extensas en una sola pasada sin fragmentación, lo que reduce la pérdida de información entre chunks.
- Bases de conocimiento empresariales: la combinación de contexto largo y capacidades multimodales permite indexar y consultar documentación con tablas, imágenes y texto en un único modelo desplegado en infraestructura propia.
- Despliegue en edge y endpoints personales: esta variante W4A8 para ARM está pensada para ejecutarse en CPUs Apple M5 Pro con 64 GiB de memoria unificada, permitiendo inferencia local sin GPU dedicada para prototipos y entornos de desarrollo.
- Automatización de tareas de agente: con 3B parámetros activos por token y contexto de 1M, resulta adecuado para pipelines de agentes que encadenan muchos pasos y acumulan historial largo sin truncar.
- Asistencia en ingeniería de software: su rendimiento en DeepSWE v1.1 (61,8) lo hace utilizable en tareas de generación y revisión de código dentro de flujos de CI/CD, aunque la integración con tool calling no está confirmada.
- Procesamiento de vídeo e imagen en pipelines de contenido: al aceptar entradas de vídeo de forma nativa, puede emplearse para descripción, etiquetado o extracción de información de material audiovisual.
- Evaluación y benchmarking en hardware heterogéneo: las 11 variantes de FlagOS para 10 chips permiten comparar el mismo modelo en distintas plataformas (Ascend, NVIDIA, AMD, ARM) para decidir la infraestructura de producción.

## Benchmarks y rendimiento

Los datos disponibles provienen de los resultados oficiales de Qwen citados en la model card del empaquetado, no de una evaluación independiente de esta variante cuantizada.

| Benchmark | Qwen4-35B-A3B | Referencia comparativa |
|---|---|---|
| DeepSWE v1.1 | 61,8 | Supera a Qwen3.8-Flash-Next |
| AutomationBench-AA | 57,9 | Supera a Qwen3.8-Flash-Next |

Según la model card, el modelo supera a Qwen3.8-27B e Inkling2 Mini en la mayoría de benchmarks evaluados. No se han publicado en la información disponible resultados desglosados de MMLU, HumanEval o GSM8K, ni mediciones de latencia o throughput para esta variante W4A8 en ARM.

## Requisitos de hardware

- VRAM/memoria: el checkpoint ocupa aproximadamente 60 GiB en disco; en el M5 Pro de 64 GiB de memoria unificada se ejecuta en CPU. Para GPUs, la variante BF16 requiere bastante más memoria; existen builds W8A8 para AMD y W4A16 para Iluvatar MR100.
- Host validado: Apple M5 Pro (Mac17,9), arm64, 64 GiB de memoria unificada, macOS 27.0.
- GPU recomendadas: no disponibles para esta variante ARM; las variantes BF16 cubren T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads e Iluvatar.
- GPU de consumo: esta variante está orientada a CPU ARM, no a GPU consumer. El tamaño del checkpoint (60 GiB) excede la VRAM de cualquier GPU de consumo actual en cuantización W4A8.
- Despliegue: vLLM 0.24.0+cpu con vllm-plugin-FL, runtime FlagOS-Arm (aproximadamente 351 MiB), FlagGems para kernels ARM, FlagTree-CPU/Triton CPU. Contenedor FlagOS-Arm disponible.
- Configuración de serving probada: una petición simultánea, contexto de 1.024 tokens, chunks de prefill de 512 tokens, 16 hilos de prefill y 12 de decode. Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta variante) | 39,8B totales / 3B activos | 1M | Sí (texto, imagen, vídeo) | Apache 2.0 | Empaquetado W4A8 para ARM por FlagOS |
| Qwen3.8-27B | 27B (no confirmado si MoE) | No disponible | No disponible | No disponible | Superado por Qwen4 según la model card |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | Superado en DeepSWE v1.1 y AutomationBench-AA |
| Inkling2 Mini | No disponible | No disponible | No disponible | No disponible | Superado en la mayoría de benchmarks según la model card |

Los datos de los modelos comparables provienen únicamente de las afirmaciones de la model card; no se dispone de especificaciones verificadas de los competidores en la información proporcionada.

## Limitaciones y advertencias

- Esta entrada es un empaquetado de despliegue comunitario (FlagOS), no el modelo original de Alibaba; los resultados de benchmarks citados son del modelo base, no de esta cuantización.
- La cuantización W4A8 puede degradar la calidad frente al BF16 original; la model card solo declara validación de consistencia del stack, no una evaluación de calidad de la cuantización.
- Idiomas limitados a chino e inglés según los metadatos; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación inherente a los modelos generativos, agravado en tareas de agente de largo horizonte donde los errores se acumulan.
- La configuración de serving probada limita el contexto a 1.024 tokens pese a que el modelo soporta 1M; alcanzar contextos largos en este hardware requeriría ajustes no documentados.
- Una sola petición simultánea en la configuración validada, lo que limita el uso en producción con concurrencia.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los componentes del runtime FlagOS y del modelo base por separado.
- El recuento real de parámetros (39,8B) difiere del nombre comercial (35B); tenerlo en cuenta para estimaciones de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-W4A8-arm-FlagOS
- ModelScope: https://modelscope.cn/models/FlagRelease/Qwen4-35B-A3B-W4A8-arm-FlagOS
- Runtime FlagOS para macOS (RC1): https://github.com/kevinzs2048/flagos-macos-runtime/releases/tag/qwen4-moe-w4a8-m5pro-rc1
- Paper, blog oficial de Qwen y demos: no disponibles en la información proporcionada.
