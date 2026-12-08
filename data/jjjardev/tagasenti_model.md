# jjjardev/tagasenti_model

## Resumen

tagasenti_model (release v6) es un modelo de clasificación de sentimiento en tres clases (negativo, neutro, positivo) especializado en tagalo y taglish, es decir, texto que alterna tagalo e inglés. Lo desarrolla jjjardev como fine-tuning de XLM-RoBERTa-large, un transformer encoder de 559.893.507 parámetros reales según los pesos en safetensors (la model card cita 355M, cifra que corresponde al backbone sin la cabeza de clasificación y sin contar el embedding de vocabulario). El modelo resuelve un problema concreto: la mayoría de herramientas de análisis de opinión rinden mal en code-switching filipino, un fenómeno muy extendido en reseñas de comercio electrónico y comentarios en redes.

La relevancia actual está en su enfoque de bajo coste y reproducibilidad: se entrenó en 9 días con una Tesla T4 de la capa gratuita de Colab y un presupuesto de 0 dólares, sobre un dataset propio de 35.686 filas (unas 34.945 tras deduplicar) con partición estratificada 80/10/10 y semilla 42. Alcanza un 84,8 % de accuracy y macro-F1 0.848 en el conjunto de test tagalo, y declara una transferencia zero-shot a hiligaynon de 58,6 % F1.

El repositorio incluye además una versión cuantizada INT8 en ONNX (unos 537 MB, cuantización dinámica con per_channel=True, opset 18) que permite inferencia en CPU sin PyTorch. La licencia Apache 2.0 facilita su integración comercial, aunque el dataset subyacente se publica bajo CC BY-SA 4.0, lo que conviene revisar antes de redistribuir derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large) con cabeza de clasificación de 3 clases |
| Parametros totales | 559.893.507 (safetensors); la model card cita 355M para el backbone |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado; p99 del corpus tagalo ~71-72 tokens, mediana ~63) |
| Tipos de cuantizacion | INT8 dinámica (ONNX, per_channel=True, opset 18); pesos originales en FP32/FP16 |
| Idiomas soportados | Tagalo (tl) e inglés (en) en régimen de code-switching taglish; transferencia parcial a hiligaynon |
| Licencia | Apache 2.0 (dataset TagaSenti bajo CC BY-SA 4.0) |
| Formato de pesos | safetensors, ONNX (INT8), compatible con transformers y text-embeddings-inference |
| Vocabulario | SentencePiece, 250.000 tokens |
| Pipeline | text-classification |
| Tamaño del repositorio | 2,8 GB |
| Fecha de creación | 29 de agosto de 2026 |
| Última actualización | 5 de octubre de 2026 |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer bidireccional XLM-RoBERTa-large con vocabulario SentencePiece de 250.000 unidades, adaptado mediante fine-tuning supervisado a una tarea de clasificación ternaria. No hay decodificación autorregresiva ni modo de razonamiento: el modelo produce directamente una de tres etiquetas. La innovación principal no está en la arquitectura, sino en la estrategia de datos: cuatro generaciones de aumentación adversarial dirigidas a corregir fallos específicos de sarcasmo, negación y hedging (atenuación epistémica del tipo "pero", "quizá", "en mi opinión").

El corpus combina una capa real de 25.000 filas perfectamente balanceada (33/33/33) con fuentes como FiReCS y SentiTaglish de reseñas de Shopee y Lazada, Amazon Polarity traducido al tagalo, NewsPH con etiquetado sintético y comentarios de TikTok con reescritura, más una capa de 10.686 filas de aumentación adversarial (9.378 tras filtrado) repartidas en categorías como contextual positivo, neutral factual, hedged e idioms. El etiquetado sintético se generó con modelos externos (Deepseek V4 Pro, Gemini 3.1 Pro), lo que introduce dependencia de la calidad de esos profesores. El entrenamiento se realizó en 3 épocas con `load_best_model_at_end`, pico de validación de 0.863 en el paso 2400.

## Capacidades

- Clasificación de sentimiento ternaria (negativo, neutro, positivo) sobre texto tagalo y taglish.
- Manejo de code-switching tagalo-inglés, frecuente en reseñas y comentarios de redes sociales.
- Robustez mejorada frente a sarcasmo, negación y fórmulas de atenuación gracias a la aumentación adversarial.
- Transferencia cross-lingual zero-shot parcial a hiligaynon (58,6 % F1 declarado).
- Inferencia en CPU sin PyTorch mediante el artefacto ONNX INT8 incluido.
- Integración directa con el pipeline `text-classification` de transformers y con text-embeddings-inference.
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto libre.
- No realiza detección fina de emociones ni análisis de sentimiento por aspectos (ABSA).

## Casos de uso

- Monitorización de reseñas en comercio electrónico: clasificar automáticamente opiniones de Shopee y Lazada en positivas, neutras y negativas para alimentar paneles de satisfacción; el modelo está entrenado sobre FiReCS y SentiTaglish, los mismos dominios de producción.
- Escucha social en comunidades filipinas: procesar comentarios de TikTok y otras redes con mezcla de tagalo, inglés y jerga, aprovechando la capa de datos de redes sociales del entrenamiento.
- Análisis de tendencias de producto: agregar el sentimiento por SKU o categoría a lo largo del tiempo para detectar caídas de percepción antes de que se reflejen en las ventas.
- Moderación asistida de bajo riesgo: priorizar colas de revisión humana marcando comentarios negativos, sin tomar decisiones automatizadas de bloqueo dado el riesgo de error en expresiones idiomáticas.
- Investigación en lenguas filipinas de bajos recursos: servir como línea base reproducible para experimentos de code-switching y transferencia cross-lingual, con dataset y particiones públicas.
- Tecnología cívica y educativa: analizar opinión ciudadana en textos tagalo formales, como noticias y comunicados, con la cautela de que el dominio de noticias se etiquetó de forma sintética.
- Despliegue en dispositivos sin GPU: usar la versión ONNX INT8 en servidores CPU o entornos edge para clasificación por lotes con latencia moderada y sin dependencia de PyTorch.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index, no verificados de forma independiente.

