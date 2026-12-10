# alexianeft/luxury-car-review-sentiment

## Resumen

Luxury car review sentiment es un modelo de clasificacion de texto en ingles obtenido mediante fine-tuning de DistilBERT sobre resenas de coches de marcas de lujo y premium. Lo desarrolla el usuario alexianeft como proyecto de curso de PLN (EPF) y clasifica cada resena en tres clases: negativa, neutra o positiva. El modelo parte de `distilbert-base-uncased`, una version destilada de BERT con 66.955.779 parametros, y se distribuye con licencia Apache 2.0.

El problema que aborda es el analisis de sentimiento especifico de dominio: las resenas de automocion de gama alta tienen un vocabulario y una estructura distintos de los corpus genericos de sentimiento, y los modelos preentrenados de proposito general rinden peor en este nicho. El autor reporta que su modelo alcanza un macro F1 de 0,622 y una exactitud de 0,820 en un conjunto de test de 2000 resenas, por encima de una linea base TF-IDF con regresion logistica y de un RoBERTa de sentimiento de Twitter sin reentrenar.

Es relevante por su caracter de ejemplo reproducible de fine-tuning de un transformer pequeno para una tarea de clasificacion muy concreta, con un coste de inferencia bajo y un tamano de repositorio de 0,3 GB. No obstante, su alcance es limitado: solo ingles, ventana de 128 tokens y un dataset de entrenamiento de unas 7700 resenas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 66.955.779 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | text-classification (3 clases: negative, neutral, positive) |
| Modelo base | distilbert/distilbert-base-uncased |
| Tamano del repositorio | 0,3 GB |
| Descargas | 19 |
| Fecha de creacion | 2026-12-07 |

## Arquitectura y entrenamiento

El modelo es un DistilBERT, es decir, un transformer encoder de 6 capas obtenido por destilacion de conocimiento a partir de BERT-base. Se ha anadido una cabeza de clasificacion sobre el token `[CLS]` para producir tres logits, uno por clase de sentimiento. No se trata de un modelo generativo ni de un MoE: es un encoder discriminativo puro.

El entrenamiento se realizo sobre resenas de consumidores de Edmunds (dataset de Kaggle), filtrando unicamente marcas de lujo y premium (25 marcas como BMW, Mercedes, Porsche, Audi o Lexus). Las etiquetas se derivaron de la puntuacion media de la resena: negativa si es menor o igual a 2,5, neutra entre 2,5 y 4, y positiva si es mayor o igual a 4. Se usaron casi 7700 resenas balanceadas, longitud maxima de 128 tokens, 2 epocas y una tasa de aprendizaje de 2e-5. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo coherente con la naturaleza discriminativa del modelo.

## Capacidades

- Clasificacion de sentimiento en tres clases (negativa, neutra, positiva) de resenas de coches en ingles.
- Especializacion en vocabulario y estructuras de resenas de marcas premium y de lujo.
- Inferencia rapida y de bajo coste por su tamano reducido (67 M de parametros).
- Entrada de hasta 128 tokens por muestra.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene modo thinking, vision ni audio.
- Multilingue: no, solo ingles.

## Casos de uso

- Monitorizacion de reputacion de concesionarios y marcas premium: el modelo permite clasificar en lote resenas de clientes y agregar el sentimiento por modelo, concesionario o periodo, aprovechando su bajo coste de inferencia para procesar miles de resenas.
- Priorizacion de quejas en atencion al cliente: al bajar el umbral de la clase negativa, como recomienda el autor, se pueden detectar clientes insatisfechos para escalar su caso, dado que el recall de la clase negativa es de 0,55.
- Analisis de voz del cliente en lanzamientos de vehiculos: clasificar resenas de un modelo recien lanzado para medir la percepcion inicial y detectar problemas recurrentes.
- Enriquecimiento de paneles de BI: integrar la salida del clasificador como etiqueta adicional en almacenes de datos de resenas para segmentar por sentimiento sin coste de LLM.
- Filtrado previo en pipelines de NLP mas grandes: usar el modelo como primera etapa para descartar resenas neutras o positivas y reservar un modelo mayor para las negativas.
- Prototipado academico y docencia: servir de base reproducible para practicas de fine-tuning de transformers en cursos de PLN, con un repositorio ligero y una model card con resultados comparativos.
- Deteccion temprana de crisis de marca: alertas cuando la proporcion de resenas negativas supera un umbral en una ventana temporal.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test (2000 resenas con la distribucion real):

| Modelo | Macro F1 | Exactitud |
|---|---|---|
| TF-IDF + regresion logistica | 0,596 | 0,814 |
| RoBERTa twitter sentiment (sin entrenar) | 0,469 | 0,814 |
| Este modelo | 0,622 | 0,820 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,27 GB solo para pesos; con activaciones y overhead, menos de 1 GB.
- VRAM estimada en fp16: aproximadamente 0,14 GB para pesos.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 3060, RTX 4090, e incluso en CPU para lotes pequenos.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM; para alto throughput, A100, H100 o L4 con procesamiento por lotes.
- Opciones de despliegue: Hugging Face Transformers (pipeline de text-classification), vLLM no aplica de forma nativa a encoders de clasificacion, TGI, ONNX Runtime, TorchScript y llama.cpp no soporta este formato de forma estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DistilBERT fine-tuned) | 67 M | 128 tokens | Sentimiento 3 clases en resenas de coches | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66 M | 512 tokens | Modelo base generico | Apache 2.0 | Hugging Face |
| RoBERTa twitter sentiment | no disponible | no disponible | Sentimiento generico en tuits | no disponible | Hugging Face |
| TF-IDF + regresion logistica | no aplica | no aplica | Sentimiento con n-gramas | no aplica | Implementacion propia |

En la comparativa reportada por el autor, este modelo supera al RoBERTa de sentimiento de Twitter sin reentrenar (macro F1 0,622 frente a 0,469) y a la linea base TF-IDF (0,622 frente a 0,596), con exactitudes muy similares en los tres casos (0,820, 0,814 y 0,814). La ventaja principal frente al modelo base es la especializacion de dominio y la cabeza de clasificacion de tres clases.

## Limitaciones y advertencias

- Las etiquetas se derivan de una puntuacion media, por lo que son ruidosas, especialmente en la clase neutra.
- El recall de la clase negativa es bajo (0,55): el modelo pierde resenas negativas, por lo que el autor recomienda bajar el umbral de esa clase para detectar mas clientes insatisfechos.
- Solo funciona en ingles y sobre resenas de coches; su rendimiento fuera de ese dominio no esta evaluado.
- Ventana de contexto de 128 tokens: las resenas largas se truncan, lo que puede perder informacion relevante.
- Dataset de entrenamiento pequeno (unas 7700 resenas) y limitado a 25 marcas premium, lo que reduce la generalizacion a otras marcas o mercados.
- Riesgo de sesgo derivado de la distribucion del corpus de Edmunds y de las marcas seleccionadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del dataset de origen (Kaggle/Edmunds) antes de explotarlo en produccion.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinacion no aplica en sentido estricto por ser un clasificador, pero si puede producir etiquetas erroneas con alta confianza en casos ambiguos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexianeft/luxury-car-review-sentiment
- Aplicacion demo en Streamlit: https://luxury-car-review-sentiment.streamlit.app
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset de origen: Edmunds consumer car reviews (Kaggle), no disponible el enlace directo en la informacion proporcionada.
