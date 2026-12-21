# ai-forever/Viridian-1-8B-Preview

## Resumen
Viridian-1-8B-Preview es un modelo de lenguaje decoder-only híbrido desarrollado por ai-forever (Sber) orientado a inferencia rápida y procesamiento de contexto largo. Combina 8.000 millones de parámetros en el modelo principal con una cabeza de predicción multi-token (MTP) de 250 millones para decodificación especulativa. La arquitectura intercala 24 capas KDA (atención lineal) y 8 capas MLA (atención multi-cabeza latente) en ocho grupos, unidas mediante Attention Residuals, y prescinde por completo de codificaciones posicionales explícitas (NoPE).

El modelo se entrenó con 5,3 billones de tokens en preentrenamiento, 400.000 millones en midtraining y 21.600 millones en SFT, con foco en matemáticas y tareas agénticas, incorporando datos en ruso durante la fase de midtraining. Las capas KDA ofrecen una ventana de contexto nativa de 256K tokens, extensible hasta 1M. La variante Flash adapta los bloques MLA con Qwen Sparse Attention (QSA), sliding-window attention (SWA) y attention sinks, logrando más de 4× de aceleración en cargas de contexto largo.

Es relevante porque demuestra que un modelo denso de 8B con arquitectura híbrida puede competir con modelos de mayor coste computacional, y porque el autor libera las recetas de entrenamiento completas junto con los pesos bajo licencia Apache 2.0. Se trata de una versión preview: está anunciada una release completa con mayor presupuesto de tokens, alineamiento por RL para tareas agénticas y cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only híbrida: 24 capas KDA + 8 capas MLA en 8 grupos intercalados, Attention Residuals, NoPE (sin codificación posicional) |
| Parametros totales | 8B (modelo principal) + 250M (cabeza MTP para decodificación especulativa) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K nativos, extensible a 1M (variante Flash: ventana efectiva de 256K, `max_position_embeddings` de 64K) |
| Tipos de cuantizacion | No disponible en la preview (anunciada para la release completa) |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (shards); código de modelo personalizado con `trust_remote_code=True` |

## Arquitectura y entrenamiento
La arquitectura es un transformer híbrido decoder-only con 24 capas KDA (atención lineal de estado recurrente) y 8 capas MLA (Multi-head Latent Attention) organizadas en ocho grupos intercalados, conectadas mediante Attention Residuals. El modelo omite por completo las codificaciones posicionales (NoPE). Las capas KDA proporcionan la ventana nativa de 256K tokens extensible a 1M, con un 100% de recall en tareas NIAH de RULER. La variante Flash sustituye los bloques MLA por Qwen Sparse Attention (QSA) combinada con sliding-window attention y attention sinks explícitos, lo que reduce el coste de atención en contexto largo.

El entrenamiento se estructuró en tres fases: preentrenamiento con 5,26 billones de tokens a 4K de contexto; midtraining en tres etapas (151.030M tokens a 4K, 150.860M a 64K y 100.120M a 256K, más una etapa Flash con 33.000M/4.000M); y SFT con 21.600M tokens a 64K de contexto (y 33.000M/4.000M en SFT Flash a 256K). El foco del entrenamiento son matemáticas y tareas agénticas, con datos en ruso introducidos en midtraining. Todos los datos de entrenamiento son públicos y con licencias permisivas. Se aplicó model souping con pesos EMA tras cada etapa para mejorar la estabilidad de los checkpoints. No se menciona RLHF ni DPO en la información disponible; el alineamiento por RL agéntico está anunciado para la release completa.

