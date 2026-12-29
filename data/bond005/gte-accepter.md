# bond005/gte-accepter

## Resumen

`gte-accepter` es un modelo de clasificación de texto en pares (cross-encoder reranker) desarrollado por el usuario `bond005` y publicado en Hugging Face bajo licencia Apache 2.0. Su tarea es concreta: recibir dos resúmenes candidatos y devolver un logit escalar que indica cuál de los dos es gramaticalmente superior. Está ajustado a partir de `Alibaba-NLP/gte-multilingual-reranker-base` (306M parámetros) y soporta inglés y ruso.

El modelo nace del proyecto `itersum`, una biblioteca de resumen jerárquico para LLMs pequeños que, en cada paso de resumen, genera varios candidatos y necesita un criterio para elegir el mejor. `gte-accepter` ocupa exactamente ese rol: ser el árbitro gramatical entre candidatos. Su diseño pairwise (comparativo) evita la necesidad de calibración absoluta de puntuaciones, algo relevante porque los modelos profesores utilizados en el entrenamiento operan en escalas numéricas distintas.

Es relevante ahora porque demuestra una aproximación eficiente al control de calidad gramatical en pipelines de resumen multi-paso con modelos compactos: 306M parámetros, contexto de 8192 tokens y carga nativa con `transformers >= 5.23` sin `trust_remote_code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (base: Alibaba-NLP/gte-multilingual-reranker-base) |
| Parametros totales | 305.959.681 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (contexto del backbone); el ejemplo de uso trunca a 1024 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

`gte-accepter` es un cross-encoder derivado del reranker `gte-multilingual-reranker-base`, con 306M parámetros y ventana de 8192 tokens. El entrenamiento reformula la tarea de reranking: los dos textos a comparar (A y B) se empaquetan como `(instruction ∥ text_A, text_B)` en la entrada `(query, passage)` del cabezal preentrenado. La instrucción es fija y dependiente del idioma: en ruso «Какое из двух резюме грамматически лучше?» y en inglés «Which of the two summaries is grammatically better?».

Las etiquetas de entrenamiento son objetivos de preferencia suaves (`P(B≻A) = σ((p_B − p_A)/T)`, con T = 0.15), destilados de modelos profesores de aceptabilidad gramatical más grandes evaluados sobre el corpus `bond005/accept`. La puntuación de un resumen es la media de las puntuaciones de sus oraciones, y cualquier oración rota descalifica al texto. Cada par se entrenó en ambos órdenes, de modo que el modelo es simétrico. Como señal adicional se utilizó RuCoLA, un corpus de oraciones rusas con anotaciones humanas de error: un texto con etiqueta de error debe perder frente a otro de longitud equivalente sin ella. Los empates cercanos entre profesores se suavizan automáticamente mediante el objetivo suave.

El diseño pairwise se justifica en la model card por tres motivos: la tarea downstream es comparativa y no absoluta; las direcciones pairwise son invariantes a escala (los profesores puntúan en escalas distintas y no hace falta calibrar); y los objetivos suaves amortiguan el ruido de los profesores sin introducir umbrales duros.

## Capacidades

- Clasificación en pares: devuelve un logit escalar por par de textos; logit positivo indica que el segundo texto es gramaticalmente mejor que el primero.
- Juicio de aceptabilidad gramatical en inglés y ruso.
- Ranking de N candidatos comparando cada uno con una referencia común.
- Modelo simétrico: entrenado en ambos órdenes de cada par.
- Carga nativa con `transformers >= 5.23` (probado con 5.27.1) sin `trust_remote_code`.
- No modela legibilidad, factualidad ni fidelidad; no es un sistema de tool calling ni un agente.

## Casos de uso

- Selección de resúmenes en pipelines de resumen jerárquico: dado un conjunto de candidatos generados por un LLM pequeño, se comparan por pares o frente a una referencia para elegir el gramaticalmente más limpio. Es el caso de uso original en `itersum`.
- Control de calidad en generación de contenido periodístico o técnico: en un banco de borradores, descartar los que contienen errores gramaticales detectables frente a alternativas correctas.
- Filtrado de traducciones automáticas en inglés y ruso: comparar dos salidas de traductores y preferir la que presenta mejor corrección gramatical.
- Evaluación automática en aplicaciones educativas de escritura: dar señal comparativa entre versiones de un texto de un estudiante antes y después de una corrección, o entre dos correcciones propuestas.
- Validación de salidas de modelos de texto compactos en producción: actuar como juez ligero (306M) para decidir entre dos respuestas sin invocar un LLM grande adicional.
- Clasificación de pares en datasets de anotación: priorizar pares para revisión humana en función del logit, reduciendo el volumen de revisión.
- Ordenación de candidatos en pipelines de generación con múltiples decodificaciones (best-of-N): rankear N salidas frente a una referencia mediante comparaciones pairwise.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación con los scripts del proyecto en tres medidas, incluyendo «Bradley–Terry-anchored rank correlation (BT-ρ)», pero el extracto proporcionado se corta antes de mostrar los valores numéricos.

## Requisitos de hardware

- El modelo tiene 305.959.681 parámetros; el repositorio ocupa 1.2 GB en safetensors (posiblemente con archivos auxiliares o variantes de precisión).
- En fp32, los pesos ocupan aproximadamente 1,2 GB; en fp16/bf16, en torno a 0,6 GB. No hay datos publicados sobre cuantizaciones específicas compatibles.
- Cabe en GPU de consumo: cualquiera con al menos ~2 GB de VRAM libre (en fp16) o ~4 GB si se incluyen activaciones y batch moderado. GPU como RTX 3060, RTX 4060, RTX 4070, RTX 4090 funcionan sin problema.
- En GPU profesional (A100, H100) el modelo ocupa una fracción mínima de la memoria; el cuello de botella será el throughput de comparaciones, no la VRAM.
- Formatos de despliegue recomendados: `transformers` con `AutoModelForSequenceClassification`, o exportación a ONNX/TensorRT/GGUF si se desea; la model card solo garantiza la carga nativa en `transformers >= 5.23`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bond005/gte-accepter | 306M | 8192 tokens | Clasificacion pairwise (gramaticalidad de resumenes, en/ru) | Apache 2.0 | Hugging Face |
| Alibaba-NLP/gte-multilingual-reranker-base | ~306M | 8192 tokens | Reranking multilingue query-passage | no disponible en la informacion | Hugging Face |
| Modelos profesores usados en el entrenamiento (identidades concretas) | mayores | no disponible | Aceptabilidad gramatical por oracion | no disponible | no disponible |

El base model, `gte-multilingual-reranker-base`, es el referente más directo: mismo backbone y misma arquitectura, pero `gte-accepter` está ajustado específicamente para comparar gramaticalidad de resúmenes en inglés y ruso, frente a la tarea general de reranking query-passage del modelo original.

## Limitaciones y advertencias

- Solo soporta inglés y ruso; no está validado para otros idiomas.
- El logit no es una probabilidad calibrada: es una puntuación de decisión comparativa. No debe interpretarse como «nivel de calidad» absoluto.
- No modela legibilidad, factualidad ni fidelidad: dos resúmenes gramaticalmente correctos pueden recibir comparaciones sin considerar si uno miente o no representan el contenido fuente.
- Riesgo de alucinación: no aplica en el sentido generativo (no genera texto), pero sí puede haber falsos positivos gramaticales no detectados.
- El ejemplo de uso trunca a `max_length=1024`, aunque el backbone soporta 8192 tokens; el comportamiento con secuencias más largas en la comparación no está documentado.
- La coherencia del resultado depende del uso correcto de la instrucción fija por idioma y del formato `(instruction ∥ text_A, text_B)`; un empaquetado distinto puede degradar la salida.
- Sin resultados numéricos de benchmarks publicados en la información disponible, no es posible cuantificar su superioridad frente a otros jueces gramaticales.
- El modelo se creó en 2026-12-29 y tiene 0 descargas y 0 likes en el momento de la consulta: madurez y validación comunitaria aún escasas.
- Licencia Apache 2.0: uso comercial permitido sin restricciones relevantes, pero conviene revisar los términos del modelo base por si hubiese condiciones adicionales no recogidas en la licencia raíz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bond005/gte-accepter
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base
- Dataset de entrenamiento: https://huggingface.co/datasets/bond005/accept
- Proyecto `itersum`: https://github.com/bond005/itersum
- Corpus RuCoLA: https://github.com/RussianNLP/RuCoLA
