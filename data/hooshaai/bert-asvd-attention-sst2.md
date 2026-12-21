# Hooshaai/bert-asvd-attention-sst2

## Resumen

`Hooshaai/bert-asvd-attention-sst2` es una variante de `google-bert/bert-base-uncased` en la que los 12 bloques de atencion multi-cabeza estandar se han sustituido por el mecanismo `asvd_attention` (atencion subcuadratica) de la libreria NeuralOps. El modelo se ha destilado sobre la tarea de clasificacion de sentimiento SST-2 (GLUE) mediante un protocolo de destilacion en dos etapas con cacheado offline de representaciones, ejecutado en una unica RTX 3090.

Su relevancia practica es doble: por un lado, demuestra que es posible recuperar casi por completo la precision del profesor original (91,28 % frente a 91,63 % de `bert-base-uncased` en la particion de validacion de SST-2) tras sustituir la atencion cuadratica por una alternativa subcuadratica; por otro, sirve como referencia reproducible de un pipeline de destilacion de bajo coste (50,2 s de entrenamiento, 8,5 GB de VRAM pico, 200 pasos) para arquitecturas de atencion modificadas.

El modelo tiene ~110 M de parametros (heredados de BERT-base), una ventana de contexto de 512 tokens, esta entrenado solo en ingles y se distribuye con licencia MIT. Su uso previsto es la clasificacion binaria de sentimiento en texto en ingles, no la generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con 12 bloques de atencion `asvd_attention` (subcuadratica) en lugar de MHA estandar |
| Parametros totales | ~110 M (heredados de `bert-base-uncased`; no se indica recuento exacto tras la sustitucion) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (valor estandar de BERT-base; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (no se documentan variantes GGUF, AWQ, GPTQ ni INT8) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch (`pytorch_model.bin` / safetensors) con `custom_code` para el modulo `asvd_attention`; repo de 0,5 GB |
| Libreria | `neuralops` (tambien compatible con `transformers` usando `trust_remote_code=True`) |
| Tarea (pipeline) | `text-classification` (clasificacion binaria de sentimiento) |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de entrenamiento | GLUE SST-2 |
| Descargas / likes | 43 descargas, 0 likes (en el momento de la consulta) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza los 12 bloques de atencion multi-cabeza estandar por `asvd_attention`, un mecanismo de atencion subcuadratica de la libreria NeuralOps (tag `attention-zoo`). No se detalla en la informacion disponible la formulacion matematica concreta de `asvd_attention` (complejidad asintotica, mecanismo de aproximacion ni si usa proyecciones de bajo rango o kernels). El resto del encoder (embeddings, capas feed-forward, normalizacion) se mantiene segun el esquema de BERT-base.

El entrenamiento se realizo mediante el protocolo "NeuralOps 2-Stage Cached Representation Distillation", que cachea offline las representaciones del profesor para no mantenerlo en VRAM. La etapa 1 alinea representaciones ocultas (coseno de alineacion oculta + MSE de subespacio) y la etapa 2 aplica KL sobre logits de secuencia junto con entropia cruzada de la tarea. Datos de telemetria: 200 pasos, 50,2 s de duracion total, 32.633,1 tokens/s de throughput y 8.487 MB de VRAM pico en una RTX 3090 de 24 GB (Sharif HPC Cluster). No se especifica el numero total de tokens de entrenamiento ni el tamano del conjunto usado para la destilacion mas alla de SST-2.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en texto en ingles, salida como dos logits (`0 = Negative`, `1 = Positive`).
- Codificacion de texto con representaciones contextuales de 768 dimensiones (heredadas de BERT-base), aprovechables como backbone para tareas derivadas.
- Inferencia en una sola pasada con ventana de hasta 512 tokens.
- Compatible con el ecosistema `transformers` (`AutoModelForSequenceClassification` con `trust_remote_code=True`) y con la API de alto nivel de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue: limitada al ingles; no hay evidencia de transferencia a otros idiomas.

## Casos de uso

- Analisis de resenas de producto o peliculas en ingles: el modelo clasifica polaridad en una pasada; su precision del 91,28 % en SST-2 lo hace adecuado para moderacion o agregacion de opiniones a gran escala.
- Monitorizacion de redes sociales en tiempo real: con 110 M de parametros y atencion subcuadratica, el coste por inferencia es bajo y permite procesar lotes grandes en GPU consumer.
- Filtrado previo en pipelines de atencion al cliente: clasificar tickets o mensajes como positivos/negativos antes de enrutarlos a un LLM generativo, reduciendo coste.
- Backbone para fine-tuning en tareas de clasificacion mas especificas (toxicity, intencion, spam) en ingles: al conservar la estructura de BERT-base, se puede reutilizar con `AutoModelForSequenceClassification` y adaptar la cabeza.
- Investigacion en atencion subcuadratica: el modelo sirve como punto de partida reproducible para comparar `asvd_attention` frente a MHA estandar en precision y coste computacional.
- Evaluacion de pipelines de destilacion: al documentar telemetria completa (pasos, tiempo, VRAM, throughput), es util como referencia para validar implementaciones propias de destilacion con cacheado offline.
- Extraccion de embeddings para recuperacion o clustering de frases en ingles: las representaciones de la capa oculta pueden usarse como features en pipelines de similitud semantica.

## Benchmarks y rendimiento

Evaluacion publicada por el autor en la particion de validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta vs pre-KD |
|---|---|---|---|---|
| Precision SST-2 | 91,63 % | 82,80 % | 91,28 % | +8,49 % |
| Perdida de validacion | 0,2428 | No disponible | 0,3088 | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE completo, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: ~440 MB de pesos mas activaciones; en FP16/BF16: ~220 MB de pesos. El repo ocupa 0,5 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM efectiva para inferencia en FP16; la RTX 3090 se uso para el entrenamiento (8,5 GB pico), por lo que una GPU de 8-12 GB es suficiente para reentrenamiento ligero.
- Cabe en GPU consumer: si, en tarjetas como GTX 1660, RTX 3060, RTX 4060 o superiores; tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps (`load_surgeried_model`), y potencialmente `vLLM` o `TGI` solo si se exporta a un formato compatible (no documentado). No se ofrecen pesos GGUF para `llama.cpp` u Ollama.
- Latencia y throughput: no se publican cifras de inferencia; el unico dato de throughput es de entrenamiento (32.633,1 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-asvd-attention-sst2` | ~110 M | 512 | 91,28 % | MIT | Hugging Face con `custom_code` |
| `google-bert/bert-base-uncased` (profesor) | ~110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face, `transformers` nativo |
| `textattack/bert-base-uncased-SST-2` (referencia habitual de la tarea) | ~110 M | 512 | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma familia y tarea; no se dispone de resultados verificados de los modelos de referencia en la informacion proporcionada, por lo que las cifras de SST-2 de terceros no se incluyen.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La tarea es clasificacion binaria de sentimiento; el modelo no genera texto ni responde preguntas.
- El modulo `asvd_attention` requiere `trust_remote_code=True` o la libreria `neuralops`; no es un checkpoint estandar de `transformers` y puede fallar en entornos con politicas de ejecucion de codigo remoto restringidas.
- La model card no detalla la formulacion matematica de `asvd_attention` ni si la ventaja subcuadratica se mantiene en longitudes cercanas a 512 tokens; conviene medir latencia real antes de asumir mejoras de coste.
- La precision reportada (91,28 %) proviene de una unica particion de validacion (872 muestras) y no hay evaluacion en test ni intervalos de confianza; la diferencia de 0,35 puntos frente al profesor puede no ser estadisticamente significativa.
- No se documentan sesgos especificos ni evaluaciones de robustez; al heredar el preentrenamiento de `bert-base-uncased`, arrastra los sesgos del corpus original.
- Licencia MIT: permite uso comercial y modificacion, pero el `custom_code` de NeuralOps debe revisarse por si impone condiciones adicionales no reflejadas en la model card.
- El modelo tiene un numero muy bajo de descargas y likes (43 y 0), lo que indica escasa validacion por parte de la comunidad; conviene tratarlo como experimental.
- El identificador de la model card menciona `tahamajs/bert-asvd-attention-sst2` en los ejemplos de codigo, mientras que el ID del repositorio es `Hooshaai/bert-asvd-attention-sst2`; verificar la ruta correcta al cargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-asvd-attention-sst2
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
