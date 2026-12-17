# artificiallouis/SYNTHSCAN-NO-v1.5

## Resumen

SYNTHSCAN-NO-v1.5 es un modelo de clasificación de texto desarrollado por el usuario artificiallouis, diseñado para la detección de texto generado por IA en noruego (bokmål y nynorsk). Se trata de un fine-tuning sobre el encoder multilingüe FacebookAI/xlm-roberta-large, según indican las etiquetas del repositorio, con intfloat/multilingual-e5-large mencionado también como modelo base en la información disponible.

El modelo resuelve un problema concreto y de creciente relevancia: distinguir contenido sintético de contenido humano en lenguas nórdicas, un ámbito históricamente desatendido por los detectores entrenados principalmente en inglés. Su pipeline declarado es text-classification, con salida binaria o probabilística orientada a la detección de texto de IA.

El repositorio ocupa 0,2 GB, tiene acceso restringido (gated) y su licencia es "synthscan-research", de tipo research-only. No consta información sobre el conjunto de datos de entrenamiento, el número de parámetros exacto ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de FacebookAI/xlm-roberta-large) |
| Parametros totales | No disponible (el modelo base xlm-roberta-large tiene ~560M; no confirmado para este checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors; cuantizaciones no publicadas) |
| Idiomas soportados | Noruego bokmål (nb) y nynorsk (nn) |
| Licencia | synthscan-research (licencia de investigación; acceso restringido en Hugging Face) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo se construye sobre FacebookAI/xlm-roberta-large, un encoder transformer de tipo RoBERTa multilingüe con ~560M de parámetros y tokenizador SentencePiece compartido entre más de 100 idiomas. La tarea es clasificación de texto (text-classification), lo que implica una cabeza de clasificación sobre la representación del token [CLS] o equivalente.

La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como DPO o RLHF (poco habituales en clasificadores encoder). Tampoco se documenta ninguna innovación técnica específica más allá del propio fine-tuning. La mención de intfloat/multilingual-e5-large como modelo base adicional sugiere que el pipeline podría combinar representaciones de ambos encoders, pero este extremo no está confirmado en la información disponible.

## Capacidades

- Clasificación de texto binaria o probabilística orientada a detectar texto generado por IA.
- Soporte específico para noruego bokmål y nynorsk, dos variantes estándar del noruego.
- Hereda del encoder xlm-roberta-large la capacidad de procesar texto multilingüe, aunque el fine-tuning está orientado a las lenguas nórdicas declaradas.
- No consta soporte de tool calling, function calling ni capacidades de agente.
- No consta modo de razonamiento (thinking) ni capacidades multimodales (visión, audio).
- No es un modelo generativo: no produce texto, solo etiquetas o puntuaciones de clasificación.

## Casos de uso

- Moderación de contenido en plataformas editoriales noruegas: el modelo puede puntuar artículos, comentarios o reseñas y marcar aquellos con alta probabilidad de ser generados por IA, ayudando a los equipos de moderación a priorizar revisiones humanas.
- Verificación en medios de comunicación: redacciones que reciben comunicados o textos de colaboradores pueden usar el clasificador como primera barrera para detectar contenido sintético antes de publicarlo.
- Filtrado en plataformas educativas: universidades y centros de formación noruegos pueden integrar el modelo en flujos de corrección para señalar trabajos sospechosos de generación automática, siempre como señal complementaria a la revisión humana.
- Investigación en detección de IA para lenguas de bajos recursos: el modelo sirve como baseline reproducible para estudios académicos sobre detección de texto sintético en noruego, un campo con pocos recursos públicos.
- Auditoría de datasets: equipos que construyen corpus noruegos pueden usar el clasificador para limpiar colecciones y eliminar muestras generadas sintéticamente antes de entrenar otros modelos.
- Monitorización de foros y redes sociales: comunidades online noruegas pueden desplegar el modelo para detectar campañas de spam o astroturfing generadas con LLM, aprovechando su especialización en las dos variantes del noruego.
- Control de calidad en pipelines de datos: empresas que generan contenido sintético en noruego para aumentación de datos pueden validar que sus propios generadores producen texto detectable o, inversamente, calibrar la dificultad de detección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,2 GB en disco; con pesos en fp32 y el encoder xlm-roberta-large (~560M parámetros) se estiman entre 2 y 3 GB de VRAM en fp32, y en torno a 1-1,5 GB en fp16/bf16. No hay datos oficiales de cuantización.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo con holgura. El modelo es pequeño para el estándar de LLM.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1660 en adelante, RTX 20/30/40, incluso en CPU con latencia aceptable para lotes pequeños).
- Opciones de despliegue: al ser un clasificador basado en transformers, puede servirse con Hugging Face Transformers, Text Embeddings Inference (TEI), o exportarse a ONNX para inferencia optimizada. No aplica vLLM ni llama.cpp en su forma habitual, aunque podría convertirse a GGUF para entornos embebidos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en la práctica, un encoder de ~560M procesa decenas de documentos por segundo en una GPU consumer con batch moderado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYNTHSCAN-NO-v1.5 | No disponible (~560M base) | No disponible | nb, nn | synthscan-research (research) | Gated en HF |
| XLM-RoBERTa-large (base) | ~560M | 512 tokens | >100 idiomas | MIT | Abierto |
| Multilingual-E5-large | ~560M | 512 tokens | >100 idiomas | MIT | Abierto |
| Detectores de IA en inglés (p. ej. basados en RoBERTa) | ~125M-560M | 512 tokens | Inglés | Variables | Abiertos |

La comparativa es aproximada: no se dispone de datos de rendimiento del modelo frente a alternativas. La principal diferencia frente a los detectores genéricos es su especialización en noruego (nb/nn) y su licencia restrictiva de investigación, que lo aleja de los encoders base abiertos con licencia MIT.

## Limitaciones y advertencias

- Licencia "synthscan-research": restringe el uso a investigación; no se autoriza uso comercial sin permiso explícito del autor.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos, lo que limita su adopción automática en pipelines.
- Sesgos conocidos: no disponibles en la información proporcionada; los detectores de texto IA suelen presentar sesgos hacia estilos de escritura formales y pueden confundir texto humano muy pulido con texto sintético.
- Riesgo de alucinación: no aplica directamente al ser un clasificador, pero sí existe riesgo de falsos positivos y falsos negativos en la detección, con implicaciones éticas si se usa para acusar a personas de usar IA.
- Limitaciones de idioma: solo cubre noruego bokmål y nynorsk; su rendimiento en otros idiomas escandinavos o en dialectos no está documentado.
- Limitaciones de contexto: no se especifica la longitud máxima de entrada; al heredar de xlm-roberta-large, es previsible un límite de 512 tokens, insuficiente para documentos largos sin troceado.
- Caveat para producción: al ser un modelo de investigación con 0 descargas y 0 likes, no hay evidencia pública de validación externa; se recomienda evaluarlo en un conjunto propio antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v1.5
- Modelo base FacebookAI/xlm-roberta-large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo base intfloat/multilingual-e5-large: https://huggingface.co/intfloat/multilingual-e5-large
