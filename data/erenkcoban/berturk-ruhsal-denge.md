# erenkcoban/berturk-ruhsal-denge

## Resumen

berturk-ruhsal-denge es un modelo de clasificación de texto publicado en Hugging Face por el usuario erenkcoban. Se trata de un fine-tuning de BERTurk, la variante de BERT entrenada específicamente para turco por el equipo de DBMDZ, sobre un corpus o tarea que el autor no documenta en la model card. El nombre sugiere un ajuste orientado al análisis de sentimiento o a la detección de estados emocionales ("ruhsal" remite a lo psicológico o anímico en turco, y "denge" a equilibrio), pero esta interpretación no está confirmada por ninguna documentación oficial.

El modelo cuenta con 110.623.496 parámetros, lo que coincide con la arquitectura BERT-base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención). El repositorio ocupa 0,4 GB e incluye pesos en formato safetensors, lo que facilita su carga con la librería transformers y su despliegue mediante text-embeddings-inference. La licencia, los idiomas soportados y los datos de entrenamiento no están declarados.

La relevancia de este modelo es limitada en el momento de redactar esta ficha: registra cero descargas y cero "likes", y la model card es la plantilla autogenerada por Hugging Face sin ningún apartado completado. Debe evaluarse, por tanto, como un artefacto experimental o de investigación personal, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only), presumiblemente BERTurk base |
| Parametros totales | 110.623.496 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERT base suele limitarse a 512 tokens, sin confirmar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (por el nombre y el preentrenamiento, probablemente turco) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-only de tipo BERT, con 110,6 millones de parámetros, cifra idéntica a la de BERT-base y a la de BERTurk base. El modelo parte presumiblemente de los pesos de BERTurk (DBMDZ), preentrenado sobre un corpus extenso de texto turco, y se ha sometido a un fine-tuning de clasificación de texto cuya naturaleza exacta se desconoce: la model card no especifica el dataset, el número de épocas, la función de pérdida ni si se emplearon técnicas de regularización o balanceo de clases.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (poco habitual en modelos encoder-only de clasificación) ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se documenta el régimen de precisión (fp32, fp16, bf16) ni la infraestructura de cómputo empleada.

## Capacidades

- Clasificación de texto: el pipeline declarado es text-classification, por lo que el modelo emite etiquetas y puntuaciones de probabilidad para una secuencia de entrada.
- Análisis de sentimiento o estados anímicos: el nombre del modelo sugiere este uso, aunque no está confirmado por la documentación.
- Procesamiento de turco: por herencia de BERTurk, se espera competencia en ese idioma, sin datos verificables.
- No soporta generación de texto, razonamiento multi-paso, código, matemáticas, visión ni audio.
- No hay evidencia de soporte de tool calling ni de capacidades de agente.
- Capacidades multilingües: no disponibles; el preentrenamiento de BERTurk es monolingüe turco.

## Casos de uso

- Moderación de comentarios en turco: el modelo puede clasificar reseñas o comentarios de usuarios en categorías predefinidas (positivo, negativo, tóxico), siempre que se valide antes la taxonomía real de salida.
- Monitorización de opiniones en redes sociales: integrado en un pipeline de ingesta, permitiría etiquetar grandes volúmenes de texto turco con un coste de cómputo bajo (110 M de parámetros).
- Investigación académica en procesamiento de lenguaje natural turco: útil como línea base para comparar fine-tunings de BERTurk en tareas de clasificación.
- Enrutamiento de tickets de soporte: clasificar la consulta entrante por categoría o urgencia antes de derivarla a un agente humano.
- Análisis de encuestas abiertas: agregar respuestas de texto libre en categorías para su explotación estadística.
- Prototipado rápido: al ser un modelo pequeño (0,4 GB) y cargable con transformers, sirve para validar pipelines de clasificación antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,45 GB solo para pesos; con activaciones y overhead, menos de 1 GB.
- VRAM estimada en fp16: aproximadamente 0,22 GB para pesos.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1650 de 4 GB o incluso en CPU para lotes pequeños.
- GPU recomendadas: no se requiere GPU dedicada; una T4, L4 o RTX 3060 ofrecen throughput muy superior al necesario.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference (etiqueta declarada), y potencialmente ONNX Runtime o TorchScript previa conversión.
- Latencia y throughput estimados: no disponibles; para un BERT-base en una GPU moderna se espera un throughput de varios cientos a miles de secuencias por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| erenkcoban/berturk-ruhsal-denge | 110,6 M | no disponible | no disponible | Hugging Face, 0 descargas |
| dbmdz/bert-base-turkish-cased (BERTurk) | 110 M | 512 tokens | MIT (segun el repositorio original) | Hugging Face, ampliamente usado |
| dbmdz/bert-base-turkish-uncased | 110 M | 512 tokens | MIT | Hugging Face |
| xlm-roberta-base | 278 M | 512 tokens | MIT | Hugging Face, multilingue |

La comparativa se limita a parámetros y disponibilidad porque no hay resultados de rendimiento publicados para el modelo objeto de esta ficha. BERTurk es el punto de partida natural y la alternativa más documentada; xlm-roberta-base ofrece cobertura multilingüe a costa de triplicar el tamaño.

## Limitaciones y advertencias

- La model card está vacía (plantilla autogenerada): no hay información sobre datos de entrenamiento, etiquetas de salida, métricas ni sesgos.
- Riesgo elevado de alucinación en el sentido de clasificaciones erróneas no calibradas: sin métricas de validación, no se puede confiar en las probabilidades de salida.
- Sesgos desconocidos: al no documentarse el corpus de fine-tuning, no se puede evaluar el sesgo demográfico, político o de género.
- Licencia no declarada: el uso comercial es jurídicamente incierto y desaconsejable sin aclaración del autor.
- Idiomas: probablemente solo turco; no usar en castellano ni en otros idiomas sin validación previa.
- Contexto: si hereda la configuración de BERT base, se limita a 512 tokens; textos más largos requerirán truncamiento o segmentación.
- Cero descargas y cero "likes": no hay evidencia de uso comunitario ni de validación externa.
- Para producción, se recomienda sustituirlo por un fine-tuning propio sobre BERTurk con dataset y métricas documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erenkcoban/berturk-ruhsal-denge
- Paper de BERT (referenciado en los tags, arxiv:1910.09700): https://arxiv.org/abs/1910.09700
- Repositorio de BERTurk (DBMDZ): https://huggingface.co/dbmdz/bert-base-turkish-cased
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
