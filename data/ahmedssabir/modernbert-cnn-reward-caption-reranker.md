# AhmedSSabir/ModernBERT-CNN-Reward-Caption-Reranker

## Resumen

ModernBERT-CNN Reward Caption Reranker es un modelo de reordenación (reranker) de subtítulos de imagen desarrollado por AhmedSSabir. No genera subtítulos ni procesa imágenes directamente: recibe un contexto visual textual (etiquetas de objetos y escena) junto con nueve subtítulos candidatos producidos por beam search y selecciona el que más probablemente coincidirá con referencias humanas. Se construye sobre ModernBERT-CNN, la versión ModernBERT del modelo BERT-CNN de relatedness semántico visual, y añade una segunda etapa de ajuste fino con recompensa listwise basada en CIDEr esperado.

El modelo tiene 149.089.025 parámetros, un tamaño de repositorio de 0,6 GB y está orientado al inglés. Su relevancia radica en que mejora la métrica CIDEr para todos los captioners y VLMs probados (excepto BLIP-2 OPT-2.7B, donde el cambio no es significativo), sin requerir nueva anotación humana: la recompensa proviene de las referencias COCO existentes y el contexto visual de Gemma 4 31B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base con cabeza CNN (clasificador de relatedness visual-semántico) |
| Parametros totales | 149.089.025 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-CNN, un ModernBERT-base con una cabeza CNN entrenada con entropía cruzada binaria sobre el dataset de relatedness semántico visual (330.790 pares contexto/subtítulo, considerados relacionados si la similitud es al menos 0,3). Sobre esta base se aplica una segunda etapa de ajuste fino con recompensa listwise.

En la etapa II, un captioner BLIP congelado (`Salesforce/blip-image-captioning-base`) genera nueve subtítulos por beam search para 10.000 imágenes de entrenamiento de COCO. Cada candidato recibe una recompensa `r_k = CIDEr(c_k, references)` frente a las referencias humanas de COCO. La puntuación de reordenación es `s_k = b_k + w * f(v, c_k)`, donde `f` es el logit de ModernBERT-CNN para el contexto visual `v` y el subtítulo `c_k`, `b_k` es un bonus aprendido por posición de beam y `w` un peso aprendido. El modelo maximiza la recompensa esperada exacta sobre los nueve candidatos, `E_{k ~ softmax(s)}[r_k]`, con la recompensa media como baseline. Se trata de un objetivo de policy gradient (REINFORCE) calculado sin muestreo, similar a minimum risk training.

El contexto visual proviene de `google/gemma-4-31B-it` con un prompt que extrae los cinco primeros sustantivos de objetos y escena visibles, formateados como `a photo of X, Y and Z`. Frente a las anotaciones de objetos de COCO en 10.638 imágenes de entrenamiento y validación, estas etiquetas alcanzan precisión 0,945 y recall 0,557, frente a 0,774 y 0,151 del contexto visual original. El entrenamiento duró 4 épocas (5.000 pasos, 8 imágenes por paso, semilla 42) con Adam, tasas de aprendizaje de 1e-6 para ModernBERT, 1e-5 para la cabeza CNN y 1e-2 para `b` y `w`, en 13 minutos sobre una NVIDIA A40.

## Capacidades

- Reordenación de subtítulos de imagen: selecciona el mejor candidato entre nueve subtítulos de beam search dado un contexto visual textual.
- Evaluación de relatedness visual-semántico entre contexto y subtítulo.
- No lee imágenes ni genera subtítulos: requiere un extractor de etiquetas externo (no incluido en el repositorio).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés (`en`).
- Capacidades especiales: entrenamiento con recompensa CIDEr listwise y policy gradient sin muestreo.

## Casos de uso

- Mejora de pipelines de image captioning: integrar el reranker tras un captioner (BLIP, Qwen3-VL-8B, Gemma 4 12B) para seleccionar el mejor de nueve candidatos y aumentar CIDEr y BLEU-4 en producción sin reentrenar el captioner.
- Evaluación automática de sistemas de descripción de imágenes: usar el modelo como componente de selección en benchmarks de captioning donde se dispone de contexto visual textual y múltiples candidatos.
- Generación de descripciones para accesibilidad: reordenar subtítulos candidatos para elegir la descripción más fiel a los objetos y escena detectados, mejorando la calidad de texto alternativo.
- Sistemas de búsqueda y etiquetado visual: puntuar la coherencia entre etiquetas de objetos/escena y descripciones candidatas en catálogos o bases de datos de imágenes.
- Filtrado de candidatos en datasets sintéticos: seleccionar automáticamente la mejor descripción entre varias generadas por un VLM para construir datasets de entrenamiento de mayor calidad.
- Investigación en RL para generación de texto: servir como referencia de implementación de policy gradient con recompensa CIDEr y baseline sin muestreo.

