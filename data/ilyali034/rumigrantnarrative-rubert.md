# ilyali034/RuMigrantNarrative-RuBERT

## Resumen

RuMigrantNarrative-RuBERT es un clasificador binario de texto en ruso obtenido mediante fine-tuning de `DeepPavlov/rubert-base-cased`. Lo publica el usuario ilyali034 y su tarea concreta es predecir si una publicación de Telegram recibe la etiqueta `anti_immigrant_llm` en el conjunto de datos `aletheos-ngo/xenophobia_migrants_telegram`. Es decir, no detecta discurso de odio ni xenofobia en sentido estricto: detecta la presencia de una narrativa antiinmigratoria tal y como fue anotada automáticamente por un LLM en el corpus de origen.

El modelo es un BERT base de 177,8 millones de parámetros con una ventana de secuencia de 128 tokens, pensado para clasificación rápida y económica sobre grandes volúmenes de mensajes. Su relevancia es doble: por un lado, aborda un fenómeno mediático actual (narrativas sobre migración en canales de Telegram en ruso); por otro, es un ejemplo transparente de los riesgos de entrenar y evaluar contra etiquetas generadas por un LLM, algo que el propio autor advierte de forma explícita.

Se trata de un artefacto en estado beta, sin validación humana completada y con métricas medidas contra etiquetas automáticas, no contra anotaciones de referencia. Debe tratarse, por tanto, como una herramienta de investigación para análisis agregado de narrativas, nunca como un detector de odio ni como base para decisiones sobre individuos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), fine-tuning de `DeepPavlov/rubert-base-cased` |
| Parametros totales | 177.854.978 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible en la model card; al ser un BERT de 177 M es compatible con cuantizacion a int8/fp16 en frameworks estandar |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), libreria transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder tipo BERT base en configuracion cased, heredado de `DeepPavlov/rubert-base-cased`, con una cabeza de clasificacion de secuencia para dos clases (`other` y `anti_immigrant_narrative`). El fine-tuning se realizo durante una sola epoca sobre 100.000 muestras de entrenamiento, con longitud maxima de 128 tokens, learning rate 2e-05, batch de 32, AdamW, weight decay 0,01, sin warmup, semilla 42 y entrenamiento en FP16. La funcion de perdida fue CrossEntropy ponderada, lo que sugiere compensacion por el desequilibrio de clases del corpus.

El conjunto de datos de origen es `aletheos-ngo/xenophobia_migrants_telegram`, con la columna de texto `content` y la columna objetivo `anti_immigrant_llm`. Se aplico un filtro `label_migrant_grey >= 0.0` y se eliminaron duplicados exactos. La particion se hizo por canales de Telegram, de modo que los canales de validacion y test quedaron excluidos del entrenamiento: 100.000 muestras y 27 canales en train, 15.000 muestras y 3 canales en validacion, y 15.000 muestras y 3 canales en test, con una proporcion de positivos en test de 0,9723. El umbral de decision seleccionado sobre validacion fue 0,10, muy por debajo del 0,5 habitual, coherente con la necesidad de maximizar recall en una clase positiva dominante. No se documenta uso de RLHF ni DPO; es un fine-tuning supervisado convencional.

## Capacidades

- Clasificacion binaria de texto en ruso: asigna cada publicacion a `other` o `anti_immigrant_narrative`.
- Deteccion de narrativa antiinmigratoria segun la definicion operativa del dataset de origen (etiqueta generada por LLM).
- Procesamiento de textos cortos y medios de hasta 128 tokens, adecuado para mensajes y posts de redes sociales.
- Salida de probabilidad calibrada de forma aproximada mediante softmax, con umbral ajustable por el usuario (el autor selecciona 0,10).
- Inferencia por lotes con `transformers` y compatibilidad con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ruso; no se documenta rendimiento en otras lenguas.

## Casos de uso

- Monitorizacion agregada de narrativas en canales de Telegram en ruso: el modelo permite etiquetar grandes volumenes de mensajes y calcular la proporcion de narrativa antiinmigratoria por canal y por periodo, con revision humana posterior.
- Investigacion academica sobre discurso migratorio: sirve como primer filtro para seleccionar subconjuntos de mensajes que un analista revisara manualmente, reduciendo el coste de anotacion.
- Analisis de tendencias temporales: al ser un BERT de 177 M con contexto de 128 tokens, el throughput es alto y permite procesar historicos completos de canales para estudiar la evolucion de la narrativa.
- Construccion de datasets derivados: las predicciones pueden usarse como preetiquetado para un posterior proceso de anotacion humana, siempre documentando que la fuente original son etiquetas de LLM.
- Sistemas de alerta temprana en ONG y observatorios de medios: integrado en un pipeline que agrupe mensajes por canal y dispare revision cuando la tasa de positivos supere un umbral definido por el analista.
- Comparacion de metodologias de anotacion: permite contrastar etiquetas generadas por LLM con etiquetas humanas en estudios de validacion, dado que el modelo reproduce fielmente el sesgo del etiquetador automatico.
- Filtrado previo en estudios de opinion publica: descartar mensajes claramente ajenos a la tematica migratoria antes de aplicar tecnicas mas costosas de analisis de sentimiento o de stance.

