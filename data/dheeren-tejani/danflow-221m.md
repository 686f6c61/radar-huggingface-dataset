# dheeren-tejani/danflow-221M

## Resumen

danflow-221M es un modelo de generacion de imagenes texto-a-imagen de tipo flow matching, con arquitectura UNet y 221 millones de parametros, desarrollado por el usuario dheeren-tejani. Se trata de un modelo entrenado integramente desde pesos aleatorios (sin backbone de difusion preentrenado) sobre latentes de 16 canales del VAE de FLUX, condicionado por etiquetas de Danbooru en lugar de por un codificador de texto CLIP en tiempo de inferencia. La condicion se procesa mediante un TagEncoder nativo con un vocabulario de 10.832 etiquetas, entrenado de extremo a extremo junto con la UNet.

El modelo esta orientado especificamente a ilustracion de estilo anime y se entrena en cinco relaciones de aspecto (9:16, 3:4, 1:1, 4:3 y 16:9) con resoluciones que van de 384x704 a 704x384. El entrenamiento completo se realizo en GPUs gratuitas de Kaggle (2x NVIDIA Tesla T4 de 15 GB) durante aproximadamente 369 horas activas (unas 738 GPU-horas T4) repartidas en cuatro fases: preentrenamiento, ajuste fino estetico en cinco buckets, RL con DiffusionNFT y destilacion SCFM para pocos pasos.

Su relevancia radica en que demuestra un pipeline completo reproducible de entrenamiento de un modelo de difusion de generacion de imagenes desde cero con recursos muy limitados, publicando dataset, scripts, pesos en safetensors y variantes de checkpoint (base, finetuned, RL y SCFM) bajo licencia Apache-2.0. Es un modelo de investigacion y experimentacion, no un generador de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de flow matching (rectified flow) con TagEncoder nativo tipo Transformer |
| Parametros totales | 221.272.720 (UNet + TagEncoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicion de hasta 96 etiquetas, max_len=96) |
| Tipos de cuantizacion | no disponible (checkpoints en float32 con pesos EMA; entrenamiento en FP16 AMP) |
| Idiomas soportados | no disponible (condicion por etiquetas de Danbooru, no texto libre) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32, EMA) |

Especificaciones adicionales de arquitectura:

| Componente | Especificacion |
|---|---|
| Espacio latente | 16 canales del VAE de FLUX (compresion espacial 8x, scaling=0.3611, shift=0.1159) |
| Backbone UNet | model_channels=192, channel_mult=(1, 2, 2, 4), 2 ResBlocks por nivel, GroupNorm(32), SiLU |
| Atencion | Self y cross-attention en niveles (1, 2, 3) y cuello de botella, 8 cabezas, context_dim=768, QK-RMSNorm por cabeza (eps=1e-6) |
| Condicionamiento | TagEncoder: Embedding(10832, 768) + Transformer pre-norm de 2 capas, 8 cabezas, GELU, max_len=96 |
| Objetivo | Rectified Flow Matching (convencion B: x_t = (1-t)epsilon + t·x_data, v = x_data - epsilon) |
| Time shift | Planificacion deformada t' = t / (s - (s-1)t), num_train_timesteps=1000 |
| Decoder VAE | madebyollin/taef1 (vista previa rapida) o black-forest-labs/FLUX.1-schnell (subfolder="vae") |

Buckets de relacion de aspecto soportados:

| Bucket | Relacion | Resolucion (WxH) | Forma latente (C, H, W) |
|:---:|:---:|:---:|:---:|
| 0 | 9:16 | 384 x 704 | (16, 88, 48) |
| 1 | 3:4 | 448 x 576 | (16, 72, 56) |
| 2 | 1:1 | 512 x 512 | (16, 64, 64) |
| 3 | 4:3 | 576 x 448 | (16, 56, 72) |
| 4 | 16:9 | 704 x 384 | (16, 48, 88) |

## Arquitectura y entrenamiento

