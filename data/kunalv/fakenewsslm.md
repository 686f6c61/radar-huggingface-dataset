# Kunalv/FakeNewsSLM

## Resumen

FakeNewsSLM es un modelo de clasificación de texto desarrollado por el usuario Kunalv, construido mediante fine-tuning de FacebookAI/roberta-base. Su propósito es detectar noticias falsas a partir de patrones estilísticos: gramática poco profesional, lenguaje emocional sensacionalista y el tono característico de blogs de internet airados. No verifica hechos, sino que clasifica el estilo de escritura.

El modelo tiene 124.647.170 parámetros (arquitectura RoBERTa base) y una ventana de contexto de 512 tokens, suficiente para procesar artículos completos y detectar indicadores ocultos en el cuerpo del texto. Se entrenó durante dos épocas sobre el dataset ISOT Fake News en dos GPUs NVIDIA T4, con un preprocesado que elimina prefijos de agencia como "Reuters" para forzar el aprendizaje de patrones lingüísticos genuinos en lugar de memorizar editores.

Es relevante como ejemplo de clasificador ligero y desplegable en hardware modesto para pipelines de moderación de contenido, aunque su validación sobre el propio dataset de entrenamiento (100 % de accuracy en 4.000 artículos no vistos del mismo corpus) limita la interpretación de ese resultado como capacidad de generalización real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base) |
| Parametros totales | 124.647.170 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 según repo) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de roberta-base, un transformer encoder con 12 capas, atención completa y 125 M de parámetros aproximados. La tarea es clasificación binaria de secuencias (text-classification) con cabecera de clasificación sobre el token de inicio. La tokenización utiliza el tokenizador BPE de RoBERTa con longitud máxima de 512 tokens.

El entrenamiento se realizó sobre el dataset ISOT Fake News, con preprocesado mediante expresiones regulares para eliminar prefijos de editoriales como "Reuters". Se ejecutaron exactamente 2 épocas en dos NVIDIA T4. No se documenta uso de RLHF, DPO ni técnicas de alineación; es un fine-tuning supervisado estándar. No se especifica el número total de tokens de entrenamiento ni la composición exacta del split.

## Capacidades

- Clasificación binaria de texto periodístico en noticias reales frente a fabricadas, basada en estilo y tono.
- Detección de lenguaje emocional sensacionalista y gramática poco profesional.
- Procesamiento de artículos completos de hasta 512 tokens, lo que permite analizar el cuerpo del texto y no solo el titular.
- Integración directa en pipelines de Hugging Face mediante `pipeline("text-classification")`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Moderación de contenido en foros y redes: el clasificador puede puntuar automáticamente publicaciones con tono sensacionalista para revisión humana, aprovechando su ventana de 512 tokens para evaluar el texto completo.
- Triaje en redacciones periodísticas: integrado en el CMS, marca artículos sospechosos antes de publicación y los deriva a un editor, dado su bajo coste computacional (125 M de parámetros).
- Filtrado previo en agregadores de noticias: descarta candidatos con estilo de blog airado antes de pasarlos a verificadores humanos o a sistemas RAG más costosos.
- Investigación académica sobre detección estilística: sirve como baseline reproducible de RoBERTa fine-tuned sobre ISOT para comparar con enfoques basados en hechos.
- Etiquetado asistido de datasets: preanota grandes volúmenes de texto en inglés para acelerar la construcción de corpus de desinformación, con revisión posterior.
- Despliegue en edge o CPU: al ser un encoder de 125 M, puede ejecutarse en CPU con latencias de decenas de milisegundos por muestra, adecuado para servicios de bajo presupuesto.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 100 % | 4.000+ artículos de validación del dataset ISOT |

No se han publicado resultados en benchmarks estándar externos (MMLU, GLUE, etc.) en la información disponible. El 100 % de accuracy corresponde a un conjunto aislado pero procedente del mismo corpus ISOT, por lo que no debe interpretarse como generalización a dominios externos.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (125 M de parámetros); aproximadamente 250-500 MB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB, incluidas NVIDIA T4, RTX 3060, RTX 4090; también funciona en CPU.
- Cabe holgadamente en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: transformers pipeline, Text Generation Inference no aplica (es encoder), ONNX Runtime, TorchScript, FastAPI con transformers, o exportación a GGUF no documentada.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño, se esperan latencias de decenas de milisegundos por muestra en GPU y de decenas a cientos de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kunalv/FakeNewsSLM | 124,6 M | 512 | Clasificación de noticias falsas (estilo) | Apache-2.0 | Hugging Face |
| FacebookAI/roberta-base | 125 M | 512 | Modelo base general (MLM) | MIT | Hugging Face |
| Modelos de detección de desinformación basados en BERT | ~110 M | 512 | Clasificación binaria | variable | variable |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgo de dataset: entrenado exclusivamente sobre ISOT, aprende correlaciones estilísticas de ese corpus; puede no generalizar a otras fuentes o idiomas.
- No verifica hechos: no dispone de base de datos en tiempo real ni capacidad de contraste factual; una noticia falsa redactada con gramática periodística profesional probablemente se clasifique como real.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos por sobreajuste al estilo del corpus.
- Solo inglés: sin soporte multilingüe documentado.
- El 100 % de accuracy reportado procede de un subconjunto del mismo dataset de entrenamiento, por lo que sobreestima el rendimiento en producción.
- Licencia Apache-2.0 permite uso comercial, pero el autor recomienda explícitamente usar el modelo como herramienta asistiva para moderadores humanos y no como decisor automático.
- No apto para sátira matizada ni desinformación sofisticada; el propio autor lo señala como fuera de alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kunalv/FakeNewsSLM
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset ISOT Fake News: no disponible enlace directo en la información proporcionada
- Paper de RoBERTa: no disponible enlace directo en la información proporcionada
