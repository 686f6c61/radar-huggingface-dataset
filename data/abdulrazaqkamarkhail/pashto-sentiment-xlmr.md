# AbdulrazaqKamarkhail/pashto-sentiment-xlmr

## Resumen

El modelo `AbdulrazaqKamarkhail/pashto-sentiment-xlmr` es un ajuste fino de XLM-RoBERTa orientado a análisis de sentimiento en pastún, publicado por el usuario AbdulrazaqKamarkhail en Hugging Face bajo licencia Apache 2.0. Con 278.045.955 parámetros, se corresponde con la variante base de XLM-RoBERTa (278M), un encoder transformer multilingüe preentrenado por Facebook AI sobre 2,5 TB de texto en 100 idiomas. El ajuste fino busca resolver la escasez de herramientas de procesamiento de lenguaje natural para pastún, un idioma de bajos recursos hablado por más de 40 millones de personas.

La relevancia del modelo radica en su especialización: mientras que los grandes modelos generativos cubren el pastún de forma irregular, un encoder afinado para clasificación ofrece latencia baja, coste computacional reducido y despliegue sencillo en entornos con recursos limitados. El repositorio ocupa 1,1 GB y contiene pesos en formato safetensors.

La información pública disponible es escasa: la model card no incluye detalles sobre el dataset de entrenamiento, las etiquetas del clasificador, los resultados de evaluación ni los idiomas soportados más allá del implícito pastún. Esta ficha refleja fielmente esa limitación y marca como "no disponible" todo dato no confirmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 278.045.955 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa base admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización posible vía herramientas externas) |
| Idiomas soportados | pastún (implícito por el nombre); no disponible en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es XLM-RoBERTa en su variante base: un transformer encoder de 12 capas, 768 dimensiones ocultas, 12 cabezas de atención y 278M de parámetros, con tokenizador SentencePiece entrenado sobre corpus multilingües. XLM-RoBERTa se preentrenó con la tarea de modelado de lenguaje enmascarado sobre 2,5 TB de texto filtrado de Common Crawl en 100 idiomas. El modelo aquí presentado añade una cabeza de clasificación de secuencias (probablemente con dos o más etiquetas de sentimiento) afinada sobre datos en pastún.

No se dispone de información sobre el dataset de ajuste fino: ni el número de ejemplos, ni la composición, ni si se aplicaron técnicas de aumento de datos, balanceo de clases o validación cruzada. Tampoco se documenta si hubo entrenamiento con RLHF o DPO (improbable en un encoder de clasificación) ni hiperparámetros de entrenamiento (learning rate, épocas, batch size). La model card no incluye ninguna innovación técnica destacable más allá del propio ajuste fino.

## Capacidades

- Clasificación de sentimiento en pastún: tarea principal para la que fue ajustado, aunque el número y nombre exacto de las etiquetas no está documentado.
- Codificación de texto multilingüe: al derivar de XLM-RoBERTa, el encoder conserva representaciones para 100 idiomas, aunque el ajuste fino puede haber degradado el rendimiento en idiomas distintos del pastún.
- Extracción de representaciones (embeddings): la salida del encoder puede reutilizarse para tareas auxiliares como similitud semántica o clustering, previa verificación empírica.
- No soporta tool calling ni function calling: es un modelo de clasificación, no un modelo generativo con instrucciones.
- No soporta agentes ni razonamiento multi-paso: carece de capacidad generativa.
- No dispone de modo thinking, visión ni audio.
- Longitud de entrada limitada por la arquitectura base (512 tokens en XLM-RoBERTa), aunque no confirmado en la model card.

## Casos de uso

