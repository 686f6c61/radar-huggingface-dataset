# artificiallouis/SYNTHSCAN-NO-v4.4-Mini

## Resumen

SYNTHSCAN-NO-v4.4-Mini es un modelo de clasificación de texto orientado a la detección de contenido generado por IA en noruego (bokmål y nynorsk). Lo publica el usuario `artificiallouis` en Hugging Face y se enmarca en la serie SYNTHSCAN, un proyecto de investigación con fines de detección de texto sintético. Se trata de un fine-tuning de `FacebookAI/xlm-roberta-large`, un transformer encoder multilingüe, por lo que hereda su arquitectura y su tamaño de 560 millones de parámetros.

El modelo resuelve un problema concreto: distinguir texto humano de texto producido por modelos de lenguaje en las dos variantes estándar del noruego, un idioma con relativamente pocos recursos respecto al inglés. El repositorio ocupa 1,6 GB e incluye pesos en formato safetensors con soporte para MLX (el framework de Apple para ejecución en silicio de Apple), además de las dependencias de PyTorch habituales.

Su relevancia es hoy principalmente investigadora y de nicho: cuenta con cero descargas y cero likes en el momento de la consulta, está sujeto a licencia `synthscan-research` y tiene acceso restringido (gated), lo que obliga a aceptar condiciones antes de descargarlo. No está pensado como un servicio general de generación ni como clasificador de producción sin evaluación previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large, fine-tuning para clasificación) |
| Parámetros totales | ~560 millones (heredados de `FacebookAI/xlm-roberta-large`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible; el repo se distribuye en safetensors (1,6 GB) y con soporte MLX |
| Idiomas soportados | Noruego bokmål (`nb`) y nynorsk (`nn`) |
| Licencia | `synthscan-research` (licencia personalizada de investigación) |
| Formato de pesos | safetensors; formato MLX para Apple Silicon |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-large`, un transformer encoder de 24 capas con atención bidireccional, y se ha afinado como clasificador de texto (pipeline `text-classification`). La consecuencia práctica es que no genera texto: produce una puntuación o etiqueta por secuencia de entrada. Al ser un encoder bidireccional, no dispone de ventana de generación autoregresiva ni de mecanismo de decodificación especulativa; la longitud máxima útil depende de la configuración de tokenización del fine-tuning, que no se detalla en la información disponible.

El dataset base declarado en los tags es `HuggingFaceFW/fineweb-2`, un corpus web multilingüe de grandes dimensiones. No se han publicado en la información disponible el número exacto de tokens de entrenamiento, la composición del conjunto (proporción de texto humano frente a sintético), los generadores usados para producir las muestras sintéticas, ni si hubo ajuste con RLHF o DPO. Tampoco consta información sobre decodificación especulativa ni técnicas de atención lineal. El registro de metadatos indica creación y actualización el mismo día (2026-12-26), lo que sugiere una publicación reciente y sin validación externa documentada.

## Capacidades

- Clasificación de texto en noruego bokmål y nynorsk, orientada a discriminar texto generado por IA de texto humano.
- Salida de tipo clasificación por secuencia (no generación de texto).
- Ejecución en Apple Silicon mediante la librería MLX, además del soporte estándar de PyTorch/safetensors.
- Uso como componente de filtrado en corpus de investigación.
- No dispone de tool calling ni function calling: es un encoder de clasificación, no un modelo conversacional.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada a las dos variantes del noruego declaradas en los tags.

## Casos de uso

- Filtrado de corpus para investigación lingüística: antes de entrenar modelos de noruego o de analizar corpus web, pasar los documentos por el clasificador para descartar muestras presumiblemente sintéticas y estimar la proporción de texto generado por IA en una colección.
- Auditoría de conjuntos de datos públicos en noruego: aplicar el modelo a subconjuntos de `fineweb-2` o a corpus propios para detectar contaminación por contenido sintético y decidir si se excluyen del entrenamiento.
- Análisis de opinión y contenido generado en medios digitales noruegos: revisar artículos o comentarios para señalar candidatos a redacción automática antes de una revisión editorial humana.
- Control de integridad en trabajos académicos en noruego: usar la puntuación del clasificador como señal preliminar en herramientas de revisión de textos, siempre con verificación humana posterior.
- Evaluación de la calidad de generadores noruegos: usar el detector para medir de forma indirecta si un modelo de lenguaje genera texto que se distingue del humano en `nb` y `nn`.
- Investigación en detección de texto generado en idiomas de bajos recursos: comparar el comportamiento de un detector específico para noruego con detectores multilingües generalistas.
- Prototipado en Mac con MLX: integración en scripts locales de investigación en equipos Apple Silicon sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño de pesos en disco: 1,6 GB (safetensors, precisión estándar de XLM-RoBERTa large); en fp16/bf16 el consumo ronda los 1,1 GB de memoria.
- VRAM estimada para inferencia en fp16: entre 1,2 y 2 GB, según el tamaño del lote y la longitud de secuencia; en fp32, alrededor de 2,5 GB.
- GPU recomendadas: cualquier GPU con más de 4 GB de VRAM para lotes pequeños; A100 o H100 apenas aportan ventaja visible por el reducido tamaño del modelo.
- Cabe sin problema en GPU de consumo: RTX 3060, 4060, 4070, 4090 y GPUs integradas de Apple Silicon, donde MLX permite ejecución nativa.
- Opciones de despliegue: PyTorch/Transformers con `AutoModelForSequenceClassification`; MLX para Mac; exportación a ONNX o cuantización a int8 para despliegues ligeros.
- Latencia y throughput: no disponibles en la información proporcionada; con un encoder de 560 millones de parámetros y secuencias de 512 tokens, el coste por documento suele ser de decenas de milisegundos en GPU de gama media, aunque no hay medición oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SYNTHSCAN-NO-v4.4-Mini | Clasificador encoder (fine-tune XLM-R large) | ~560 M | No disponible | nb, nn | synthscan-research | Gated en HF |
| XLM-RoBERTa-large (base) | Encoder multilingüe | ~560 M | 512 tokens | 100 idiomas | MIT (en HF) | Abierto |
| Detectores de texto generado multilingües (p. ej. variantes type de OpenAI detector o RoFT) | Clasificadores encoder | ≤355 M (RoBERTa base) | 512 tokens | Principalmente inglés | MIT en la mayoría | Abiertos |
| Detectores de texto IA para idiomas nórdicos | No disponible | No disponible | No disponible | da, sv, no | No disponible | No disponible |

La comparación directa con detectores específicos de noruego no está documentada en la información disponible; la fila correspondiente se incluye a modo de referencia y no aporta valores.

## Limitaciones y advertencias

- Licencia `synthscan-research`: no permite uso comercial sin autorización expresa; en producción comercial no debe emplearse sin revisar el texto de la licencia.
- Acceso restringido (gated): la descarga exige aceptar condiciones en Hugging Face; no es un modelo de uso inmediato.
- Cobertura de idioma estrecha: solo bokmål y nynorsk; los resultados fuera de esos idiomas no tienen garantía.
- Riesgo de falsos positivos y falsos negativos: no hay matriz de confusión ni métricas publicadas (AUC, precisión, recall), por lo que no se puede cuantificar su fiabilidad.
- Sensibilidad probable a la longitud de la entrada y al dominio del texto: sin documentación sobre datos de entrenamiento, el comportamiento fuera del corpus de ajuste (`fineweb-2`) es incierto.
- Sesgos no evaluados: al derivar de un corpus web, puede heredar sesgos de dominio y de registro lingüístico.
- Riesgo de alucinación: no aplica a este tipo de modelo (clasificación), pero sí puede producir etiquetas erróneas con seguridad aparente si la puntuación es mal calibrada.
- Uso en producción: no debe usarse como único mecanismo de decisión en contextos sensibles (académicos, legales o editoriales) sin validación humana.
- Estado incipiente: 0 descargas, 0 likes y creación/actualización el mismo día; no existe validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v4.4-Mini
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Dataset declarado: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Paper de XLM-RoBERTa: https://arxiv.org/abs/1911.02116
