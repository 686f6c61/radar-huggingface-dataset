# AhmedSSabir/BERT-CNN-Reward-Caption-Reranker

## Resumen

BERT-CNN-Reward-Caption-Reranker es un modelo de reranking de descripciones de imágenes desarrollado por AhmedSSabir. Se trata de un BERT-base (`google-bert/bert-base-uncased`) con una cabeza CNN añadida, afinado mediante una recompensa listwise basada en CIDEr esperado. Su función no es leer imágenes ni generar descripciones, sino seleccionar, entre nueve candidatos de búsqueda por haz (beam search) generados por otro modelo, la descripción con mayor probabilidad de coincidir con referencias humanas.

El modelo parte del modelo de relevancia semántica visual BERT-CNN presentado en el artículo *Visual Semantic Relatedness Dataset for Image Captioning* (arXiv:2301.08784) y añade una segunda etapa de entrenamiento con refuerzo por política, sin nuevas anotaciones humanas: la recompensa se calcula a partir de las referencias COCO existentes. Recibe como entrada las nueve descripciones candidatas y un conjunto de etiquetas textuales extraídas de la imagen (objetos, escena), y devuelve la descripción seleccionada.

Su relevancia radica en que mejora el rendimiento de generadores de descripciones externos sin reentrenarlos: según la model card, aplicado a los nueve candidatos de Gemma 4 12B sobre 5.000 imágenes del conjunto de test Karpathy de COCO, eleva CIDEr de 0,9624 a 0,9783.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con cabeza CNN (BERT-CNN) |
| Parametros totales | 108.966.401 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base, 512 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería pytorch) |
| Modelo base | google-bert/bert-base-uncased |
| Tamaño del repositorio | 0,4 GB |
| Pipeline | no disponible |
| Código personalizado | sí (requiere `inference.py` del repo) |

## Arquitectura y entrenamiento

La arquitectura es un BERT-base (`bert-base-uncased`) al que se le acopla una cabeza CNN que produce una puntuación de relevancia semántica visual. El entrenamiento se estructura en dos etapas. La etapa I corresponde al BERT-CNN del artículo original: preentrenamiento con entropía cruzada binaria sobre un conjunto de 330.790 pares contexto-descripción, etiquetados como relacionados si su puntuación de similitud es al menos 0,3.

La etapa II es el afinado con recompensa listwise que da nombre al modelo. Para 10.000 imágenes de entrenamiento de COCO, un captioner BLIP congelado (`Salesforce/blip-image-captioning-base`) genera nueve candidatos por búsqueda por haz; a cada candidato se le asigna una recompensa `r_k = CIDEr(c_k, referencias)` frente a las descripciones humanas de COCO. La puntuación de reranking es `s_k = b_k + w * f(v, c_k)`, donde `f` es el logit del BERT-CNN, `b_k` es un bonus aprendido por posición de haz y `w` un peso aprendido. El objetivo maximiza la recompensa esperada exacta `E_{k ~ softmax(s)}[r_k]`, con la recompensa media como línea base, calculada sin muestreo. El entrenamiento duró 4 épocas (5.000 pasos) con Adam, tasas de aprendizaje de 1e-6 para BERT, 1e-5 para la cabeza CNN y 1e-2 para `b` y `w`, en 7 minutos sobre una RTX A5000.

## Capacidades

- Reranking de descripciones de imágenes: selecciona la mejor entre nueve candidatos generados por búsqueda por haz.
- Puntuación de relevancia semántica visual entre un contexto textual (etiquetas de objetos y escena) y una descripción.
- Integración con generadores externos (BLIP, Gemma 4 12B) sin reentrenamiento del generador.
- Exposición de logits crudos mediante `reranker.logits(context, captions)` para usos fuera del esquema de nueve candidatos.
- Soporte de ejecución en CPU y GPU (`device="cpu"` o `"cuda"`).
- No lee imágenes ni genera descripciones por sí mismo.
- No dispone de tool calling, capacidades de agente ni multilingües (solo inglés).

## Casos de uso