El modelo es una UNet de flow matching (rectified flow) sin backbone preentrenado de difusion. La condicion textual se implementa mediante un TagEncoder propio: una tabla de embeddings de 10.832 entradas por 768 dimensiones seguida de un Transformer pre-norm de 2 capas y 8 cabezas con GELU y longitud maxima de 96 etiquetas. Este codificador se entrena de extremo a extremo dentro de la UNet, lo que elimina la necesidad de un codificador CLIP en tiempo de inferencia y permite condicionar directamente con etiquetas de Danbooru. La UNet usa model_channels=192, multiplicadores de canal (1, 2, 2, 4), dos ResBlocks por nivel, GroupNorm con 32 grupos, activacion SiLU, y bloques de self-attention y cross-attention en los niveles 1, 2 y 3 mas el cuello de botella, con 8 cabezas, context_dim=768 y QK-RMSNorm por cabeza. El espacio latente son latentes de 16 canales del VAE de FLUX con compresion espacial 8x.

El entrenamiento se estructuro en cuatro fases sobre 2x NVIDIA Tesla T4 (15 GB cada una) en FP16 AMP. La fase 1 de preentrenamiento uso 2,65 millones de latentes en formato 3:4 del dataset publico dheeren-tejani/dit_latents (unos 7.950 de validacion), con 1.000.000 de micro-pasos (500.000 del optimizador), batch efectivo 64 y 328,0 horas de computo activo, alcanzando una perdida de validacion de 0,5573 (0,5503 ajustada al train) con una pendiente de ley de potencia de -0,48. La fase 2 de ajuste fino estetico en cinco buckets uso 427.440 muestras de entrenamiento y 2.560 de validacion estatica en un subconjunto curado privado, con 80.000 micro-pasos, batch efectivo 128 y 26,6 horas, reduciendo la validacion macro de 0,56399 a 0,56205 y con ganancias relativas aproximadamente el doble mayores en relaciones de aspecto no vistas (9:16, 4:3, 16:9). La fase 3 aplico RL con DiffusionNFT sobre rollouts en linea (14.400 en total, con VAE de FLUX en FP32) y un ensamble de tres modelos de recompensa, durante 300 iteraciones y 48 rollouts por paso, con LoRA de rango 32, en 5,4 horas. La fase 4 consistio en destilacion SCFM (ruta A) para inferencia en pocos pasos, conservando CFG externo y prompts negativos. No se han documentado detalles sobre RLHF o DPO; la optimizacion por preferencias se realiza mediante DiffusionNFT.

## Capacidades

- Generacion de imagenes de ilustracion de estilo anime a partir de etiquetas de Danbooru (vocabulario de 10.832 etiquetas).
- Condicionamiento directo por etiquetas, sin codificador de texto CLIP en tiempo de inferencia.
- Generacion en cinco relaciones de aspecto: 9:16, 3:4, 1:1, 4:3 y 16:9, con resoluciones de entre 384x704 y 704x384.
- Soporte de prompt negativo y classifier-free guidance (CFG recomendado de 4,5 en los checkpoints RL y finetuned; 5,0 en el base).
- Inferencia en pocos pasos con el checkpoint SCFM: 8 pasos (shift 1,75-2,0) o 4 pasos (shift 2,0-2,5).
- Ajuste de planificacion temporal mediante time shift configurable (1,5 por defecto en los checkpoints RL y finetuned).
- Generacion en 50 pasos Euler con los checkpoints RL y finetuned para maxima calidad.
- Compatibilidad con TensorRT segun el repositorio de GitHub del proyecto.
- Soporte de interfaz web propia en el repositorio de GitHub.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso: es exclusivamente un modelo texto-a-imagen (condicionado por etiquetas).
- No dispone de capacidades de vision, audio ni modo de razonamiento.

## Casos de uso