| Tarea | Dataset / split | Métrica | Valor |
|---|---|---|---|
| Análisis de sentimiento tagalo/taglish (3 clases) | TagaSenti v6, test (35.686 filas, ~34.945 deduplicadas, 80/10/10, semilla 42) | Accuracy | 0.848 |
| Análisis de sentimiento tagalo/taglish (3 clases) | TagaSenti v6, test | Macro F1 | 0.848 |
| Transferencia zero-shot | HiliSenti (hiligaynon) | F1 | 0.586 (la model card cita también 0.624 para v4) |
| Conjunto adversarial de 100 ejemplos | Interno | Techo aproximado | ~83 % |
| Validación (pico) | TagaSenti v6 | Métrica de validación | 0.863 en el paso 2400 |

La model card indica que la mejor versión histórica del proyecto fue v4 (32.179 filas), con F1 de test 0.866 y HiliSenti 0.624, y que v5.1 alcanzó 0.856 como mejor checkpoint guardado. La release v6 prioriza la alineación con el dataset público sobre el pico de precisión.

## Requisitos de hardware

- VRAM estimada en FP32: unos 2,2 GB para los 559,9 M de parámetros; en FP16, alrededor de 1,1 GB, más memoria de activaciones para lotes pequeños.
- La versión ONNX INT8 ocupa aproximadamente 537 MB y está pensada para inferencia en CPU sin GPU.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM sirve para FP16; una Tesla T4 (16 GB) fue suficiente para el entrenamiento, por lo que la inferencia es holgada en A100, H100, L4 o RTX 4090.
- Cabe en GPU de consumo: sí, en GTX 1660, RTX 3060, RTX 4060 y superiores; incluso en CPU con el artefacto ONNX.
- Opciones de despliegue: transformers con pipeline `text-classification`, ONNX Runtime para el modelo cuantizado, text-embeddings-inference y endpoints compatibles; también es viable servirlo con TorchServe o FastAPI.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un encoder de 128 tokens, se espera un throughput alto por lotes, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tagasenti_model (v6) | 559,9 M | 128 tokens | Sentimiento ternario tagalo/taglish | Apache 2.0 | Hugging Face, ONNX INT8 incluido |
| XLM-RoBERTa-large (base) | 559,9 M | 512 tokens | Masked LM multilingüe | MIT | Hugging Face |
| Modelos de sentimiento filipino basados en bert-base-multilingual | ~178 M | 512 tokens | Sentimiento binario o ternario | Variable según autor | Hugging Face, sin datos comparativos verificados |

La comparación directa con alternativas específicas de sentimiento filipino no está disponible en la información proporcionada: no se han publicado métricas de terceros sobre el mismo split de TagaSenti v6. Frente a XLM-RoBERTa-large sin fine-tuning, la ventaja es la especialización en tres clases y en code-switching; la desventaja es el contexto reducido a 128 tokens frente a los 512 del backbone original.

## Limitaciones y advertencias

- Sesgos de dominio: el entrenamiento se apoya en reseñas de comercio electrónico y comentarios de TikTok, por lo que el rendimiento puede degradarse en textos formales, legales o técnicos.
- Riesgo de alucinación de etiqueta: al ser un clasificador, no genera texto, pero puede asignar con confianza alta etiquetas incorrectas en expresiones irónicas o idiomáticas; la model card reporta una tasa de error del 47 % (8 de 17 errores) en la categoría de modismos del conjunto adversarial.
- Dependencia de etiquetado sintético: parte del corpus (NewsPH, TikTok) se etiquetó con modelos externos, lo que puede propagar sus sesgos y errores.
- Limitación de contexto: truncado a 128 tokens; documentos más largos pierden información.
- Cobertura lingüística estrecha: solo tagalo y taglish; la transferencia a hiligaynon es parcial y no se evaluaron cebuano ni ilocano.
- Restricciones de licencia: los pesos son Apache 2.0, pero el dataset TagaSenti es CC BY-SA 4.0, lo que puede afectar a la redistribución de derivados entrenados sobre él.
- Uso en producción de alto riesgo: no apto para moderación, decisiones legales o financieras sin verificación humana.
- Métricas no verificadas: los resultados del model-index están marcados como no verificados y proceden del propio autor.
- No soporta ABSA ni detección fina de emociones, pese a que el nombre del proyecto pueda sugerir mayor granularidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjjardev/tagasenti_model
- Dataset TagaSenti: https://huggingface.co/datasets/jjjardev/tagasenti
- Modelo base XLM-RoBERTa-large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Dataset FiReCS: https://huggingface.co/datasets/ccosme/FiReCS
- Dataset SentiTaglish: https://huggingface.co/datasets/ccosme/SentiTaglishProductsAndServices
- Dataset Amazon Polarity: https://huggingface.co/datasets/fancyzhx/amazon_polarity
- Dataset NewsPH: https://huggingface.co/datasets/jcblaise/newsph
- Dataset TikTok Hate Speech filipino: https://huggingface.co/datasets/imperialite/filipino-tiktok-hatespeech
- DOI del dataset: 10.57967/hf/9620
