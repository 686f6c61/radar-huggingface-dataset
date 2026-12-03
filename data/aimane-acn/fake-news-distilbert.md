# aimane-acn/fake-news-distilbert

## Resumen

fake-news-distilbert es un modelo de clasificación de texto publicado en Hugging Face por el usuario aimane-acn bajo licencia Apache 2.0. Se trata de un ajuste fino de DistilBERT, la variante destilada de BERT desarrollada originalmente por Hugging Face, orientado a la detección de noticias falsas. El repositorio contiene pesos en formato safetensors con 66.955.010 parámetros, lo que corresponde a la arquitectura estándar de DistilBERT (66 millones de parámetros, 6 capas, 12 cabezas de atención y una dimensión oculta de 768).

El modelo resuelve una tarea concreta de clasificación binaria o multiclase de textos periodísticos, presumiblemente etiquetando contenido como falso o veraz. Su relevancia práctica deriva de su tamaño reducido: al tratarse de un encoder de 66 millones de parámetros, es viable ejecutarlo en CPU y en GPUs de consumo con requisitos de memoria muy bajos, lo que lo hace atractivo para pipelines de moderación de contenido a gran escala donde el coste por inferencia es determinante.

No obstante, la información pública disponible es extremadamente escasa. La model card no incluye descripción del dataset de entrenamiento, métricas de evaluación, idiomas soportados ni detalles sobre el procedimiento de ajuste. El repositorio tiene 28 descargas y 1 like, lo que indica un uso muy limitado y ninguna validación por parte de la comunidad. Cualquier evaluación de su calidad debe hacerse, por tanto, mediante pruebas propias sobre datos representativos del dominio objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (límite arquitectónico estándar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización dinámica a int8 mediante PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es DistilBERT, un transformer encoder de 6 capas con 768 dimensiones ocultas y 12 cabezas de atención por capa, obtenido mediante destilación por conocimiento a partir de BERT-base. DistilBERT conserva aproximadamente el 97 % del rendimiento de BERT-base en tareas de comprensión del lenguaje (GLUE) con un 40 % menos de parámetros y una velocidad de inferencia unas dos veces superior. El modelo base emplea tokenización WordPiece con un vocabulario de 30.522 tokens y una longitud máxima de secuencia de 512 tokens.

Sobre el entrenamiento específico de este ajuste no hay información: la model card no documenta el dataset utilizado, el número de épocas, la función de pérdida, la composición de las etiquetas ni si hubo validación o evaluación. Tampoco se indica si el ajuste se realizó sobre un corpus en inglés, en otro idioma o multilingüe. Esta ausencia de documentación impide reproducir el entrenamiento o estimar su calidad de forma indirecta.

## Capacidades

- Clasificación de texto: el modelo está diseñado para etiquetar textos, presumiblemente en la tarea de detección de noticias falsas (clasificación binaria o multiclase).
- Encoder bidireccional: al ser un modelo tipo BERT, no genera texto libre; produce representaciones contextuales y logits de clasificación.
- Longitud de entrada: hasta 512 tokens por secuencia, adecuado para titulares, párrafos y artículos cortos.
- No soporta tool calling ni function calling: es un modelo de clasificación, no un modelo generativo con soporte de herramientas.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; no se especifica el idioma de entrenamiento.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Moderación de contenido en plataformas de noticias: el modelo puede puntuar titulares y cuerpos de artículo para señalar candidatos a desinformación antes de la revisión humana, aprovechando su bajo coste de inferencia para procesar grandes volúmenes.
- Filtrado previo en agregadores RSS: integrado como primer clasificador en un pipeline que descarte contenido sospechoso y lo derive a sistemas más costosos o a revisores humanos, gracias a sus 66 millones de parámetros y su viabilidad en CPU.
- Señal auxiliar en verificadores de hechos: usar la probabilidad de salida como una característica más dentro de un sistema de verificación que combine múltiples fuentes, sin depender exclusivamente de este modelo.
- Investigación académica sobre detección de desinformación: servir como línea base ligera para comparar contra modelos mayores en experimentos de clasificación, con la ventaja de que cabe en cualquier GPU de consumo.
- Clasificación por lotes en entornos con recursos limitados: desplegado con cuantización dinámica int8 en servidores sin GPU, procesando miles de documentos por hora con un consumo de memoria inferior a 1 GB.
- Prototipado rápido de clasificadores de texto: reutilizar la cabeza de clasificación como punto de partida para ajustes adicionales sobre dominios específicos (política, salud, finanzas) cuando se dispone de datos etiquetados propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de exactitud, F1, precisión o recall, ni comparaciones con otros modelos. Tampoco hay información sobre el conjunto de evaluación empleado ni sobre el equilibrio de clases del dataset de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para los pesos (66,9 M de parámetros × 4 bytes), más activaciones y overhead del runtime; en la práctica, menos de 1 GB en total.
- VRAM estimada con cuantización int8: aproximadamente 70 MB para los pesos; el modelo completo cabe holgadamente en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencias de decenas de milisegundos por secuencia corta. En GPU, cualquier tarjeta con al menos 2 GB de VRAM es suficiente (GTX 1050, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en todas las GPU de consumo modernas e incluso en placas integradas con suficiente memoria del sistema.
- Opciones de despliegue: Hugging Face Transformers (PyTorch), pipeline de clasificación de texto, TorchScript, ONNX Runtime, así como exportación a otros runtimes de inferencia. No hay evidencia de que existan pesos en formato GGUF para llama.cpp u Ollama, dado que el repositorio solo contiene safetensors.
- Latencia y throughput estimados: no disponibles de forma oficial. Por el tamaño del modelo, es razonable esperar miles de inferencias por segundo en GPU para secuencias cortas y cientos por segundo en CPU multinúcleo, aunque estas cifras no están verificadas para este ajuste concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aimane-acn/fake-news-distilbert | 66,9 M | 512 tokens | Clasificación de noticias falsas | Apache 2.0 | Hugging Face, 28 descargas |
| distilbert-base-uncased (Hugging Face) | 66,9 M | 512 tokens | Modelo base general (requiere ajuste) | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased (Google) | 110 M | 512 tokens | Modelo base general (requiere ajuste) | Apache 2.0 | Hugging Face, ampliamente usado |
| roberta-base (Meta) | 125 M | 512 tokens | Modelo base general (requiere ajuste) | MIT | Hugging Face, ampliamente usado |

La comparación relevante es contra los modelos base de la misma familia: este ajuste parte de DistilBERT y hereda su tamaño y coste, pero no dispone de la documentación ni de la validación comunitaria de los modelos base oficiales. Frente a BERT-base o RoBERTa-base, ofrece menor coste computacional a cambio de una capacidad de representación algo inferior, aunque la diferencia real en la tarea concreta no puede evaluarse sin métricas publicadas.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento: se desconoce la procedencia de los datos, el idioma, el equilibrio de clases y el posible sesgo político o temático.
- Riesgo elevado de alucinación en el sentido de clasificaciones erróneas: sin métricas publicadas no hay forma de estimar la precisión real fuera del conjunto de entrenamiento.
- Sesgos desconocidos: al no documentarse la composición del corpus, no puede descartarse un sesgo sistemático hacia determinadas fuentes, ideologías o estilos de redacción.
- Limitación de contexto: 512 tokens máximo; los artículos largos deben truncarse o dividirse, lo que puede degradar la clasificación.
- Idiomas: no se especifica el idioma de entrenamiento; no debe asumirse que funcione correctamente en castellano sin validación previa.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías sobre el rendimiento ni sobre la idoneidad para producción.
- Falta de validación comunitaria: 28 descargas y 1 like indican que el modelo no ha sido auditado por terceros; no es recomendable usarlo como única señal en sistemas de moderación o verificación.
- Riesgo de uso indebido: clasificar contenido periodístico como falso sin supervisión humana puede tener consecuencias reputacionales y legales; debe combinarse con revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aimane-acn/fake-news-distilbert
- DistilBERT (paper original, Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- BERT (paper original, Devlin et al., 2018): https://arxiv.org/abs/1810.04805
- Documentación de DistilBERT en Hugging Face: https://huggingface.co/docs/transformers/model_doc/distilbert
- Modelo base distilbert-base-uncased: https://huggingface.co/distilbert-base-uncased