- Generacion de ilustraciones anime para prototipado: el modelo permite crear imagenes de estilo anime a partir de etiquetas de Danbooru con un coste de computo bajo (221M de parametros), adecuado para explorar ideas visuales o bocetos rapidos antes de pasar a modelos mayores.
- Investigacion sobre entrenamiento de modelos de difusion desde cero: dado que publica el dataset, scripts y pesos de cada fase, es util para reproducir y estudiar pipelines de flow matching con recursos limitados (Kaggle T4).
- Experimentacion con destilacion para pocos pasos: la variante SCFM permite comparar calidad y velocidad entre 4, 8 y 50 pasos con el mismo backbone, util en estudios de destilacion y aceleracion de muestreo.
- Ajuste fino personalizado sobre un backbone propio: el checkpoint base (pretraining) esta pensado para investigacion y ajuste fino con conjuntos propios de etiquetas, sin depender de pesos preentrenados de terceros.
- Generacion controlada por etiquetas estructuradas: al usar un vocabulario cerrado de 10.832 etiquetas, resulta adecuado en entornos donde la condicion se construye programaticamente (bases de datos de etiquetas) en lugar de texto libre.
- Integracion en demos y aplicaciones con presupuesto de VRAM reducido: con 221M de parametros y checkpoints en float32, el modelo puede desplegarse en infraestructura modesta o en GPUs de consumo, y con SCFM en 4-8 pasos reduce la latencia para interfaces interactivas.
- Evaluacion comparativa de metodos de optimizacion por preferencias: los checkpoints RL (DiffusionNFT) frente a finetuned permiten analizar el efecto de RL en PickScore y precision de conteo en un modelo pequeno.

## Benchmarks y rendimiento

Resultados de entrenamiento y evaluacion publicados en la model card:

| Fase | Dato o metrica | Valor |
|---|---|---|
| Preentrenamiento | Perdida de validacion | 0,5573 (0,5503 ajustada al train) |
| Preentrenamiento | Pendiente de ley de potencia | -0,48 |
| Ajuste fino 5-bucket | Validacion macro | 0,56399 a 0,56205 |
| RL (DiffusionNFT) | PickScore en held-out | +0,26 respecto a la linea base |
| RL (DiffusionNFT) | Precision de conteo | Mejorada respecto al finetuned (sin cifra exacta publicada) |
| SCFM frente a 50 pasos | Retencion de estructura | Aproximadamente 85-95 % en 6-12 veces menos pasos |
| Finetuned frente a RL | pixMAE en semillas emparejadas | Aproximado 0,02-0,04 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de generacion de imagenes. Tampoco se proporcionan metricas FID, CLIPScore ni comparativas cuantitativas frente a otros modelos de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; con 221M de parametros en float32, el peso del modelo ocupa aproximadamente 0,9 GB, y hay que sumar el VAE decoder (FLUX VAE o taef1) y los tensores de activacion. El entrenamiento se realizo en 2x Tesla T4 de 15 GB en FP16 AMP, lo que indica que la inferencia en una unica GPU de consumo es viable.
- GPU recomendadas: el propio autor entreno en 2x NVIDIA Tesla T4 (15 GB). Para inferencia se puede usar una sola T4, A100, H100 o una RTX 4090. No se han publicado recomendaciones explicitas para inferencia.
- Caben en GPU de consumo: si; por el tamano de parametros (221M), cabe en tarjetas como RTX 3090, RTX 4090 o equivalentes con holgura, aunque la model card no publica requisitos minimos exactos.
- Opciones de despliegue: el repositorio de GitHub incluye codigo de inferencia, interfaz web y soporte de TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles de forma numerica. La variante SCFM reduce los pasos de 50 a 4-8, con lo que reduce la latencia en un factor de 6-12 veces en pasos de muestreo, segun la model card.

## Comparativa con modelos similares

No se han publicado comparativas cuantitativas con modelos similares en la informacion disponible. A continuacion se incluye una tabla cualitativa con las diferencias conocidas respecto a modelos de referencia del mismo dominio, limitada a los datos disponibles:

