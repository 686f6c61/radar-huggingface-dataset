# carolinalatorre/beto-cantemist-ner

## Resumen
`carolinalatorre/beto-cantemist-ner` es un modelo de clasificación de tokens (token classification) publicado en Hugging Face por el usuario carolinalatorre. El identificador sugiere que se trata de un ajuste fino de BETO (el modelo BERT en español) orientado a reconocimiento de entidades nombradas (NER) sobre el corpus CANTEMIST, un conjunto de textos clínicos oncológicos en español. El pipeline declarado es `token-classification` y la librería es `transformers`.

El modelo tiene 109.262.595 parámetros de pesos completos según los metadatos del Hub, lo que coincide con el tamaño típico de la arquitectura BERT-base (aproximadamente 110 millones de parámetros). El repositorio ocupa 0,4 GB y los pesos se distribuyen en formato safetensors. No hay información publicada sobre licencia, idiomas soportados, datos de entrenamiento ni métricas de evaluación.

La relevancia de este modelo es limitada en el estado actual: la model card es la plantilla automática de Hugging Face sin completar, el repositorio no registra descargas ni likes, y no se documentan resultados. Debe tratarse como un artefacto experimental o de uso privado hasta que el autor publique detalles verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (familia BETO, según el identificador; no confirmado en la model card) |
| Parametros totales | 109.262.595 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (arquitectura BERT típica: 512 tokens; no confirmado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el identificador sugiere español) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La información disponible indica únicamente que el modelo usa la librería `transformers`, la arquitectura `bert` y la tarea `token-classification`. El recuento de parámetros (109,3 millones) es consistente con BERT-base, el backbone de BETO. No se documenta en la model card ni el número de capas, ni la dimensión oculta, ni el mecanismo de atención, ni si se empleó alguna variante de atención lineal o decodificación especulativa.

No hay información sobre el procedimiento de entrenamiento: ni el número de tokens, ni la composición del dataset, ni si hubo ajuste fino supervisado, RLHF o DPO. El nombre del repositorio sugiere un ajuste fino sobre CANTEMIST para NER clínico, pero esto no está confirmado por el autor. La model card contiene únicamente los marcadores `[More Information Needed]` en todas las secciones de entrenamiento y evaluación.

## Capacidades
- Clasificación de tokens a nivel de secuencia, orientada presumiblemente a reconocimiento de entidades nombradas.
- No se documenta soporte de generación de texto, razonamiento, código ni matemáticas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el identificador sugiere español, pero no está confirmado.
- No se documenta ningún modo especial (thinking mode, visión, audio).

## Casos de uso
- Extracción de entidades clínicas en informes oncológicos: si el ajuste fino sobre CANTEMIST es correcto, el modelo podría etiquetar entidades como tumores, tratamientos o localizaciones anatómicas en texto clínico en español. La idoneidad depende de métricas no publicadas.
- Preanotación en pipelines de anotación humana: el modelo podría generar etiquetas preliminares para que anotadores las revisen, reduciendo el coste de etiquetado en corpus biomédicos.
- Búsqueda semántica sobre historiales clínicos: las etiquetas de entidades permitirían indexar documentos por entidades extraídas y facilitar consultas estructuradas.
- Construcción de datasets derivados: las predicciones podrían usarse como señal débil para entrenar modelos posteriores, siempre que se valide la calidad.
- Análisis de literatura científica biomédica en español: extracción de entidades en resúmenes o artículos para construir grafos de conocimiento.
- Integración en sistemas de información hospitalaria: como componente de un pipeline de procesamiento de lenguaje natural clínico, sujeto a validación regulatoria y de privacidad antes de cualquier uso real.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos, más activaciones; en la práctica, menos de 1 GB para secuencias cortas.
- VRAM estimada en fp16: aproximadamente 0,22 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; también es viable en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` con PyTorch; exportación a ONNX; cuantización dinámica con `bitsandbytes` o `optimum`; no se documenta soporte verificado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| carolinalatorre/beto-cantemist-ner | 109,3 M | no disponible | token-classification | no disponible | Hugging Face (0 descargas) |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 | modelo base | no disponible en la información | Hugging Face |
| bsc-pln/biomedical-ner-spanish (referencia ilustrativa) | ~110 M | 512 | NER biomédico | no disponible en la información | no verificado |
| PlanTL-GOB-ES/roberta-base-biomedical-es | ~125 M | 512 | modelo base biomédico | no disponible en la información | Hugging Face |

La comparativa es aproximada: no se dispone de métricas del modelo evaluado ni de confirmación de que los modelos de referencia estén disponibles con esas características exactas.

## Limitaciones y advertencias
- La model card está sin completar: no hay información sobre sesgos, datos de entrenamiento ni evaluación.
- Riesgo de alucinación no evaluado; en tareas de NER, el riesgo se traduce en falsos positivos y negativos no cuantificados.
- No se documenta la licencia, por lo que el uso comercial no está autorizado de forma explícita y debe consultarse con el autor.
- No se documenta la longitud de contexto efectiva ni el dominio exacto de entrenamiento.
- El repositorio no registra descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.
- Uso en entornos clínicos: cualquier aplicación real requeriría validación externa, cumplimiento de normativa de datos de salud (RGPD, etc.) y auditoría de sesgos.
- El identificador sugiere español, pero no hay confirmación oficial del idioma ni de la cobertura léxica.

## Enlaces
- Hugging Face: https://huggingface.co/carolinalatorre/beto-cantemist-ner
- Paper de referencia citado en los tags (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
