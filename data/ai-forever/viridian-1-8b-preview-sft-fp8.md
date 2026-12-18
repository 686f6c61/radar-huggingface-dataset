# ai-forever/Viridian-1-8B-Preview-SFT-FP8

## Resumen

Viridian-1-8B-Preview-SFT-FP8 es la versión cuantizada en FP8 dinámico (W8A8, con escalas per-channel para pesos y per-token para activaciones) del checkpoint SFT de Viridian-1-8B-Preview, un modelo de lenguaje híbrido decoder-only desarrollado por ai-forever (Sber). El modelo base tiene 8.313.537.098 parámetros de pesos completos según los metadatos del Hub, y la cuantización FP8 solo afecta a las 96 proyecciones gate, up y down de los MLP del backbone, lo que reduce el tamaño del repositorio a 11,8 GB.

La arquitectura es híbrida: ocho grupos intercalados con 24 capas KDA y ocho capas MLA conectadas mediante Attention Residuals, sin codificación posicional explícita (NoPE). Incluye una cabeza de predicción multi-token (MTP) de 250 millones de parámetros para decodificación especulativa. Las capas KDA soportan una ventana de contexto nativa de 256K tokens, extensible a 1M, y el checkpoint SFT se sirve con una ventana configurada de 65.536 tokens.

Es relevante ahora porque combina inferencia eficiente y contexto largo nativo en un modelo denso de 8B, con recetas de entrenamiento y datasets abiertos, y porque esta variante FP8 está pensada para despliegue en vLLM con `compressed-tensors` y `llmcompressor`. Es una versión preview: el autor anuncia una release completa con mayor presupuesto de tokens de preentrenamiento y alineamiento con RL para tareas agénticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida decoder-only: 8 grupos intercalados, 24 capas KDA + 8 capas MLA con Attention Residuals, NoPE |
| Parámetros totales | 8.313.537.098 (metadatos del Hub); 8B en el modelo principal + 250M en la cabeza MTP |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens configurados en este checkpoint SFT; KDA nativo 256K, extensible a 1M |
| Tipos de cuantización | FP8 dinámico W8A8 (per-channel en pesos, per-token en activaciones), solo en 96 proyecciones MLP gate/up/down |
| Idiomas soportados | Inglés y ruso (en, ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 11,8 GB), con `compressed-tensors`; requiere `trust_remote_code` |

## Arquitectura y entrenamiento

El modelo combina dos tipos de bloque de atención en ocho grupos intercalados: 24 capas KDA (atención lineal) y ocho capas MLA (multi-head latent attention), unidas mediante Attention Residuals, una innovación que según el autor mejora la estabilidad del entrenamiento y reduce la pérdida de entropía cruzada con el mismo presupuesto de tokens. No utiliza codificación posicional explícita (NoPE). La cabeza MTP de 250M parámetros permite decodificación especulativa. Existe una variante "Flash" que adapta los bloques MLA a Qwen Sparse Attention (QSA) junto con sliding-window attention y attention sinks, con una aceleración declarada de más de 4× en cargas de contexto largo.

El entrenamiento del modelo base se realizó en tres fases: preentrenamiento con 5,26 billones de tokens (contexto 4K), midtraining en tres etapas (151,03B a 4K, 150,86B a 64K y 100,12B a 256K) y SFT con 21,6 billones de tokens a 64K. El foco principal son matemáticas y tareas agénticas, con datasets en ruso introducidos durante el midtraining. Todo el material de entrenamiento es de licencia permisiva y el autor publica las recetas completas. Tras cada etapa se aplica model souping con pesos EMA.

## Capacidades

