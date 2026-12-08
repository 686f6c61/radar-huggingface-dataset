# FlagRelease/Qwen4-35B-A3B-BF16-mthreads-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo MoE (mixture of experts) nativamente multimodal desarrollado por Alibaba Qwen, publicado como pesos abiertos bajo licencia Apache 2.0. Acepta entradas de texto, imagen y vídeo, activa aproximadamente 3B de parámetros por pasada de inferencia y soporta de forma nativa una ventana de contexto de 1M de tokens. Su arquitectura híbrida combina atención lineal con atención dispersa, orientada a flujos de trabajo de agentes de largo horizonte y tareas especializadas.

El repositorio concreto que nos ocupa, `FlagRelease/Qwen4-35B-A3B-BF16-mthreads-FlagOS`, es una adaptación cross-chip publicada por la Zhongzhi FlagOS Community. Empaqueta los pesos BF16 del modelo con una pila software unificada multi-chip que permite desplegarlo en hardware de T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads e Iluvatar, además de variantes W4A16, W8A8 y W4A8 para otros aceleradores. La comunidad ha publicado 11 variantes de despliegue para 10 chips distintos, cubriendo desde centros de datos hasta endpoints personales.

El interés actual del modelo reside en su combinación de contexto extremadamente largo (1M tokens), multimodalidad nativa y activación reducida por token, junto con la disponibilidad de builds listos para hardware no-NVIDIA. Según los resultados oficiales citados en la model card, obtiene 61.8 en DeepSWE v1.1 y 57.9 en AutomationBench-AA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con atención lineal y atención dispersa; nativamente multimodal (texto, imagen, vídeo) |
| Parametros totales | 56.823.261.843 (≈56,8B, según safetensors del repo) |
| Parametros activos | ≈3B por pasada de inferencia |
| Longitud de contexto | 1M tokens (nativa) |
| Tipos de cuantizacion | BF16 (esta build); variantes W4A16, W8A8 y W4A8 en otras builds de FlagOS |
| Idiomas soportados | Chino (zh) e inglés (en) según la model card; el tag del repo indica solo en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Qwen4-35B-A3B emplea una arquitectura MoE con enrutamiento disperso en la que, de los aproximadamente 56,8B de parámetros totales, solo unos 3B se activan por token. La capa de atención es híbrida: combina atención lineal (de coste lineal respecto a la longitud de secuencia) con atención dispersa, un diseño pensado para sostener ventanas de contexto de hasta 1M tokens sin el crecimiento cuadrático típico de la atención densa. El modelo es nativamente multimodal, con torre de visión y procesamiento de vídeo integrados en el mismo transformer.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni de si se aplicaron etapas de RLHF o DPO. La model card menciona explícitamente capacidades mejoradas para flujos de agentes de largo horizonte y tareas especializadas, y la evaluación oficial incluye benchmarks de ingeniería de software (DeepSWE v1.1) y automatización de tareas (AutomationBench-AA), lo que sugiere entrenamiento orientado a uso agéntico. La build de FlagOS no modifica los pesos: añade una pila de despliegue (SGLang con sglang-plugin-FL y FlagGems-SGLang) validada contra una referencia vLLM 0.32 sobre los mismos pesos.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento extendido (etiquetas think) según la model card.
- Comprensión de imágenes y vídeo de forma nativa, sin adaptadores externos.
- Razonamiento matemático de nivel alto (Math_500: 93,8 en la referencia NVIDIA).
- Razonamiento científico y de dominio (GPQA Diamond: 84,85 en la referencia NVIDIA).
- Capacidades de ingeniería de software y automatización de tareas (DeepSWE v1.1: 61,8; AutomationBench-AA: 57,9).
- Soporte de tool calling y function calling a través de la API compatible con OpenAI servida por SGLang.
- Flujos agénticos de largo horizonte gracias a la ventana de 1M tokens y a la atención híbrida.
- Capacidades multilingües limitadas a chino e inglés según la model card.
- Despliegue en hardware heterogéneo (NVIDIA, Ascend, Hygon, Kunlunxin, MetaX, Moore Threads, Iluvatar, T-Head) mediante la pila FlagOS.

## Casos de uso

- Análisis de documentos largos: con 1M tokens de contexto, el modelo puede ingerir informes anuales completos, expedientes o bases de conocimiento extensas en una sola pasada sin fragmentación por retrieval, lo que reduce la pérdida de contexto entre fragmentos.
- Bases de conocimiento empresariales: la combinación de contexto largo y multimodalidad permite indexar y consultar documentación que mezcla texto, capturas de pantalla y vídeos de formación, manteniendo la coherencia entre modalidades.
- Agentes de automatización de tareas: los resultados en AutomationBench-AA (57,9) y el soporte de tool calling lo hacen adecuado para orquestar acciones multi-paso sobre APIs y sistemas internos, con la ventana larga como memoria de trabajo del agente.
- Asistencia en ingeniería de software: con 61,8 en DeepSWE v1.1, puede integrarse en pipelines de revisión de código, generación de parches y resolución de incidencias, usando el contexto largo para razonar sobre repositorios completos.
- Despliegue en borde y hardware no-NVIDIA: las builds FlagOS para Moore Threads, Ascend, Hygon y otros permiten servir el modelo en infraestructura existente de partners industriales sin migrar a GPUs NVIDIA, gracias a la adaptación cross-chip.
- Procesamiento de vídeo para monitorización o análisis de contenido: la entrada de vídeo nativa permite resumir, etiquetar o responder preguntas sobre material audiovisual sin pipelines separados de extracción de frames.
- Atención al cliente con contexto largo: conversaciones multi-turno que acumulan historial extenso e incluyen imágenes adjuntas (capturas, facturas) pueden gestionarse sin truncar el contexto.

