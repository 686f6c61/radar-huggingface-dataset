# hana123467/arabic-sentiment-mbert-hard

## Resumen

`hana123467/arabic-sentiment-mbert-hard` es un modelo de clasificacion de sentimiento en arabe obtenido mediante fine-tuning de `google-bert/bert-base-multilingual-cased` (mBERT) sobre el conjunto de datos HARD Arabic Dataset. Lo publica el usuario hana123467 en Hugging Face y resuelve una tarea concreta de analisis de sentimiento en tres clases (negativo, neutro y positivo) sobre resenas y texto en arabe.

Se trata de un encoder BERT de 177,8 millones de parametros con ventana de contexto de 256 tokens, entrenado durante 2 epocas con una tasa de aprendizaje de 2e-5 y un lote de 16 sobre una muestra estratificada de 12.000 resenas. Su relevancia practica radica en que ofrece un punto de partida ligero y desplegable en CPU o GPU de gama media para clasificacion de opinion en arabe, con metricas de test publicadas (87,98 % de exactitud y 82,10 % de F1 macro).

No es un modelo generativo ni un LLM: no produce texto, no soporta tool calling ni razonamiento multi-paso. Es un clasificador de secuencias supervisado, pensado para integrarse en pipelines de procesamiento de lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, `bert-base-multilingual-cased`) |
| Parametros totales | 177.855.747 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior a int8/fp16 mediante herramientas externas) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repositorio: 0,7 GB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `google-bert/bert-base-multilingual-cased`, un encoder BERT multilingue de 12 capas y 177,8 millones de parametros con tokenizador WordPiece en version cased. Sobre esa base se realizo un fine-tuning de clasificacion de secuencias con cabeza de tres clases (negativo, neutro, positivo) para sentimiento en arabe.

El entrenamiento utilizo el HARD Arabic Dataset con una muestra estratificada de 12.000 resenas extraidas del split de entrenamiento compartido. La configuracion fue de 2 epocas, tasa de aprendizaje 2e-5, tamano de lote 16, longitud maxima de secuencia 256 y semilla aleatoria 42. No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa, atencion lineal ni destilacion; es un fine-tuning supervisado clasico de BERT.

## Capacidades

- Clasificacion de sentimiento en arabe en tres clases: negativo, neutro y positivo.
- Procesamiento de texto en arabe con tokenizacion WordPiece multilingue en version cased.
- Inferencia por lotes mediante la API `pipeline("text-classification")` de Transformers.
- Entrada limitada a 256 tokens por secuencia, adecuada para resenas y frases cortas o medianas.
- No soporta generacion de texto, tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No tiene capacidades multilingues efectivas declaradas: aunque la base es multilingue, el modelo solo se ha ajustado y evaluado para arabe.

## Casos de uso

- Analisis de resenas de productos y servicios en arabe: el modelo clasifica cada resena en negativo, neutro o positivo con una exactitud de test del 87,98 %, lo que permite agregar puntuaciones de satisfaccion por producto o comercio en pipelines de scraping y monitorizacion.
- Monitorizacion de reputacion en redes sociales: procesar menciones y comentarios en arabe en tiempo casi real, clasificando el sentimiento por lotes gracias a que el modelo cabe en GPU de gama media y en CPU con cuantizacion.
- Enrutamiento de tickets de atencion al cliente: usar la clase predicha para dirigir quejas (negativo) a soporte prioritario y comentarios neutros o positivos a canales de feedback, reduciendo el triaje manual.
- Analisis de encuestas y formularios abiertos en arabe: clasificar respuestas de texto libre en estudios de mercado o encuestas de satisfaccion, aprovechando la ventana de 256 tokens para respuestas tipicas.
- Filtrado de contenido y deteccion de opinion negativa en foros: marcar automaticamente publicaciones con sentimiento negativo para revision humana en comunidades moderadas.
- Investigacion academica en PLN arabe: servir como linea base reproducible (semilla 42, hiperparametros documentados) para comparar tecnicas de clasificacion de sentimiento sobre el HARD Arabic Dataset.
- Clasificacion por lotes en entornos sin GPU: al ser un BERT base de 177,8 millones de parametros, puede ejecutarse en CPU con cuantizacion int8 para volumenes moderados de documentos.

## Benchmarks y rendimiento

Resultados de test publicados en la model card (conjunto HARD Arabic Dataset):

| Metrica | Valor |
|---|---|
| Accuracy | 87,98 % |
| Macro Precision | 83,34 % |
| Macro Recall | 80,99 % |
| Macro F1-score | 82,10 % |
| Weighted Precision | 87,65 % |
| Weighted Recall | 87,98 % |
| Weighted F1-score | 87,77 % |

F1 por clase en el conjunto de test:

| Clase | F1 |
|---|---|
| Negativo | 80,22 % |
| Neutro | 72,24 % |
| Positivo | 93,84 % |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,7 GB de pesos mas activaciones; en fp16 alrededor de 0,36 GB; con cuantizacion int8 en torno a 0,18 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para estas ultimas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU.
- Opciones de despliegue: Transformers (`pipeline`), TorchServe, ONNX Runtime, TensorFlow Serving (si se exporta), y servidores de inferencia como TGI o vLLM aunque no son el caso de uso tipico para un encoder BERT pequeno. No se proporcionan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un BERT base con secuencias de hasta 256 tokens, la latencia por peticion en GPU es del orden de milisegundos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hana123467/arabic-sentiment-mbert-hard | 177,8 M | 256 tokens | Sentimiento arabe (3 clases) | no disponible | Hugging Face |
| google-bert/bert-base-multilingual-cased | 177,8 M | 512 tokens (arquitectura) | Base multilingue sin ajuste | Apache 2.0 (segun el modelo base) | Hugging Face |
| aubmindlab/bert-base-arabertv02 | ~136 M | 512 tokens (arquitectura) | Base en arabe | Apache 2.0 | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110 M | 512 tokens (arquitectura) | Base en arabe | no disponible | Hugging Face |

Nota: las cifras de los modelos comparables provienen de conocimiento general de la comunidad y no de la informacion proporcionada en esta busqueda; deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica licencia en el repositorio, lo que impide confirmar si el uso comercial esta permitido. Es un riesgo relevante para produccion.
- Entrenado sobre una muestra de 12.000 resenas del HARD Arabic Dataset, por lo que puede generalizar mal fuera del dominio de resenas y del registro linguistico de ese corpus.
- Ventana de contexto de 256 tokens: textos mas largos se truncan, lo que puede degradar la clasificacion de documentos extensos.
- Rendimiento desigual por clase: el F1 de la clase neutra (72,24 %) es notablemente inferior al de positivo (93,84 %), lo que sugiere confusiones entre neutro y las otras dos clases.
- Solo arabe: aunque la base es multilingue, no hay evidencia de rendimiento en otros idiomas.
- Riesgo de sesgo derivado del dataset HARD y de la base mBERT, no evaluado en la model card.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos ambiguos, sarcasticos o con dialectos arabes no representados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni informes independientes de uso.
- No se documentan limitaciones de seguridad, sesgos demograficos ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/hana123467/arabic-sentiment-mbert-hard
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-cased
