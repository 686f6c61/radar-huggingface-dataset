# FlagRelease/Qwen4-35B-A3B-BF16-metax-FlagOS

## Resumen
Qwen4-35B-A3B es un modelo MoE multimodal nativo de código abierto desarrollado por Alibaba Qwen. Acepta entradas de texto, imagen y vídeo, activa solo 3.000 millones de parámetros por inferencia y soporta de forma nativa una ventana de contexto de 1 millón de tokens. Su arquitectura híbrida combina atención lineal y atención dispersa (sparse attention), orientada a flujos de trabajo agente de largo horizonte.

La versión documentada aquí es la adaptación a MetaX realizada por la comunidad FlagOS (Zhongzhi FlagOS Community) en formato BF16, con scripts de despliegue listos para usar y la imagen de contenedor FlagOS-Metax. El modelo se publica bajo licencia Apache 2.0 con pesos abiertos.

Su relevancia actual radica en la adaptación "Day 0" a 10 chips distintos con 11 variantes de despliegue (desde 16 bits hasta 4 bits), lo que amplía la cobertura de infraestructura desde centros de datos hasta endpoints personales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con arquitectura híbrida (atención lineal + atención dispersa) |
| Parametros totales | 56.823.261.843 (según metadatos del Hub; fuente extraña y potencialmente inconsistente con el nombre "35B") |
| Parametros activos | 3B por inferencia |
| Longitud de contexto | 1M tokens nativo; la configuración de ejemplo del servidor usa max-model-len 65536 |
| Tipos de cuantizacion | BF16 (esta variante); la familia incluye BF16, W4A16 (Iluvatar MR100), W8A8 (AMD) y W4A8 (Mac ARM CPU) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) multimodal nativo con una arquitectura híbrida que combina atención lineal y atención dispersa. Esta combinación está diseñada para mejorar el rendimiento en flujos de trabajo agente de largo horizonte y en tareas especializadas, aprovechando la ventana de contexto nativa de 1M tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre el uso de RLHF o DPO en la información proporcionada. La variante documentada (FlagRelease/Qwen4-35B-A3B-BF16-metax-FlagOS) es una adaptación de despliegue a GPUs MetaX C550 x2 mediante el stack FlagOS, con validación de consistencia frente al stack nativo de NVIDIA en varios benchmarks públicos.

## Capacidades
- Generación de texto y razonamiento, con soporte multilingüe en chino e inglés.
- Comprensión multimodal nativa: acepta entradas de texto, imagen y vídeo.
- Razonamiento matemático (Math_500 reportado en 91.78 en esta variante).
- Tareas de razonamiento científico (GPQA_Diamond reportado en 86.91).
- Evaluación multimodal de comprensión (Mmbenc_en 92.6, MmStar 80.67).
- Soporte de flujos agente de largo horizonte y tareas de automatización (AutomationBench-AA 57.9).
- Ingeniería de software (DeepSWE v1.1 61.8).
- El servidor de ejemplo usa un reasoning parser específico (`qwen3`), lo que indica soporte de modo de razonamiento mediante etiquetas think.
- Integración con vLLM (servidor OpenAI-compatible en `/v1/chat/completions`) y soporte de prefix caching y offloading de CPU para el módulo engram.

## Casos de uso
- Análisis de documentos extensos: la ventana de contexto nativa de 1M tokens permite procesar libros completos, expedientes o históricos sin troceado agresivo, con coherencia entre secciones alejadas.
- Bases de conocimiento empresariales: ingestar documentación corporativa heterogénea (texto y tablas) y responder preguntas con grounding sobre el corpus, aprovechando el modo de razonamiento para explicitar el proceso.
- Automatización de tareas multi-paso: las puntuaciones en AutomationBench-AA (57.9) y DeepSWE v1.1 (61.8) lo hacen adecuado para pipelines de agentes que encadenan acciones y herramientas.
- Asistencia sobre vídeo e imagen: el modelo acepta vídeo como entrada, útil para resumen automático de reuniones grabadas, revisión de material audiovisual o extracción de información de capturas de pantalla y figuras.
- Razonamiento matemático y científico asistido: usable como copiloto para quéstions de matemáticas y ciencias (Math_500 91.78, GPQA_Diamond 86.91) en herramientas de formación o validación de soluciones.
- Despliegue en borde y hardware no-NVIDIA: la familia de variantes FlagOS (incluyendo W4A8 para Mac ARM CPU y W4A16 para Iluvatar) permite ejecutar el modelo en endpoints personales y aceleradores alternativos a NVIDIA, reduciendo dependencia de proveedor.
- Inferencia en GPUs MetaX: la imagen FlagOS-Metax y los scripts preconfigurados permiten levantar el servidor con 2 GPUs MetaX C550 mediante tensor parallel de 2 en cuestión de minutos.

