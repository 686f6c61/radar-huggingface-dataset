# ai-forever/Viridian-1-8B-Preview-SFT

## Resumen

Viridian-1-8B-Preview-SFT es un modelo de lenguaje decoder-only híbrido desarrollado por ai-forever (Sberbank) y publicado en Hugging Face bajo licencia Apache 2.0. Combina 24 capas KDA (atención lineal) y 8 capas MLA (Multi-head Latent Attention) conectadas mediante Attention Residuals, con un total de 8.313.537.098 parámetros en el modelo principal y una cabeza MTP (multi-token prediction) de 250 millones de parámetros para decodificación especulativa.

El modelo prescinde por completo de codificaciones posicionales explícitas (NoPE) y ofrece una ventana de contexto nativa de 256K tokens, extensible hasta 1M con un recuerdo del 100 % en tareas NIAH de RULER. El checkpoint SFT que nos ocupa está configurado para 65.536 tokens de contexto (prompt más salida) y ha sido entrenado sobre 5,3 billones de tokens en preentrenamiento, 400.000 millones en midtraining y 21.600 millones en SFT, con foco en matemáticas y tareas agénticas, e incorporando ruso durante el midtraining.

Es relevante ahora porque propone una arquitectura híbrida que reduce el coste de inferencia en contextos largos (la variante Flash reporta más de 4× de aceleración con QSA, sliding-window attention y attention sinks) y porque el autor publica las recetas de entrenamiento, mezclas de datos y código de evaluación. Se trata de una versión preview: la release completa con mayor presupuesto de preentrenamiento, alineamiento RL agéntico y cuantizaciones está anunciada pero no disponible todavía.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only híbrida: 8 grupos intercalados con 24 capas KDA y 8 capas MLA, Attention Residuals, NoPE (sin codificación posicional) |
| Parámetros totales | 8.313.537.098 (modelo principal de 8B + cabeza MTP de 250M) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens en este checkpoint SFT; 256K nativos en la arquitectura KDA, extensibles a 1M |
| Tipos de cuantización | No disponible (la cuantización está anunciada para la release completa) |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, con custom_code; plugin de vLLM incluido) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido decoder-only organizado en ocho grupos intercalados que alternan 24 capas KDA (atención lineal) con 8 capas MLA (Multi-head Latent Attention), unidas mediante Attention Residuals. El modelo elimina explícitamente las codificaciones posicionales (NoPE), lo que junto con KDA y Attention Residuals permite alcanzar 256K de contexto nativo y 1M extendido con 100 % de recuerdo en NIAH de RULER. La cabeza MTP de 250M parámetros habilita decodificación especulativa. En la variante Flash, las capas MLA se adaptan con Qwen Sparse Attention (QSA), sliding-window attention (SWA) y attention sinks explícitos, con una aceleración superior a 4× en cargas de contexto largo.

El entrenamiento se reparte en tres fases: 5,26 billones de tokens de preentrenamiento con contexto de 4K; midtraining en tres etapas (151.030 millones a 4K, 150.860 millones a 64K y 100.120 millones a 256K, más una etapa Flash de 33.000/4.000 millones); y SFT con 21.600 millones de tokens y contexto de 64K. El foco está en matemáticas y tareas agénticas, y los datos en ruso se introducen en el midtraining. Todos los datos de entrenamiento son públicos y con licencias permisivas. Tras cada etapa se aplica model souping con pesos EMA para mejorar la estabilidad de los checkpoints y las métricas de evaluación.

## Capacidades

