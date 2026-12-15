# ai-forever/Viridian-1-8B-Midtrain-256K-Preview

## Resumen

Viridian-1-8B-Midtrain-256K-Preview es un checkpoint intermedio (midtrain, etapa 3) de un modelo de lenguaje decoder-only híbrido de 8.000 millones de parámetros desarrollado por ai-forever (Sber). Combina 24 capas KDA (atención lineal) con 8 capas MLA (atención multi-cabeza latente) distribuidas en ocho grupos intercalados y conectadas mediante Attention Residuals, prescindiendo por completo de codificación posicional explícita (NoPE). Su ventana de contexto nativa es de 262.144 tokens, extensible hasta 1M según el autor.

El checkpoint corresponde a la fase de midtraining con contexto largo, tras 5,26 billones de tokens de preentrenamiento y 400.000 millones adicionales de midtraining, con foco en matemáticas, tareas agénticas y datos en ruso introducidos en esta etapa. Se publica bajo licencia Apache 2.0 con recetas de entrenamiento abiertas, lo que lo convierte en una referencia relevante para investigar arquitecturas híbridas de contexto largo con inferencia eficiente.

Incluye una cabeza de predicción multi-token (MTP) de 250 millones de parámetros para decodificación especulativa, y una variante Flash que adapta los bloques MLA con Qwen Sparse Attention y attention sinks, con una aceleración declarada superior a 4x en cargas de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only híbrida: 24 capas KDA (atención lineal) + 8 capas MLA en 8 grupos intercalados, con Attention Residuals y NoPE (sin codificación posicional) |
| Parametros totales | 8.313.537.098 (8,3B), más cabeza MTP de ~250M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible a 1M según el autor |
| Tipos de cuantizacion | No disponible en la información proporcionada (el autor anuncia cuantizaciones en la release completa) |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 33,3 GB) |

## Arquitectura y entrenamiento

La arquitectura es una pila decoder-only híbrida formada por ocho grupos intercalados que alternan 24 capas KDA (atención lineal, presumiblemente basada en kernel diferencial) y 8 capas MLA, unidas mediante Attention Residuals, un mecanismo que el autor declara mejora la estabilidad del entrenamiento y reduce la pérdida de entropía cruzada con el mismo presupuesto de tokens. El modelo omite por completo codificación posicional explícita (NoPE), delegando la información de posición a las capas recurrentes KDA. Incorpora además una cabeza MTP de 250M parámetros para decodificación especulativa.

El entrenamiento se divide en tres fases: preentrenamiento con 5,26 billones de tokens y contexto de 4K; midtraining en tres etapas (151.030 millones de tokens a 4K, 150.860 millones a 64K y 100.120 millones a 256K, que es la etapa de este checkpoint); y SFT con 21.600 millones de tokens a 64K. Los datos de midtraining incluyen conjuntos en ruso y el foco se sitúa en matemáticas y tareas agénticas. El autor declara que todos los datos de entrenamiento son públicos y de licencias permisivas. Se emplea model souping con pesos EMA tras cada etapa para estabilizar los checkpoints. La variante Flash sustituye la atención MLA por Qwen Sparse Attention junto con sliding-window attention y attention sinks.

## Capacidades

- Generación de texto autoregresiva en inglés y ruso, con ventana nativa de 262.144 tokens.
- Razonamiento matemático reforzado por el énfasis del entrenamiento en matemáticas.
- Tareas agénticas y de múltiples pasos, según el foco declarado del midtraining.
- Recuperación en contexto largo: el autor reporta 100 % de recall en tareas NIAH de RULER con la combinación KDA + Attention Residuals.
- Decodificación especulativa mediante la cabeza MTP de 250M parámetros.
- Compatibilidad con vLLM (plugin incluido) y con transformers mediante `trust_remote_code=True`.
- No es un modelo instruct: es un checkpoint base de midtraining, sin alineación RLHF/DPO ni formato de chat declarado.

## Casos de uso

