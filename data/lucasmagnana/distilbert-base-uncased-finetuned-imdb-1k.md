# LucasMagnana/distilbert-base-uncased-finetuned-imdb-1K

## Resumen

distilbert-base-uncased-finetuned-imdb-1K es un ajuste fino (fine-tuning) del modelo DistilBERT base uncased, una version destilada de BERT desarrollada originalmente por Hugging Face. El modelo lo publica el usuario LucasMagnana en Hugging Face y esta orientado a la tarea de fill-mask (prediccion de tokens enmascarados). Se trata de un experimento de ajuste fino generado con la libreria Trainer de Transformers, sin documentacion adicional sobre el conjunto de datos ni los objetivos concretos del entrenamiento.

El modelo conserva la arquitectura transformer encoder de DistilBERT, con 66.985.530 parametros totales y un tamano de repositorio de 3,2 GB. Al derivar de distilbert-base-uncased, hereda el vocabulario y el tokenizador en minusculas del modelo original, asi como su caracter multilingue limitado (predominantemente ingles). Su relevancia es limitada: se trata de un checkpoint de investigacion o prueba, no de un modelo de produccion, y su interes principal es como ejemplo de ajuste fino ligero sobre una base ampliamente conocida.

La licencia Apache 2.0 permite uso comercial y modificacion, pero la ausencia de documentacion sobre datos de entrenamiento, evaluacion y limitaciones hace recomendable tratarlo con cautela en entornos reales. El nombre sugiere un ajuste sobre el dataset IMDb con un subconjunto de 1K ejemplos, aunque la model card no lo confirma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 66.985.530 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de distilbert-base-uncased, un transformer encoder de 6 capas y 66 millones de parametros obtenido mediante destilacion de BERT base. La tarea de cabecera es fill-mask, es decir, prediccion de tokens enmascarados sobre el vocabulario del tokenizador WordPiece en minusculas.

Segun la model card, el entrenamiento se realizo con los siguientes hiperparametros: learning rate de 0,0002, tamano de batch de 8 (entrenamiento y evaluacion), semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal, 16 epocas y framework Transformers 5.17.0 con PyTorch 2.13.0+cu130. La model card indica explicitamente que el conjunto de datos es "unknown" y que no se proporcionan resultados de evaluacion; no hay informacion sobre composicion del dataset, numero de tokens de entrenamiento ni uso de RLHF o DPO.

## Capacidades

- Prediccion de tokens enmascarados (fill-mask) sobre texto en ingles en minusculas.
- Representaciones contextuales de frases para tareas downstream (clasificacion, NER, similitud) mediante fine-tuning adicional.
- Extraccion de embeddings de tokens y de secuencia a partir del encoder.
- No dispone de capacidades de generacion de texto libre, razonamiento multi-paso ni agentes.
- No soporta tool calling ni function calling.
- Capacidades multilingues limitadas al vocabulario del modelo base, predominantemente ingles.
- No incluye modo thinking, vision ni audio.

## Casos de uso

- Prototipado de pipelines de fill-mask: util para validar rapidamente como se comporta un DistilBERT ajustado en tareas de prediccion de palabras enmascaradas antes de invertir en modelos mayores.
- Base para fine-tuning downstream: el checkpoint puede servir como punto de partida para clasificacion de resenas o analisis de sentimiento, aprovechando que ya ha pasado por un ajuste sobre datos tipo IMDb.
- Experimentos academicos de destilacion: sirve para comparar el efecto de un ajuste fino corto (16 epocas, batch 8) sobre una base destilada frente al modelo original.
- Extraccion de caracteristicas para busqueda semantica: los embeddings del encoder pueden indexarse en un motor vectorial para recuperacion de documentos en ingles.
- Educacion y demos: ejemplo didactico de como se publica un modelo generado con Trainer y que metadatos minimos debe incluir una model card.
- Pruebas de integracion con la Inference API de Hugging Face: el tag endpoints_compatible permite desplegarlo en endpoints gestionados para validar flujos de fill-mask.

## Benchmarks y rendimiento

El model-index declarado por el autor no contiene resultados:

| Benchmark | Resultado |
|---|---|
| Resultados declarados | ninguno (lista vacia) |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo para pesos (67 M de parametros), mas activaciones; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- En fp16: aproximadamente 0,14 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) o incluso CPU para inferencia por lotes pequenos.
- Cabe holgadamente en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: transformers (pipeline fill-mask), vLLM no aplica de forma nativa para fill-mask, ONNX Runtime, TorchScript y la Inference API de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU para secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-base-uncased-finetuned-imdb-1K | 66.985.530 | no disponible | fill-mask | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66.955.392 | 512 tokens | masked LM | Apache 2.0 | Hugging Face |
| bert-base-uncased | 109.482.240 | 512 tokens | masked LM | Apache 2.0 | Hugging Face |
| roberta-base | 124.645.890 | 512 tokens | masked LM | MIT | Hugging Face |

Los datos de parametros y contexto de los modelos comparables son los publicos de sus respectivas model cards; no se dispone de comparacion de rendimiento porque este checkpoint no publica metricas.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta el dataset, el objetivo del ajuste ni los resultados; la procedencia real de los datos de entrenamiento es desconocida.
- Riesgo de alucinacion y sesgos heredados de distilbert-base-uncased, entrenado sobre corpus web en ingles con los sesgos asociados.
- El modelo esta orientado a fill-mask, no a generacion de texto; usarlo fuera de esa tarea requiere fine-tuning adicional.
- La ventana de contexto efectiva no esta documentada; el modelo base admite 512 tokens, pero no se confirma en este checkpoint.
- El nombre sugiere un subconjunto de 1K ejemplos de IMDb, lo que implica un ajuste muy pequeno y posible sobreajuste; no hay evaluacion que lo confirme o descarte.
- La licencia Apache 2.0 permite uso comercial, pero la falta de trazabilidad de los datos de entrenamiento traslada al usuario la responsabilidad legal sobre su uso en produccion.
- No debe emplearse como modelo de produccion sin una evaluacion propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LucasMagnana/distilbert-base-uncased-finetuned-imdb-1K
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentacion de DistilBERT en Transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Dataset IMDb: https://huggingface.co/datasets/imdb
- Documentacion de Trainer: https://huggingface.co/docs/transformers/main_classes/trainer