- Generación de texto conversacional con plantilla ChatML v5 (bundled `chat_template.jinja`), con opciones de razonamiento (`reasoning=True`) y de sistema de desarrollo.
- Razonamiento matemático reforzado por el foco del entrenamiento en matemáticas.
- Tareas agénticas y de múltiples pasos (el alineamiento RL agéntico está anunciado para la release completa).
- Procesamiento de contexto largo: 65.536 tokens en este checkpoint SFT, hasta 256K/1M en la arquitectura.
- Multilingüe limitado a inglés y ruso.
- Decodificación especulativa mediante cabeza MTP de 250M parámetros.
- Servido acelerado en vLLM mediante plugin incluido; ruta PyTorch KDA portátil para inferencia de referencia.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Atención al cliente en inglés y ruso: con 65.536 tokens de ventana en este checkpoint, el modelo puede mantener conversaciones multi-turno con historiales extensos y documentos adjuntos sin truncar el contexto.
- Análisis de documentos largos: informes, contratos o expedientes de decenas de miles de tokens procesados en una sola pasada gracias al contexto configurado de 64K (y 256K en la arquitectura subyacente).
- Asistentes de programación con razonamiento: el modo `reasoning` y el entrenamiento en matemáticas lo hacen adecuado para explicar algoritmos, depurar código y resolver problemas cuantitativos paso a paso.
- Agentes de múltiples pasos en entornos controlados: el foco agéntico del SFT permite encadenar subtareas y mantener estado en contextos largos; conviene validar el comportamiento antes de producción porque el alineamiento RL agéntico aún no está incluido.
- Generación aumentada por recuperación (RAG) sobre corpus extensos: la ventana de 64K permite inyectar muchos fragmentos recuperados, y la decodificación especulativa con la cabeza MTP reduce la latencia de generación.
- Evaluación e investigación de arquitecturas híbridas: al publicarse recetas de entrenamiento, mezclas de datos y código de evaluación, el modelo sirve como referencia reproducible para estudiar KDA, MLA y Attention Residuals.
- Despliegue en vLLM para cargas de contexto largo: el plugin incluido y la variante Flash (más de 4× de aceleración con QSA y SWA) lo orientan a servicios con prompts muy largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card afirma que el modelo establece un nuevo estado del arte entre LLMs híbridos densos de 8B y que compite con modelos más costosos, y menciona 100 % de recuerdo en NIAH de RULER con contexto de 256K, pero no incluye tablas numéricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 16,6 GB solo para pesos (8,31B parámetros × 2 bytes), más overhead de KV cache y activaciones; el repositorio ocupa 33,3 GB porque incluye múltiples artefactos.
- GPU recomendadas: NVIDIA con soporte de bfloat16; para contexto de 64K se recomienda A100 80GB o H100, y para 256K/1M se necesita memoria adicional para la caché de atención.
- Compatibilidad con GPU de consumo: en bfloat16 no cabe en tarjetas de 16 GB; en tarjetas de 24 GB (RTX 3090/4090) sería ajustado incluso sin cuantización oficial, que no está disponible en esta preview.
- Opciones de despliegue: vLLM 0.34.0 con el plugin incluido (recomendado para contexto largo acelerado) y Transformers con `trust_remote_code=True` (ruta PyTorch KDA portátil, solo para inferencia de referencia).
- Latencia y throughput: no disponibles. La model card solo indica una aceleración superior a 4× en la variante Flash para cargas de contexto largo y recomienda vLLM para servido acelerado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo se sitúa en la categoría de LLMs densos de ~8B con contexto largo, donde los competidores habituales son modelos de 7-9B con ventanas de 32K-128K; sin embargo, no hay cifras verificables en la información disponible para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es una versión preview: el autor anuncia una release completa con mayor presupuesto de preentrenamiento, alineamiento RL agéntico y cuantizaciones; el comportamiento puede cambiar entre checkpoints.
- Solo soporta inglés y ruso; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- El alineamiento RL agéntico no está incluido en esta preview, por lo que el uso en agentes autónomos en producción requiere validación adicional.
- La ruta PyTorch KDA es solo de referencia; para producción se recomienda vLLM, lo que añade dependencia de una versión concreta (0.34.0) y de un entorno Python 3.11.18.
- Requiere `trust_remote_code=True` y código personalizado (`custom_code`), con la superficie de confianza que ello implica.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos de los datasets de entrenamiento citados por el autor.
- No hay cuantizaciones oficiales disponibles, lo que limita el despliegue en hardware de consumo.
- La ventana efectiva de este checkpoint SFT es de 65.536 tokens, no de 256K; para contexto mayor hay que usar los checkpoints Midtrain o la variante Flash.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT
- Checkpoint base de la familia: https://huggingface.co/ai-forever/Viridian-1-8B-Preview
- Pretrain: https://huggingface.co/ai-forever/Viridian-1-8B-Pretrain-Preview
- Midtrain 4K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-4K-Preview
- Midtrain 64K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-64K-Preview
- Midtrain 256K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Preview
- Midtrain 256K Flash: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Flash-Preview
- SFT Flash: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT-Flash
- Artículo en Habr (ruso): https://habr.com/ru/companies/sberbank/articles/1112484/