## Benchmarks y rendimiento

Resultados sobre las 5.000 imágenes de test Karpathy de COCO con Gemma 4 12B como captioner:

| Method | BLEU-4 | METEOR | ROUGE-L | CIDEr | SPICE | BERTScore |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline: Gemma 4 12B, top beam | 0.2441 | 0.2739 | 0.5288 | 0.9624 | 0.2248 | 0.9438 |
| Gemma 4 12B + original ModernBERT-CNN | 0.2395 | 0.2703 | 0.5240 | 0.9436 | 0.2186 | 0.9437 |
| Gemma 4 12B + BERT-CNN Reward | 0.2458 | 0.2766 | 0.5314 | 0.9783 | 0.2267 | 0.9448 |
| Gemma 4 12B + this model | 0.2558 | 0.2807 | 0.5381 | 1.0152 | 0.2347 | 0.9453 |

En validación (734 imágenes retenidas), el checkpoint de la época 4 alcanzó CIDEr 1.2408 frente a 1.0956 del primer beam. El modelo mejora CIDEr para todos los captioners y VLMs probados (por ejemplo, Qwen3-VL-8B y Gemma 4 12B) excepto BLIP-2 OPT-2.7B, donde el cambio no es significativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 149 millones de parámetros y pesos safetensors de 0,6 GB, la inferencia en fp32 requiere aproximadamente 0,6 GB de VRAM más overhead.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA A40.
- Cabe en GPU consumer: sí, por el tamaño del modelo (0,6 GB en safetensors), aunque no se especifican requisitos exactos.
- Opciones de despliegue: el repositorio incluye código de inferencia propio (`inference.py` con `CaptionReranker` y `photo_context`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CIDEr (Gemma 4 12B, COCO Karpathy test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModernBERT-CNN Reward Caption Reranker | 149.089.025 | no disponible | 1.0152 | no disponible | Hugging Face |
| BERT-CNN Reward Caption Reranker | no disponible | no disponible | 0.9783 | no disponible | Hugging Face |
| ModernBERT-CNN (original) | no disponible | no disponible | 0.9436 | no disponible | Hugging Face |

El baseline sin reranker (Gemma 4 12B, top beam) obtiene CIDEr 0,9624. El modelo supera tanto al BERT-CNN Reward como al ModernBERT-CNN original en todas las métricas de la tabla de evaluación.

## Limitaciones y advertencias

- No lee imágenes ni genera subtítulos: depende de un extractor de etiquetas externo (no incluido en el repositorio) para producir el contexto visual.
- Solo soporta inglés; no hay capacidades multilingües.
- Licencia no disponible: no se puede confirmar si permite uso comercial.
- El contexto visual debe seguir el formato `a photo of X, Y and Z` con los cinco primeros sustantivos extraídos por Gemma 4 31B; desviarse del formato o del extractor puede degradar el rendimiento.
- Requiere exactamente nueve subtítulos en orden de beam search (mejor beam primero).
- El modelo no mejora de forma significativa con BLIP-2 OPT-2.7B; el beneficio depende del captioner.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Longitud de contexto no disponible; no se especifican límites de tokens para el contexto visual ni los subtítulos.

## Enlaces

- Hugging Face: https://huggingface.co/AhmedSSabir/ModernBERT-CNN-Reward-Caption-Reranker
- Modelo base ModernBERT-CNN: https://huggingface.co/AhmedSSabir/ModernBERT-CNN-Caption-Reranker
- BERT-CNN Reward Caption Reranker: https://huggingface.co/AhmedSSabir/BERT-CNN-Reward-Caption-Reranker
- Dataset: AhmedSSabir/Textual-Image-Caption-Dataset
- Paper Visual Semantic Relatedness Dataset for Image Captioning: https://arxiv.org/abs/2301.08784
- Paper self-critical sequence training (Rennie et al., 2017): https://arxiv.org/abs/1612.00563
- Paper minimum risk training (Shen et al., 2016): https://arxiv.org/abs/1512.02433
- Paper REINFORCE (Williams, 1992): https://link.springer.com/article/10.1007/BF00992696
- Gemma 4 12B: https://huggingface.co/google/gemma-4-12B-it
- Gemma 4 31B: google/gemma-4-31B-it
- BLIP captioner: Salesforce/blip-image-captioning-base
