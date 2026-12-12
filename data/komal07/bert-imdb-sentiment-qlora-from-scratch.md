# KOMAL07/bert-imdb-sentiment-qlora-from-scratch

## Resumen

bert-imdb-sentiment-qlora-from-scratch es un ajuste fino de `google-bert/bert-base-uncased` para clasificación binaria de sentimiento (positivo/negativo) sobre el conjunto de datos IMDB de reseñas de películas en inglés. Lo desarrolla el usuario KOMAL07 y su particularidad principal no es el modelo en sí, sino el procedimiento: la implementación de QLoRA (LoRA, escalado rsLoRA y lógica de fusión de adaptadores) está escrita desde cero en PyTorch, apoyándose únicamente en bitsandbytes para la cuantización NF4 y el optimizador paginado.

El modelo parte de la arquitectura BERT-base (transformer encoder bidireccional de 12 capas, 768 dimensiones ocultas, 110 millones de parámetros) y añade una cabeza de clasificación de dos etiquetas entrenada de forma completa, mientras que el resto de pesos se adaptan mediante LoRA de rango 8 con escalado rsLoRA. El resultado reportado es una precisión del 92,72% sobre las 25.000 reseñas del split de test de IMDB, frente a un 51,18% de la línea base sin ajuste.

Es relevante ahora como referencia educativa y reproducible: demuestra que una implementación artesanal de QLoRA puede igualar el resultado de los adaptadores fusionados en los pesos base (ambos reportan 92,72% de precisión y 0,2715 de pérdida), lo que valida la corrección de la lógica de merge. El repositorio ocupa 0,4 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (BERT-base) con cabeza de clasificación secuencial |
| Parametros totales | 110 millones (bert-base-uncased) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max sequence length de entrenamiento y de la tokenizadora) |
| Tipos de cuantizacion | NF4 con doble cuantización durante el entrenamiento; checkpoint final en safetensors (probablemente fp16/fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`imdb_qlora_merged_checkpoint.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un BERT-base estándar: 12 capas de atención multi-cabeza, 768 dimensiones ocultas, 12 cabezas de atención y aproximadamente 110 millones de parámetros. Sobre él se monta una cabeza de clasificación de dos clases (`num_labels=2`) que se entrena de forma completa, mientras que el resto de la red se adapta con LoRA de rango 8 y alpha 8, con escalado rsLoRA activado y dropout de 0,1. Los módulos objetivo de LoRA son query, key, value, dense y word_embeddings; el clasificador queda excluido del adaptador y se entrena íntegramente.

El entrenamiento usa QLoRA con cuantización NF4 de doble cuantización y cómputo en fp16, optimizador paged AdamW de 32 bits, learning rate de 3e-5 con 100 pasos de calentamiento, weight decay de 0,001, batch size de 16, gradient checkpointing y clipping de gradiente a 1,0. Se ejecutan 3 épocas (4.689 pasos) sobre el dataset `stanfordnlp/imdb` con semilla 42 determinista. La innovación técnica destacable es la implementación propia de las capas LoRA, el escalado rsLoRA y la lógica de fusión de adaptadores, verificada porque el resultado fusionado coincide exactamente con el del adaptador cuantizado.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés.
- Análisis de polaridad en reseñas y opiniones de dominio cinematográfico.
- Inferencia sobre secuencias de hasta 512 tokens.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés; no se reporta transferencia a otros idiomas.
- No es un modelo generativo: no produce texto, solo logits de clasificación.

## Casos de uso

- Análisis de sentimiento de reseñas de películas: el modelo clasifica polaridad positiva o negativa en reseñas de hasta 512 tokens, adecuado para monitorizar opiniones en plataformas de cine con la precisión reportada del 92,72%.
- Moderación de comentarios en foros de cine: permite filtrar automáticamente comentarios negativos o positivos para priorizar revisión humana, usando la probabilidad de la clase positiva como puntuación de confianza.
- Etiquetado de datasets de opinión: sirve para preetiquetar grandes volúmenes de reseñas antes de una revisión manual, reduciendo el coste de anotación gracias a su tamaño reducido y su licencia MIT.
- Investigación educativa sobre QLoRA: el repositorio incluye el código de la implementación desde cero, útil para estudiar y reproducir el flujo completo de cuantización NF4, LoRA y fusión de adaptadores en un caso real.
- Prototipado rápido en CPU o GPU modesta: con 110 millones de parámetros y pesos en safetensors de 0,4 GB, se puede desplegar en entornos con recursos limitados para validar pipelines de clasificación.
- Base para ajuste en dominios afines: al ser un BERT-base con licencia permisiva, se puede reentrenar la cabeza o los adaptadores sobre reseñas de productos, libros o series con un esfuerzo computacional bajo.
- Clasificación por lotes en pipelines de datos: su naturaleza encoder-only y su contexto de 512 tokens permiten procesar lotes grandes con latencia baja en comparación con modelos generativos.

## Benchmarks y rendimiento

| Modelo | Accuracy (IMDB test, 25k) | Loss |
|---|---|---|
| Baseline (frozen, untrained head) | 51,18% | 0,6915 |
| QLoRA fine-tuned (NF4) | 92,72% | 0,2715 |
| Merged into base weights | 92,72% | 0,2715 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp16 con los pesos fusionados; en torno a 0,3-0,5 GB si se cuantiza a 8 bits o 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1650, RTX 3050, RTX 4060, T4, L4, A10G, A100 y H100 sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, TorchScript; no es compatible con `PeftModel.from_pretrained` por usar una implementación propia, por lo que hay que cargar el checkpoint fusionado con el código del repositorio. No se distribuye en GGUF, por lo que llama.cpp u Ollama requerirían conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-imdb-sentiment-qlora-from-scratch | 110 M | 512 | Clasificación binaria de sentimiento | MIT | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66 M | 512 | Clasificación binaria de sentimiento | Apache 2.0 | Hugging Face |
| roberta-base (ajustado a IMDB, variantes) | 125 M | 512 | Clasificación binaria de sentimiento | MIT | Hugging Face |
| textattack/bert-base-uncased-imdb | 110 M | 512 | Clasificación binaria de sentimiento | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativos de estos modelos en la información proporcionada; las cifras de precisión de las alternativas no se han verificado en esta ficha.

## Limitaciones y advertencias

- Solo inglés: el modelo no está entrenado ni evaluado en otros idiomas, por lo que su uso en castellano u otras lenguas no es fiable.
- Dominio restringido: entrenado exclusivamente con reseñas de películas de IMDB; puede degradarse en reseñas de productos, servicios o textos de otro dominio.
- Etiquetas binarias: no existe clase neutra, de modo que textos ambiguos se fuerzan a positivo o negativo.
- Riesgo de sesgo: al derivar de `bert-base-uncased` y del dataset IMDB, puede heredar sesgos de género, culturales o de estilo presentes en las reseñas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en textos fuera de distribución.
- Carga no estándar: no funciona con `PeftModel.from_pretrained`; hay que usar el código del repositorio y el checkpoint fusionado, lo que complica la integración en pipelines estándar.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene evaluar el modelo sobre datos propios antes de producción.
- No se han publicado evaluaciones fuera del split de test de IMDB ni análisis de robustez ante adversariales.

## Enlaces

- Hugging Face: https://huggingface.co/KOMAL07/bert-imdb-sentiment-qlora-from-scratch
- Código de la implementación QLoRA: https://github.com/MUPPALLA2003/QLoRA
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Paper QLoRA (Dettmers et al., 2023): https://arxiv.org/abs/2305.14314
- Paper LoRA (Hu et al., 2021): https://arxiv.org/abs/2106.09685
- Paper rsLoRA (Kalajdzievski, 2023): https://arxiv.org/abs/2312.03732