## Capacidades
- Generación de texto en inglés y ruso.
- Razonamiento y matemáticas (foco principal del entrenamiento).
- Tareas agénticas y razonamiento multi-paso (foco declarado del entrenamiento).
- Procesamiento de contexto largo: 256K tokens nativos, hasta 1M, con 100% de recall en NIAH/RULER.
- Decodificación especulativa mediante la cabeza MTP de 250M parámetros.
- Inferencia acelerada en contexto largo con la variante Flash (QSA + SWA + attention sinks, >4× de speedup).
- Integración con vLLM mediante plugin instalable incluido en el repositorio.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso
- Análisis de documentos extensos: con 256K tokens de contexto nativo (extensible a 1M), el modelo puede procesar contratos, informes técnicos o expedientes completos sin troceado, manteniendo coherencia gracias a las capas KDA.
- Atención al cliente multilingüe en ruso e inglés: el entrenamiento con datos en ruso durante midtraining permite gestionar conversaciones multi-turno en ambos idiomas con latencia baja gracias a la decodificación especulativa MTP.
- Razonamiento matemático y tutoría: el foco en matemáticas del entrenamiento lo hace adecuado para resolución de problemas paso a paso y generación de explicaciones.
- Pipelines agénticos de múltiples pasos: el entrenamiento orientado a tareas agénticas y el contexto largo permiten mantener el estado de una tarea compleja a lo largo de muchas llamadas.
- Servidores de inferencia de alto rendimiento: el plugin de vLLM incluido en el repositorio permite desplegar el modelo con la misma configuración, tokenizador y shards SafeTensors que Transformers, con soporte nativo de GPU.
- Procesamiento de código y documentación técnica en contexto largo: la ventana de 256K permite analizar repositorios o ficheros de documentación extensos en una sola pasada.
- Investigación en arquitecturas híbridas: al liberarse recetas de entrenamiento, configuraciones y código de evaluación, el modelo sirve como base reproducible para estudiar atención lineal y Attention Residuals.
- Evaluación de retrieval en contexto largo: los resultados de 100% de recall en NIAH/RULER lo hacen útil como baseline en tareas de recuperación de información dentro de ventanas muy largas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks numéricos en la información disponible. La model card afirma que Viridian-1-8B establece un nuevo estado del arte entre LLMs híbridos densos de 8B, superando a modelos de tamaño y presupuesto de tokens comparables y compitiendo con modelos sustancialmente más caros, y reporta un 100% de recall en tareas NIAH de RULER, pero no incluye tablas con valores concretos de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo denso de 8B, en bfloat16 serían necesarios aproximadamente 16 GB solo de pesos, más la caché KV; en cuantización de 4 bits, alrededor de 5-6 GB. Estos valores son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no disponible. El ejemplo de la model card requiere una GPU NVIDIA con PyTorch/CUDA compatibles y usa bfloat16.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por el tamaño del modelo, un modelo denso de 8B en bfloat16 no cabe en GPUs de consumo de 8-12 GB sin cuantización, y la release preview no incluye cuantizaciones.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (backend KDA de referencia en PyTorch, lento en prefills largos) y vLLM mediante el plugin instalable en `vllm_plugin/` del repositorio (integración nativa en GPU). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; la variante Flash reporta más de 4× de speedup en cargas de contexto largo.

## Comparativa con modelos similares
No se dispone de tablas comparativas con valores concretos en la información proporcionada. La model card indica que Viridian-1-8B supera a modelos híbridos densos de 8B con presupuestos de entrenamiento comparables y compite con modelos más caros, pero no nombra los modelos de referencia ni aporta cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Viridian-1-8B-Preview | 8B + 250M MTP | 256K (hasta 1M) | Apache 2.0 | Hugging Face (preview) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Es una versión preview: el autor anuncia una release completa con mayor presupuesto de pretraining, alineamiento por RL agéntico y cuantizaciones, por lo que el rendimiento final puede cambiar.
- No se han publicado benchmarks numéricos que permitan verificar las afirmaciones de estado del arte.
- Soporte lingüístico limitado a inglés y ruso; no se declara soporte para castellano ni otros idiomas.
- No se menciona alineamiento por RLHF/DPO en esta preview, lo que puede implicar mayor riesgo de respuestas no alineadas o alucinaciones en producción.
- Requiere `trust_remote_code=True` en Transformers, lo que implica ejecutar código personalizado del autor.
- El backend KDA de referencia en PyTorch prioriza corrección y es lento en prefills largos; para serving en GPU hay que usar el plugin de vLLM.
- En la variante Flash, la ventana efectiva de serving es de 256K aunque `max_position_embeddings` sea 64K, lo que puede confundir en configuraciones.
- No hay cuantizaciones publicadas en la preview, lo que limita el despliegue en hardware con poca VRAM.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (el autor indica que todos son permisivos).
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ai-forever/Viridian-1-8B-Preview
- Artículo en Habr (ruso): https://habr.com/ru/companies/sberbank/articles/1112484/
- Checkpoint Pretrain: https://huggingface.co/ai-forever/Viridian-1-8B-Pretrain-Preview
- Checkpoint Midtrain 4K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-4K-Preview
- Checkpoint Midtrain 64K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-64K-Preview
- Checkpoint Midtrain 256K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Preview
- Checkpoint Midtrain 256K Flash: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Flash-Preview
- Checkpoint SFT: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT
- Checkpoint SFT Flash: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT-Flash
