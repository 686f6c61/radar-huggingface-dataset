# Manasa31/swedish-grammaticality-scorer

## Resumen

Swedish grammaticality scorer es un pipeline de puntuación de gramaticalidad para sueco que predice un valor continuo entre 0 y 1, donde 0 indica baja corrección gramatical y 1 indica alta corrección. Lo desarrolla el usuario Manasa31 y se publica bajo licencia MIT. No es un checkpoint de Transformers al uso, sino una composición de un codificador ModernBERT-large (de AI-Sweden-Models) con pooling medio ponderado por máscara de atención, seguido de un regresor de vectores de soporte con kernel RBF precedido de un StandardScaler. El resultado se serializa como pipeline de scikit-learn en un fichero `svr.joblib`.

El modelo resuelve una tarea acotada: asignar una nota de aceptabilidad gramatical a frases en sueco. Su relevancia es limitada por el tamaño del conjunto de entrenamiento (478 ejemplos) y por la longitud máxima de secuencia (128 tokens), pero puede servir como señal auxiliar en filtrado de corpus, evaluación de salidas de modelos generativos en sueco o detección de errores gramaticales en pipelines de control de calidad.

La arquitectura combina un encoder de 395 millones de parámetros (ModernBERT-large) con un regresor clásico entrenado sobre representaciones congeladas o extraídas. El repositorio ocupa 0.0 GB según los metadatos de Hugging Face, lo que sugiere que los pesos del encoder no se alojan en el repo y se descargan desde su repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder) + StandardScaler + SVR con kernel RBF |
| Parametros totales | No disponible (el encoder ModernBERT-large tiene ~395M; el SVR es un modelo no paramétrico) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sueco |
| Licencia | MIT |
| Formato de pesos | `svr.joblib` (scikit-learn); encoder descargado desde AI-Sweden-Models/ModernBERT-large |

## Arquitectura y entrenamiento

El pipeline usa ModernBERT-large como extractor de características. Las representaciones se obtienen mediante mean pooling con máscara de atención, es decir, se promedian los estados ocultos de los tokens reales ignorando el padding. Sobre ese vector se aplica un StandardScaler y después una Support Vector Regression con kernel RBF, que produce una puntuación continua. El modelo se distribuye como un pipeline de scikit-learn serializado con joblib, no como un `AutoModel` de Transformers, lo que implica que la inferencia requiere cargar el encoder por separado y ejecutar el pipeline de scikit-learn.

El entrenamiento se realizó con 478 ejemplos, una cifra muy reducida que condiciona la capacidad de generalización. No se especifica en la información disponible la composición del dataset, el número de tokens de entrenamiento, ni si hubo ajuste fino del encoder o si este permaneció congelado. Tampoco se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de regresión de este tipo. La innovación técnica es mínima: se trata de un enfoque clásico de extracción de embeddings más regresión, sin decodificación especulativa ni atención lineal.

## Capacidades

- Puntuación de gramaticalidad en sueco: devuelve un valor continuo entre 0 y 1 para una frase de entrada.
- Clasificación binaria implícita: con un umbral adecuado, la puntuación puede convertirse en etiqueta gramatical/no gramatical.
- Procesamiento por lotes: la interfaz `predict.py` acepta JSONL de entrada y genera JSONL de salida con `id` y `score`.
- Integración con scikit-learn: el pipeline `svr.joblib` puede cargarse con `joblib.load` y usarse dentro de flujos de Python.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: está entrenado y orientado a sueco.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Filtrado de corpus suecos: puntuar frases extraídas de web o de datasets y descartar aquellas con score bajo antes de usarlas para entrenar otros modelos, reduciendo ruido gramatical.
- Control de calidad de salidas generativas: pasar las respuestas de un LLM en sueco por el scorer y marcar como sospechosas las que obtengan puntuaciones bajas para revisión humana.
- Evaluación de sistemas de traducción: comparar la gramaticalidad media de las traducciones al sueco de distintos motores sobre un conjunto fijo de frases.
- Detección de errores en correctores ortográficos: usar el score como señal complementaria para priorizar sugerencias en herramientas de escritura en sueco.
- Análisis lingüístico y anotación: generar una puntuación continua de aceptabilidad para estudios de corpus o para preanotar datos que luego se revisan manualmente.
- Filtrado en pipelines de aumento de datos: descartar paráfrasis o variaciones sintéticas en sueco que el modelo puntúe como poco gramaticales antes de incorporarlas a un dataset.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Correlacion de Spearman (test held-out) | 0.528 |
| ROC-AUC (test held-out) | 0.783 |
| Tiempo de prediccion | 32.3 segundos |
| Throughput | 223 muestras/minuto |

