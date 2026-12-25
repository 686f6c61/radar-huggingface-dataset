# mostafa710/distilbert-base-uncased-finetuned-emotions

## Resumen

`distilbert-base-uncased-finetuned-emotions` es un modelo de clasificacion de texto obtenido mediante ajuste fino de DistilBERT (version sin mayusculas) sobre el conjunto de datos `dair-ai/emotion`. Lo ha publicado el usuario mostafa710 en Hugging Face y su proposito es asignar a una frase en ingles una de seis categorias emocionales: tristeza, alegria, amor, ira, miedo y sorpresa.

Se trata de un clasificador ligero de 66,9 millones de parametros, derivado de la arquitectura transformer encoder de DistilBERT (6 capas, destilada de BERT-base), lo que lo hace adecuado para inferencia de baja latencia en CPU o GPU de consumo. El entrenamiento se realizo con la libreria `transformers` (Trainer) durante 2 epocas con una tasa de aprendizaje de 2e-05, y el autor declara una precision del 93,95 % y un F1 de 93,96 % en el split de validacion del dataset.

Su relevancia practica reside en que ofrece un clasificador de emociones pequeno, con licencia Apache 2.0 y formato compatible con el pipeline `text-classification` de transformers y con text-embeddings-inference, lo que facilita su despliegue en servicios de analisis de sentimiento o moderacion de contenido sin requerir hardware especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.958.086 |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | No disponible en la informacion proporcionada (DistilBERT admite hasta 512 tokens, pero no se declara en la ficha) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible; el modelo base es `uncased` en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas obtenido por destilacion de BERT-base, y le anade una cabeza de clasificacion de secuencia con 6 clases (una por emocion). El ajuste fino se realizo sobre el dataset `dair-ai/emotion`, con etiquetas LABEL_0 (sadness), LABEL_1 (joy), LABEL_2 (love), LABEL_3 (anger), LABEL_4 (fear) y LABEL_5 (surprise).

El entrenamiento se ejecuto con `transformers` 5.24.1, PyTorch 2.14.1+cu130 y Datasets 5.0.1, usando AdamW fusionado (`AdamW_TORCH_FUSED`, betas 0,9/0,999, epsilon 1e-08), tasa de aprendizaje 2e-05 con scheduler lineal, batch de 32 en entrenamiento y evaluacion, semilla 42 y 2 epocas (1000 pasos). El autor no documenta tecnicas adicionales como RLHF, DPO o decodificacion especulativa; al ser un modelo encoder para clasificacion, no hay decodificacion autoregresiva.

## Capacidades

- Clasificacion de texto en ingles en 6 categorias emocionales: sadness, joy, love, anger, fear y surprise.
- Analisis de sentimiento y deteccion de emociones a nivel de frase o documento corto.
- Inferencia rapida en CPU y GPU de consumo gracias a su tamano reducido (66,9 M de parametros).
- Compatible con el pipeline `text-classification` de `transformers` y con endpoints compatibles con text-embeddings-inference.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (es un clasificador, no un modelo generativo).
- Capacidad multilingue: no disponible; el modelo base es `uncased` en ingles.

## Casos de uso

- Analisis de sentimiento en resenas o encuestas: el modelo clasifica cada frase en una de las seis emociones, permitiendo agregar metricas de polaridad emocional por producto o campana.
- Moderacion de contenido en comunidades: detectar mensajes con carga de ira o miedo para priorizar revision humana, con latencia baja al ser un modelo de 66,9 M de parametros.
- Enrutamiento de tickets de soporte: clasificar la emocion predominante del cliente para escalar casos de ira o frustracion a agentes senior.
- Sistemas de recomendacion basados en emocion: etiquetar resenas o comentarios y usar la emocion como senal adicional en el ranking de contenidos.
- Monitorizacion de redes sociales: procesar grandes volumenes de texto corto en ingles para construir series temporales de emociones por tema o marca.
- Investigacion en psicologia computacional o NLP: usar el modelo como linea base de clasificacion emocional en experimentos academicos con el dataset `dair-ai/emotion`.
- Preprocesado para pipelines de analisis mas amplios: generar etiquetas emocionales como caracteristica de entrada para modelos de resumen, generacion o recomendacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (dataset `dair-ai/emotion`, split de validacion; metricas no verificadas):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9395 |
| F1 | 0,9396 |
| Loss (validacion) | 0,1632 (segun la model card) |

Evolucion durante el entrenamiento segun el autor:

| Epoca | Step | Validation Loss | Accuracy | F1 |
|---|---|---|---|---|
| 1.0 | 500 | 0,2188 | 0,9265 | 0,9277 |
| 2.0 | 1000 | 0,1632 | 0,9400 | 0,9401 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es un clasificador de emociones y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,27 GB para los pesos (66,9 M de parametros), con picos adicionales segun el tamano del batch.
- En fp16/bf16: aproximadamente 0,13 GB de pesos; cabe holgadamente en cualquier GPU de consumo (GTX 1660, RTX 3060, RTX 4090) y en CPU.
- GPU recomendadas: cualquier GPU consumer o profesional; no requiere A100 ni H100. En CPU moderna la inferencia por frase es del orden de milisegundos, aunque no se dispone de mediciones oficiales de latencia ni throughput.
- Opciones de despliegue: pipeline `text-classification` de `transformers`, text-embeddings-inference (el modelo esta marcado como compatible), servidores de inferencia basados en transformers y exportacion a ONNX si se desea optimizar en CPU. No se declara soporte GGUF ni llama.cpp.
- El repo ocupa 0,5 GB, lo que sugiere pesos en fp32 ademas de posibles artefactos del entrenamiento.

## Comparativa con modelos similares

No se dispone de comparativas oficiales en la informacion proporcionada. Como referencia estructural, el modelo comparte arquitectura base con `distilbert-base-uncased` (66 M de parametros, licencia Apache 2.0, sin ajuste emocional) y con otros ajustes finos de DistilBERT sobre `dair-ai/emotion` publicados por la comunidad, pero no hay datos de rendimiento de esos modelos en la informacion disponible para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-base-uncased-finetuned-emotions | 66,9 M | No disponible | Accuracy 0,9395 / F1 0,9396 (validacion) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased (base) | 66 M | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros ajustes de DistilBERT sobre emotion | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos: el autor advierte que el modelo puede mostrar sesgos derivados del dataset de entrenamiento (`dair-ai/emotion`), que contiene textos en ingles con una distribucion concreta de emociones.
- Alucinacion: al ser un clasificador, no genera texto, pero puede asignar etiquetas erroneas con alta confianza en frases ambiguas o con emociones mixtas.
- Granularidad emocional: el autor indica que el modelo esta optimizado para clasificacion emocional y puede no captar matices emocionales sutiles ni emociones no representadas en las seis clases.
- Idioma: no hay declaracion de idiomas soportados; el modelo base es `uncased` en ingles, por lo que su uso en castellano no esta garantizado.
- Longitud de entrada: no se especifica en la informacion proporcionada; el limite practico de DistilBERT es de 512 tokens, pero conviene verificarlo antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribucion y el aviso de licencia.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la ficha, y la model card fue generada automaticamente por el Trainer; no consta validacion independiente de las metricas.
- Caveat de produccion: las metricas declaradas son del split de validacion del dataset de entrenamiento y no estan verificadas (`verified: false` en el model-index), por lo que se recomienda evaluar el modelo sobre datos propios antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/mostafa710/distilbert-base-uncased-finetuned-emotions
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/dair-ai/emotion