- Monitorización de redes sociales en pastún: clasificar publicaciones y comentarios en plataformas como Facebook o X para detectar sentimiento negativo y activar alertas de reputación. El modelo es adecuado por su bajo coste de inferencia (278M parámetros) y su especialización lingüística.
- Análisis de opinión de clientes: procesar reseñas y encuestas en pastún para agregar métricas de satisfacción por producto o región. La clasificación por secuencia permite puntuar miles de textos por hora en una sola GPU consumer.
- Moderación de contenido: filtrar mensajes con tono hostil o negativo en foros y comunidades de habla pastún, usando el clasificador como primera capa de triaje antes de revisión humana.
- Investigación en lingüística computacional: servir como baseline para estudios sobre análisis de sentimiento en lenguas de bajos recursos, comparando su rendimiento con modelos multilingües genéricos.
- Enriquecimiento de datasets: etiquetar automáticamente grandes corpus de pastún con polaridad de sentimiento para entrenar modelos posteriores o construir series temporales de opinión pública.
- Integración en pipelines de análisis de medios: clasificar titulares y artículos de prensa en pastún para estudios de sesgo mediático o seguimiento de narrativas, con despliegue en CPU si el volumen no exige GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (278M parámetros × 4 bytes), alrededor de 550 MB en fp16 y unos 300 MB en int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una NVIDIA T4, RTX 3060 o superior es más que suficiente. Para lotes grandes, una A100 o H100 permitiría throughput muy alto, aunque el modelo no las aprovecha por su tamaño reducido.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más (GTX 1650, RTX 3050, RTX 4090, etc.). También puede ejecutarse en CPU con latencia aceptable para clasificación por lotes.
- Opciones de despliegue: Hugging Face Transformers con PyTorch, ONNX Runtime, TorchScript, o servidores de inferencia como TGI (Text Generation Inference no aplica a clasificación; usar TEI, Text Embeddings Inference, o un servidor FastAPI propio). llama.cpp y Ollama no están orientados a encoders de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia arquitectónica, un encoder base de 278M procesa típicamente cientos de secuencias por segundo en una GPU moderna con lotes de 32 y secuencias de 128 tokens, pero este dato no está verificado para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AbdulrazaqKamarkhail/pashto-sentiment-xlmr | 278M | no disponible (base: 512) | Clasificación de sentimiento en pastún | Apache 2.0 | Hugging Face (18 descargas) |
| xlm-roberta-base (Facebook AI) | 278M | 512 | Modelo base multilingüe, sin ajuste de sentimiento | MIT | Hugging Face, ampliamente usado |
| bert-base-multilingual-cased (Google) | 178M | 512 | Modelo base multilingüe, sin ajuste de sentimiento | Apache 2.0 | Hugging Face |
| AfriBERTa / modelos de bajos recursos | variable | 512 | Modelos multilingües para lenguas de bajos recursos | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo porque el autor no ha publicado benchmarks. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no describe el dataset, las etiquetas, el proceso de entrenamiento ni la evaluación, lo que impide validar su calidad antes de usarlo en producción.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas: sin métricas publicadas, no se puede estimar la precisión real del modelo.
- Sesgos desconocidos: al no documentarse la composición del dataset, no es posible evaluar sesgos de género, etnia, dialecto o registro. El pastún tiene variantes dialectales (pastún del norte, del sur, etc.) que pueden estar desigualmente representadas.
- Limitación de contexto: como encoder XLM-RoBERTa, la entrada máxima es de 512 tokens, insuficiente para documentos largos sin truncamiento o segmentación.
- Cobertura lingüística incierta: aunque el nombre indica pastún, no se confirma si el modelo maneja pastún en escritura árabe-persa, transliteración latina o ambas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte. Al ser un ajuste fino sobre XLM-RoBERTa (MIT), la licencia Apache 2.0 es compatible.
- Madurez del repositorio: 18 descargas y 0 likes indican un modelo recién publicado y sin validación por la comunidad. No se recomienda su uso en producción sin una evaluación propia sobre datos representativos.
- Fecha de creación futura (2026-12-02): el repositorio muestra una fecha de creación posterior a la actual, lo que sugiere un posible error de metadatos o una publicación programada; conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/AbdulrazaqKamarkhail/pashto-sentiment-xlmr
- XLM-RoBERTa (modelo base): https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper de XLM-RoBERTa: https://arxiv.org/abs/1911.02116
- Repositorio de fairseq (preentrenamiento de XLM-R): https://github.com/facebookresearch/fairseq
- Documentación de Transformers para clasificación de secuencias: https://huggingface.co/docs/transformers/tasks/sequence_classification
