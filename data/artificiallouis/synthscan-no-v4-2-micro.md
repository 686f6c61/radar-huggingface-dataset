# artificiallouis/SYNTHSCAN-NO-v4.2-Micro

## Resumen

SYNTHSCAN-NO-v4.2-Micro es un modelo de clasificación de texto especializado en detección de texto generado por IA, desarrollado por artificiallouis. Está construido como un fine-tuning de FacebookAI/xlm-roberta-large, lo que le proporciona una arquitectura transformer encoder con unos 560 millones de parámetros, orientada a tareas de clasificación binaria o multiclase sobre fragmentos de texto.

El modelo se distribuye bajo la biblioteca MLX (Apple Machine Learning framework), lo que indica que está pensado para ejecutarse de forma eficiente en hardware de Apple Silicon (chips M1, M2, M3, M4). Su etiqueta de "flagship" y su versión "v4.2" sugieren que forma parte de una familia iterativa de modelos SYNTHSCAN, aunque no se dispone de documentación pública sobre las versiones anteriores.

Su relevancia radica en el creciente interés por herramientas de detección de contenido sintético en entornos educativos, editoriales y de moderación de plataformas. El acceso está restringido (gated), por lo que requiere aceptar condiciones de uso antes de la descarga.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) |
| Parámetros totales | Aproximadamente 560 millones (derivado de xlm-roberta-large) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (formato MLX y safetensors; posibles cuantizaciones MLX no documentadas) |
| Idiomas soportados | Noruego Bokmål (nb), Noruego Nynorsk (nn) |
| Licencia | synthscan-research (licencia personalizada, acceso restringido) |
| Formato de pesos | Safetensors, MLX, PyTorch |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura XLM-RoBERTa large de Facebook AI: un transformer encoder de 24 capas, 16 cabezas de atención y dimensión de embedding de 1024, con aproximadamente 560 millones de parámetros. XLM-RoBERTa está preentrenado de forma multilingüe sobre datos de CommonCrawl en 100 idiomas, aunque este fine-tuning se ha especializado específicamente en noruego (nb y nn).

No se dispone de información pública sobre el proceso de entrenamiento específico: no se documentan el número de tokens de fine-tuning, la composición del dataset, el uso de técnicas de RLHF/DPO (poco habituales en clasificación) ni innovaciones técnicas concretas. La etiqueta "synthscan" y "ai-text-detection" confirman que la tarea es la detección de texto generado artificialmente, probablemente mediante clasificación supervisada sobre pares de textos humanos y sintéticos.

## Capacidades

- Clasificación de texto para detección de contenido generado por IA.
- Soporte específico para noruego bokmål (nb) y nynorsk (nn).
- Inferencia optimizada para Apple Silicon mediante MLX.
- No se documentan capacidades de generación de texto, razonamiento, código ni matemáticas (es un modelo discriminativo, no generativo).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni thinking mode.

## Casos de uso

- Detección de ensayos generados por IA en entornos educativos noruegos: el modelo clasifica fragmentos de texto en bokmål o nynorsk para señalar posible contenido sintético, útil en plataformas de evaluación académica.
- Moderación de contenido en plataformas editoriales: permite filtrar artículos o contribuciones de usuarios que puedan haber sido generados automáticamente, integrándose en pipelines de revisión previa a publicación.
- Verificación de reseñas y opiniones en comercio electrónico: se usaría para puntuar reseñas en noruego y priorizar aquellas con alta probabilidad de ser sintéticas para revisión humana.
- Análisis forense de documentos en investigación periodística: clasifica corpus de textos en noruego para identificar patrones de generación automática en fuentes sospechosas.
- Detección de spam y contenido fraudulento en foros noruegos: el modelo puede integrarse como clasificador previo en sistemas de moderación comunitaria.
- Investigación académica en detección de IA: sirve como baseline o componente en estudios comparativos sobre detectores en lenguas escandinavas, ejecutándose localmente en Mac con MLX.
- Filtrado de datasets de entrenamiento: permite limpiar corpus noruegos eliminando muestras sintéticas antes de usarlos para entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp16 (560 M parámetros), alrededor de 600 MB en int8 y unos 300 MB en int4.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) por el soporte nativo de MLX; también funciona en GPU NVIDIA (A100, H100, RTX 4090) usando los pesos PyTorch o safetensors.
- Cabe en cualquier GPU consumer moderna (RTX 3060 o superior) y en cualquier Mac con chip Apple Silicon.
- Opciones de despliegue: MLX (nativo), PyTorch/Transformers, posible conversión a ONNX; no se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI (es un modelo de clasificación, no generativo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYNTHSCAN-NO-v4.2-Micro | ~560 M | No disponible | nb, nn | synthscan-research | Gated en Hugging Face |
| XLM-RoBERTa large (base) | ~560 M | 512 tokens | 100 idiomas | MIT | Público |
| mDeBERTa-v3-base | ~278 M | 512 tokens | 100 idiomas | MIT | Público |
| NorBERT (Norway) | ~124 M | 512 tokens | nb | MIT | Público |

Los modelos comparables son clasificadores multilinguales o específicos de noruego. SYNTHSCAN se distingue por estar especializado en detección de texto IA y por su distribución en MLX, pero carece de benchmarks públicos que permitan comparar su rendimiento frente a alternativas genéricas.

## Limitaciones y advertencias

- No se han publicado benchmarks, métricas de precisión, recall ni F1, por lo que el rendimiento real es desconocido.
- Riesgo de sesgos no evaluados: el fine-tuning sobre datos sintéticos puede heredar sesgos de los generadores utilizados en el dataset de entrenamiento.
- Riesgo de alucinación no aplica directamente (clasificador), pero sí de falsos positivos y falsos negativos en la detección.
- Limitaciones de idioma: solo se declara soporte para noruego bokmål y nynorsk; otros idiomas no están garantizados pese a estar basado en XLM-RoBERTa.
- Limitaciones de contexto: no se documenta la longitud máxima, aunque XLM-RoBERTa estándar admite 512 tokens.
- Restricciones de licencia: la licencia "synthscan-research" y el acceso restringido indican que el uso comercial puede requerir autorización explícita del autor; es imprescindible leer los términos antes de desplegar en producción.
- El modelo requiere aceptar condiciones en Hugging Face, lo que impide su descarga automatizada sin credenciales.
- La popularidad nula (0 descargas, 0 likes) y la ausencia de documentación reducen la madurez del modelo para uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v4.2-Micro
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
