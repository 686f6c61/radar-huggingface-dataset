# mahmudnosirov/context-extractor

## Resumen

Context Extractor es un modelo de extracción de frases relevantes para una consulta (query-focused sentence extraction) desarrollado por el usuario de Hugging Face mahmudnosirov. Recibe como entrada un par formado por una consulta de búsqueda y un texto, y devuelve una puntuación de relevancia por cada frase del texto, de modo que solo se conservan los fragmentos que responden a la consulta. Su propósito práctico es reducir textos largos antes de pasarlos a un LLM, ahorrando tokens y mejorando la precisión del contexto.

El modelo parte de mMiniLMv2-L6-H384, un transformer destilado de XLM-R Large, y se ha afinado como cross-encoder de token classification con 106.846.465 parámetros y 6 capas. Está especializado en uzbeko (alfabeto latino y cirílico) y ruso, los dos idiomas mayoritarios del corpus de medios de Uzbekistán con el que se entrenó. La ventana de entrada es de 512 tokens y los textos más largos se procesan por ventanas.

Su relevancia actual radica en que ofrece una etapa de filtrado barata y rápida (el autor afirma que es 10 veces más rápida que XLM-R Large) para pipelines RAG y de búsqueda en lenguas de bajos recursos, donde los modelos grandes multilingües resultan caros. El modelo se distribuye en formato safetensors bajo la librería transformers con pipeline de token-classification.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mMiniLMv2-L6-H384, destilado de XLM-R Large), cross-encoder con cabeza de token classification |
| Parametros totales | 106.846.465 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por ventana; textos largos se leen en ventanas |
| Tipos de cuantizacion | no disponible (el repo solo incluye safetensors en float32/float16 segun dispositivo) |
| Idiomas soportados | uzbeko (latino y cirilico) y ruso |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Capas | 6 |
| Dimension oculta | 384 |
| Tamano del repo | 0,9 GB |
| Pipeline | token-classification |
| Modelo base | nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large |
| Descargas | 94 |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de 6 capas y 384 dimensiones ocultas, inicializado desde mMiniLMv2-L6-H384, que a su vez es un destilado de XLM-R Large. Sobre esa base se añade una cabeza de clasificación por token que produce un logit binario por token; la puntuación de una frase es la media de los logits de sus tokens. El modelo se usa como cross-encoder: la consulta y el texto se concatenan en el formato `<s> query </s></s> text </s>` y se procesan conjuntamente, de modo que la atención cruza ambas secuencias.

El entrenamiento se realizó en tres fases. Primero, un pase de masked-word training sobre 479 millones de tokens de textos públicos de Telegram y YouTube de Uzbekistán (51% uzbeko en latino, 21,5% uzbeko en cirílico y 27% ruso). Después, una etapa 1 de puntuación de frases con 16,2 millones de pares (consulta, texto) generados a partir de 97.423 consultas escritas por Gemini sobre textos aleatorios de tres semanas, con candidatos recuperados por similitud semántica mediante multilingual-e5-large-instruct y etiquetado de fragmentos de hasta unos 150 caracteres; una época sobre 2,79 mil millones de tokens con learning rate 5e-5. La etapa 2 continuó con 19,1 millones de pares nuevos de 114.516 consultas, incluyendo estilos variados (otro alfabeto, otro idioma, pregunta, vaga, con errores, nombre propio, tema cercano no respondido) y las grafías reales de entidades; el etiquetado se hizo con Gemini por triple anotación y mayoría, con pérdida de entropía cruzada binaria por token, AdamW, learning rate 2e-5, weight decay 0,01, batches de 16.384 tokens y aproximadamente 52 minutos en una RTX PRO 6000.

## Capacidades

- Extracción de frases relevantes para una consulta dentro de un texto, con una puntuación numérica por frase.
- Filtrado y compresión de contexto antes de pasarlo a un LLM, eliminando fragmentos que no responden a la consulta.
- Procesamiento de textos largos mediante ventanas de 512 tokens gestionadas por el script `predict.py`.
- Manejo de consultas en distintos estilos: misma lengua que el texto, otro alfabeto, otro idioma, preguntas, consultas vagas, con errores ortográficos o nombres propios.
- Soporte de uzbeko en alfabeto latino y cirílico, y de ruso.
- Segmentación en frases de hasta unos 150 caracteres, uniendo piezas muy cortas a sus vecinas.
- API programática mediante `transformers` (AutoModelForTokenClassification) y mediante el script `predict.py` con función `score()` y uso por línea de comandos.
- No soporta tool calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Filtrado previo en pipelines RAG: dado un conjunto de documentos recuperados, el modelo puntúa cada frase frente a la consulta del usuario y solo se envían al LLM generador las frases con puntuación positiva, reduciendo el coste en tokens y el ruido en el contexto.
- Búsqueda en medios uzbekos y rusos: integrado en un buscador sobre canales de Telegram y YouTube de Uzbekistán, permite resaltar el fragmento exacto que responde a la consulta del usuario en lugar de devolver el texto completo.
- Resumen extractivo guiado por pregunta: para un artículo o transcripción larga, se pasa la pregunta del usuario y se conservan únicamente las frases que la responden, generando un resumen centrado en la consulta sin necesidad de un modelo generativo.
- Moderación y curación de contenido: identificación de fragmentos de un mensaje o hilo que tratan un tema concreto (por ejemplo, una entidad o un evento) para su revisión o etiquetado posterior.
- Atención al cliente sobre base documental: localización de los pasajes de la documentación interna que responden a la consulta del cliente antes de que un LLM componga la respuesta, con contexto más corto y relevante.
- Preprocesado para anotación humana: el modelo propone las frases candidatas relevantes y el anotador solo revisa esas, acelerando la creación de datasets de evaluación o de entrenamiento en uzbeko y ruso.
- Deduplicación y enrutado de consultas: puntuación de la relevancia de un texto frente a varias consultas candidatas para decidir a qué cola o categoría asignarlo.