## Benchmarks y rendimiento

Resultados de evaluación comparando la referencia NVIDIA nativa con la build FlagOS sobre hardware Zhenwu (según la model card):

| Métrica | Qwen4-35B-A3B-Nvidia-Origin | Qwen4-35B-A3B-Zhenwu-FlagOS |
|---|---:|---:|
| Math_500 | 93,8 | 91,8 |
| GPQA_Diamond | 84,85 | 82,8 |
| Mmbench_en | 93,2 | 92,7 |
| MmStar | 79,93 | 79,13 |

Rendimiento de servicio en la build FlagOS (Moore Threads MTT S5000, 80 GB, SGLang; 128 peticiones por ronda, 1.024 tokens de salida por petición, concurrencia 64):

| Entrada / salida | Concurrencia | Salida (tok/s) | Total (tok/s) | TTFT medio (s) | TPOT medio (ms) |
|---|---:|---:|---:|---:|---:|
| 4K / 1K | 64 | 517,06 | 2.585,29 | 9,44 | 114,70 |
| 16K / 1K | 64 | 397,32 | 6.754,38 | 36,18 | 125,90 |
| 32K / 1K | 64 | 240,31 | 7.930,21 | 122,73 | 104,84 |

Resultados oficiales de Qwen citados en la model card: 61,8 en DeepSWE v1.1 y 57,9 en AutomationBench-AA, superando a Qwen3.8-Flash-Next y, en la mayoría de benchmarks evaluados, a Qwen3.8-27B e Inkling2 Mini. No se detallan en la información disponible los resultados completos de esa comparación.

## Requisitos de hardware

- VRAM para BF16: los pesos suman aproximadamente 113,7 GB en safetensors, por lo que se necesita al menos un acelerador de 140 GB o varios en tensor parallel; una sola GPU de 80 GB no basta en BF16.
- Build de referencia validada: 1 × Moore Threads MTT S5000 de 80 GB con driver MUSA 5.2 y runtime Docker mthreads, sirviendo con SGLang más sglang-plugin-FL y FlagGems-SGLang.
- Cuantizaciones reducidas: las variantes W4A16 (Iluvatar MR100), W8A8 (AMD) y W4A8 (CPU ARM de Mac) de FlagOS rebajan sustancialmente el requisito de memoria, aunque la información disponible no detalla sus cifras exactas de VRAM.
- GPU recomendadas: MTT S5000 (80 GB) para la build documentada; por tamaño, A100/H100 de 80 GB en paralelo o aceleradores Ascend, Hygon y Kunlunxin cubiertos por FlagOS.
- GPU de consumo: no cabe en BF16 en tarjetas de consumo; solo las builds cuantizadas de 4 bits podrían acercarse, sin datos confirmados en la información disponible.
- Opciones de despliegue: SGLang (stack FlagOS), vLLM 0.32 como referencia de validación, y contenedor FlagOS-Mthreads listo para usar; no se mencionan llama.cpp, Ollama ni TGI.
- Throughput y latencia: ver tabla de rendimiento; 517 tok/s de salida con entradas de 4K y TTFT de 9,44 s en la configuración medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | ≈56,8B | ≈3B | 1M | Apache 2.0 | Multimodal nativo; resultados superiores a Qwen3.8-27B e Inkling2 Mini en la mayoría de benchmarks según la model card |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Superado por Qwen4-35B-A3B en DeepSWE v1.1 y AutomationBench-AA según la model card |
| Qwen3.8-27B | 27B (según nombre) | denso (no confirmado) | no disponible | no disponible | Superado en la mayoría de benchmarks evaluados según la model card |
| Inkling2 Mini | no disponible | no disponible | no disponible | no disponible | Superado en la mayoría de benchmarks evaluados según la model card |

Los datos de los modelos comparables provienen únicamente de las afirmaciones de la model card; no se dispone de sus especificaciones completas en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: la model card declara solo chino e inglés; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Alucinación: no se documentan tasas de alucinación ni evaluaciones de veracidad; como todo LLM, requiere verificación en dominios críticos.
- Sesgos: no se publica información sobre sesgos demográficos, culturales o lingüísticos del modelo.
- Contexto de 1M tokens: aunque es nativo, el coste de atención y memoria crece con la longitud; el TTFT medido sube de 9,44 s (4K) a 122,73 s (32K) en la configuración de referencia.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero la build FlagOS incluye componentes de la pila software (SGLang, FlagGems) cuyas licencias conviene revisar por separado.
- Madurez del ecosistema: la build está validada contra vLLM 0.32 y un único acelerador documentado (MTT S5000); el soporte en otros chips se anuncia pero no se detallan sus cifras de rendimiento.
- Repositorio con pocas descargas (42) y sin likes: ecosistema de validación todavía reducido.
- La model card tiene una sección de guía truncada; no se documentan todos los pasos de integración con AnythingLLM.
- El tag del repositorio indica solo inglés mientras la model card declara chino e inglés: posible inconsistencia en los metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-BF16-mthreads-FlagOS
- ModelScope (descarga de pesos): `modelscope download --model FlagRelease/Qwen4-35B-A3B-BF16-mthreads-FlagOS`
- Imagen Docker FlagOS: `harbor.baai.ac.cn/flagrelease-public/qwen4-35b-a3b-1202-s5000-sglang:20261204-r5`
- AnythingLLM: https://anythingllm.com/
- Paper, blog oficial de Qwen y repositorio del modelo base: no disponible en la información proporcionada.
