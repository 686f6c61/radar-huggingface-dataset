# chena2339/finbert-fx-sentiment

## Resumen

FinBERT-fx-sentiment es un modelo de clasificación de sentimiento financiero publicado por el usuario chena2339 en Hugging Face. Aunque la model card es prácticamente vacía (solo declara la licencia Apache 2.0), los metadatos del repositorio y el recuento real de parámetros en safetensors permiten identificar su base: se trata de un RoBERTa de 124.647.939 parámetros, cifra que coincide con la arquitectura RoBERTa-base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, vocabulario de 50.265 tokens). El tag `roberta` y el formato de pesos `safetensors` confirman esta adscripción.

El nombre sugiere un ajuste fino orientado a sentimiento en el dominio de divisas (forex), probablemente derivado de la familia FinBERT o de alguna variante de análisis de sentimiento sobre noticias financieras. El modelo resuelve la tarea de clasificar texto financiero en categorías de sentimiento (positivo, negativo, neutral), un problema habitual en el procesamiento de noticias económicas, informes de analistas y comunicados de bancos centrales.

Es relevante ahora por su tamaño contenido, que permite inferencia en CPU y en GPUs de consumo, y por su licencia permisiva Apache 2.0, que facilita su integración en productos comerciales. No obstante, la ausencia de documentación limita seriamente su evaluación rigurosa: no hay información sobre el dataset de entrenamiento, las etiquetas exactas, el rendimiento o los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer, base) |
| Parametros totales | 124.647.939 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa-base admite tipicamente hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion dinamica posible via ONNX/PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo RoBERTa en configuracion base: 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion, 124,6 millones de parametros y un vocabulario de 50.265 tokens (tokenizador BPE de RoBERTa). Sobre esta base se anade una cabeza de clasificacion de secuencia (pooler + capa densa) para la tarea de sentimiento. El modelo no es autorregresivo: no genera texto, solo produce logits de clasificacion a partir de una secuencia de entrada.

No hay informacion publicada sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, el proceso de ajuste (supervisado, RLHF, DPO) ni las etiquetas utilizadas. El nombre sugiere un ajuste fino sobre corpus financiero orientado a divisas, pero se trata de una inferencia a partir del identificador del repositorio, no de un dato documentado. No se han publicado innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.); es un ajuste fino convencional de un encoder preentrenado.

## Capacidades

- Clasificacion de sentimiento de texto financiero (la tarea declarada implicita en el nombre del modelo).
- Procesamiento de secuencias de hasta 512 tokens, segun la arquitectura RoBERTa-base (no confirmado por el autor).
- Analisis de noticias, comunicados y textos de dominio economico en funcion de los datos de ajuste (no documentados).
- No soporta generacion de texto, tool calling, function calling ni razonamiento multi-paso: es un modelo discriminativo de clasificacion.
- Capacidades multilingues: no disponibles; no hay evidencia de entrenamiento en castellano ni en otros idiomas distintos del ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Analisis de sentimiento de noticias forex: clasificar titulares y articulos economicos en positivo, negativo o neutral para alimentar senales de trading o dashboards de riesgo. Adecuado por su tamano reducido y su dominio financiero declarado, aunque requiere validacion previa del etiquetado real.
- Monitorizacion de comunicados de bancos centrales: procesar extractos de politica monetaria y detectar el tono (hawkish/dovish) como proxy de sentimiento, con inferencia en CPU para pipelines de baja latencia.
- Filtrado de menciones en redes sociales financieras: clasificar grandes volumenes de tuits o posts en lotes, aprovechando el bajo coste computacional de un encoder de 124 M de parametros.
- Enriquecimiento de pipelines de datos de mercado: anadir una columna de sentimiento a bases de datos de noticias historicas para estudios cuantitativos o backtesting.
- Preprocesamiento para sistemas RAG: usar el modelo como clasificador previo que descarte o priorice documentos financieros antes de pasarlos a un LLM generativo.
- Investigacion academica en NLP financiero: servir como baseline ligero para comparar con FinBERT, FinBERT-tone u otros modelos de sentimiento, dado su coste de inferencia minimo.
- Moderacion de contenido en foros de inversion: detectar mensajes con carga negativa extrema para revision humana, siempre con supervision y umbrales calibrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB (124,6 M de parametros x 4 bytes) mas activaciones; en FP16, unos 0,25 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas o en CPU.
- Inferencia en CPU viable con throughput de cientos a miles de secuencias por segundo en lotes, dependiendo del hardware y de la longitud de secuencia (estimacion orientativa, no medida por el autor).
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers, ONNX Runtime, TorchScript, y exportacion a formatos cuantizados (INT8) para CPU. No se ha publicado version GGUF ni integracion con Ollama o vLLM.
- Latencia tipica de un RoBERTa-base: del orden de milisegundos por secuencia en GPU moderna para entradas de 128-512 tokens (estimacion estandar de la arquitectura, no medida en este modelo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chena2339/finbert-fx-sentiment | 124,6 M | no disponible (tipico 512) | Sentimiento financiero | Apache 2.0 | Hugging Face, 35 descargas |
| ProsusAI/finbert | ~110 M (BERT-base) | 512 | Sentimiento financiero | Apache 2.0 | Hugging Face, ampliamente usado |
| yiyanghkust/finbert-tone | ~110 M (BERT-base) | 512 | Tono financiero (3 clases) | Apache 2.0 | Hugging Face, muy usado |
| distilroberta-base (base generica) | 82 M | 512 | Masked LM (no sentimiento) | Apache 2.0 | Hugging Face |

La comparacion con ProsusAI/finbert y yiyanghkust/finbert-tone es la mas directa por dominio y tamano, pero no hay datos de rendimiento de este modelo que permitan establecer una comparacion cuantitativa. La ventaja principal frente a ellos es la misma licencia permisiva y un tamano similar; la desventaja es la falta de documentacion y de validacion publica.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documentan datos de entrenamiento, etiquetas, metricas ni limitaciones, lo que impide una evaluacion rigurosa.
- Riesgo elevado de sesgos desconocidos: al no conocerse la composicion del corpus de ajuste, no se puede evaluar el sesgo de dominio, geografico o temporal.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas o sobreconfiadas fuera de la distribucion de entrenamiento.
- Idiomas no documentados: no hay evidencia de soporte para castellano; usarlo en textos en espanol sin validacion previa es arriesgado.
- Contexto limitado a 512 tokens por la arquitectura base, insuficiente para documentos financieros largos sin truncado o segmentacion.
- Uso comercial permitido por Apache 2.0, pero sin garantias del autor sobre calidad o idoneidad para produccion.
- Solo 35 descargas y 0 likes: sin validacion comunitaria, conviene tratarlo como modelo experimental y validarlo con un conjunto de test propio antes de desplegarlo.
- No es un modelo generativo: no puede sustituir a un LLM en tareas de redaccion, resumen o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chena2339/finbert-fx-sentiment
- ProsusAI/finbert (referencia de dominio): https://huggingface.co/ProsusAI/finbert
- yiyanghkust/finbert-tone (referencia de dominio): https://huggingface.co/yiyanghkust/finbert-tone
- Documentacion de RoBERTa en Transformers: https://huggingface.co/docs/transformers/model_doc/roberta
