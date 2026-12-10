# ltg/norbert4-xlarge

## Resumen

NorBERT 4 xlarge es un modelo de lenguaje noruego desarrollado por el grupo Language Technology Group (LTG) de la Universidad de Oslo, liderado por David Samuel. Es la cuarta generación de la familia NorBERT y su principal innovación es que unifica en un mismo checkpoint las capacidades de un encoder bidireccional tipo BERT y de un decoder unidireccional tipo GPT, lo que permite usarlo tanto para tareas de comprensión (masked language modeling, clasificación, NER, QA) como para generación de texto autorregresiva. Con 987 millones de parámetros, es el mayor de los cinco tamaños de la familia NorBERT 4.

El modelo se ha entrenado desde cero sobre 600.000 millones de tokens en noruego bokmål, nynorsk y sami septentrional, empleando los corpus HPLT 2.0, FineWeb2 y Mímir Core. Está diseñado específicamente para codificar textos largos: fue entrenado con secuencias de 16.384 tokens y utiliza atención de ventana deslizante, lo que le permite generalizar a contextos aún mayores. Incorpora FlashAttention 2 con unpadding para reducir el coste de memoria y aumentar el throughput.

Su relevancia actual radica en que cubre un hueco importante: los modelos abiertos de gran tamaño rara vez ofrecen cobertura de calidad para lenguas nórdicas minoritarias como el sami septentrional, y casi nunca combinan encoder y decoder en un único checkpoint con licencia Apache 2.0. Esto lo hace atractivo tanto para investigación en lingüística computacional como para despliegues en producción con requisitos de soberanía lingüística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-BERT (encoder bidireccional y decoder unidireccional en un mismo checkpoint), con atención de ventana deslizante y FlashAttention 2 |
| Parametros totales | 987 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | entrenado con 16.384 tokens; la ventana deslizante permite generalizar a secuencias mayores |
| Tipos de cuantizacion | no disponible (no se documentan en la model card; al ser un modelo PyTorch con código custom, la cuantización dependería de herramientas externas) |
| Idiomas soportados | noruego bokmål (nb), noruego nynorsk (nn), sami septentrional (se), noruego genérico (no) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (safetensors/bin según repo); requiere `trust_remote_code=True` por el wrapper `modeling_gptbert.py` |

## Arquitectura y entrenamiento

NorBERT 4 xlarge emplea una arquitectura denominada GPT-BERT, descrita en el artículo "GPT or BERT: why not both?" (Charpentier y Samuel, BabyLM Challenge 2024). La idea central es entrenar un único transformer que pueda operar en dos modos: como encoder bidireccional con objetivos de masked language modeling y como decoder causal con objetivos autorregresivos. Esto se consigue mediante máscaras de atención configurables y un diseño de entrenamiento mixto, de modo que el mismo conjunto de pesos sirve para `AutoModelForMaskedLM` y `AutoModelForCausalLM`.

El entrenamiento se realizó desde cero sobre 600.000 millones de tokens procedentes de HPLT 2.0, FineWeb2 y Mímir Core, con textos de hasta 16.384 tokens. La atención de ventana deslizante junto con FlashAttention 2 y unpadding reduce el coste cuadrático habitual y permite procesar secuencias largas con un uso de memoria contenido. La model card menciona que la calidad del corpus y el ajuste fino de hiperparámetros mejoran el rendimiento respecto a NorBERT 3, pero no detalla si se aplicaron fases de RLHF o DPO; al tratarse de un modelo base, lo habitual es que no las incluya.

## Capacidades

- Enmascarado y predicción de tokens (masked language modeling) en modo encoder bidireccional.
- Generación de texto autorregresiva en modo decoder causal, incluyendo tareas de traducción zero-shot con plantillas de prompt.
- Codificación de textos largos de hasta 16.384 tokens, con capacidad de generalizar a secuencias superiores gracias a la ventana deslizante.
- Clases de Hugging Face implementadas: `AutoModel`, `AutoModelForMaskedLM`, `AutoModelForCausalLM`, `AutoModelForSequenceClassification`, `AutoModelForTokenClassification`, `AutoModelForQuestionAnswering` y `AutoModelForMultipleChoice`.
- Soporte multilingüe limitado a las lenguas nórdicas cubiertas: bokmål, nynorsk y sami septentrional.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.
- No se documenta un tokenizador específico para código o matemáticas; el foco es texto natural nórdico.

## Casos de uso

