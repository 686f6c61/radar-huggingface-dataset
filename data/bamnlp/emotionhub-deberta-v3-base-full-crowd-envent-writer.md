# bamnlp/emotionhub-deberta-v3-base-full-crowd-envent-writer

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-full-crowd-envent-writer` es un clasificador de emociones en texto en inglés, desarrollado por el grupo BamNLP de la Universidad de Bamberg en el marco del proyecto emotionanalysis.de. Se trata de un ajuste fino (fine-tuning) del modelo base `microsoft/deberta-v3-base` para la tarea de clasificación multietiqueta de emociones, donde cada emoción recibe una probabilidad independiente y se predice si supera un umbral específico ajustado por el autor.

El modelo resuelve el problema del análisis emocional granular en texto, distinguiendo doce categorías (ira, asco, miedo, alegría, tristeza, sorpresa, vergüenza/culpa, confianza, ninguna, aburrimiento, orgullo y alivio). Su relevancia radica en que emplea el corpus crowd-enVent en su variante de escritor, basado en la teoría de evaluación dimensional de emociones, lo que permite un etiquetado emocional más rico que los esquemas clásicos de seis emociones básicas.

Con 184 millones de parámetros, un contexto de entrada de hasta 256 tokens (según el ejemplo de uso de la model card) y pesos en float16, es un modelo compacto y desplegable en infraestructura modesta, orientado a investigación en análisis emocional y a aplicaciones de procesamiento de lenguaje natural en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) para clasificación de secuencias |
| Parametros totales | 184.431.372 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (según el ejemplo de truncation de la model card) |
| Tipos de cuantizacion | Pesos publicados en float16; cuantizaciones GGUF/INT8 no disponibles oficialmente |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors, transformers |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura DeBERTa-v3-base, un transformer encoder con atención desacoplada y embeddings de posición relativos mejorados respecto a DeBERTa-v2 (el tag de la librería indica `deberta-v2` por compatibilidad de implementación). Sobre la cabeza del modelo base se añade una capa de clasificación multietiqueta con doce salidas, una por emoción, aplicando una función sigmoide sobre los logits para obtener probabilidades independientes por etiqueta.

El ajuste fino se realizó sobre el corpus crowd-enVent en su variante de escritor, descrito en el trabajo de Troiano, Oberländer y Klinger (2023) sobre modelado dimensional de emociones con teorías de evaluación, publicado en Computational Linguistics. El autor indica que el entrenamiento se realizó con la semilla 13 y reporta un macro-F1 de validación de 0,642. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un clasificador). Los umbrales de decisión por emoción están ajustados y se distribuyen en el fichero `card.json` del repositorio.

## Capacidades

- Clasificación multietiqueta de emociones en texto en inglés con doce categorías: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, boredom, pride y relief.
- Salida de una probabilidad independiente por emoción mediante sigmoide sobre los logits.
- Predicción basada en umbrales ajustados por emoción (por ejemplo, sadness 0.90, trust 0.30, fear 0.40), lo que permite calibrar la sensibilidad del modelo.
- Mecanismo de respaldo: si ninguna emoción supera su umbral, se devuelve la más probable.
- Procesamiento por lotes con padding y truncación a 256 tokens.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Análisis de sentimiento emocional en redes sociales: el modelo permite etiquetar publicaciones con múltiples emociones simultáneas (por ejemplo, alegría y orgullo), útil para estudios de opinión pública y monitorización de marca.
- Moderación de comunidades online: detección de textos con alta probabilidad de ira o asco para priorizar revisiones humanas en foros y plataformas de comentarios.
- Investigación en psicología computacional: análisis de corpus de textos narrativos o diarios personales para estudiar la distribución de emociones como vergüenza/culpa o alivio, gracias a las etiquetas adicionales más allá de las seis básicas.
- Atención al cliente: clasificación automática de tickets y reseñas según la emoción dominante para enrutar casos de frustración o enfado a agentes especializados.
- Análisis de reseñas de productos: detección de emociones como sorpresa o aburrimiento en opiniones de usuarios, complementando el análisis de polaridad tradicional.
- Sistemas de recomendación sensibles al estado emocional: uso de las probabilidades por emoción como features en pipelines de personalización de contenido.
- Investigación en teoría de evaluación emocional: validación de hipótesis sobre la relación entre dimensiones de appraisal y etiquetas emocionales en textos en inglés.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0,642 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,4 GB para los pesos, más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB en GPU.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4090, GTX 1660, e incluso en CPU para volúmenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesamiento por lotes a gran escala.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (según tag `text-embeddings-inference`), endpoints compatibles de Hugging Face; no se menciona soporte nativo en llama.cpp u Ollama al ser un modelo de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo de 184 M de parámetros, se espera latencia de milisegundos por lote en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-crowd-envent-writer | 184 M | 256 tokens | Clasificación multietiqueta de emociones (12 etiquetas) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens | Modelo base (encoder) | MIT | Hugging Face |
| Modelos de emoción tipo GoEmotions (RoBERTa-base) | ~125 M | 512 tokens | Clasificación de emociones (27 etiquetas GoEmotions) | Varía (MIT/Apache) | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada. La comparación se limita a parámetros, contexto, tarea y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre un corpus específico (crowd-enVent), puede reflejar sesgos de anotación y de dominio.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir falsos positivos o negativos en la clasificación, especialmente en textos ambiguos o irónicos.
- Limitación de idioma: solo inglés; su uso en otros idiomas no está validado.
- Limitación de contexto: truncación a 256 tokens; textos más largos pierden información.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es necesario citar los papers del corpus de entrenamiento según indica el autor.
- Caveat para producción: los umbrales están ajustados para el corpus de validación; pueden requerir recalibración en dominios distintos. El macro-F1 de 0,642 indica un rendimiento moderado, no apto para decisiones críticas sin supervisión humana.
- El modelo no es generativo ni soporta agentes, tool calling o razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-crowd-envent-writer
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset crowd-enVent (writer): https://www.emotionanalysis.de/datasets/#crowd-envent@writer
- Paper de referencia: Troiano, Oberländer, Klinger (2023). Dimensional Modeling of Emotions in Text with Appraisal Theories. Computational Linguistics 49(1). https://doi.org/10.1162/coli_a_00461
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
