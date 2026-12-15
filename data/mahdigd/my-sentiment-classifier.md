# MahdiGD/my-sentiment-classifier

## Resumen

`MahdiGD/my-sentiment-classifier` es un modelo de clasificacion de texto basado en DistilBERT, ajustado para analisis de sentimiento binario (POSITIVE / NEGATIVE). Lo publica el usuario MahdiGD como ejercicio de despliegue, segun indica la propia model card, y se distribuye bajo licencia Apache 2.0 en formato safetensors.

El modelo resuelve una tarea acotada: asignar una etiqueta de polaridad a una frase o documento corto en ingles. Su relevancia practica es la de un clasificador ligero y desplegable en CPU o GPU de gama baja, no la de un modelo generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling.

Con 66.955.010 parametros de pesos completos (el checkpoint tipico de DistilBERT con cabeza de clasificacion), un repositorio de 0,3 GB y pipeline `text-classification`, encaja en escenarios de filtrado, enrutado y analisis de opinion a gran escala donde el coste por inferencia es el factor critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) con cabeza de clasificacion |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT trabaja habitualmente con 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, ONNX ni int8) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el ejemplo esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un transformer encoder obtenido por destilacion de BERT: reduce el numero de capas respecto al modelo original y conserva la representacion contextual bidireccional. Sobre el encoder se anade una cabeza de clasificacion que produce dos logits, uno por etiqueta (POSITIVE y NEGATIVE), con salida softmax en el pipeline de `transformers`.

La model card no documenta el proceso de entrenamiento: no se indica el dataset utilizado, el numero de tokens, la composicion de los datos, la longitud de las secuencias ni si hubo tecnicas de ajuste como RLHF, DPO o calibracion de umbrales. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.), algo coherente con un modelo de clasificacion y no generativo. El autor lo describe explicitamente como un ejercicio de re-publicacion para despliegue.

## Capacidades

- Clasificacion binaria de sentimiento (POSITIVE / NEGATIVE) sobre texto.
- Inferencia mediante el pipeline `text-classification` de `transformers`, con salida de etiqueta y puntuacion de confianza.
- Procesamiento de entradas cortas en una sola pasada, sin generacion autoregresiva.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; no se declaran idiomas y el unico ejemplo es en ingles.
- No dispone de modo de razonamiento (thinking), vision, audio ni otras modalidades.

## Casos de uso

- Analisis de opinion en redes sociales: clasificar menciones o publicaciones cortas en lotes masivos para obtener series temporales de polaridad, aprovechando el bajo coste por inferencia de un encoder de 67 millones de parametros.
- Enrutado de tickets de soporte: etiquetar automaticamente la carga emocional de un mensaje entrante para priorizar o derivar a un agente humano cuando la puntuacion NEGATIVE sea alta.
- Monitorizacion de resenas de producto: procesar resenas de e-commerce en un pipeline batch y agregar el porcentaje de sentimiento positivo por producto o categoria.
- Filtrado previo en un pipeline RAG o de moderacion: descartar o marcar fragmentos con polaridad negativa antes de pasarlos a un modelo generativo, reduciendo coste y ruido.
- Control de calidad de encuestas: clasificar respuestas abiertas de NPS o satisfaccion y cruzarlas con la puntuacion numerica declarada para detectar incoherencias.
- Clasificacion en el borde o en contenedores ligeros: desplegar el modelo en CPU dentro de un microservicio o una funcion serverless, ya que el checkpoint ocupa 0,3 GB y no requiere GPU.
- Deteccion de crisis de marca: ejecutar inferencia continua sobre menciones publicas y disparar alertas cuando la proporcion de etiquetas NEGATIVE supere un umbral configurable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3 GB en fp32 para los pesos (67 millones de parametros), mas el overhead de activaciones segun la longitud de secuencia; no se documentan mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo no necesita A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier RTX (por ejemplo RTX 3060, 4060 o superiores) e incluso en iGPU con memoria compartida.
- Opciones de despliegue: pipeline de `transformers` en Python, `text-classification` de Hugging Face Inference Endpoints, exportacion a ONNX para runtime de CPU; no se publican variantes GGUF para llama.cpp ni pesos para Ollama o vLLM.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MahdiGD/my-sentiment-classifier | 66.955.010 | no disponible | Sentimiento binario | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens (estandar DistilBERT) | Sentimiento binario | Apache 2.0 | Hugging Face, referencia ampliamente usada |
| roberta-base (fine-tuned para sentimiento) | ~125 M | 512 tokens | Sentimiento binario | MIT (base) | Hugging Face, multitud de checkpoints comunitarios |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | 512 tokens | Sentimiento de 3 clases | MIT (base) | Hugging Face, orientado a redes sociales |

La comparativa se basa en la categoria (clasificadores de sentimiento basados en encoders BERT/RoBERTa); no se dispone de datos de rendimiento de este checkpoint concreto para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card no documenta dataset de entrenamiento ni evaluacion, por lo que no hay evidencia publicada de precision, recall ni F1.
- El modelo tiene 0 descargas y 0 likes en el Hub, y el autor lo describe como ejercicio de despliegue: no debe asumirse calidad de produccion sin una evaluacion propia.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea y de sobreconfianza en la puntuacion softmax, especialmente en textos fuera de dominio o con sarcasmo e ironia.
- Idiomas no declarados: el unico ejemplo es en ingles, por lo que el uso en castellano no esta respaldado por la documentacion.
- Longitud de contexto no documentada: las entradas largas pueden truncarse silenciosamente si no se gestiona el tokenizador.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, sin restricciones copyleft; conviene conservar el aviso de licencia y el archivo NOTICE si se redistribuye.
- No se ofrecen pesos cuantizados ni formatos alternativos, lo que limita el despliegue en runtimes que no sean `transformers` u ONNX.
- Al ser un clasificador binario, no distingue intensidad ni neutralidad: textos neutros se forzaran a una de las dos etiquetas.

## Enlaces

- Hugging Face: https://huggingface.co/MahdiGD/my-sentiment-classifier
