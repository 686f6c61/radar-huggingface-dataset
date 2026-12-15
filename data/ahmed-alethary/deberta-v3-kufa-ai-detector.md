# Ahmed-Alethary/deberta-v3-kufa-ai-detector

## Resumen

DeBERTa-v3 KUFA AI-text detector es un modelo de clasificación de texto desarrollado por Ahmed-Alethary (en colaboración con A. H. Aliwy) que distingue documentos en inglés escritos por humanos de documentos generados por inteligencia artificial. Se trata de un ajuste fino de `microsoft/deberta-v3-base` sobre el dataset KUFA, un corpus propio con documentos etiquetados binariamente (Humano = 0, IA = 1) repartidos en siete dominios: académico, respuestas, noticias, opinión, reseñas, relato y wiki.

El modelo tiene 184.423.682 parámetros (aproximadamente 184 M), una ventana de contexto de 512 tokens y un tamaño de repositorio de 0,7 GB en formato safetensors. Su relevancia radica en que viene acompañado de una publicación científica (SupCon-Attn, IJIES 2027) y de métricas de evaluación detalladas por dominio, con un F1 global de 0,9918 sobre 8.289 documentos de test, lo que lo convierte en una referencia útil para tareas de detección de texto generado por IA en inglés.

La decisión de clasificación se toma con un umbral de probabilidad de 0,46, seleccionado sobre el conjunto de validación para maximizar F1 (F1 de validación = 0,9964). El modelo requiere una normalización específica del texto de entrada (eliminación de caracteres invisibles, URLs, correos, emojis, expansión de contracciones, etc.) que debe replicarse exactamente para obtener el rendimiento reportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer encoder con atención desenredada), ajustado desde `microsoft/deberta-v3-base` |
| Parametros totales | 184.423.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en inferencia) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 según el repo; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un encoder transformer con atención desenredada y preentrenado con ELECTRA-style replaced token detection. Sobre esa base se añade una cabeza de clasificación de secuencias para dos clases (Humano/IA) y se ajusta con el dataset KUFA, dividido en splits fijos de entrenamiento y validación.

El entrenamiento se realizó durante 5 épocas, con tamaño de lote 32, tasa de aprendizaje 2e-5, entropía cruzada ponderada por clase y semilla 42. El umbral de decisión (0,46) se eligió sobre el conjunto de validación maximizando F1. La publicación asociada (SupCon-Attn) describe una metodología de codificación de frases con aprendizaje contrastivo supervisado y agrupación por atención (attention pooling) para clasificación a nivel de documento e interpretación a nivel de frase; el modelo publicado en el Hub es el detector a nivel de documento resultante de ese trabajo.

La innovación destacable no está tanto en la arquitectura (es un fine-tuning estándar de DeBERTa-v3) como en el pipeline de normalización de texto y en la evaluación detallada por dominio, que permite conocer el rendimiento esperado según el tipo de documento.

## Capacidades

- Clasificación binaria de documentos en inglés: Humano (0) frente a IA-generado (1).
- Detección de texto generado por máquina a nivel de documento completo (no a nivel de frase en esta versión publicada).
- Funciona sobre siete dominios documentales evaluados: académico, respuestas, noticias, opinión, reseñas, relato y wiki.
- Devuelve una probabilidad `p_ai` calibrada con umbral configurable (0,46 por defecto).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidades multilingües: no disponibles; solo inglés.
- No dispone de modo de pensamiento (thinking), visión, audio ni otras modalidades.

## Casos de uso

- Moderación de contenido en plataformas educativas: detectar si un trabajo académico entregado por un estudiante ha sido generado íntegramente por IA. El modelo rinde especialmente bien en el dominio académico (F1 = 0,993 sobre 5.378 documentos), lo que lo hace adecuado para este escenario con revisión humana posterior.
- Verificación editorial en medios de comunicación: filtrar artículos de noticias o columnas de opinión sospechosas de generación automática antes de su publicación, aprovechando los F1 de 0,9917 (noticias) y 0,9974 (opinión) reportados.
- Control de calidad en reseñas de productos: identificar reseñas generadas por IA en plataformas de comercio electrónico (F1 = 0,9924 en el dominio de reseñas) para priorizar revisiones manuales o aplicar políticas de la plataforma.
- Detección en foros y respuestas (Q&A): clasificar respuestas generadas automáticamente en comunidades técnicas o educativas (F1 = 0,9981 en el dominio de respuestas, con recall 1,0).
- Auditoría de contenidos wiki y enciclopédicos: revisar ediciones o artículos sospechosos de haber sido producidos por modelos generativos (F1 = 0,9764 en wiki, el dominio con menor rendimiento pero aún alto).
- Filtrado de datos para entrenamiento de modelos: descartar documentos generados por IA de un corpus antes de usarlo para preentrenamiento o fine-tuning, evitando contaminación por datos sintéticos.
- Análisis forense de relatos y contenidos creativos: detectar historias generadas automáticamente en plataformas de escritura (F1 = 0,9842 en relato).

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split de test de KUFA (nivel documento):

