# kartoffel33333/distilbert-rotten-tomatoes

## Resumen

distilbert-rotten-tomatoes es un modelo de clasificación de texto obtenido mediante ajuste fino (fine-tuning) de distilbert-base-uncased, la versión destilada de BERT desarrollada por Hugging Face. Lo publica el usuario kartoffel33333 en Hugging Face y, por el nombre, está orientado a la clasificación de reseñas de la crítica de cine Rotten Tomatoes (análisis de sentimiento o clasificación de reseñas positivas/negativas). El repositorio tiene 28 descargas y ningún "like", lo que indica un uso muy limitado y un carácter experimental más que de producción.

El modelo conserva la arquitectura transformer encoder de DistilBERT, con 66.955.010 parámetros (6 capas, 12 cabezas de atención, dimensión oculta 768), y se distribuye en formato safetensors con un tamaño de repositorio de 0,8 GB. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, aunque la model card no documenta el conjunto de datos de entrenamiento ni los resultados de evaluación.

La relevancia de esta ficha es acotada: se trata de un modelo pequeño, ligero y de bajo coste computacional, útil como ejemplo de ajuste fino con la librería Trainer de Transformers, pero sin documentación suficiente para garantizar su calidad en producción. La información disponible sobre datos, métricas y comportamiento es mínima.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parámetros totales | 66.955.010 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el modelo base es principalmente inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un transformer encoder de 6 capas con 12 cabezas de atención y dimensión oculta 768, destilado a partir de BERT-base mediante destilación de conocimiento. DistilBERT reduce el número de capas a la mitad y conserva aproximadamente el 97 % del rendimiento de BERT en tareas de comprensión del lenguaje, con una velocidad de inferencia notablemente superior. El vocabulario es el de BERT uncased (WordPiece, 30.522 tokens), y el modelo base fue preentrenado en inglés.

El ajuste fino se realizó con la librería Transformers (versión 5.24.1) y PyTorch 2.15.0, usando el optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, learning rate de 2e-05, scheduler lineal, batch de entrenamiento y evaluación de 8, semilla 42 y 2 épocas. La model card indica explícitamente que el conjunto de datos de entrenamiento es "unknown" (desconocido) y no aporta información sobre composición, número de tokens ni si hubo técnicas de RLHF o DPO (no aplicables en un clasificador de este tipo). No se documenta ninguna innovación técnica adicional más allá de la propia destilación del modelo base.

## Capacidades

- Clasificación de texto: el pipeline declarado es text-classification, orientado a etiquetar secuencias (probablemente reseñas de cine).
- Análisis de sentimiento: por el nombre del modelo, se espera que distinga reseñas positivas de negativas, aunque no se documentan las etiquetas exactas.
- Codificación de texto: al ser un encoder, puede emplearse para extraer embeddings contextuales de frases y párrafos.
- Ajuste fino adicional: al conservar la arquitectura de DistilBERT, es reutilizable como base para otras tareas de clasificación.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas; el modelo base es principalmente inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de reseñas de cine: el uso previsto por el nombre del modelo es etiquetar críticas de Rotten Tomatoes como positivas o negativas; encaja en un pipeline de análisis de opinión sobre contenido audiovisual.
- Moderación de comentarios: puede filtrar reseñas tóxicas o negativas en foros y plataformas de contenido, dado su bajo coste de inferencia.
- Enrutamiento de tickets de soporte: clasificar mensajes de usuarios en categorías simples en sistemas de atención al cliente con volumen alto.
- Análisis de sentimiento en redes sociales: procesar grandes lotes de textos cortos en inglés con un modelo de 67 millones de parámetros que cabe en CPU.
- Etiquetado de datasets: usar el modelo como anotador automático preliminar para construir conjuntos de datos de clasificación que luego se revisen manualmente.
- Prototipado y experimentación: servir como ejemplo de ajuste fino con Trainer para desarrolladores que quieran replicar el flujo con sus propios datos.
- Extracción de embeddings para búsqueda semántica: generar representaciones vectoriales de reseñas para un motor de búsqueda o sistema de recomendación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model-index de la model card declara una entrada vacía (`results: []`), por lo que no hay métricas de precisión, F1, MMLU, HumanEval ni GSM8K que se puedan citar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en FP32 (67 M de parámetros × 4 bytes) y alrededor de 0,15 GB en FP16; con cuantización INT8 podría bajar a unos 0,07 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; una NVIDIA T4, RTX 3060 o superior ofrece un rendimiento holgado. En A100 o H100 el modelo queda infrautilizado.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1 GB de VRAM; también funciona en CPU con latencias aceptables para lotes pequeños.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Embeddings Inference (el tag text-embeddings-inference está presente), vLLM no aplica de forma nativa a clasificadores, y llama.cpp u Ollama no soportan este formato de encoder de forma directa.
- Latencia y throughput estimados: no disponibles; para un modelo de este tamaño se espera un throughput alto en GPU y decenas de milisegundos por lote en CPU, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| distilbert-rotten-tomatoes | 66.955.010 | no disponible (hasta 512) | apache-2.0 | Hugging Face | Ajuste fino sin documentar |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | hasta 512 | apache-2.0 | Hugging Face | Clasificador de sentimiento ampliamente usado y documentado |
| roberta-base | ~125 M | hasta 512 | mit | Hugging Face | Encoder más grande, mayor coste y mejor rendimiento general |
| bert-base-uncased | ~110 M | hasta 512 | apache-2.0 | Hugging Face | Modelo base original, sin destilar |

La comparación con distilbert-base-uncased-finetuned-sst-2-english es la más directa: mismo tamaño y misma tarea, pero con documentación y evaluación públicas. roberta-base y bert-base-uncased ofrecen más parámetros y, en general, mejor rendimiento, a cambio de mayor coste computacional.

## Limitaciones y advertencias

- La model card indica explícitamente "More information needed" en descripción, usos previstos, datos de entrenamiento y resultados; no hay garantía sobre el comportamiento real del modelo.
- No se documentan sesgos conocidos, pero al derivar de distilbert-base-uncased hereda los sesgos del corpus inglés con el que se preentrenó.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador), pero sí riesgo de clasificaciones erróneas por falta de evaluación publicada.
- Limitación de idioma: el modelo base es principalmente inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Limitación de contexto: DistilBERT admite secuencias de hasta 512 tokens; textos más largos requieren truncamiento.
- Licencia Apache 2.0: permite uso comercial, pero al no haber evaluación pública no se recomienda su uso en producción sin validación propia.
- El modelo tiene 28 descargas y ningún "like", lo que sugiere escasa validación por parte de la comunidad.
- No se especifican las etiquetas de salida ni la taxonomía de clases; es necesario inspeccionar el config.json del repositorio para conocerlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kartoffel33333/distilbert-rotten-tomatoes
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de DistilBERT (Hugging Face): https://huggingface.co/docs/transformers/model_doc/distilbert
- Librería Transformers: https://github.com/huggingface/transformers