## Benchmarks y rendimiento

El autor publica una única métrica de evaluación sobre 500 consultas de dos meses excluidos del entrenamiento (septiembre de 2026 y octubre de 2025): 86.275 pares (consulta, texto), 835.331 fragmentos, de los cuales 48.341 fueron seleccionados. Cada texto fue marcado por Gemini tres veces.

| Metrica | Valor |
|---|---|
| AUC de fragmento (seleccionado vs no seleccionado) | 0,972 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas generativas en la información disponible, ya que el modelo no es generativo. Tampoco se ofrecen comparaciones numéricas con modelos alternativos más allá de la afirmación cualitativa de ser 10 veces más rápido que XLM-R Large.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, alrededor de 0,43 GB para los pesos (107M parámetros); en float16, alrededor de 0,21 GB, más memoria para activaciones y el texto de entrada.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el autor menciona una RTX PRO 6000 para el entrenamiento, pero la inferencia es muy ligera.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna e incluso en iGPU con suficiente memoria compartida; también funciona en CPU en float32.
- Opciones de despliegue: `transformers` (AutoModelForTokenClassification), el script `predict.py` incluido en el repo, y servidores compatibles con el pipeline de token-classification (por ejemplo, TGI o endpoints de Hugging Face). No se documenta soporte de llama.cpp, Ollama o vLLM.
- Latencia y throughput: no se publican cifras concretas; el autor indica que es 10 veces más rápido que XLM-R Large.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Tarea | Licencia |
|---|---|---|---|---|---|
| Context Extractor (este) | 106,8M | 512 tokens por ventana | uz, ru | Extracción de frases por consulta | no disponible |
| XLM-R Large | 560M | 512 tokens | 100 idiomas | Encoder multilingüe general | MIT |
| mMiniLMv2-L6-H384 | ~107M | 512 tokens | multilingüe | Encoder destilado general | MIT |
| multilingual-e5-large-instruct | 560M | 512 tokens | multilingüe | Embeddings de recuperación | MIT |

El modelo se diferencia de los encoders generales en que está afinado específicamente para la tarea de puntuar fragmentos frente a una consulta, con datos de uzbeko y ruso, y en que es aproximadamente 10 veces más rápido que XLM-R Large según el autor. No se dispone de comparaciones de rendimiento publicadas frente a alternativas en la misma tarea.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo en producción.
- Cobertura lingüística limitada a uzbeko (latino y cirílico) y ruso; el rendimiento en otros idiomas no está evaluado.
- Ventana de 512 tokens: los textos largos requieren segmentación por ventanas, lo que puede perder dependencias entre fragmentos alejados.
- El modelo fue entrenado con frases de hasta unos 150 caracteres; frases mucho más largas pueden degradar la puntuación.
- Riesgo de sesgo derivado del corpus de medios de Uzbekistán (Telegram, YouTube), que puede sobrerrepresentar ciertos temas, registros y puntos de vista.
- Riesgo de alucinación en el sentido de marcar como relevantes fragmentos que mencionan entidades o temas cercanos pero no responden a la consulta; el entrenamiento incluye ejemplos negativos de este tipo, pero no lo elimina.
- Las etiquetas de entrenamiento y evaluación provienen de anotaciones de Gemini, por lo que el modelo hereda los sesgos y errores del anotador automático.
- No es un modelo generativo: no produce texto, solo puntuaciones por frase; requiere un componente adicional para la segmentación y el ensamblaje final.
- El repositorio tiene pocas descargas (94) y ningún like, lo que sugiere una validación externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahmudnosirov/context-extractor
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large
- Dataset de entrenamiento: https://huggingface.co/datasets/mahmudnosirov/uzbekistan-media-2025-2026
