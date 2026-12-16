# billybuilds-tech/afroxlmr-swahili-sentiment-web

## Resumen

`afroxlmr-swahili-sentiment-web` es una version cuantizada a 8 bits y podada del modelo de clasificacion de sentimientos en suajili `billybuilds-tech/afroxlmr-swahili-sentiment`, desarrollado por el usuario billybuilds-tech. Su proposito es ejecutar inferencia de clasificacion de texto directamente en el navegador mediante transformers.js, reduciendo el tamano del modelo de 1.112 MB a 125 MB sin apenas perdida de rendimiento (Macro F1 de 0,574 frente a 0,578 del original).

El modelo se basa en una arquitectura XLM-RoBERTa (familia AfroXLMR) adaptada al suajili, con un vocabulario reducido de 250.002 a 34.025 piezas de palabra para eliminar tokens que el suajili raramente utiliza. Esta pensado exclusivamente para clasificar sentimiento en textos en suajili, como tweets, y su relevancia radica en demostrar que es posible desplegar modelos de PLN multilingues en entornos cliente sin servidor, manteniendo un 98% de coincidencia de etiqueta con el modelo original sobre 748 tweets de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia XLM-RoBERTa / AfroXLMR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (q8); pesos ONNX |
| Idiomas soportados | Suajili (sw) |
| Licencia | MIT |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

El modelo parte de `billybuilds-tech/afroxlmr-swahili-sentiment`, un clasificador de sentimiento basado en la familia AfroXLMR (variante de XLM-RoBERTa orientada a lenguas africanas). Sobre esa base se aplico un proceso de poda de vocabulario: de las 250.002 piezas de palabra originales se conservaron 34.025, seleccionando aquellas que aparecen en los tweets de entrenamiento o al menos tres veces en la Wikipedia en suajili. Posteriormente, los pesos se cuantizaron a 8 bits para su distribucion en formato ONNX compatible con transformers.js.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste fino supervisado o RLHF. La model card indica que el entrenamiento se realizo sobre tweets en suajili y que el texto debe preprocesarse eliminando enlaces, nombres, puntuacion y emojis antes de la inferencia, replicando el formato de los datos de entrenamiento.

## Capacidades

- Clasificacion de sentimiento en textos en suajili (etiquetas de polaridad, segun la model card).
- Inferencia en navegador mediante transformers.js con pesos ONNX cuantizados a 8 bits.
- Ejecucion sin servidor: el modelo corre en el cliente web, lo que reduce costes de infraestructura y latencia de red.
- Procesamiento de textos cortos tipo tweet, con preprocesado previo obligatorio (eliminar enlaces, nombres, puntuacion y emojis).
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales.
- No es multilingue: esta disenado exclusivamente para suajili.

## Casos de uso

- Monitorizacion de redes sociales en suajili: el modelo puede clasificar en tiempo real el sentimiento de tweets o publicaciones desde una aplicacion web, ejecutandose en el navegador del usuario sin enviar datos a un servidor, lo que es adecuado por su tamano de 125 MB y su entrenamiento especifico sobre tweets.
- Analisis de opinion en encuestas o formularios web: integrado en una pagina con transformers.js, permite etiquetar respuestas abiertas en suajili a medida que el usuario las envia, aprovechando la inferencia local para preservar la privacidad de los datos.
- Moderacion de contenido en comunidades en linea: como clasificador de polaridad, puede marcar comentarios negativos o conflictivos en foros y chats en suajili antes de que lleguen a un moderador humano.
- Panel de analitica de marca en Africa Oriental: una aplicacion web puede mostrar el sentimiento agregado de menciones en suajili sin necesidad de backend, usando el modelo ONNX directamente en el cliente.
- Prototipado rapido de PLN para desarrolladores: al ejecutarse con una llamada a `pipeline` de transformers.js, sirve para validar ideas de clasificacion de sentimiento en suajili sin montar infraestructura de GPU ni servidores de inferencia.
- Educacion e investigacion: permite a estudiantes e investigadores probar clasificacion de sentimiento en suajili desde el navegador, con un modelo ligero y de licencia MIT que puede modificarse y redistribuirse libremente.

## Benchmarks y rendimiento

La model card proporciona una comparativa interna entre variantes del modelo sobre el conjunto de prueba (748 tweets):

| Version | Tamano | Macro F1 en test |
|---|---:|---:|
| Original | 1.112 MB | 0,578 |
| Sin piezas de palabra raramente usadas en suajili | 450 MB | 0,580 |
| La misma con pesos en 8 bits (este modelo) | 125 MB | 0,574 |

Ademas, la model card indica que este modelo asigna la misma etiqueta que el original en el 98% de los 748 tweets de prueba. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; al ejecutarse en navegador mediante transformers.js con pesos ONNX q8, el modelo ocupa aproximadamente 125 MB en memoria del cliente.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU del navegador o en GPU integrada mediante WebGPU/WebGL si el runtime lo soporta.
- Cabe en cualquier dispositivo consumer: si, dado su tamano de 125 MB, es apto para portatiles, moviles y navegadores de escritorio.
- Opciones de despliegue: transformers.js (libreria principal, con `dtype: "q8"`), y en general cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| afroxlmr-swahili-sentiment-web (este) | no disponible | no disponible | Macro F1 0,574 (test propio) | MIT | Hugging Face, transformers.js |
| afroxlmr-swahili-sentiment (original) | no disponible | no disponible | Macro F1 0,578 (test propio) | MIT (segun modelo base) | Hugging Face |
| Variante podada sin cuantizar | no disponible | no disponible | Macro F1 0,580 (test propio) | MIT (segun modelo base) | Hugging Face |

No se dispone de datos de otros modelos comparables de clasificacion de sentimiento en suajili en la informacion proporcionada.

## Limitaciones y advertencias

- Precision limitada: la model card advierte que aproximadamente cuatro de cada diez respuestas individuales son incorrectas (Macro F1 de 0,574 sobre el conjunto de prueba).
- Sesgo hacia la clase neutral: muchas quejas se etiquetan como neutral, segun la model card.
- Requiere preprocesado estricto: es necesario eliminar enlaces, nombres, puntuacion y emojis antes de la inferencia para replicar el formato de entrenamiento; no hacerlo puede degradar el rendimiento.
- Solo suajili: el modelo esta disenado exclusivamente para suajili y no debe usarse con otros idiomas.
- Vocabulario reducido: la poda a 34.025 piezas de palabra puede limitar la cobertura de terminos poco frecuentes o neologismos en suajili.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda verificar las condiciones del modelo base original.
- Caveat para produccion: el rendimiento por debajo de 0,58 de Macro F1 implica que no es adecuado para decisiones automatizadas de alto riesgo sin supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billybuilds-tech/afroxlmr-swahili-sentiment-web
- Modelo base: https://huggingface.co/billybuilds-tech/afroxlmr-swahili-sentiment
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/billybuilds-tech/swahili-sentiment-tracker
- Codigo de generacion del modelo: https://github.com/billybuilds-tech/swahili-sentiment-tracker/blob/main/src/swahili_sentiment/web_model.py
