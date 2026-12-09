# FlagRelease/Qwen4-35B-A3B-BF16-iluvatar-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo MoE multimodal nativo desarrollado por Alibaba Qwen que acepta entradas de texto, imagen y vídeo, activa únicamente 3B de parámetros por inferencia y soporta de forma nativa una ventana de contexto de 1M de tokens. La variante aquí descrita, Qwen4-35B-A3B-BF16-iluvatar-FlagOS, es una adaptación cross-chip publicada por la comunidad Zhongzhi FlagOS para GPUs Iluvatar, distribuida en BF16 a través del repositorio FlagRelease.

El modelo emplea una arquitectura híbrida que combina atención lineal y atención dispersa, orientada a flujos de trabajo agénticos de largo horizonte. Según los resultados oficiales citados en la model card, obtiene 61,8 en DeepSWE v1.1 y 57,9 en AutomationBench-AA, superando a Qwen3.8-Flash-Next y a Qwen3.8-27B e Inkling2 Mini en la mayoría de benchmarks evaluados.

Esta ficha se centra en el paquete de despliegue FlagOS para Iluvatar, que incluye una imagen de contenedor con vLLM 0.32.0, el plugin vllm-plugin-FL y el stack FlagGems, validado frente a una referencia nativa vLLM sobre los mismos pesos. Está pensado para equipos que necesitan ejecutar el modelo sobre hardware Iluvatar (BI-V150) en lugar de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal híbrida (atención lineal + atención dispersa) |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | 3B por inferencia |
| Longitud de contexto | 1M tokens (nativo); 32.768 tokens en la configuración de servicio incluida |
| Tipos de cuantizacion | BF16 en este repo; la familia FlagOS ofrece variantes W4A16 (Iluvatar MR100), W8A8 (AMD) y W4A8 (Mac ARM) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (31 shards, 105,84 GiB) |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) con 56,8B parámetros totales y 3B activos por token, construido sobre una arquitectura híbrida que combina mecanismos de atención lineal con atención dispersa. Esta combinación está diseñada para sostener flujos agénticos de largo horizonte y manejar contextos de hasta 1M tokens sin el coste cuadrático de la atención densa completa. El modelo es multimodal nativo: procesa texto, imagen y vídeo como entradas.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Sí menciona soporte de MTP (multi-token prediction), aunque la validación de esta adaptación no midió dicha capacidad ni las capacidades multimodales. El paquete FlagOS sustituye partes del stack de cómputo por FlagGems (implementaciones de kernels en Triton) y el plugin vllm-plugin-FL, con el objetivo de ejecutar los mismos pesos sobre GPUs Iluvatar mediante un stack de software unificado multi-chip.

## Capacidades

- Generación de texto y razonamiento de propósito general, con resultados destacados en matemáticas (MATH-500: 91,91 en esta adaptación).
- Capacidad multimodal nativa de texto, imagen y vídeo (no medida en esta adaptación FlagOS).
- Razonamiento matemático y resolución de problemas cuantitativos.
- Ingeniería de software y tareas de código, evaluado en DeepSWE v1.1 (61,8).
- Automatización de tareas y flujos agénticos, evaluado en AutomationBench-AA (57,9).
- Soporte de contexto largo de hasta 1M tokens para análisis de documentos extensos.
- Capacidades multilingües limitadas a chino e inglés.
- Soporte de MTP (multi-token prediction) según la model card, no validado en este port.

## Casos de uso

- Análisis de documentos largos: la ventana nativa de 1M tokens permite procesar informes, contratos o expedientes completos sin troceado, manteniendo coherencia entre secciones distantes.
- Bases de conocimiento empresariales: con 3B parámetros activos por token, el coste de inferencia por consulta es bajo en relación con el conocimiento total del modelo, adecuado para RAG sobre corpus extensos en chino e inglés.
- Flujos agénticos de automatización: los resultados en AutomationBench-AA (57,9) lo sitúan como candidato para pipelines de agentes multi-paso con tool calling.
- Asistencia en ingeniería de software: el rendimiento en DeepSWE v1.1 (61,8) respalda su uso en generación y revisión de código dentro de pipelines de CI/CD.
- Despliegue en centros de datos con hardware no NVIDIA: la adaptación FlagOS permite ejecutar el modelo sobre 8× Iluvatar BI-V150 (32 GB cada una) con vLLM, útil en entornos con requisitos de soberanía tecnológica.
- Despliegue en el borde y endpoints personales: las variantes W4A16, W8A8 y W4A8 de la familia FlagOS amplían la cobertura a GPUs de consumo y CPUs ARM.
- Procesamiento de vídeo e imagen en pipelines documentales: aunque no validado en este port, el modelo acepta entradas visuales nativas para tareas de extracción y descripción.

