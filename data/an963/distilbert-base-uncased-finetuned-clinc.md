# An963/distilbert-base-uncased-finetuned-clinc

## Resumen

distilbert-base-uncased-finetuned-clinc es un modelo de clasificación de texto obtenido mediante fine-tuning del checkpoint distilbert-base-uncased, la variante destilada de BERT desarrollada originalmente por Hugging Face. Lo publica el usuario An963 en Hugging Face y está pensado para tareas de clasificación de intenciones, presumiblemente sobre el conjunto de datos CLINC (aunque la model card no lo confirma explícitamente, ya que indica "unknown dataset"). Con 67.069.591 parámetros, es un modelo compacto orientado a inferencia de baja latencia.

El modelo resuelve el problema clásico de clasificación de intenciones en asistentes conversacionales y sistemas de enrutamiento de consultas: dado un enunciado en lenguaje natural, asignarle una etiqueta de intención predefinida. Su relevancia práctica radica en su tamaño reducido y su licencia Apache 2.0, que permiten desplegarlo en entornos con recursos limitados y usarlo comercialmente sin restricciones adicionales.

Se trata de un artefacto generado automáticamente con el Trainer de Transformers (tag `generated_from_trainer`), sin documentación sustantiva por parte del autor: la model card no describe el dataset, las etiquetas, las métricas ni los usos previstos. Cualquier evaluación de su calidad debe hacerse empíricamente antes de considerarlo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT destilado (DistilBERT) |
| Parametros totales | 67.069.591 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT base admite 512 tokens) |
| Tipos de cuantizacion | no disponible (compatible con cuantizacion dinamica de PyTorch y con formatos derivados, pero no declarados por el autor) |
| Idiomas soportados | no disponible (el modelo base es uncased en ingles; el autor no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es DistilBERT: un transformer encoder con 6 capas, 12 cabezas de atencion y dimension oculta de 768, destilado por Hugging Face a partir de BERT-base mediante destilacion de conocimiento (aproximadamente la mitad de parametros que BERT-base). Sobre esta base se anade una cabeza de clasificacion de secuencias para `text-classification`.

El fine-tuning se realizo con el Trainer de Transformers con los siguientes hiperparametros: learning rate 2e-05, batch size de entrenamiento y evaluacion de 48, semilla 42, optimizador AdamW fusionado (betas 0.9/0.999, epsilon 1e-08), scheduler lineal, 10 epocas y AMP nativo. El autor no especifica el dataset de entrenamiento (la model card indica "unknown dataset"), ni el numero de ejemplos, ni la composicion de las etiquetas, ni si hubo validacion o early stopping. Las versiones de framework declaradas son Transformers 5.24.1, PyTorch 2.15.0+cu132, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de texto: asigna una etiqueta de intencion a un enunciado de entrada (pipeline `text-classification`).
- Enrutamiento de intenciones en asistentes conversacionales, presumiblemente sobre el esquema de etiquetas de CLINC (no confirmado por el autor).
- Inferencia rapida en CPU y GPU de gama baja gracias a sus 67 millones de parametros.
- Compatible con text-embeddings-inference y con endpoints de Hugging Face (tags `text-embeddings-inference` y `endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- Capacidades multilingues: no declaradas; el tokenizador base es uncased en ingles.

## Casos de uso

- Clasificacion de intenciones en chatbots: el modelo recibe el turno del usuario y devuelve la intencion para que el orquestador del dialogo seleccione la accion o el flujo correspondiente. Su tamano permite ejecutarlo en cada turno con latencia minima.
- Enrutamiento de tickets de soporte: clasificar automaticamente correos o mensajes entrantes en categorias (facturacion, cancelacion, cambio de plan, etc.) para asignarlos al equipo adecuado.
- Preetiquetado en anotacion de datos: usar el modelo como primer paso de etiquetado automatico en un pipeline de human-in-the-loop, reduciendo el coste de anotacion manual.
- Filtrado y triaje en tiempo real: clasificar grandes volumenes de mensajes cortos (comentarios, formularios, chats) en un servicio de bajo coste desplegado en CPU.
- Clasificacion de comandos de voz transcritos: integrar el modelo tras un ASR para determinar la intencion del usuario en asistentes de voz o IVR.
- Baseline para experimentos de NLP: servir como referencia rapida en la comparacion de tecnicas de clasificacion de intenciones antes de escalar a modelos mayores.

## Benchmarks y rendimiento

El model-index del autor declara una lista de resultados vacia. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB de pesos, con picos de memoria de alrededor de 1 GB segun batch y longitud de secuencia.
- En fp16 o con cuantizacion dinamica de PyTorch: por debajo de 150 MB de pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo esta sobredimensionado para una A100 o H100 y funciona bien en RTX 3060, RTX 4090, T4 o incluso en CPU.
- Cabe holgadamente en cualquier GPU de consumo, incluida una GTX 1650 de 4 GB.
- Opciones de despliegue: pipeline de Transformers, Text Embeddings Inference (tag declarado), endpoints de Hugging Face, ONNX Runtime y TorchScript; tambien es exportable a llama.cpp no aplica, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por su tamano, se espera un throughput alto en CPU y muy alto en GPU con batch grande, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| An963/distilbert-base-uncased-finetuned-clinc | 67,1 M | no disponible | Clasificacion de intenciones | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| Modelos CLINC fine-tuned de referencia | variable | variable | Clasificacion de intenciones | variable | Hugging Face |

No hay datos de rendimiento publicados para este checkpoint que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, las etiquetas ni el esquema de clasificacion; es imprescindible inspeccionar `config.json` e `id2label` antes de usarlo.
- No hay metricas de evaluacion publicadas; el rendimiento real es desconocido.
- El modelo base es uncased y entrenado principalmente en ingles; el comportamiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea fuera de la distribucion de entrenamiento.
- Posibles sesgos heredados del corpus de preentrenamiento de DistilBERT (sesgos de genero, raza y dominio).
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, sin restricciones adicionales declaradas por el autor.
- Artefacto generado automaticamente por el Trainer; no hay evidencia de validacion por parte del autor ni de mantenimiento posterior.
- Solo 29 descargas y 0 likes en el momento de la consulta: baja validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/An963/distilbert-base-uncased-finetuned-clinc
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentacion de DistilBERT en Transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