El tiempo de evaluación incluye la carga del encoder. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El encoder ModernBERT-large (~395M parámetros) en fp16 requiere aproximadamente 0.8 GB solo para pesos, más activaciones y overhead; en la práctica, entre 2 y 4 GB de VRAM para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para el encoder; una RTX 3060, RTX 4060 o superior es suficiente. Para mayor throughput, A10, L4 o A100.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más, siempre que se ejecute el encoder en fp16 o con cuantización.
- Opciones de despliegue: no es compatible directamente con vLLM, TGI ni Ollama, ya que no es un modelo generativo ni un checkpoint de Transformers estándar. El despliegue se realiza mediante un script de Python que carga el encoder con Transformers y el pipeline con joblib, o mediante un servicio HTTP propio (FastAPI, Flask).
- Latencia y throughput: 223 muestras/minuto según la model card, equivalente a unas 3.7 muestras por segundo en el entorno de evaluación del autor. La latencia por muestra ronda los 270 ms en ese mismo entorno, incluyendo overhead de carga.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swedish grammaticality scorer (este) | Encoder + SVR | ~395M (encoder) + SVR | 128 tokens | MIT | Hugging Face |
| Modelos de aceptabilidad tipo NorBERT/Swedish BERT fine-tuned | Encoder fine-tuned | 100-400M | 512 tokens | Variable | Hugging Face |
| Correctores gramaticales comerciales (p. ej. LanguageTool para sueco) | Basados en reglas + ML | No disponible | Frase | Propietaria | API/SaaS |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada. La comparación se limita a características estructurales.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeño (478 ejemplos): alto riesgo de sobreajuste y baja generalización a dominios no vistos.
- Correlación de Spearman de 0.528 en test: la señal es moderada y no debe interpretarse como un juicio gramatical definitivo.
- Longitud máxima de 128 tokens: frases u oraciones más largas se truncan, lo que puede distorsionar la puntuación.
- Solo sueco: no es válido para otros idiomas, incluidos el noruego o el danés, pese a su similitud.
- Riesgo de sesgo hacia los tipos de frase presentes en los 478 ejemplos de entrenamiento; dominios como lenguaje técnico, jurídico o coloquial pueden puntuarse de forma inconsistente.
- No es un checkpoint estándar de Transformers: requiere cargar el encoder por separado y el pipeline de scikit-learn, lo que complica su integración en plataformas de serving convencionales.
- Licencia MIT: permite uso comercial y modificación, pero el encoder ModernBERT-large subyacente tiene su propia licencia que debe verificarse en su repositorio original.
- El repositorio no incluye los pesos del encoder (tamaño 0.0 GB), por lo que la reproducibilidad depende de que el repositorio AI-Sweden-Models/ModernBERT-large siga disponible.
- No apto como sistema de corrección gramatical completo: no localiza errores ni ofrece sugerencias, solo asigna una puntuación global.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manasa31/swedish-grammaticality-scorer
- Encoder base: https://huggingface.co/AI-Sweden-Models/ModernBERT-large
- Repositorio de ModernBERT (paper y código): no disponible en la información proporcionada
- Demo o espacio asociado: no disponible en la información proporcionada
