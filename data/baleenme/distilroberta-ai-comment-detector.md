# baleenme/distilroberta-ai-comment-detector

## Resumen

`distilroberta-ai-comment-detector` es un clasificador binario de texto desarrollado por el usuario `baleenme` sobre la base de `distilroberta-base` (DistilBERT/RoBERTa). Su tarea es estimar si un comentario corto en ingles sobre un producto ha sido escrito por una IA generativa o por una persona. Devuelve un unico logit: cuanto mas alto, mayor probabilidad estimada de que el texto sea generado por IA.

El modelo tiene 82,1 millones de parametros y una ventana de contexto de 192 tokens, lo que lo hace ejecutable en CPU. Se distribuye en dos formatos: `safetensors` (328 MB) para Transformers y un ONNX cuantizado dinamicamente a int8 (83 MB) para ONNX Runtime. El repositorio ocupa 0,4 GB.

Su relevancia es practica: ofrece una alternativa ligera y desplegable en local para moderacion de comentarios y filtrado de reseñas, aunque el propio autor advierte de que el resultado es una estimacion, no una prueba: con un umbral fijado en 5,0 detecta solo el 39 % de comentarios de Claude y marca el 0,8 % de comentarios humanos de Hacker News.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa destilada (encoder transformer, `distilroberta-base`) con cabeza de clasificacion de secuencia |
| Parametros totales | 82.119.169 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 192 tokens (truncado en inferencia y entrenamiento) |
| Tipos de cuantizacion | int8 dinamico (ONNX `model_qint8.onnx`); pesos completos en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (328 MB) y ONNX (83 MB, int8) |

## Arquitectura y entrenamiento

Se trata de un encoder transformer destilado de RoBERTa (`distilbert/distilroberta-base`) adaptado como `AutoModelForSequenceClassification` con una unica salida logit. No emplea mecanismos de decodificacion ni atencion lineal: es un clasificador puro de una pasada sobre secuencias de hasta 192 tokens. La inferencia en Transformers se realiza con `input_ids` y `attention_mask`; la version ONNX expone las mismas entradas y una salida `logit`.

El entrenamiento se realizo sobre unos 19.000 ejemplos, una epoca, con tasa de aprendizaje 3e-5 y longitud maxima de 192 tokens. La composicion es: 8.000 reseñas de producto del dataset DACTYL (MIT), mitad humanas y mitad generadas por IA; 2.768 comentarios humanos de posts "Show HN" de Hacker News anteriores a ChatGPT, usados dos veces; y 1.902 comentarios generados por Gemini y Gemma sobre los mismos productos con longitud similar, usados tres veces. No se documenta RLHF ni DPO; el modelo es un clasificador supervisado, no un modelo generativo.

## Capacidades

- Clasificacion binaria de texto corto en ingles: un unico logit donde valores mayores indican mayor probabilidad de texto generado por IA.
- Deteccion de comentarios de producto generados por modelos como Claude, Gemini o Gemma, con distinto rendimiento segun el estilo de generacion.
- Inferencia en CPU gracias al tamano reducido y a la version ONNX int8.
- Compatibilidad con `transformers`, ONNX Runtime y endpoints de Text Embeddings Inference (tag `text-embeddings-inference`).
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni soporte multilingue: solo ingles.

## Casos de uso

- Moderacion de comentarios en foros y plataformas de reseñas: ejecutar el clasificador sobre comentarios en ingles de mas de 20 palabras, tras eliminar enlaces, imagenes y @menciones, y revisar manualmente los que superen el umbral configurado.
- Filtrado previo de reseñas de producto en tiendas online: el modelo se entrena con reseñas del dataset DACTYL y puede marcar candidatos sospechosos antes de la revision humana.
- Analisis de calidad de datos en pipelines de scraping: detectar comentarios generados automaticamente al recopilar opiniones para estudios de mercado o datasets de investigacion.
- Investigacion sobre deteccion de texto generado: servir como linea base ligera (82 M de parametros) para comparar con detectores de mayor tamano o con modelos multilingues.
- Despliegue en entornos sin GPU: la version ONNX int8 de 83 MB cabe en un contenedor pequeno y permite inferencia en CPU con baja latencia.
- Auditoria de comunidades tipo Hacker News: el autor lo valido sobre comentarios de "Show HN" y puede aplicarse como senal preliminar, siempre con revision humana.
- Clasificacion por lotes en notebooks o scripts de analisis: con `max_length=192` y truncado, procesa grandes volumenes de comentarios cortos de forma economica.

