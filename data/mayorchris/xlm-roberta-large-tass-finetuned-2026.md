# MayorChris/xlm-roberta-large-tass-finetuned-2026

## Resumen

xlm-roberta-large-tass-finetuned-2026 es un modelo de clasificación de texto obtenido mediante fine-tuning supervisado de FacebookAI/xlm-roberta-large, el encoder multilingüe de tipo transformer desarrollado por el equipo de Facebook AI Research. Lo publica el usuario MayorChris en Hugging Face y su propósito declarado es la clasificación de texto, presumiblemente sobre un corpus interno no documentado (la model card indica "unknown dataset"). Con 559.893.507 parámetros, hereda la arquitectura XLM-RoBERTa large: 24 capas, 16 cabezas de atención y una dimensión oculta de 1024, con un vocabulario SentencePiece de 250.002 tokens.

El interés de esta ficha es limitado pero concreto: se trata de un checkpoint de clasificación afinado con un conjunto de hiperparámetros documentado (learning rate 1e-5, batch 16, 10 épocas, optimizador AdamW fused, scheduler lineal) y con métricas de validación trazables a lo largo del entrenamiento. Alcanza un F1 macro de 0,6794 y una accuracy de 0,6805 en el conjunto de evaluación, valores que reflejan un problema de clasificación de dificultad moderada y un modelo que empieza a sobreajustar a partir de la época 5-6 (la validation loss sube de 0,7456 a 1,4452 mientras el training loss cae de 0,7616 a 0,1929).

Es relevante ahora porque ejemplifica el flujo típico de fine-tuning de encoders multilingües con la pila moderna de Transformers (5.20.2) y porque su licencia MIT permite reutilización comercial sin fricción, algo poco habitual en modelos derivados de XLM-R. No obstante, la ausencia de documentación sobre el dataset, las etiquetas y el dominio de aplicación limita seriamente su uso fuera del contexto original del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con cabeza de clasificación de secuencia |
| Parametros totales | 559.893.507 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base soporta hasta 512 tokens posicionales) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa; admite cuantización dinámica estándar de PyTorch) |
| Idiomas soportados | no disponible en la model card; el modelo base XLM-RoBERTa es multilingüe (100 idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es XLM-RoBERTa large, un transformer encoder de 24 capas con atención multi-cabeza (16 cabezas), dimensión oculta de 1024 y normalización de capas previa a la atención. El modelo base fue preentrenado por Facebook AI con objetivos de masked language modeling sobre corpus multilingües de CommonCrawl (100 idiomas), y este checkpoint añade una cabeza de clasificación sobre la representación del token especial `<s>`. El repositorio ocupa 170,2 GB, un tamaño desproporcionado para 560 millones de parámetros, lo que sugiere que contiene múltiples checkpoints intermedios o artefactos de entrenamiento además de los pesos finales.

El fine-tuning se realizó con 10 épocas, learning rate 1e-5, batch de entrenamiento 16, batch de evaluación 32, semilla 42, optimizador AdamW fused con betas (0,9, 0,999) y epsilon 1e-8, y scheduler lineal. No se documenta el número de tokens de entrenamiento, la composición del dataset, el número de clases ni si hubo aumento de datos. La curva de validación muestra un sobreajuste claro: la validation loss mínima se alcanza en la época 2 (0,7456) y crece de forma monotónica hasta 1,4452 en la época 10, mientras que el F1 macro se estabiliza alrededor de 0,68 desde la época 3. El checkpoint final no es, por tanto, el mejor en términos de pérdida de validación, aunque sí en F1 macro (0,6794 en la época 9).

## Capacidades

- Clasificación de texto por secuencia: produce una etiqueta por entrada a partir de la cabeza afinada; el número y la semántica de las clases no están documentados.
- Extracción de representaciones contextuales: al ser un encoder, puede usarse como extractor de embeddings (el tag `text-embeddings-inference` sugiere compatibilidad con TEI).
- Multilingüismo potencial: hereda el vocabulario y el preentrenamiento de XLM-RoBERTa, que cubre 100 idiomas, aunque no hay evidencia de que el fine-tuning haya preservado el rendimiento en todos ellos.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede desplegarse en Hugging Face Inference Endpoints sin adaptadores.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni visión: es un modelo discriminativo, no generativo.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Moderación de contenido en foros multilingües: el modelo puede clasificar mensajes en varios idiomas si el fine-tuning preservó la cobertura del encoder base; conviene validar por idioma antes de producción dado que el dataset es desconocido.
- Enrutamiento de tickets de soporte: usar la etiqueta predicha para dirigir incidencias al equipo adecuado, con la ventaja de que el modelo es pequeño (560 M) y puede servirse en CPU con latencia aceptable.
- Clasificación de documentos internos en pipelines ETL: integrar el modelo en un servicio de inferencia con TEI o con un endpoint de Hugging Face para etiquetar lotes de texto antes de indexarlos.
- Análisis de sentimiento o temática en reseñas: siempre que las clases del checkpoint coincidan con las categorías de interés; en caso contrario, reentrenar la cabeza sobre datos propios.
- Filtrado previo en sistemas de retrieval: usar las probabilidades de la cabeza como señal de relevancia o categoría para descartar documentos antes de pasarlos a un modelo generativo más costoso.
- Detección de spam o abuso en comunidades online: aprovechar el bajo coste computacional para clasificar en tiempo real cada mensaje entrante.
- Baseline para experimentos de fine-tuning: servir como punto de partida reproducible (hiperparámetros documentados, licencia MIT) para comparar contra nuevos afinamientos sobre el mismo corpus.

## Benchmarks y rendimiento

La model card no incluye resultados en benchmarks estándar (MMLU, GLUE, XNLI, etc.); el model-index está vacío. Los únicos datos disponibles son las métricas de validación del propio entrenamiento:

| Epoca | Validation loss | F1 macro | F1 weighted | Accuracy |
|---|---|---|---|---|
| 1 | 0,7947 | 0,6250 | 0,6295 | 0,6400 |
| 2 | 0,7456 | 0,6673 | 0,6706 | 0,6722 |
| 3 | 0,7761 | 0,6747 | 0,6790 | 0,6878 |
| 4 | 0,8394 | 0,6771 | 0,6803 | 0,6743 |
| 5 | 0,8890 | 0,6801 | 0,6828 | 0,6826 |
| 6 | 0,9449 | 0,6817 | 0,6838 | 0,6837 |
| 7 | 1,1400 | 0,6718 | 0,6752 | 0,6785 |
| 8 | 1,3173 | 0,6793 | 0,6810 | 0,6837 |
| 9 | 1,4452 | 0,6794 | 0,6805 | 0,6805 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 2,2 GB (560 M parámetros × 4 bytes) más el overhead de activaciones, aproximadamente 3-4 GB en total.
- VRAM estimada en fp16/bf16: alrededor de 1,1-1,5 GB, apta para GPUs de gama media.
- VRAM estimada con cuantización int8 dinámica: en torno a 0,6-0,9 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 3060, T4, L4). Para lotes grandes, A10G o A100 reducen el tiempo por token.
- Cabe en GPU consumer: sí, en todas las RTX 30/40 con 6 GB o más, e incluso en CPU con latencias de decenas de milisegundos por secuencia corta.
- Opciones de despliegue: transformers con pipeline de `text-classification`, Text Embeddings Inference (TEI) por el tag `text-embeddings-inference`, Hugging Face Inference Endpoints (`endpoints_compatible`), ONNX Runtime y TorchScript. vLLM y llama.cpp no aplican a encoders de clasificación.
- Throughput estimado: no disponible; dependerá del hardware y de la longitud de las secuencias. En una T4 con batch 32 y secuencias de 128 tokens es razonable esperar cientos de secuencias por segundo, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tarea | Disponibilidad |
|---|---|---|---|---|---|
| MayorChris/xlm-roberta-large-tass-finetuned-2026 | 560 M | hasta 512 tokens (base) | MIT | Clasificación de texto (clases no documentadas) | Hugging Face, 69 descargas |
| FacebookAI/xlm-roberta-large | 560 M | 512 tokens | MIT | Encoder multilingüe preentrenado | Hugging Face, ampliamente usado |
| FacebookAI/roberta-large | 355 M | 512 tokens | MIT | Encoder en inglés preentrenado | Hugging Face |
| google-bert/bert-base-multilingual-cased | 178 M | 512 tokens | Apache 2.0 | Encoder multilingüe preentrenado | Hugging Face |

