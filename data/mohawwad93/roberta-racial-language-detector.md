# mohawwad93/roberta-racial-language-detector

## Resumen

El modelo `roberta-racial-language-detector` es un clasificador de texto binario desarrollado por el usuario mohawwad93, publicado en Hugging Face bajo licencia MIT. Se trata de un ajuste fino (fine-tuning) de `roberta-base` orientado a la deteccion de lenguaje racista y discurso de odio, con dos etiquetas de salida: `NEUTRAL` (0) y `FLAGGED` (1). Su proposito es servir como componente de moderacion de contenido y filtrado de seguridad en aplicaciones que procesan texto en ingles.

El modelo cuenta con 124.647.170 parametros totales, coherente con la arquitectura RoBERTa base (encoder transformer de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion). Al ser un modelo de clasificacion, no genera texto ni mantiene conversaciones: recibe una secuencia y devuelve una etiqueta con su puntuacion de confianza. El repositorio ocupa 2.5 GB, lo que sugiere que incluye pesos en safetensors y posiblemente artefactos adicionales del entrenamiento.

Es relevante en el contexto actual de moderacion automatizada de comunidades y plataformas, donde los equipos necesitan clasificadores ligeros y desplegables en infraestructura modesta. Su tamano compacto permite inferencia en CPU o en GPUs de consumo, y su integracion con la libreria `transformers` facilita su uso mediante `pipeline` o su despliegue con Text Embeddings Inference (TEI). No obstante, la informacion publicada sobre el modelo es muy limitada: no se detallan los datasets de entrenamiento, las metricas de evaluacion ni las caracteristicas del proceso de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa base (encoder transformer) |
| Parametros totales | 124.647.170 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa base admite hasta 512 tokens, aunque no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantizacion dinamica via PyTorch) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `roberta-base`, un encoder transformer basado en BERT con mejoras en el preentrenamiento (eliminacion del objetivo de prediccion de siguiente frase, mascaras dinamicas y mayor volumen de datos). La cabeza de clasificacion es una capa lineal sobre el token `[CLS]` que produce dos logits correspondientes a las etiquetas `NEUTRAL` y `FLAGGED`.

Segun la model card, el ajuste se realizo sobre "un dataset unificado que combina multiples benchmarks de discurso de odio y sesgo racial". No se especifica el numero de ejemplos, la composicion exacta de los datasets, la proporcion de clases ni si se aplicaron tecnicas de balanceo. Tampoco se documenta si hubo entrenamiento con RLHF, DPO o alguna estrategia de aumento de datos. Esta ausencia de detalle sobre el corpus de entrenamiento es una limitacion importante para evaluar la robustez y los sesgos del clasificador.

## Capacidades

- Clasificacion binaria de texto en ingles: asigna la etiqueta `NEUTRAL` o `FLAGGED` a una secuencia de entrada.
- Deteccion de discurso de odio y lenguaje racista, segun la descripcion del autor.
- Integracion con la libreria `transformers` mediante `pipeline("text-classification", ...)`.
- Compatible con Text Embeddings Inference (TEI) y con endpoints de Hugging Face, segun los tags del repositorio.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Moderacion de comentarios en plataformas: el clasificador puede filtrar en tiempo real comentarios de usuarios y marcar como `FLAGGED` aquellos con lenguaje racista antes de su publicacion, con una latencia baja gracias a sus 124M de parametros.
- Pre-filtrado en pipelines de revision humana: se puede usar como primera etapa para priorizar la revision manual de contenido sospechoso, reduciendo la carga de los moderadores humanos.
- Filtrado de datasets de entrenamiento: util para limpiar corpus de texto en ingles antes de usarlos en el entrenamiento de modelos generativos, eliminando muestras con lenguaje de odio.
- Analisis de toxicidad en redes sociales: procesamiento por lotes de publicaciones para generar metricas agregadas de incidencia de lenguaje racista en comunidades o periodos concretos.
- Proteccion de comunidades y foros: integracion en sistemas de moderacion automatica de foros tecnicos o plataformas educativas para bloquear mensajes ofensivos dirigidos.
- Clasificacion de contenido en herramientas de monitorizacion de marca: deteccion de menciones racistas o de odio hacia una marca o figura publica en ingles.
- Componente de seguridad en pipelines RAG o chatbots: filtrado de entradas de usuario antes de pasarlas a un LLM generativo, evitando que prompts ofensivos lleguen al modelo principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, F1, AUC ni comparaciones con otros clasificadores de discurso de odio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.5 GB en FP32 (124M de parametros) y alrededor de 0.25 GB en FP16. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencias aceptables para clasificacion por lotes. En GPU, cualquier modelo desde una GTX 1060 en adelante es suficiente.
- Cabe en GPU de consumo: si, en practicamente todas (RTX 3060, RTX 4090, etc.), e incluso en GPUs integradas para cargas moderadas.
- Opciones de despliegue: `transformers` (pipeline), Text Embeddings Inference (TEI), endpoints de Hugging Face, ONNX Runtime y TorchScript. Tambien es posible exportarlo a otros runtimes de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en CPU y muy alto en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mohawwad93/roberta-racial-language-detector | 124.6M | no disponible (RoBERTa base: 512) | Clasificacion binaria de odio/racismo | MIT | Hugging Face |
| cardiffnlp/twitter-roberta-base-hate | ~125M | 512 | Clasificacion de odio en Twitter | no disponible en la informacion | Hugging Face |
| Hate-speech-CNERG/dehatebert-mono-english | ~110M | 512 | Deteccion de discurso de odio | no disponible en la informacion | Hugging Face |
| facebook/roberta-hate-speech-dynabench-r4-target | ~125M | 512 | Clasificacion de odio (Dynabench) | no disponible en la informacion | Hugging Face |

La comparativa se basa en modelos publicos de la misma categoria (clasificadores encoder de ~110-125M de parametros para deteccion de odio en ingles). No se dispone de metricas de rendimiento del modelo evaluado que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre datasets de odio no documentados, el modelo puede heredar sesgos de etiquetado, sobrerrepresentar ciertos grupos o falsos positivos sobre dialectos o variedades del ingles (por ejemplo, AAVE).
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas (falsos positivos y falsos negativos) con alta confianza.
- Limitaciones de contexto e idioma: solo soporta ingles; no se documenta el maximo de tokens real usado en el ajuste. Textos en otros idiomas o codigo mezclado pueden producir clasificaciones poco fiables.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion. No obstante, el autor no ofrece garantias ni asume responsabilidad por el uso.
- Caveat para produccion: la falta de documentacion sobre el dataset de entrenamiento, el proceso de evaluacion y las metricas impide validar su calidad. Se recomienda evaluarlo en un conjunto propio antes de desplegarlo y combinarlo con revision humana.
- El modelo tiene muy poca traccion (23 descargas, 0 likes) y no ha sido validado por la comunidad; su uso en produccion conlleva riesgo reputacional y de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohawwad93/roberta-racial-language-detector
- Documentacion de RoBERTa en transformers: https://huggingface.co/docs/transformers/model_doc/roberta
- Paper de RoBERTa (Liu et al., 2019): https://arxiv.org/abs/1907.11692
- Documentacion de Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