## Benchmarks y rendimiento

El autor publica mediciones propias con umbral de corte 5,0 y la version int8 evaluada con ONNX Runtime 1.23.2 en Linux arm64:

| Textos | safetensors | int8 |
|---|---|---|
| 600 comentarios humanos de "Show HN" (2018-2021) | 0,8 % marcados como IA | 0,8 % marcados como IA |
| 200 comentarios de producto escritos por Claude (fuera de entrenamiento) | 39 % detectados | 35 % detectados |

Rendimiento por estilo de generacion, medido con el modelo sin cuantizar y un umbral que marca el 1 % de los comentarios humanos:

| Instruccion de generacion | Deteccion |
|---|---|
| "write a comment" | 90 % |
| "with an opinion" | 54 % |
| "ask something" | 30 % |
| "casual, human-sounding" | 8 % |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia con safetensors: aproximadamente 0,35-0,6 GB (pesos de 328 MB mas activaciones), ejecutable tambien en CPU.
- Version ONNX int8: 83 MB de pesos, apta para entornos de menos de 0,2 GB de RAM y para CPU arm64 y x86.
- GPU: innecesaria. Si se usa, cualquier GPU consumer como GTX 1660, RTX 3060 o superiores gestiona el modelo con holgura; tambien cabe en GPU integradas.
- Despliegue: Transformers (`AutoModelForSequenceClassification`), ONNX Runtime, Text Embeddings Inference por compatibilidad de endpoints. No se documenta soporte GGUF, Ollama ni vLLM.
- Latencia y throughput: no disponibles. La model card solo indica que es "pequeno para CPU" y que el int8 fue medido en Linux arm64.
- No usar el softmax de pipeline de dos clases: el modelo tiene una unica salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| `baleenme/distilroberta-ai-comment-detector` | 82,1 M | 192 tokens | Clasificador binario sobre distilroberta-base | Apache 2.0 | Solo ingles, ONNX int8 no disponible |
| Detectores de texto generado basados en RoBERTa | Orden de 125 M en adelante (no disponible en detalle) | Tipicos 512 tokens (no disponible en detalle) | Clasificacion texto generado | Variable segun modelo | No se dispone de datos concretos en la informacion proporcionada |
| Modelos de deteccion de IA multilingues | No disponible | No disponible | Clasificacion | No disponible | No se dispone de datos en la informacion proporcionada |

La comparativa se limita a la informacion disponible; no se han podido verificar cifras de modelos alternativos concretos.

## Limitaciones y advertencias

- Es una estimacion, no una prueba: el propio autor indica que falla en la mayoria de comentarios de IA y que a veces marca personas. No sancionar a nadie basandose solo en su salida.
- Con umbral 5,0 detecta solo el 39 % de los comentarios de Claude (safetensors) y el 35 % (int8), con un 0,8 % de falsos positivos sobre 600 comentarios humanos.
- El umbral se eligio sobre esos mismos 600 comentarios humanos; en otros sitios el rendimiento puede degradarse y conviene calibrar el corte con textos propios.
- Solo ingles: la propia model card pide descartar textos en otros idiomas.
- Recomendaciones de preprocesado: eliminar enlaces, imagenes y @menciones, y omitir textos de menos de 20 palabras.
- Sensible al estilo de generacion: detecta el 90 % de comentarios instructivos ("write a comment") pero solo el 8 % de textos "casual, human-sounding".
- La version int8 puede ofrecer logits distintos en otras maquinas y versiones de ONNX Runtime; conviene medir en el entorno de despliegue.
- No probado con hablantes de ingles como segunda lengua, con otros tipos de texto ni con texto de IA editado por personas.
- Licencia Apache 2.0: permite uso comercial, pero el aviso de "estimacion, no prueba" debe trasladarse a los flujos de moderacion en produccion.
- Solo 0 descargas y 0 likes en el momento de la consulta: modelo recien publicado, sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/baleenme/distilroberta-ai-comment-detector
- Dataset DACTYL: https://huggingface.co/datasets/ShantanuT01/DACTYL
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