- Generación de texto conversacional en inglés y ruso, con plantilla ChatML v5 incluida en `chat_template.jinja`.
- Razonamiento matemático reforzado por el foco del entrenamiento en matemáticas.
- Tareas agénticas y de múltiples pasos, según el énfasis declarado del entrenamiento.
- Contexto largo: ventana configurada de 65.536 tokens en este checkpoint, con 100 % de recall en tareas NIAH de RULER según el autor para la arquitectura KDA a 256K.
- Decodificación especulativa mediante la cabeza MTP de 250M parámetros.
- Compatibilidad con vLLM y con `compressed-tensors` para carga de pesos FP8.
- No se documenta soporte de tool calling, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Análisis de documentos largos en ruso o inglés: con 65.536 tokens de ventana configurada y capas KDA de contexto nativo largo, el modelo puede resumir contratos, informes técnicos o expedientes completos en una sola pasada sin troceado agresivo.
- Asistentes conversacionales multi-turno: la plantilla ChatML v5 y el ajuste SFT permiten mantener diálogos con historial extenso, y la decodificación especulativa vía MTP reduce la latencia percibida en respuestas largas.
- Razonamiento matemático asistido: el entrenamiento centrado en matemáticas lo hace adecuado para resolución de problemas paso a paso, verificación de cálculos y generación de explicaciones didácticas.
- Pipelines agénticos de varios pasos: el foco en tareas agénticas del SFT permite encadenar subtareas (planificación, ejecución, revisión) en flujos automatizados, aunque el soporte formal de tool calling no está documentado.
- Despliegue en producción con vLLM: la cuantización FP8 W8A8 con `compressed-tensors` y `llmcompressor` está orientada a servir el modelo con menor huella de memoria y mayor throughput en GPUs NVIDIA.
- Procesamiento de código y documentación técnica bilingüe: útil para equipos que trabajan simultáneamente en ruso e inglés y necesitan traducción, revisión o generación de documentación con contexto largo.
- Evaluación e investigación de arquitecturas híbridas: al publicarse recetas, datasets y código de evaluación, sirve como referencia reproducible para estudiar KDA, MLA y Attention Residuals.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor afirma que el modelo establece un nuevo estado del arte entre LLMs híbridos densos de 8B y que logra 100 % de recall en tareas NIAH de RULER a 256K, pero no se incluyen tablas numéricas de MMLU, HumanEval, GSM8K ni comparativas cuantitativas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el repo pesa 11,8 GB en FP8; el modelo base en bfloat16 ocupa aproximadamente 16,6 GB solo en pesos, más KV cache y activaciones.
- Atención importante: con `compressed-tensors` en Transformers, los pesos MLP se descomprimen en el primer forward pass, por lo que hay que reservar memoria GPU para los pesos expandidos (del orden de 16 GB o más según el contexto).
- GPU recomendadas: H100 o A100 para contexto largo (65K-256K) y serving con vLLM; L40S o RTX 4090 (24 GB) pueden alojar el modelo en FP8 con contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como RTX 4090 con cuantización FP8 y contexto reducido; en 16 GB es ajustado por la descompresión de pesos.
- Opciones de despliegue: vLLM (soportado explícitamente por los tags), Transformers con `trust_remote_code` y las versiones de `requirements.txt`; llama.cpp, Ollama y TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles; el autor declara más de 4× de aceleración en la variante Flash con QSA para cargas de contexto largo, no para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Viridian-1-8B-Preview-SFT-FP8 | 8,31B (denso) | 65.536 configurado; 256K nativo KDA | Apache 2.0 | Híbrido KDA+MLA, NoPE, cabeza MTP, FP8 |
| Llama 3.1 8B Instruct | 8,03B (denso) | 128K | Llama 3.1 Community | Transformer estándar, amplio ecosistema |
| Qwen2.5 7B Instruct | 7,62B (denso) | 128K | Apache 2.0 | Transformer estándar, multilingüe |
| Gemma 2 9B | 9,24B (denso) | 8K | Gemma Terms | Transformer con atención alterna local/global |

Los datos de Llama 3.1 8B, Qwen2.5 7B y Gemma 2 9B son de conocimiento general y no provienen de la información proporcionada; no hay benchmarks comparativos publicados para Viridian en la documentación disponible. La ventaja diferencial de Viridian es la arquitectura híbrida con contexto nativo de 256K y decodificación especulativa integrada; su desventaja es el ecosistema incipiente y el estado preview.

## Limitaciones y advertencias

- Versión preview: el autor anuncia una release completa con más tokens de preentrenamiento y alineamiento RL; los resultados actuales pueden cambiar.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de alucinación.
- Idiomas limitados a inglés y ruso; el rendimiento en castellano no está documentado.
- La cuantización FP8 solo cubre 96 proyecciones MLP; el resto de pesos permanece en mayor precisión, y en Transformers la descompresión en el primer forward puede provocar picos de memoria GPU.
- Requiere `trust_remote_code=True` y versiones concretas de dependencias (`huggingface-hub==1.33.0` y `requirements.txt`), lo que añade riesgo de mantenimiento en producción.
- No se documenta soporte de tool calling ni de modo de razonamiento explícito, lo que limita su uso directo en pipelines agénticos que dependan de function calling.
- Licencia Apache 2.0 permite uso comercial, pero el código personalizado del modelo debe auditarse por ejecutarse con `trust_remote_code`.
- El contexto configurado en este checkpoint es de 65.536 tokens, no los 256K nativos de la arquitectura; para aprovechar el contexto extendido hay que usar checkpoints específicos (Midtrain-256K o Flash).

## Enlaces

- Hugging Face: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT-FP8
- Modelo base: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT
- Checkpoint SFT Flash: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT-Flash
- Artículo en Habr (ruso): https://habr.com/ru/companies/sberbank/articles/1112484/
- Checkpoints de preentrenamiento y midtraining: https://huggingface.co/ai-forever/Viridian-1-8B-Pretrain-Preview, https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-4K-Preview, https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-64K-Preview, https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Preview, https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Flash-Preview