- Clasificación de documentos en noruego: usar `AutoModelForSequenceClassification` para etiquetar noticias, informes o tickets con categorías predefinidas, aprovechando el contexto largo para documentos completos sin truncar.
- Reconocimiento de entidades nombradas (NER): con `AutoModelForTokenClassification`, extraer nombres de personas, organizaciones y lugares en corpus administrativos o periodísticos en bokmål y nynorsk.
- Respuesta a preguntas extractiva: con `AutoModelForQuestionAnswering`, construir sistemas de QA sobre normativa o documentación pública noruega, donde el contexto de 16.384 tokens permite incluir secciones extensas.
- Traducción zero-shot entre inglés y noruego: la model card incluye un ejemplo de plantilla de prompt para traducción; útil para prototipos o para lenguas con pocos recursos como el sami septentrional.
- Completado de texto y asistencia de redacción: en modo decoder, generar continuaciones o rellenar huecos en textos administrativos y educativos en noruego.
- Investigación en lingüística computacional: al ser un modelo entrenado desde cero con licencia Apache 2.0 y con arquitectura GPT-BERT, sirve como base para estudiar transferencia entre objetivos bidireccionales y causales en lenguas de bajos recursos.
- Búsqueda semántica y recuperación: usar las representaciones del encoder para indexar y recuperar documentos largos en noruego, con la ventaja de procesar pasajes de hasta 16.384 tokens en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una imagen (`model_performance.png`) que sugiere una comparativa de rendimiento frente a NorBERT 3, pero no se proporcionan cifras numéricas en el texto. Tampoco se ofrecen resultados de NorBench ni de tareas estándar como MMLU o HumanEval para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 2 GB solo para los pesos (987 M de parámetros), más overhead de activaciones que crece con la longitud de secuencia; para contextos de 16.384 tokens se recomienda al menos 16-24 GB.
- En FP32, los pesos ocupan unos 4 GB; en cuantización de 8 bits o 4 bits (si se aplica con herramientas externas) podría reducirse a 1-2 GB, aunque no se documenta soporte oficial.
- GPU recomendadas: A100 (40/80 GB) o H100 para entrenamiento y para inferencia con contextos máximos; RTX 4090 (24 GB) o RTX A6000 (48 GB) son viables para inferencia con secuencias largas.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) para secuencias moderadas; en GPUs de 8-12 GB solo con secuencias cortas o cuantización.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el wrapper `modeling_gptbert.py`); se recomienda instalar FlashAttention 2 y aplicar `torch.compile`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el código custom puede complicar su integración en estos motores.
- Latencia y throughput estimados: no disponibles; la model card solo indica que FlashAttention 2 y `torch.compile` mejoran la eficiencia, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| NorBERT 4 xlarge | 987 M | 16.384 tokens (extensible) | nb, nn, se | Apache 2.0 | Encoder y decoder en un mismo checkpoint |
| NorBERT 4 large | 360 M | 16.384 tokens (extensible) | nb, nn, se | Apache 2.0 | Misma familia, menor tamaño y coste |
| NorBERT 4 base | 149 M | 16.384 tokens (extensible) | nb, nn, se | Apache 2.0 | Versión ligera para despliegues con pocos recursos |
| NorBERT 3 (generación anterior) | no disponible en la información | no disponible | noruego | no disponible en la información | Referencia de comparación citada por el autor |

No se dispone de datos de benchmarks que permitan comparar rendimiento numérico con NorBERT 3 ni con modelos noruegos de otros autores (por ejemplo, NB-BERT de la Biblioteca Nacional de Noruega), por lo que la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo base: no está ajustado para instrucciones ni para diálogo; su uso directo en tareas conversacionales requiere fine-tuning.
- Cobertura lingüística limitada a noruego (bokmål y nynorsk) y sami septentrional; no se garantiza un rendimiento aceptable en sueco, danés, finés u otras lenguas.
- Riesgo de alucinación en modo decoder: al ser un modelo entrenado desde cero y de tamaño medio, la generación libre puede producir contenido factualmente incorrecto.
- Sesgos: los corpus HPLT 2.0 y FineWeb2 son rastreos web, por lo que pueden arrastrar sesgos de género, geográficos y culturales presentes en internet; la model card no documenta auditorías de sesgo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar `modeling_gptbert.py` antes de desplegarlo en producción.
- Compatibilidad limitada con motores de inferencia estándar (vLLM, TGI, llama.cpp) debido al código custom; esto puede complicar el escalado.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero no hay garantías de soporte ni mantenimiento por parte del autor.
- No se documentan políticas de filtrado de contenido ni salvaguardas; en producción habrá que añadir capas propias de moderación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ltg/norbert4-xlarge
- Familia NorBERT 4 xsmall (17M): https://huggingface.co/ltg/norbert4-xsmall
- Familia NorBERT 4 small (40M): https://huggingface.co/ltg/norbert4-small
- Familia NorBERT 4 base (149M): https://huggingface.co/ltg/norbert4-base
- Familia NorBERT 4 large (360M): https://huggingface.co/ltg/norbert4-large
- Artículo "GPT or BERT: why not both?" (BabyLM Challenge 2024): https://aclanthology.org/2024.conll-babylm.24/
- Artículo NorBench (NoDaLiDa 2023): https://aclanthology.org/2023.nodalida-1.61/
- Contacto del autor: davisamu@uio.no
