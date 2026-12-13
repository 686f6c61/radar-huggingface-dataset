# AhmedSSabir/ModernBERT-CNN-Reward-Caption-Reranker

## Resumen

ModernBERT-CNN Reward Caption Reranker es un modelo de reranking de subtítulos (captions) de imágenes desarrollado por AhmedSSabir. No genera texto ni lee imágenes: recibe un contexto visual textual (etiquetas de objetos y escena extraídas por un VLM) junto con las nueve mejores captions de beam search de un generador, y selecciona la que más probablemente coincida con las referencias humanas. Resuelve un problema concreto del pipeline de image captioning: los generadores producen candidatos razonables pero la selección del mejor candidato suele ser subóptima.

El modelo parte de ModernBERT-CNN, la versión ModernBERT del modelo de relacionamiento semántico visual BERT-CNN del paper "Visual Semantic Relatedness Dataset for Image Captioning" (arXiv:2301.08784), y añade una segunda etapa de fine-tuning con una recompensa listwise basada en CIDEr esperado. Tiene 149.089.025 parámetros, arquitectura ModernBERT-base con cabeza CNN, y está entrenado exclusivamente en inglés sobre el dataset COCO.

Su relevancia radica en que mejora la métrica CIDEr para todos los captioners y VLMs evaluados (Qwen3-VL-8B, Gemma 4 12B) excepto BLIP-2 OPT-2.7B, donde la mejora no es significativa. En Gemma 4 12B eleva CIDEr de 0,9624 a 1,0152 sobre las 5.000 imágenes de test COCO Karpathy. Es un modelo pequeño y especializado, pensado como componente de un pipeline mayor, no como modelo autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base con cabeza CNN (clasificador de relacionamiento visual) |
| Parametros totales | 149.089.025 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors, pytorch |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT-base al que se le añade una cabeza CNN que puntúa la relación semántica visual entre un contexto visual textual y una caption candidata. El entrenamiento consta de dos etapas. La etapa I (ModernBERT-CNN) se pre-entrena con entropía cruzada binaria sobre el dataset de relacionamiento semántico visual (330.790 pares contexto/caption, considerados relacionados si la similitud es al menos 0,3). La etapa II, que produce este modelo, aplica un fine-tuning con recompensa listwise: se congelan las captions de un BLIP captioner (Salesforce/blip-image-captioning-base) que genera nueve captions por beam search para 10.000 imágenes de entrenamiento COCO; cada candidata recibe una recompensa CIDEr contra las referencias humanas de COCO; y la puntuación de reranking es s_k = b_k + w·f(v, c_k), donde f es el logit ModernBERT-CNN, b_k es un bonus aprendido por posición de beam y w un peso aprendido. Se maximiza la recompensa esperada exacta sobre los nueve candidatos mediante un objetivo de gradiente de política sin muestreo, con la recompensa media como baseline.

Una innovación destacable es el uso de contexto visual generado por un VLM (Gemma 4 31B) en lugar de las etiquetas originales del dataset, que provenían de clasificadores de imagen y eran ruidosas. El prompt pide listar objetos y escena claramente visibles, respondiendo solo con sustantivos cortos separados por comas, y los cinco primeros sustantivos forman el contexto "a photo of X, Y and Z". Frente a las anotaciones de objetos de COCO en las 10.638 imágenes de entrenamiento y validación con objetos, estas etiquetas alcanzan precisión 0,945 y recall 0,557, frente a 0,774 y 0,151 del contexto visual original. No se usa anotación humana nueva: la recompensa proviene de las captions de referencia COCO existentes. El entrenamiento de la etapa II fue de 4 épocas (5.000 pasos, 8 imágenes por paso, semilla 42) con Adam, tasas de aprendizaje de 1e-6 para ModernBERT, 1e-5 para la cabeza CNN y 1e-2 para b y w, y tardó 13 minutos en una NVIDIA A40. Se conservó el checkpoint con mejor CIDEr en 734 imágenes de validación reservadas (época 4: 1,2408 frente a 1,0956 del primer beam).

## Capacidades

- Reranking de captions de imágenes: selecciona la mejor entre exactamente nueve captions de beam search, en el orden de beam del generador.
- Puntuación de relacionamiento semántico visual entre un contexto textual (etiquetas de objetos y escena) y una caption.
- Integración como componente de un pipeline de image captioning, no como generador autónomo.
- No lee imágenes directamente: requiere que un VLM externo extraiga las etiquetas visuales.
- No genera captions: solo elige entre candidatas existentes.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidad especial: bonus aprendido por posición de beam, que exige respetar el orden de beam search del generador.

## Casos de uso

