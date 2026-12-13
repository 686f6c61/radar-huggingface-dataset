# mginesti/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning supervisado del modelo base mrm8488/electricidad-base-discriminator, un transformer tipo ELECTRA entrenado especificamente para espanol. Lo publica el usuario mginesti en Hugging Face y esta orientado a la clasificacion de textos, presumiblemente resenas o contenidos relacionados con la web Muchocine, aunque la model card no documenta la tarea exacta ni las etiquetas de salida.

El modelo cuenta con 109.854.725 parametros (unos 110 millones) y un repositorio de 0,4 GB en formato safetensors. Es, por tanto, un modelo pequeno y ligero, apto para inferencia en CPU o en GPUs de consumo, pero con capacidad limitada en comparacion con los transformers generativos actuales. Su interes es acotado: se trata de un clasificador especializado y no de un modelo de proposito general.

La relevancia de esta ficha es principalmente documental: la model card esta generada automaticamente por el Trainer de Hugging Face, sin descripcion de la tarea, el dataset ni las etiquetas, y los resultados de evaluacion declarados son inconsistentes (accuracy de 0,1667 en la evaluacion final frente a 0,9978 en el ultimo epoch de validacion). Cualquier uso en produccion requiere validacion propia antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (transformer encoder, discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base ELECTRA suele usar 512 tokens, pero no se confirma en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar via transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo base entrenado en espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | mrm8488/electricidad-base-discriminator |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de ELECTRA, una arquitectura de transformer encoder en la que el preentrenamiento se realiza mediante deteccion de tokens reemplazados (replaced token detection) en lugar del enmascaramiento clasico de BERT. El modelo base, electricidad-base-discriminator, es la variante discriminadora de Electricidad, un proyecto de modelos ELECTRA en espanol. Al ser un encoder bidireccional, no genera texto: produce representaciones y logits de clasificacion por secuencia.

El entrenamiento documentado en la model card es minimo: 3 epochs, learning rate 5e-05, batch size de 64, optimizador AdamW (variante fused) con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y semilla 42. No se especifica el dataset de entrenamiento (aparece como "None dataset"), ni el numero de tokens, ni si hubo aumento de datos, ni la composicion del corpus. Tampoco se documenta ninguna innovacion tecnica adicional. Las versiones de framework declaradas son Transformers 5.27.1, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de texto por secuencia (pipeline text-classification): devuelve etiquetas y puntuaciones de probabilidad.
- Especializacion probable en resenas o contenidos de cine (por el nombre del modelo), aunque las etiquetas no estan documentadas.
- No es un modelo generativo: no produce texto libre, resumenes ni traducciones.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- Capacidades multilingues no documentadas; el modelo base es monolingue en espanol.
- No dispone de modo de razonamiento (thinking), vision ni audio.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible) y con la API de transformers.

## Casos de uso

- Clasificacion de resenas de cine: el modelo puede etiquetar resenas de peliculas en castellano por sentimiento o categoria, siempre que se valide previamente el conjunto de etiquetas real, ya que no esta documentado.
- Moderacion de comentarios: con un encoder de 110 millones de parametros se puede filtrar contenido en foros o secciones de comentarios con baja latencia y coste reducido.
- Etiquetado automatico de catalogos editoriales: clasificar resenas o fichas de peliculas para enriquecer metadatos en una base de datos.
- Analisis de opinion a escala en CPU: al ser un modelo pequeno, permite procesar grandes volumenes de texto en infraestructura sin GPU.
- Prototipado rapido de pipelines de NLP: sirve como baseline para comparar con clasificadores mas grandes antes de invertir en modelos superiores.
- Filtrado previo en sistemas de recomendacion: clasificar textos de usuarios para alimentar un motor de recomendacion de contenido cinematografico.
- Investigacion academica sobre ELECTRA en espanol: util como ejemplo de fine-tuning de Electricidad para experimentos controlados.

## Benchmarks y rendimiento

La model card declara los siguientes resultados de entrenamiento y evaluacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor declarado |
|---|---|
| Loss en evaluacion final | 5,8130 |
| Accuracy en evaluacion final | 0,1667 |
| Validation loss (epoch 1) | 0,0800 |
| Accuracy (epoch 1) | 0,9788 |
| Validation loss (epoch 2) | 0,0203 |
| Accuracy (epoch 2) | 0,9965 |
| Validation loss (epoch 3) | 0,0115 |
| Accuracy (epoch 3) | 0,9978 |

Advertencia: existe una discrepancia grave entre la accuracy de validacion del ultimo epoch (0,9978) y la accuracy de evaluacion final (0,1667), con una loss de evaluacion de 5,8130. Estos datos son inconsistentes y no permiten afirmar un rendimiento real fiable.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos, mas overhead de activaciones y tokenizador; en la practica cabe en cualquier GPU con 2 GB o mas.
- VRAM estimada en fp16: aproximadamente 0,25 GB de pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo desde una GTX 1650 o RTX 3050 en adelante es suficiente; tambien A100, H100 o RTX 4090 sin aprovechar su capacidad.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en placas integradas para lotes pequenos.
- Opciones de despliegue: transformers (pipeline), Hugging Face Inference Endpoints (tag endpoints_compatible), ONNX Runtime, y conversion a GGUF para llama.cpp si se desea, aunque no esta documentada por el autor. vLLM y TGI no estan orientados a clasificacion en esta configuracion.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en CPU y muy alto en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-muchocine | 109,9 M | no disponible | Clasificacion de texto (es) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | no disponible | Modelo base ELECTRA (es) | no disponible en esta ficha | Hugging Face |
| BERT-base-multilingual-cased | ~178 M | 512 tokens | Clasificacion/generacion de representaciones | Apache 2.0 | Hugging Face |
| RoBERTa-base BNE (es) | ~125 M | 512 tokens | Clasificacion y representaciones (es) | no disponible en esta ficha | Hugging Face |

La comparativa es aproximada: los datos de los modelos alternativos no se han verificado en la informacion proporcionada y deben contrastarse en sus respectivas model cards.

## Limitaciones y advertencias

- Model card incompleta: no documenta la tarea, el dataset, las etiquetas ni el uso previsto; el texto indica explicitamente "More information needed".
- Resultados de evaluacion inconsistentes: accuracy final de 0,1667 frente a 0,9978 en validacion, con loss de evaluacion de 5,8130; no es posible confiar en el rendimiento declarado.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no se pueden evaluar sesgos de genero, ideologia o representacion.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificaciones erroneas con alta confianza en dominios distintos al de entrenamiento.
- Limitacion de contexto: al ser un encoder ELECTRA, la ventana sera probablemente de 512 tokens, aunque no se confirma; textos largos requeriran truncado o segmentacion.
- Monolingue en espanol (por el modelo base), sin capacidades multilingues documentadas.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor; el modelo base tambien carece de licencia indicada en esta informacion.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni validacion externa.
- Para produccion, se recomienda reentrenar o validar con un conjunto propio y documentar las etiquetas antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mginesti/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Paper de ELECTRA: https://arxiv.org/abs/2003.10555
- Documentacion de transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
