# JairoPozoLCL/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning supervisado del codificador ELECTRA base `mrm8488/electricidad-base-discriminator`, que a su vez es un modelo Electricidad entrenado especificamente para espanol. Lo desarrolla el usuario JairoPozoLCL y esta publicado en Hugging Face bajo la libreria transformers. El nombre sugiere un uso orientado a clasificar contenido relacionado con la web Muchocine, aunque la model card no documenta la tarea exacta, las etiquetas ni el dataset empleado.

El modelo resuelve una tarea de clasificacion de secuencias (pipeline `text-classification`) y es relevante unicamente como ejemplo de fine-tuning de un encoder ligero en espanol: con 109,8 millones de parametros y un repositorio de 0,4 GB, es desplegable en CPU y en GPUs de consumo. No es un modelo generativo ni un LLM conversacional, por lo que no compite con modelos tipo Llama o Mistral.

La informacion publicada es muy escasa: la model card es la plantilla autogenerada por el Trainer de Hugging Face, sin descripcion, sin lista de etiquetas, sin dataset identificado y sin licencia declarada. Cualquier uso en produccion exige inspeccionar el repositorio y validar el modelo contra datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ELECTRA (discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Electricidad emplea 512 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion dinamica via PyTorch/ONNX) |
| Idiomas soportados | no disponible (modelo base orientado a espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `mrm8488/electricidad-base-discriminator`, un ELECTRA base adaptado al espanol. ELECTRA entrena un discriminador que distingue tokens originales de tokens sustituidos por un generador, lo que resulta mas eficiente en computo que el enmascaramiento clasico de BERT para el mismo presupuesto de entrenamiento. La cabeza de clasificacion se anade sobre el pooler del encoder para producir logits por clase.

El entrenamiento se realizo con el Trainer de Hugging Face durante 3 epocas, con learning rate 5e-5, batch size 64, semilla 42, optimizador AdamW fused y scheduler lineal. El conjunto de entrenamiento no se identifica en la model card ("None dataset"). La curva de validacion muestra convergencia rapida: perdida 0,6979 en la epoca 1, 0,1093 en la epoca 2 y 0,0340 en la epoca 3, con exactitud de 0,9745, 0,9928 y 0,9981 respectivamente. El step final registrado es 1962, lo que sugiere un conjunto de entrenamiento de tamano moderado. No se documenta RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades

- Clasificacion de texto en espanol: asigna una etiqueta a una secuencia de entrada mediante la pipeline `text-classification`.
- Fine-tuning supervisado sobre un encoder ELECTRA: adecuado para tareas de clasificacion con etiquetas cerradas.
- Inferencia en CPU: el tamano del modelo (0,4 GB) permite ejecucion sin GPU.
- Compatibilidad con endpoints de Hugging Face: el tag `endpoints_compatible` indica que puede desplegarse en Inference Endpoints.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni function calling.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues: no documentadas; el modelo base esta orientado a espanol.

## Casos de uso

- Clasificacion de resenas o criticas de cine: dado el nombre del modelo y su base en espanol, encaja en tareas de analisis de sentimiento o categorizacion de resenas, aunque las etiquetas concretas deben verificarse en el repositorio.
- Moderacion de comentarios en foros en castellano: el encoder puede etiquetar contenido como aceptable o no aceptable si se reentrena la cabeza con datos propios.
- Enrutamiento de tickets de soporte: clasificar consultas entrantes en categorias predefinidas con latencia baja en CPU.
- Filtrado previo en pipelines de datos: descartar o etiquetar documentos antes de pasarlos a un LLM generativo, reduciendo coste.
- Prototipado rapido de clasificadores en espanol: servir como punto de partida con fine-tuning adicional sobre un dataset propio.
- Analisis de encuestas abiertas: agrupar respuestas de texto libre en categorias cerradas en entornos con recursos limitados.
- Despliegue en edge o entornos sin GPU: al ocupar 0,4 GB, puede ejecutarse en contenedores pequenos o dispositivos con poca memoria.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluacion (datos del autor):

| Metrica | Valor |
|---|---|
| Loss (validacion) | 0,0116 |
| Accuracy (validacion) | 0,9981 |

Evolucion por epoca:

| Epoca | Step | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1.0 | 654 | 0,6979 | 0,1059 | 0,9745 |
| 2.0 | 1308 | 0,1093 | 0,0316 | 0,9928 |
| 3.0 | 1962 | 0,0340 | 0,0116 | 0,9981 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible. El model-index esta vacio. La exactitud de 0,9981 debe interpretarse con cautela: sin conocer el dataset ni su distribucion, no es comparable con resultados publicados de otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (109,8 M de parametros, ~0,44 GB de pesos); en fp16 o int8, por debajo de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o T4 es mas que suficiente. Tambien funciona en A100/H100 aunque no las aprovecha.
- Cabe en GPU de consumo y en CPU: si, en cualquier GPU consumer moderna e incluso en CPU con latencia aceptable para clasificacion por lotes.
- Opciones de despliegue: transformers con pipeline `text-classification`, Hugging Face Inference Endpoints, ONNX Runtime, TorchScript y, con conversion previa, llama.cpp no aplica (no es un modelo generativo). vLLM y TGI no estan orientados a este tipo de encoder.
- Latencia y throughput: no disponibles en la informacion proporcionada; en CPU se espera del orden de milisegundos a decenas de milisegundos por secuencia corta, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-muchocine | 109,8 M | no disponible | Clasificacion de texto (es) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | 512 (segun modelo base) | Encoder preentrenado (es) | no disponible | Hugging Face |
| BERT-base-multilingual-cased | ~178 M | 512 | Encoder multilingue | Apache 2.0 | Hugging Face |
| RoBERTa-base-bne | ~125 M | 512 | Encoder en espanol | Apache 2.0 | Hugging Face |

La comparativa es orientativa: no hay benchmarks comunes publicados para este modelo frente a las alternativas, por lo que no puede establecerse una jerarquia de rendimiento. La principal diferencia practica es que las alternativas citadas tienen licencia declarada y documentacion de entrenamiento, mientras que clasificador-muchocine no.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de un encoder entrenado con corpus en espanol, puede heredar sesgos de ese corpus.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la cabeza de clasificacion puede producir etiquetas erroneas con alta confianza en entradas fuera de distribucion.
- Limitaciones de contexto o idioma: la longitud maxima de entrada no se declara; el modelo base Electricidad suele limitarse a 512 tokens, pero no esta confirmado. El rendimiento fuera del espanol no esta documentado.
- Restricciones de licencia: la licencia no esta declarada, lo que impide asumir uso comercial sin consultar al autor.
- Dataset y etiquetas no documentados: no se conoce el conjunto de entrenamiento ni el significado de las clases, lo que bloquea su uso directo en produccion sin inspeccion del repositorio.
- Exactitud de validacion muy alta (0,9981) sin contexto: puede indicar un dataset pequeno, poco diverso o con fuga de datos; debe validarse con datos propios.
- Sin mantenimiento ni descargas: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en comunidad.
- Fecha de creacion en 2026: el repositorio aparece con fecha futura respecto a la mayoria de referencias, lo que conviene verificar antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JairoPozoLCL/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Documentacion de ELECTRA (paper original): https://arxiv.org/abs/2003.10555
- Documentacion de transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
