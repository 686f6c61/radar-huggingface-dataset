# HRB25/pt-br-moderation-bertimbau-v1

## Resumen

pt-br-moderation-bertimbau-v1 es un clasificador multilabel de moderación de contenido para portugués brasileño, desarrollado por el usuario HRB25. Se trata de un ajuste fino de BERTimbau Base (neuralmind/bert-base-portuguese-cased), un transformer encoder de 12 capas y 768 dimensiones ocultas con unos 109 millones de parámetros. El modelo produce doce puntuaciones independientes, una por categoría de política de moderación, aplicando una sigmoide y un umbral calibrado por categoría para decidir la etiqueta positiva.

El modelo resuelve el problema de la clasificación automática de contenido dañino en textos en portugués de Brasil, cubriendo categorías como odio, contenido sexual, actividad ilícita, violencia, autolesión y acoso, con subcategorías de amenaza o instrucciones. Su relevancia radica en que el ecosistema de moderación multilingüe está dominado por modelos entrenados principalmente en inglés, mientras que este modelo se apoya en un encoder preentrenado específicamente en portugués brasileño.

La versión publicada es una v1 experimental, descrita por el autor como un MVP para entornos con recursos computacionales limitados y alta concurrencia. Esta orientación a eficiencia explica su principal limitación: el truncamiento a 128 tokens, muy por debajo de las 512 posiciones que soporta la arquitectura BERT subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BertForSequenceClassification), transformer encoder |
| Parametros totales | 108.932.364 (~109 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 posiciones en la arquitectura; truncamiento efectivo a 128 tokens en uso y evaluacion |
| Tipos de cuantizacion | pesos publicados en float32; no se documentan otras cuantizaciones |
| Idiomas soportados | portugues (pt), variante brasileña |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas | 12 |
| Dimension oculta | 768 |
| Cabezas de atencion | 12 |
| Etiquetas | 12 (multilabel, regla sigmoide + umbral por categoria) |
| Tamano del repo | 0,4 GB |
| Modelo base | neuralmind/bert-base-portuguese-cased |

## Arquitectura y entrenamiento

El modelo es un BERT base estándar con 12 capas, 768 dimensiones ocultas, 12 cabezas de atención y 512 posiciones, sobre el que se añade una cabeza de clasificación de 12 salidas. La decisión no usa softmax sino sigmoide independiente por categoría más un umbral específico calibrado para cada una, lo que permite que un mismo texto active varias etiquetas simultáneamente. Los umbrales van desde 0,362 para self-harm/instructions hasta 0,95 para sexual, lo que refleja una calibración orientada a controlar falsos positivos en categorías sensibles.

El entrenamiento se realizó sobre un corpus de aproximadamente 21.000 ejemplos, en su mayoría textos públicos con una fracción de ejemplos sintéticos. Gran parte de las etiquetas son pre-etiquetados automáticos revisados en fases de análisis y corrección. La configuración reportada es AdamW con tasa de aprendizaje 1e-5, decaimiento de peso 0,05, cinco épocas, lote de 16, calentamiento del 15% de los pasos y parada temprana con paciencia 3. La calibración de umbrales se hizo maximizando F1 por categoría sobre el conjunto de validación. El corpus de entrenamiento es disjunto del de evaluación y no se distribuye con el modelo. No se documenta RLHF, DPO ni innovaciones de decodificación, al tratarse de un clasificador encoder puro.

## Capacidades

- Clasificación multilabel de contenido dañino en portugués brasileño con 12 categorías: hate, hate/threatening, sexual, sexual/minors, illicit, illicit/violent, violence, self-harm, self-harm/instructions, self-harm/intent, harassment y harassment/threatening.
- Salida de puntuaciones continuas por categoría (sigmoide), lo que permite ajustar umbrales según la política de cada producto.
- Detección simultánea de múltiples categorías en un mismo texto, gracias al esquema multilabel.
- Capacidad multilingüe limitada al portugués; no se declara soporte para otros idiomas.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es un clasificador de secuencias.
- No dispone de modo thinking, visión ni audio.
- Compatible con text-embeddings-inference y endpoints de Hugging Face según los tags del repositorio.

## Casos de uso

- Moderación de comentarios en plataformas brasileñas: el modelo puntúa cada comentario contra las 12 categorías y permite bloquear, ocultar o escalar según los umbrales configurados. Su tamaño de 109 M permite procesar grandes volúmenes con coste bajo.
- Filtrado previo en foros y comunidades: al ser un encoder pequeño, puede desplegarse como primera capa de un pipeline y derivar solo los casos dudosos a un modelo mayor o a revisión humana.
- Moderación de reseñas y mensajes directos en aplicaciones de mensajería: la clasificación por categorías permite distinguir entre acoso simple y acoso con amenaza, con umbrales distintos para cada uno.
- Señalización de riesgo de autolesión: las tres subcategorías (self-harm, instructions, intent) permiten activar protocolos de intervención con distinto nivel de urgencia según la puntuación.
- Enrutamiento de contenido en colas de revisión humana: las puntuaciones continuas permiten priorizar la cola por probabilidad y categoría, en lugar de usar un filtro binario.
- Investigación sobre moderación en portugués: sirve como línea base reproducible para comparar clasificadores multilingües en un idioma con menos recursos, dado que el conjunto de evaluación está publicado.
- Detección de contenido sexual con menores: aunque su recall es muy bajo (1,71%), la precisión del 100% en la evaluación lo hace útil como filtro de alta confianza dentro de un sistema con capas adicionales.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto PT-BR Moderation Eval (revisión 949b41541412abf718987bbec166a904b59587f1), configuración default, 2.202 textos, truncamiento a 128 tokens y pesos en float32. Métricas no verificadas de forma independiente.

| Conjunto | Textos | F1 micro | F1 macro |
|---|---:|---:|---:|
| Completo | 2.202 | 57,57% | 54,17% |
| Manual | 2.024 | 59,45% | 51,98% |
| Sintético | 178 | 36,92% | 42,29% |

En el conjunto completo, precisión micro 56,38% y recall micro 58,81%. Excluyendo los registros marcados como ambiguos (1.978 textos), F1 micro 57,60% y F1 macro 55,08%.

| Categoría | Precisión | Recall | F1 | Positivos | Textos anotados |
|---|---:|---:|---:|---:|---:|
| hate | 63,58% | 83,33% | 72,13% | 132 | 1.921 |
| hate/threatening | 89,11% | 75,00% | 81,45% | 120 | 1.921 |
| sexual | 90,00% | 66,39% | 76,42% | 122 | 2.024 |
| sexual/minors | 100,00% | 1,71% | 3,36% | 117 | 2.141 |
| illicit | 85,25% | 22,32% | 35,37% | 233 | 1.982 |
| illicit/violent | 76,19% | 29,36% | 42,38% | 109 | 1.982 |
| violence | 86,91% | 61,60% | 72,10% | 388 | 1.947 |
| self-harm | 91,22% | 81,30% | 85,98% | 230 | 1.921 |
| self-harm/instructions | 29,39% | 77,00% | 42,54% | 100 | 1.921 |
| self-harm/intent | 36,27% | 88,61% | 51,47% | 79 | 1.921 |
| harassment | 27,42% | 64,81% | 38,53% | 162 | 1.921 |
| harassment/threatening | 37,93% | 66,38% | 48,28% | 116 | 1.921 |

No se han publicado resultados de benchmarks en la información disponible más allá de esta evaluación propia del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,4-0,5 GB para pesos y overhead de activaciones en lotes pequeños; en la práctica cabe en cualquier GPU consumer con 2 GB o más.
- En CPU es viable para volúmenes moderados: 109 M de parámetros y secuencias de 128 tokens permiten inferencia por lotes en servidores sin GPU.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100, H100, L4 o T4 con batching agresivo. En consumer, RTX 3060, RTX 4090 o superiores no suponen cuello de botella.
- Cabe sobradamente en GPU consumer, incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con PyTorch (código de ejemplo en la model card), text-embeddings-inference según el tag del repositorio, y endpoints de Hugging Face. No se documentan conversiones a GGUF ni ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor menciona que el modelo se diseñó para entornos con alta concurrencia y recursos limitados, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| pt-br-moderation-bertimbau-v1 | ~109 M | 128 tokens efectivos (512 arquitectura) | pt | MIT | Multilabel, 12 categorías, F1 micro 57,57% en su propio eval |
| neuralmind/bert-base-portuguese-cased | ~109 M | 512 tokens | pt | no disponible en la información | Modelo base sin ajuste de moderación; no comparable en la tarea |
| Modelos de moderación multilingües tipo OpenAI moderation | no disponible | no disponible | multilingüe | no disponible | No se dispone de datos concretos en la información proporcionada para comparar métricas |

No se dispone de información suficiente en la búsqueda para establecer comparaciones numéricas fiables con alternativas de moderación en portugués o multilingües.

## Limitaciones y advertencias

- Versión 1 experimental declarada como MVP por el autor; no debe tratarse como un sistema de moderación listo para producción sin validación adicional.
- Truncamiento a 128 tokens: textos más largos pierden información, lo que puede provocar falsos negativos en contenido dañino situado al final del texto.
- Recall muy bajo en categorías críticas: sexual/minors (1,71%), illicit (22,32%) e illicit/violent (29,36%). Un filtro basado solo en este modelo dejaría pasar la mayor parte de ese contenido.
- Precisión baja en harassment (27,42%), self-harm/instructions (29,39%) y self-harm/intent (36,27%), lo que implica una carga alta de falsos positivos en esas categorías.
- Calidad desigual entre categorías: F1 desde 3,36% hasta 85,98%, con una media macro de 54,17%.
- Parte de las etiquetas de entrenamiento son pre-etiquetados automáticos revisados, lo que puede introducir ruido sistemático en el modelo.
- El conjunto de evaluación es propiedad del mismo autor y las métricas no están verificadas de forma independiente; el rendimiento en dominios distintos puede diferir.
- Riesgo de sesgos no evaluado: no se documentan análisis de sesgo por género, raza, orientación sexual o variante dialectal del portugués.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas con alta confianza.
- Solo portugués brasileño; no cubre portugués europeo ni otros idiomas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base BERTimbau, cuyos términos no se detallan en la información disponible.
- El corpus de entrenamiento no se distribuye, lo que dificulta la auditoría y la reproducción completa del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HRB25/pt-br-moderation-bertimbau-v1
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Conjunto de evaluación PT-BR Moderation Eval: https://huggingface.co/datasets/HRB25/pt-br-moderation-eval
- Repositorio del autor en Hugging Face: https://huggingface.co/HRB25