| Nivel | N | Accuracy | F1 | Precision | Recall | MCC | AUC |
|---|---|---|---|---|---|---|---|
| Documento — Global | 8289 | 0,9918 | 0,9918 | 0,9871 | 0,9966 | 0,9836 | 0,9998 |
| Documento — Académico | 5378 | 0,9929 | 0,9930 | 0,9882 | 0,9978 | 0,9859 | 0,9999 |
| Documento — Respuestas | 516 | 0,9981 | 0,9981 | 0,9961 | 1,0000 | 0,9961 | 1,0000 |
| Documento — Noticias | 483 | 0,9917 | 0,9917 | 0,9917 | 0,9917 | 0,9834 | 0,9993 |
| Documento — Opinión | 386 | 0,9974 | 0,9974 | 0,9948 | 1,0000 | 0,9948 | 1,0000 |
| Documento — Reseñas | 525 | 0,9924 | 0,9924 | 0,9962 | 0,9886 | 0,9848 | 0,9999 |
| Documento — Relato | 501 | 0,9840 | 0,9842 | 0,9727 | 0,9960 | 0,9683 | 0,9995 |
| Documento — Wiki | 500 | 0,9760 | 0,9764 | 0,9612 | 0,9920 | 0,9525 | 0,9987 |

Validación: F1 = 0,9964 con umbral 0,46. No se han publicado resultados de benchmarks comparativos con otros detectores (por ejemplo, RoBERTa-based detectors o GPTZero) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,8 GB con precisión fp32/fp16 para un modelo de 184 M de parámetros y secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficiente; también funciona en CPU con latencia aceptable para lotes pequeños.
- Cabe holgadamente en GPU consumer de gama media y baja (incluso en iGPU con suficiente memoria compartida).
- Opciones de despliegue: `transformers` (Pipeline de text-classification), Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference` presente en el repo), Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`), y exportación a ONNX o cuantización dinámica mediante `optimum` si se requiere menor latencia. No se documenta soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ahmed-Alethary/deberta-v3-kufa-ai-detector | 184 M | 512 tokens | Detección IA vs humano (documento) | MIT | Hub HF |
| Detectores basados en RoBERTa (p. ej. `roberta-base-openai-detector`) | ~125 M | 512 tokens | Detección IA vs humano | MIT | Hub HF |
| Detectores basados en DeBERTa-v3-large fine-tuned | ~435 M | 512 tokens | Detección IA vs humano | variable | Hub HF |

No se dispone en la información proporcionada de métricas comparativas directas entre este modelo y alternativas de la misma categoría. La principal diferencia frente a detectores genéricos es la evaluación por dominio y la publicación científica asociada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; no se garantiza su comportamiento en otros idiomas.
- La ventana de contexto es de 512 tokens: los documentos más largos se truncan, lo que puede degradar la detección si la señal de IA está en la parte final del documento.
- Requiere aplicar exactamente la normalización de texto del model card (eliminación de caracteres invisibles, URLs, correos, emojis, expansión de contracciones, etc.); sin ella el rendimiento puede caer de forma significativa.
- El umbral 0,46 está calibrado sobre la validación de KUFA; en dominios distintos o con distribuciones de texto diferentes puede requerir recalibración.
- Riesgo de falsos positivos sobre textos humanos muy formales o escritos por no nativos; riesgo de falsos negativos sobre texto IA editado o parafraseado por humanos.
- No detecta contenido generado por IA a nivel de frase en esta versión publicada (la publicación menciona interpretación a nivel de frase, pero no se documenta en el repo).
- La evaluación se limita a los siete dominios del dataset KUFA; el rendimiento fuera de esos dominios no está verificado.
- Licencia MIT: permite uso comercial sin restricciones, pero sin garantía del autor.
- Uso responsable: la detección de texto IA no es prueba concluyente y no debería usarse como única evidencia en contextos disciplinarios o legales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ahmed-Alethary/deberta-v3-kufa-ai-detector
- Dataset KUFA: https://huggingface.co/datasets/Ahmed-Alethary/Kufa_Dataset
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Publicación: A. A. Alethary and A. H. Aliwy, "SupCon-Attn: Supervised Contrastive Sentence Encoding with Attention-Pooled Document Classification for AI-Generated Text Detection and Sentence-Level Interpretation," *International Journal of Intelligent Engineering and Systems*, vol. 20, no. 1, pp. 1092–1113, 2027, doi: 10.22266/ijies2027.0131.49.
