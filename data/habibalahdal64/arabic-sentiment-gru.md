# habibalahdal64/arabic-sentiment-gru

## Resumen

`arabic-sentiment-gru` es un clasificador de sentimiento en arabe basado en una red neuronal recurrente GRU (Gated Recurrent Unit), publicado por el usuario `habibalahdal64` en diciembre de 2026. El modelo resuelve una tarea de clasificacion multiclase: asigna una resena arabe a una de tres categorias (Negative, Mixed o Positive). Se distribuye en formato nativo de Keras (`model_gru.keras`) junto con el tokenizador ajustado (`tokenizer.pkl`) y un modulo de preprocesado (`preprocessing.py`).

El modelo se entreno sobre el conjunto Arabic 100K Reviews, compuesto por aproximadamente 100.000 resenas en arabe, y reporta una precision (accuracy) global del 67,86 % y un F1 macro de 67,96 %. La entrada se limita a 100 tokens tras tokenizacion y padding. Es un modelo pequeno y ligero, orientado a inferencia en CPU o GPU de consumo, y su relevancia radica en ofrecer un punto de partida reproducible para analisis de sentimiento en arabe, una lengua con menos recursos que el ingles.

No se dispone de informacion sobre el numero exacto de parametros, la arquitectura interna detallada (numero de capas, unidades ocultas, embeddings) ni la licencia, ya que la model card no los documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente GRU (TensorFlow/Keras) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 100 tokens (maxlen de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (codigo `ar`) |
| Licencia | no disponible |
| Formato de pesos | `.keras` (formato nativo de Keras 3 / TensorFlow), tokenizador en `tokenizer.pkl` |

## Arquitectura y entrenamiento

El modelo emplea una red recursiva de tipo GRU para clasificacion de texto en tres clases. Los textos se limpian con `clean_text`, se convierten a secuencias numericas mediante un `Tokenizer` ajustado y se truncan o rellenan a una longitud maxima de 100 tokens. La prediccion devuelve las probabilidades por clase; la etiqueta se obtiene con `argmax` sobre el vector de probabilidades, con el mapeo `{0: Negative, 1: Mixed, 2: Positive}`.

El entrenamiento se realizo sobre el conjunto Arabic 100K Reviews (unas 100.000 resenas en arabe). El pipeline de preprocesado documentado incluye eliminacion de etiquetas HTML y entidades, URLs, correos y nombres de usuario, eliminacion de emojis y diacriticos arabes, normalizacion de alef y alef maksura, eliminacion de tatweel, normalizacion de digitos, eliminacion de caracteres en ingles, reduccion de caracteres y palabras duplicadas consecutivas y normalizacion de espacios. No se informa de tecnicas de alineacion con preferencias humanas (RLHF/DPO), ni del numero de tokens o epocas de entrenamiento, ni de la composicion exacta del dataset mas alla del total de resenas.

## Capacidades

- Clasificacion de sentimiento en arabe en tres categorias: Negative, Mixed y Positive.
- Prediccion de probabilidades por clase (confianza) ademas de la etiqueta predicha.
- Preprocesado de texto arabe incluido como codigo separado (`preprocessing.py`).
- No soporta tool calling / function calling.
- No es un modelo generativo: no produce texto libre ni soporta razonamiento multi-paso.
- No tiene capacidades de vision, audio ni multilingues; solo arabe.
- No dispone de modo de razonamiento (thinking).

## Casos de uso

- Analisis de resenas de productos en comercio electronico: clasificar resenas arabes en positiva, mixta o negativa para agregar valoraciones y detectar productos con problemas recurrentes, con la limitacion de ventana de 100 tokens por resena.
- Monitorizacion de opinion en redes sociales y foros: procesar mensajes cortos en arabe dialectal o estandar; el limite de 100 tokens encaja con mensajes breves, aunque el rendimiento puede variar segun el dialecto.
- Filtrado de feedback en aplicaciones de soporte: encaminar comentarios de usuarios hacia colas de atencion segun su polaridad, usando la probabilidad devuelta como criterio de confianza.
- Analisis exploratorio en investigacion academica: utilizar el modelo y su dataset (Arabic 100K Reviews) como linea base reproducible para comparar con modelos transformer en tareas de sentimiento en arabe.
- Clasificacion por lotes en entornos con recursos limitados: al ser un modelo GRU pequeno en formato Keras, puede ejecutarse en CPU para procesar lotes de resenas sin necesidad de GPU.
- Preetiquetado semiautomatico de datos: usar el modelo para etiquetar rapidamente un corpus arabe y luego revisar manualmente los casos con baja confianza, acelerando la anotacion de nuevos conjuntos.

## Benchmarks y rendimiento

Resultados de evaluacion reportados en la model card:

| Metrica | Valor |
|---|---:|
| Accuracy | 67,86 % |
| Macro Precision | 68,11 % |
| Macro Recall | 67,86 % |
| Macro F1-score | 67,96 % |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo GRU pequeno con secuencias de 100 tokens en formato Keras, se espera que quepa en GPUs de consumo, aunque no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el modelo puede ejecutarse en CPU o en cualquier GPU compatible con TensorFlow.
- Cabe en consumer GPU: probablemente si, dado el tamano del repositorio (0,0 GB reportado) y la ausencia de cuantizacion disponible.
- Opciones de despliegue: TensorFlow/Keras (carga con `tf.keras.models.load_model('model_gru.keras')`); no se documentan formatos vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia contextual, en la clasificacion de sentimiento en arabe existen modelos transformer multilingues y especificos para arabe que suelen superar el 67,86 % de accuracy reportado por este GRU, pero no se dispone de cifras verificadas en este material para incluirlas en una comparativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arabic-sentiment-gru | no disponible | 100 tokens | 67,86 % accuracy | no disponible | Hugging Face (42 descargas) |
| Alternativas transformer | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo se entreno con resenas arabes y puede heredar sesgos del dataset.
- Riesgo de alucinacion: no aplica como modelo generativo, pero las probabilidades devueltas no garantizan la correccion de la etiqueta, segun advierte la propia model card.
- Limitacion de idioma: solo arabe; el rendimiento puede variar entre dialectos y estilos de escritura, como senala el autor.
- Limitacion de contexto: la entrada se trunca a 100 tokens, por lo que resenas largas pueden perder informacion relevante.
- Restricciones de licencia: la licencia no esta declarada, lo que impide asumir permisos de uso comercial en produccion sin consultar al autor.
- Caveat para produccion: el modelo depende de un pipeline de preprocesado concreto (`preprocessing.py`) y de un tokenizador serializado con `pickle`; ambos deben mantenerse en la misma version que el entrenamiento. El accuracy del 67,86 % puede ser insuficiente para aplicaciones sensibles sin validacion adicional.
- Tamanos y requisitos de hardware no documentados, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/habibalahdal64/arabic-sentiment-gru
- Dataset: https://huggingface.co/datasets/habibalahdal64/arabic-sentiment-dataset
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
