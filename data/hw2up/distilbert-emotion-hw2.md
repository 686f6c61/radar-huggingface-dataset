# hw2up/distilbert-emotion-hw2

## Resumen

`hw2up/distilbert-emotion-hw2` es un modelo DistilBERT ajustado para clasificacion de emociones en textos cortos en ingles. Lo publica el usuario hw2up como parte de la asignatura "Artificial Intelligence Fundamentals" (trabajo practico 2), y esta entrenado sobre el dataset `emotion`, con seis clases: sadness, joy, love, anger, fear y surprise. Con 66,96 millones de parametros, es un modelo encoder pequeno y ligero, pensado para tareas de clasificacion de secuencias, no para generacion.

Su relevancia practica es la de un clasificador rapido y barato de emociones sobre tweets y frases cortas: alcanza 0,9280 de accuracy y 0,9284 de F1 ponderado en el conjunto de test, con un coste de inferencia minimo. Es util como componente de pipelines de analisis de sentimiento fino, moderacion o enrutado de conversaciones, y como referencia docente de un flujo completo de fine-tuning con Transformers.

No es un modelo generalista: no genera texto, no soporta tool calling ni razonamiento multi-paso, y su ambito queda restringido a clasificacion de emociones en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT-base, 6 capas) |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (DistilBERT-base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en fp32; compatible con cuantizacion dinamica de PyTorch y ONNX, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y pytorch_model.bin (dos formatos equivalentes) |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un encoder transformer de 6 capas obtenido por destilacion de BERT-base, con vocabulario WordPiece sin distinguir mayusculas (`distilbert-base-uncased`). Sobre la cabeza de clasificacion se anaden 6 salidas, una por emocion, con el mapeo `id2label` documentado en el `config.json`: 0 sadness, 1 joy, 2 love, 3 anger, 4 fear y 5 surprise.

El ajuste se hizo sobre el dataset `emotion` con 16.000 tweets en ingles para entrenamiento, 2.000 de validacion y 2.000 de test. La mejor configuracion seleccionada en validacion fue `learning_rate=2e-5`, `num_train_epochs=2`, `batch_size=8` y `weight_decay=0.01`, con optimizador AdamW y planificador lineal de learning rate, ajustando todos los parametros. El entrenamiento se ejecuto en una NVIDIA GeForce RTX 5070 Laptop GPU de 8 GB con PyTorch 2.11.0+cu128, Transformers 5.27.1 y Datasets 5.2.0. No se documenta uso de RLHF, DPO ni tecnicas adicionales de alineamiento; es un fine-tuning supervisado clasico. El conjunto de test no se utilizo para seleccion de modelo ni para ajuste de hiperparametros.

## Capacidades

- Clasificacion de texto en seis emociones (sadness, joy, love, anger, fear, surprise) con probabilidades por clase mediante `pipeline("text-classification", top_k=None)`.
- Entrada de texto corto en ingles, orientada a tweets y frases de una o pocas lineas.
- Inferencia rapida en CPU y GPU gracias al tamano reducido del encoder (66,96 M de parametros).
- Integracion directa con la libreria `transformers` y con Text Embeddings Inference (etiqueta `text-embeddings-inference` y `endpoints_compatible` en el Hub).
- No soporta generacion de texto, tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Analisis de sentimiento fino en redes sociales: clasificar tweets o comentarios en las seis emociones para medir la reaccion emocional a una campana o a un lanzamiento, aprovechando que el modelo esta entrenado precisamente sobre tweets en ingles.
- Moderacion de comunidades: detectar mensajes con carga de anger o fear como senal previa para revisar contenido potencialmente conflictivo, usando las probabilidades por clase como umbral configurable.
- Enrutado de tickets de soporte: clasificar el tono emocional de un mensaje entrante para priorizar casos con anger o sadness y asignarlos a un agente humano antes que a respuestas automaticas.
- Analisis de encuestas abiertas: procesar respuestas cortas en ingles y agregar la distribucion de emociones por segmento, con un coste de inferencia muy bajo al ser un encoder pequeno.
- Investigacion academica y docencia: servir como ejemplo reproducible de fine-tuning de DistilBERT con receta, hiperparametros y particiones documentadas, util en cursos de procesamiento de lenguaje natural.
- Senal auxiliar en pipelines de recomendacion o publicidad: incorporar la emocion predominante de un texto como feature adicional en un modelo de ranking o de segmentacion de audiencias.
- Filtrado previo en sistemas de analisis de opiniones: combinar la emocion detectada con un clasificador de polaridad para separar quejas (anger, sadness) de elogios (joy, love) antes de un analisis mas costoso.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Split | Accuracy | Weighted F1 | Macro F1 |
|---|---|---|---|
| Validacion | 0,9425 | 0,9424 | 0,9171 |
| Test | 0,9280 | 0,9284 | 0,8881 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible. La diferencia entre F1 ponderado (0,9284) y F1 macro (0,8881) en test indica un rendimiento algo inferior en las clases menos representadas del dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (66,96 M de parametros, aproximadamente 268 MB de pesos mas activaciones y overhead de runtime); el repositorio ocupa 0,5 GB porque incluye dos formatos de pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio autor entreno en una RTX 5070 Laptop de 8 GB. Para inferencia, una RTX 3060, RTX 4090 o incluso una GPU integrada son mas que suficientes. En entornos de servidor, A100 o H100 no aportan ventaja practica por el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (soportado segun las etiquetas del Hub), y exportacion a ONNX o TorchScript para servidores ligeros. No se documenta soporte de llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera inferencia en el orden de milisegundos por frase en GPU y de decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hw2up/distilbert-emotion-hw2 | 66,96 M | no disponible (hasta 512 en DistilBERT-base) | Clasificacion de emociones (6 clases, ingles) | apache-2.0 | Hugging Face |
| distilbert/distilbert-base-uncased | 66,96 M | 512 | Modelo base sin cabeza de clasificacion | apache-2.0 | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | no disponible en esta busqueda | no disponible | Clasificacion de emociones (7 clases, ingles) | no disponible en esta busqueda | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento. La comparativa se limita a parametros, tarea y licencia.

## Limitaciones y advertencias

- Hereda el ruido de etiquetas y los sesgos demograficos del dataset `emotion`, segun advierte el propio autor.
- No debe usarse para decisiones de alto impacto (seleccion de personal, diagnostico, moderacion automatizada sin revision humana).
- Dificultades documentadas con negacion, sarcasmo, construcciones contrastivas y emociones mixtas.
- Solo ingles: no hay soporte multilingue.
- Ambito restringido a textos cortos; el comportamiento en documentos largos no esta validado.
- No es un modelo generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling.
- La licencia apache-2.0 permite uso comercial, pero el autor limita explicitamente el uso previsto a investigacion y docencia.
- El F1 macro en test (0,8881) es inferior al F1 ponderado (0,9284), lo que sugiere menor fiabilidad en clases minoritarias.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni soporte a largo plazo garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/hw2up/distilbert-emotion-hw2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset `emotion`: https://huggingface.co/datasets/emotion
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