## Benchmarks y rendimiento

| Métrica | Qwen4-35B-A3B-Nvidia-Origin (vLLM 0.32 nativo) | Qwen4-35B-A3B-Iluvatar-FlagOS |
|---|---|---|
| MATH-500 | 93,8 | 91,91 |
| GPQA-Diamond | 84,85 | En evaluación (197 preguntas: 80,71%) |
| MMBench-en | 93,2 | En evaluación |
| MMBench (MmStar) | 79,93 | En evaluación |

Evaluado el 2026-12-01/02 con evalscope 1.11.1 contra un servicio en modo grafo, 16 peticiones concurrentes, muestreo con temperature=1.0, top_k=20, top_p=0.95. MATH-500 sin errores; la última pregunta de GPQA-Diamond se interrumpió por OOM del host y se contabilizó como incorrecta. La columna Nvidia-Origin corresponde a vLLM 0.32 nativo sobre los mismos pesos. Las capacidades multimodales y MTP no se midieron en este port.

## Requisitos de hardware

- VRAM estimada en BF16: los pesos ocupan 105,84 GiB, por lo que se necesita un total de al menos 120-130 GB de memoria de GPU contando caché KV y overhead.
- Configuración validada: 8× Iluvatar BI-V150 de 32 GB (256 GB totales), con tensor-parallel-size 8.
- GPUs NVIDIA equivalentes: 2× H100 80 GB o 4× A100 80 GB serían suficientes para BF16; una RTX 4090 (24 GB) no admite el modelo completo en BF16.
- GPUs de consumo: posibles con las variantes cuantizadas de la familia FlagOS (W4A16, W4A8), no con este repo BF16.
- Opciones de despliegue: vLLM 0.32.0 con vllm-plugin-FL 0.5.0-dev y FlagGems 5.5.0; imagen Docker `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:qwen4-35b-a3b-iluvatar-20261202`. Otras variantes FlagOS cubren chips de T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX y Moore Threads.
- Parámetros de servicio recomendados: `--max-model-len 32768`, `--gpu-memory-utilization 0.9`, `--max-num-seqs 16`, `--language-model-only`, con captura de CUDA graphs para tamaño 16.
- Throughput y latencia: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 56,8B | 3B | 1M | Apache 2.0 | MoE multimodal; supera a Qwen3.8-Flash-Next en DeepSWE v1.1 y AutomationBench-AA |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | Referencia oficial de Qwen; superado en los dos benchmarks citados |
| Qwen3.8-27B | 27B (aproximado) | Denso | No disponible | No disponible | Superado por Qwen4-35B-A3B en la mayoría de benchmarks evaluados |
| Inkling2 Mini | No disponible | No disponible | No disponible | No disponible | Superado por Qwen4-35B-A3B en la mayoría de benchmarks evaluados |

Los datos de los modelos comparables provienen únicamente de las afirmaciones de la model card; no se dispone de especificaciones detalladas de los mismos.

## Limitaciones y advertencias

- Idiomas: solo chino e inglés; no hay soporte declarado para castellano ni otras lenguas.
- Multimodalidad no validada en este port: la configuración de servicio usa `--language-model-only` y la model card confirma que visión y MTP no se midieron.
- Contexto efectivo reducido: aunque el modelo soporta 1M tokens, la configuración incluida limita `--max-model-len` a 32.768.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican las precauciones habituales en producción.
- Sesgos: no documentados en la model card.
- Dependencia de hardware específico: este repo está adaptado a Iluvatar BI-V150; requiere el stack FlagOS y el plugin vllm-plugin-FL, con versiones fijadas (transformers 5.19.0, tokenizers 0.23.3) que pueden divergir del ecosistema estándar.
- Reproducibilidad: los benchmarks FlagOS se ejecutaron con una configuración concreta (16 concurrentes, sampling fijo); los resultados pueden variar con otros parámetros.
- Madurez: el repositorio tiene 39 descargas y 0 likes, con creación el 2026-12-03; es una adaptación muy reciente y poco validada por la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los componentes del stack FlagOS y de los kernels FlagGems por separado.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-BF16-iluvatar-FlagOS
- ModelScope (paquetes FlagRelease): no disponible URL directa en la información proporcionada
- Imagen Docker: `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:qwen4-35b-a3b-iluvatar-20261202`
- Repositorio del plugin: `flagos-day0/vllm-plugin-FL` en la referencia `cc449122`
- Paper, blog o demo oficiales: no disponibles en la información proporcionada