- Mejora de sistemas de image captioning en producción: integrar el reranker tras un generador de descripciones para seleccionar el mejor candidato de búsqueda por haz, elevando métricas como CIDEr sin reentrenar el generador.
- Evaluación automática de descripciones: usar `reranker.logits(context, captions)` para puntuar la relevancia semántica visual de descripciones candidatas frente a etiquetas de contexto.
- Generación de descripciones para accesibilidad: en pipelines de texto alternativo para imágenes, el reranker puede filtrar candidatos que mencionen objetos o escenas incorrectos.
- Filtrado de candidatos en bases de datos de imágenes etiquetadas: seleccionar la descripción más coherente con las etiquetas de objeto y escena extraídas por un detector.
- Investigación en métricas de captioning: reproducir los experimentos de la model card sobre el conjunto de test Karpathy de COCO para comparar generadores.
- Sistemas de búsqueda multimodal: refinar las descripciones asociadas a imágenes antes de indexarlas, mejorando la recuperación por texto.
- Prototipado rápido en CPU: el modelo es pequeño (0,4 GB en el repo) y puede ejecutarse en CPU para experimentos sin GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 5.000 imágenes del conjunto de test Karpathy de COCO:

| Método | BLEU-4 | METEOR | ROUGE-L | CIDEr | SPICE | BERTScore |
|---|---:|---:|---:|---:|---:|---:|
| Gemma 4 12B, beam 1 de 9 | 0,2441 | 0,2739 | 0,5288 | 0,9624 | 0,2248 | 0,9438 |
| Gemma 4 12B + este modelo | 0,2458 | 0,2766 | 0,5314 | 0,9783 | 0,2267 | 0,9448 |

Evaluación en dominio (candidatos BLIP de 9 haces sobre las mismas 5.000 imágenes):

| Método | CIDEr |
|---|---:|
| Best Beam | 1,0632 |
| Este modelo | 1,1470 |

El modelo sustituye la descripción principal de Gemma 4 en 1.298 de 5.000 imágenes: CIDEr mejora en 751, empeora en 543 y empata en 4. La model card indica que la ganancia varía según el captioner y está ausente en BLIP-2 OPT-2.7B sobre COCO.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 108,97 millones de parámetros en precisión completa (fp32) ocuparía aproximadamente 0,44 GB de pesos, más el overhead de activaciones.
- GPU recomendadas: el entrenamiento se realizó en una RTX A5000; no se especifican requisitos mínimos de GPU para inferencia.
- Cabe en GPU de consumo: sí, por tamaño (0,4 GB de repo), aunque no hay confirmación explícita en la model card.
- Opciones de despliegue: el repositorio incluye código personalizado (`inference.py` con la clase `CaptionReranker`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el entrenamiento de 5.000 pasos tardó 7 minutos en una RTX A5000, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de reranking de descripciones en la información disponible. La model card únicamente compara el rendimiento del propio reranker frente a la línea base del captioner sin reranking (Gemma 4 12B y BLIP), no frente a otros rerankers.

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| BERT-CNN-Reward-Caption-Reranker | 108,97 M | no disponible | Reranking de descripciones | no disponible |
| Gemma 4 12B (generador comparado) | 12 B | no disponible | Generación de descripciones | no disponible |
| BLIP image-captioning-base (generador usado en entrenamiento) | no disponible | no disponible | Generación de descripciones | no disponible |

## Limitaciones y advertencias

- El modelo no lee imágenes ni genera descripciones: depende de que el usuario proporcione las etiquetas de contexto visual y los nueve candidatos.
- El repositorio no incluye el extractor de etiquetas; el usuario debe suministrar las etiquetas de objetos y escena.
- `rerank` requiere exactamente nueve descripciones en el orden de haz del generador, debido al bonus aprendido por posición de haz.
- La ganancia de rendimiento depende del captioner: la model card indica que está ausente en BLIP-2 OPT-2.7B sobre COCO.
- En la evaluación con Gemma 4, el modelo empeoró el CIDEr en 543 de las 1.298 imágenes en las que sustituyó la descripción principal.
- Solo soporta inglés.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial.
- No se han publicado datos sobre sesgos, riesgo de alucinación ni cuantizaciones.
- El modelo tiene 27 descargas y 0 likes en el Hub, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhmedSSabir/BERT-CNN-Reward-Caption-Reranker
- Artículo de referencia (arXiv:2301.08784): https://arxiv.org/abs/2301.08784
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Captioner usado en el entrenamiento: https://huggingface.co/Salesforce/blip-image-captioning-base
- Generador comparado en la evaluación: https://huggingface.co/google/gemma-4-12B-it
- Conjunto de datos: AhmedSSabir/Textual-Image-Caption-Dataset (referenciado en los metadatos del Hub)