Frente a XLM-RoBERTa large sin afinar, este checkpoint añade una cabeza de clasificación entrenada, pero carece de la documentación y la reproducibilidad del modelo original. Frente a RoBERTa large, ofrece cobertura multilingüe a costa de un 58 % más de parámetros. No se dispone de comparaciones de rendimiento en benchmarks comunes porque el autor no las publica.

## Limitaciones y advertencias

- Dataset de entrenamiento desconocido: la model card indica "unknown dataset", por lo que no se puede evaluar la representatividad, el equilibrio de clases ni la calidad de las etiquetas.
- Sobreajuste evidente: la validation loss crece de forma monotónica desde la época 2; el checkpoint final no es el óptimo en pérdida y el F1 macro se estanca en torno a 0,68.
- Métricas modestas: F1 macro de 0,6794 y accuracy de 0,6805 indican un margen de error considerable para producción en dominios sensibles.
- Idiomas no documentados: aunque el modelo base es multilingüe, no hay evidencia de que el fine-tuning haya mantenido el rendimiento en idiomas distintos del corpus original.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en entradas fuera de distribución.
- Sesgos: hereda los sesgos de los corpus de CommonCrawl usados en el preentrenamiento de XLM-R, y el fine-tuning puede amplificarlos si el dataset estaba desequilibrado.
- Licencia MIT: permite uso comercial y modificación sin restricciones, pero el autor no ofrece garantías ni soporte.
- Repositorio de 170,2 GB: contiene probablemente checkpoints intermedios y artefactos de entrenamiento; conviene descargar solo los archivos de pesos necesarios.
- Sin model card sustantiva: no hay información sobre el número de clases, el esquema de etiquetas ni el dominio, lo que impide reutilizarlo sin ingeniería inversa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MayorChris/xlm-roberta-large-tass-finetuned-2026
- Modelo base XLM-RoBERTa large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Paper de XLM-RoBERTa (Conneau et al., 2019): https://arxiv.org/abs/1911.02116
- Documentación de Transformers para clasificación de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