## Benchmarks y rendimiento
Resultados reportados en la model card comparando la variante MetaX-FlagOS frente al origen NVIDIA:

| Metrica | Qwen4-35B-A3B-Nvidia-Origin | Qwen4-35B-A3B-Metax-FlagOS |
|---|---|---|
| Math_500 | 93.8 | 91.78 |
| GPQA_Diamond | 84.85 | 86.91 |
| Mmbenc_en | 93.2 | 92.6 |
| MmStar | 79.93 | 80.67 |

Además, según resultados oficiales citados en la model card, Qwen4-35B-A3B obtiene 61.8 en DeepSWE v1.1 y 57.9 en AutomationBench-AA, superando a Qwen3.8-Flash-Next y por encima de Qwen3.8-27B e Inkling2 Mini en la mayoría de benchmarks evaluados.

## Requisitos de hardware
- VRAM estimada: para BF16 con 56.8B parámetros totales (según metadatos) serían necesarios del orden de 110 GB o más, coherente con un repo de 113.7 GB; la configuración de ejemplo usa 2 GPUs MetaX C550 con tensor-parallel=2 y gpu-memory-utilization 0.89, con CPU offload activado para engram-config.
- GPU recomendadas: la variante documentada está validada en MetaX C550 x2; la familia FlagOS cubre T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads e Iluvatar.
- Consumer GPU: no cabe en BF16 en una GPU de consumo; las variantes cuantizadas (W4A8, W4A16) y las builds para Mac ARM CPU están dirigidas a endpoints personales.
- Opciones de despliegue: vLLM (imagen FlagOS con vLLM 0.32.0, mismo stack de servidor OpenAI-compatible); descarga vía ModelScope o Hugging Face.
- Latencia y throughput: no disponibles; la configuración usa max-num-seqs 64 y max-num-batched-tokens 8192 con prefix caching y CUDA graphs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks citados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 3B activos (56.8B totales según metadatos) | 1M tokens | DeepSWE v1.1 61.8; AutomationBench-AA 57.9 | Apache 2.0 | Hugging Face y ModelScope (con variantes FlagOS) |
| Qwen3.8-Flash-Next | no disponible | no disponible | inferior en DeepSWE v1.1 y AutomationBench-AA | no disponible | no disponible |
| Qwen3.8-27B | 27B (según nombre) | no disponible | inferior en la mayoría de benchmarks evaluados | no disponible | no disponible |
| Inkling2 Mini | no disponible | no disponible | inferior en la mayoría de benchmarks evaluados | no disponible | no disponible |

## Limitaciones y advertencias
- Idiomas limitados a chino e inglés; no consta soporte de castellano.
- No hay información sobre datos de entrenamiento ni procedimientos de alineación (RLHF/DPO), lo que dificulta evaluar sesgos.
- Riesgo de alucinación no cuantificado en la información disponible; el modo de razonamiento ayuda a auditar pasos pero no elimina el riesgo.
- Los parámetros totales de metadatos (56.8B) no coinciden con el nombre "35B" del modelo; conviene verificar antes de dimensionar infraestructura.
- La variante documentada está orientada a hardware MetaX y depende de la imagen FlagOS; usar en GPU NVIDIA implica revisar la variante adecuada.
- La configuración de ejemplo limita max-model-len a 65536 pese al contexto nativo de 1M, por lo que el contexto máximo efectivo depende de los recursos asignados.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las notas del autor original de Qwen para términos adicionales.

## Enlaces
- Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-BF16-metax-FlagOS
- ModelScope (referenciado en la model card): modelo FlagRelease/Qwen4-35B-A3B-BF16-metax-FlagOS
- Repositorio de imágenes FlagOS: harbor.baai.ac.cn/flagrelease-public/qwen4-35b-metax001-gems0.0-tree0.7.0-cxnone-plugin0.3.0-vllm0.32.0-sglangnone-sglangflnone-cp312-pt210-maca39-x64-3.8.1:202612041337
- No se proporcionan papers, blogs ni demos adicionales en la información disponible.