- Mejora de pipelines de image captioning en producción: se coloca como etapa final tras un captioner o VLM que genere nueve candidatas por beam search, y selecciona la caption con mayor CIDEr esperado; adecuado porque mejora la métrica para todos los captioners evaluados salvo BLIP-2 OPT-2.7B.
- Generación de descripciones para accesibilidad: en sistemas que describen imágenes para usuarios con discapacidad visual, el reranker elige la caption más fiel a las referencias humanas, reduciendo descripciones erróneas o incompletas.
- Etiquetado y catalogación de imágenes en bases de datos: se usa para seleccionar la descripción más precisa entre candidatas generadas, mejorando la calidad del metadato almacenado.
- Evaluación y selección de modelos de captioning: sirve como componente de comparación entre captioners y VLMs, ya que se han medido mejoras en Qwen3-VL-8B y Gemma 4 12B.
- Búsqueda visual y recuperación de imágenes: las captions rerankeadas alimentan índices de texto para búsqueda semántica sobre catálogos de imágenes.
- Investigación en métricas de captioning: permite estudiar el efecto del reranking sobre BLEU-4, METEOR, ROUGE-L, CIDEr, SPICE y BERTScore en un conjunto controlado de 5.000 imágenes COCO Karpathy.
- Moderación y verificación de descripciones: en flujos donde la caption generada se usa para decisiones automatizadas, el reranker filtra candidatas menos relacionadas con el contexto visual.

## Benchmarks y rendimiento

Resultados sobre las 5.000 imágenes de test COCO Karpathy, con captions de Gemma 4 12B:

| Metodo | BLEU-4 | METEOR | ROUGE-L | CIDEr | SPICE | BERTScore |
|---|---:|---:|---:|---:|---:|---:|
| Baseline: Gemma 4 12B, top beam | 0,2441 | 0,2739 | 0,5288 | 0,9624 | 0,2248 | 0,9438 |
| Gemma 4 12B + ModernBERT-CNN original | 0,2395 | 0,2703 | 0,5240 | 0,9436 | 0,2186 | 0,9437 |
| Gemma 4 12B + BERT-CNN Reward | 0,2458 | 0,2766 | 0,5314 | 0,9783 | 0,2267 | 0,9448 |
| Gemma 4 12B + este modelo | 0,2558 | 0,2807 | 0,5381 | 1,0152 | 0,2347 | 0,9453 |

En validación (734 imágenes reservadas), el checkpoint conservado alcanza CIDEr 1,2408 frente a 1,0956 del primer beam. El modelo mejora CIDEr para todos los captioners y VLMs probados (Qwen3-VL-8B, Gemma 4 12B) excepto BLIP-2 OPT-2.7B, donde el cambio no es significativo, y supera al BERT-CNN Reward model en cada caso. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 149 millones de parámetros, en fp32 ocupa aproximadamente 0,6 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor reporta entrenamiento en una NVIDIA A40; para inferencia basta una GPU consumer como RTX 3060, RTX 4090 o similares, o incluso CPU (el ejemplo de uso emplea device="cpu").
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: inferencia mediante el script `inference.py` incluido en el repositorio (requiere descargar el snapshot con huggingface_hub); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CIDEr (Gemma 4 12B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModernBERT-CNN Reward Caption Reranker (este) | 149.089.025 | no disponible | 1,0152 | no disponible | Hugging Face |
| BERT-CNN Reward Caption Reranker | no disponible | no disponible | 0,9783 | no disponible | Hugging Face |
| ModernBERT-CNN Caption Reranker (original) | no disponible | no disponible | 0,9436 | no disponible | Hugging Face |
| Baseline Gemma 4 12B (top beam, sin reranker) | no disponible | no disponible | 0,9624 | no disponible | Hugging Face |

Los tres modelos de reranking son del mismo autor y comparten el enfoque de relacionamiento semántico visual; este modelo añade la etapa de fine-tuning con recompensa listwise y el contexto visual generado por VLM. No se dispone de comparación con rerankers de terceros en la información proporcionada.

## Limitaciones y advertencias

- No lee imágenes ni genera captions: depende de un VLM externo para extraer el contexto visual y de un captioner externo para generar las nueve candidatas.
- Requiere exactamente nueve captions en el orden de beam search del generador; el bonus aprendido por posición de beam hace que el orden importe.
- El repositorio no incluye el extractor de etiquetas; para reproducir los resultados hay que usar Gemma 4 31B con el prompt indicado y pasar las cinco primeras etiquetas por `photo_context`.
- Entrenado y evaluado solo en inglés y sobre COCO; el rendimiento en otros dominios o idiomas no está documentado.
- Riesgo de alucinación: el modelo puede seleccionar captions que suenan plausibles pero no reflejan fielmente el contenido visual, especialmente si el contexto visual es ruidoso o incompleto.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre COCO, hereda los sesgos de ese dataset.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- La mejora sobre BLIP-2 OPT-2.7B no es significativa, por lo que no conviene asumir ganancias universales.
- Solo 6 descargas y 0 likes en el momento de la consulta: comunidad y soporte muy limitados.
- El modelo base referenciado en los metadatos es el propio modelo (finetune de sí mismo), lo que puede indicar una configuración de repositorio poco convencional.

## Enlaces

- Hugging Face: https://huggingface.co/AhmedSSabir/ModernBERT-CNN-Reward-Caption-Reranker
- Modelo base ModernBERT-CNN: https://huggingface.co/AhmedSSabir/ModernBERT-CNN-Caption-Reranker
- BERT-CNN Reward Caption Reranker: https://huggingface.co/AhmedSSabir/BERT-CNN-Reward-Caption-Reranker
- Paper de referencia: https://arxiv.org/abs/2301.08784
- Dataset: https://huggingface.co/datasets/AhmedSSabir/Textual-Image-Caption-Dataset
- Gemma 4 12B: https://huggingface.co/google/gemma-4-12B-it
- Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it
- BLIP captioner: https://huggingface.co/Salesforce/blip-image-captioning-base