| Modelo | Parametros | Contexto o condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| danflow-221M | 221M | 10.832 etiquetas Danbooru, max_len=96 | Apache-2.0 | Hugging Face (dheeren-tejani/danflow-221M) |
| FLUX.1-schnell | no disponible en la informacion | codificador de texto CLIP/T5 | no disponible en la informacion | Hugging Face |
| SDXL | no disponible en la informacion | codificador de texto CLIP | no disponible en la informacion | Hugging Face |
| PixArt, SD1.5 y otros modelos texto-a-imagen | no disponible | codificador de texto y etiquetas | no disponible en la informacion | Hugging Face |

La comparativa no es exhaustiva porque la informacion proporcionada no incluye metricas de rendimiento de los modelos alternativos. Como referencia de posicionamiento, danflow-221M es considerablemente mas pequeno que los modelos de difusion de imagen habituales (221M frente a miles de millones de parametros) y se condiciona por etiquetas cerradas en lugar de texto libre.

## Limitaciones y advertencias

- El modelo solo se condiciona por etiquetas de Danbooru del vocabulario de 10.832 entradas; no admite texto libre, por lo que las peticiones en lenguaje natural deben mapearse previamente a etiquetas.
- Esta especializado en ilustracion anime de Danbooru; no se recomienda para fotografia realista, generacion de texto en imagen ni otros dominios.
- Las resoluciones estan restringidas a las cinco relaciones de aspecto y tamanos fijos documentados (384x704, 448x576, 512x512, 576x448 y 704x384); no se indican capacidades de escalado a otras resoluciones.
- La model card advierte de que la variante SCFM presenta suavidad visible en rostros y detalles finos en comparacion con el modo de 50 pasos.
- Sesgos: al entrenarse con datos de Danbooru pueden reproducirse sesgos de representacion, estereotipos y patrones esteticos del dataset de origen. No se han publicado analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: como modelo generativo de imagenes, puede producir artefactos anatomicos (manos, ojos, conteo de dedos) y errores de conteo, aunque se reportan mejoras en precision de conteo con RL. Las rejillas de entrenamiento se generaron sin prompt negativo y no representan el rendimiento final.
- La longitud maxima de condicionamiento es de 96 etiquetas; secuencias mas largas no estan documentadas.
- El checkpoint base solo se entreno en la relacion 3:4 (448x576); las otras relaciones se incorporan en la fase de ajuste fino, por lo que el uso del base fuera de 3:4 no esta garantizado.
- El modelo tiene 22 descargas y 0 me gusta en Hugging Face, por lo que la validacion por la comunidad es limitada; los resultados son mayoritariamente autoinformados por el autor.
- Licencia Apache-2.0: permite uso comercial y modificacion, siempre que se cumplan las condiciones de la licencia (aviso de copyright, etc.).
- El repositorio ocupa 5,4 GB e incluye archivos auxiliares (latent_stats.safetensors, tag_vocab.json, config.json, tag_init.safetensors) necesarios para la inferencia correcta; su omision puede impedir el uso del modelo.
- La compuerta del VAE requiere descargar el VAE de FLUX (black-forest-labs/FLUX.1-schnell o madebyollin/taef1), que tiene su propia licencia ajena a Apache-2.0; conviene revisar sus terminos para uso comercial.
- No se documenta la composicion exacta del subconjunto de ajuste fino, que es privado y curado, lo que limita la reproducibilidad de las fases 2 a 4.
- No se proporcionan estimaciones de latencia ni de throughput en hardware concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dheeren-tejani/danflow-221M
- Dataset de preentrenamiento: https://huggingface.co/datasets/dheeren-tejani/dit_latents
- Codigo, interfaz web, TensorRT y documentacion de fases: https://github.com/dheeren-tejani/danflow-221M
- Fase de preentrenamiento (docs): https://github.com/dheeren-tejani/danflow-221M/tree/main/pretraining
- Fase de ajuste fino (docs): https://github.com/dheeren-tejani/danflow-221M/tree/main/finetune
- Licencia: https://huggingface.co/dheeren-tejani/danflow-221M/blob/main/LICENSE
- VAE taef1: https://huggingface.co/madebyollin/taef1
- VAE de FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Inicializacion de embeddings de etiquetas (SigLIP2): https://huggingface.co/google/siglip2-base-patch16-224