- Procesamiento de documentos extensos: análisis de contratos, informes o expedientes de hasta 256K tokens en una sola pasada, aprovechando la ventana nativa y el recall declarado en NIAH.
- Investigación en arquitecturas híbridas: el checkpoint permite reproducir y comparar capas KDA frente a MLA con las recetas de entrenamiento publicadas por el autor.
- Búsqueda y resumen sobre corpus largos en ruso e inglés: recuperación de información dispersa en textos de cientos de miles de tokens.
- Base para fine-tuning posterior: al ser un checkpoint de midtraining con licencia Apache 2.0, sirve como punto de partida para SFT propio en dominios específicos.
- Evaluación de decodificación especulativa: la cabeza MTP permite medir ganancias de throughput en pipelines de serving con vLLM.
- Serving de alto rendimiento en contexto largo: la variante Flash, con QSA y attention sinks, está orientada a cargas de trabajo de contexto largo con aceleración superior a 4x.
- Experimentación con modelos sin codificación posicional: útil para estudiar extrapolación de contexto más allá de los 256K tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor afirma en la model card que el modelo establece un nuevo estado del arte entre LLMs híbridos densos de 8B y reporta 100 % de recall en NIAH dentro de RULER, pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni comparativas numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16-17 GB solo para pesos (8,3B parámetros), más caché KV y activaciones; el repo ocupa 33,3 GB, lo que sugiere pesos en múltiples precisiones.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para contexto largo; una RTX 4090 de 24 GB puede alojar los pesos en bf16 pero queda muy justa para ventanas de 256K.
- En consumer GPU: viable en RTX 4090 (24 GB) con contextos moderados; en GPUs de 16 GB requeriría cuantización, no publicada en esta release.
- Despliegue: vLLM 0.34.0 con el plugin incluido (entorno Python 3.11.18) para serving nativo en GPU; transformers con `trust_remote_code=True` para uso de referencia, aunque el backend KDA en PyTorch puro es lento en prefills largos.
- Latencia y throughput: no disponibles; el autor solo declara una aceleración superior a 4x de la variante Flash frente a la atención densa en contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Viridian-1-8B-Midtrain-256K-Preview | 8,3B densos + MTP 250M | 256K (extensible a 1M) | Híbrida KDA + MLA, NoPE | Apache 2.0 | Checkpoint de midtraining, sin SFT |
| Qwen3-8B | 8,2B densos | 32K nativo (128K con YaRN) | Transformer denso con GQA | Apache 2.0 | Ampliamente soportado en vLLM y llama.cpp |
| Llama-3.1-8B | 8,0B densos | 128K | Transformer denso con GQA | Llama 3.1 Community | Ecosistema maduro de herramientas |
| Gemma-2-9B | 9,2B densos | 8K | Transformer denso con GQA y SWA | Gemma Terms | Contexto corto comparado con Viridian |

La ventaja diferencial de Viridian es la ventana nativa de 256K con arquitectura híbrida y licencia Apache 2.0; su desventaja frente a Qwen3-8B o Llama-3.1-8B es la madurez del ecosistema de serving y la ausencia de una versión instruct en esta release.

## Limitaciones y advertencias

- Es un checkpoint base de midtraining: no está alineado con RLHF/DPO ni tiene plantilla de chat, por lo que no debe usarse directamente como asistente conversacional.
- Solo cubre inglés y ruso; el rendimiento en castellano no está documentado.
- Riesgo de alucinación propio de un modelo base sin alineación; no se han publicado evaluaciones de seguridad ni de sesgos.
- El soporte de contexto largo depende del backend: el backend KDA de referencia en PyTorch es lento en prefills largos y el rendimiento real solo se obtiene con el plugin de vLLM.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de desplegarlo en producción.
- La release es una preview: el autor anuncia una versión completa con mayor presupuesto de preentrenamiento, alineación con RL agéntico y cuantizaciones, por lo que la API y los pesos pueden cambiar.
- Aunque la licencia es Apache 2.0, los datos de entrenamiento y las dependencias de código personalizado deben verificarse por separado para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Preview
- Checkpoint de preentrenamiento: https://huggingface.co/ai-forever/Viridian-1-8B-Pretrain-Preview
- Midtrain etapa 1 (4K): https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-4K-Preview
- Midtrain etapa 2 (64K): https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-64K-Preview
- Midtrain etapa 3 Flash (256K): https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Flash-Preview
- Checkpoint SFT: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT
- Checkpoint SFT Flash: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT-Flash
- Artículo en Habr (ruso): https://habr.com/ru/companies/sberbank/articles/1112484/