## Benchmarks y rendimiento

Metricas de test publicadas por el autor, calculadas contra etiquetas generadas automaticamente por LLM (no contra anotacion humana):

| Metrica | Valor |
|---|---:|
| Precision | 0,9689 |
| Recall | 0,8869 |
| F1 clase positiva | 0,9261 |
| F1 con umbral 0,5 | 0,8871 |
| Macro F1 | 0,4635 |
| Accuracy | 0,8623 |
| PR-AUC | 0,9909 |

Matriz de confusion en test: TN = 1, FP = 415, FN = 1650, TP = 12934. La clase negativa esta practicamente ausente en test (solo 416 negativos frente a 14584 positivos), lo que explica el macro F1 bajo de 0,4635 pese al F1 positivo alto. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,4 GB para los pesos, mas overhead de activaciones y tokenizador; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- En CPU es viable para lotes moderados, dado el tamano de 177 M de parametros y la secuencia maxima de 128 tokens.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100, H100, L4 o RTX 4090 permiten procesar decenas de miles de textos por minuto con batching.
- Cabe holgadamente en GPUs consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con cuantizacion.
- Opciones de despliegue: `transformers` con PyTorch, text-embeddings-inference (el repo esta marcado como compatible con endpoints), ONNX Runtime y llama.cpp/GGUF si se convierte el modelo. vLLM y TGI no estan pensados para clasificadores BERT, aunque TGI soporta algunos modelos de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano y la secuencia de 128 tokens, se espera un throughput muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| RuMigrantNarrative-RuBERT | 177,8 M | 128 | Clasificacion binaria de narrativa antiinmigratoria en ruso | MIT | Hugging Face |
| DeepPavlov/rubert-base-cased | 177,8 M | 512 | Modelo base ruso, sin cabeza de clasificacion especifica | Apache 2.0 (segun el modelo base) | Hugging Face |
| RuBERT-base (DeepPavlov) fine-tuned para hate speech en ruso | ~177 M | 512 | Clasificacion de toxicidad/discurso de odio | variable segun el checkpoint | Hugging Face (multiples checkpoints de la comunidad) |

La comparacion directa con otros clasificadores de narrativa migratoria en ruso no esta disponible en la informacion proporcionada. La diferencia clave frente al modelo base es la cabeza de clasificacion y el dominio especifico; frente a detectores de hate speech, la tarea es distinta: aqui se detecta una narrativa, no toxicidad.

## Limitaciones y advertencias

- Las etiquetas de origen fueron generadas automaticamente por un LLM, no por anotadores humanos; los errores y sesgos del etiquetador se heredan en el modelo.
- No es un detector validado de xenofobia, racismo ni discurso de odio; el autor lo advierte explicitamente.
- Los informes neutrales sobre delitos cometidos por migrantes pueden etiquetarse como positivos, generando falsos positivos sistematicos.
- El modelo puede aprender atajos lexicos en lugar de la postura real del autor.
- La evaluacion en test se limita a canales de Telegram reservados; el rendimiento en VK u otras redes es desconocido.
- La validacion humana no se ha completado, por lo que las metricas reportadas no son una medida fiable de calidad real.
- La clase negativa esta practicamente ausente en test (416 negativos), lo que hace que el macro F1 (0,4635) y la precision sobre la clase negativa sean poco informativos.
- El umbral seleccionado (0,10) es agresivo y prioriza recall sobre precision; debe recalibrarse para cada despliegue.
- Las predicciones no establecen las creencias ni intenciones de una persona; no deben usarse para perfilado individual, vigilancia, censura automatizada ni decisiones sobre personas u organizaciones.
- Licencia MIT permite uso comercial, pero el uso responsable restringe explicitamente el perfilado individual y la vigilancia.
- Ventana de contexto de solo 128 tokens: textos mas largos se truncan y pueden perder informacion relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilyali034/RuMigrantNarrative-RuBERT
- Dataset de origen: https://huggingface.co/datasets/aletheos-ngo/xenophobia_migrants_telegram
- Modelo base: https://huggingface.co/DeepPavlov/rubert-base-cased
