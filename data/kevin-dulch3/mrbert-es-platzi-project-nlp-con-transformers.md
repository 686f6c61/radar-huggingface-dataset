# kevin-dulch3/MrBERT-es-platzi-project-nlp-con-transformers

## Resumen

MrBERT-es-platzi-project-nlp-con-transformers es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning del modelo base BSC-LT/MrBERT-es, desarrollado por el Barcelona Supercomputing Center (BSC-LT). El autor del fine-tuning es el usuario de Hugging Face kevin-dulch3, que lo publica como parte de un proyecto formativo de Platzi sobre NLP con transformers. El modelo resuelve tareas de clasificación de secuencias (text-classification) sobre texto en espanol.

El modelo se apoya en la arquitectura ModernBERT, una evolucion de la familia BERT que incorpora mejoras de eficiencia como attention con RoPE, alternancia de capas locales y globales, y un mayor contexto nativo. Con 150.245.378 parametros totales y pesos en formato safetensors, el repositorio ocupa 1,2 GB, lo que lo situa en la categoria de modelos encoder de tamano base-plus, adecuado para inferencia en CPU y GPU de consumo.

La relevancia de esta ficha es acotada: se trata de un fine-tuning experimental con 31 descargas y sin likes, entrenado sobre un dataset no documentado en la model card. Aporta un punto de referencia de accuracy de 0,8609 en su conjunto de evaluacion, pero carece de informacion sobre la tarea concreta, las etiquetas y la composicion de los datos, lo que limita su reutilizacion directa en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tuning de BSC-LT/MrBERT-es |
| Parametros totales | 150.245.378 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | no disponible (modelo base orientado a espanol) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de BSC-LT/MrBERT-es, un encoder basado en ModernBERT adaptado al espanol. ModernBERT sustituye el positional encoding absoluto clasico por RoPE (rotary positional embeddings), alterna capas de attention local y global para reducir coste computacional en secuencias largas, y emplea activaciones GeGLU junto con normalizacion previa a la capa. El resultado es un encoder mas eficiente que BERT clasico a igualdad de parametros, con mejor comportamiento en contextos largos.

El entrenamiento del fine-tuning se realizo con el Trainer de Hugging Face durante 2 epocas, con learning rate 2e-05, batch de entrenamiento y evaluacion de 8, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y semilla 42. Se registran 5000 pasos totales (2500 por epoca). La model card no especifica el dataset utilizado ("None dataset"), ni el numero de tokens, ni si hubo RLHF/DPO (no aplicable en un encoder de clasificacion). Las versiones de framework declaradas son Transformers 5.22.1, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de texto (text-classification): el pipeline declarado es text-classification, por lo que el modelo emite etiquetas y puntuaciones sobre secuencias de entrada.
- Codificacion de texto en espanol: hereda del modelo base BSC-LT/MrBERT-es la representacion de texto en castellano.
- Generacion de embeddings de secuencia: al ser un encoder, puede utilizarse para extraer representaciones vectoriales (con la cabeza de clasificacion eliminada o mediante el hidden state del token CLS).
- Tool calling / function calling: no soportado (no es un modelo generativo ni esta entrenado para ello).
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: no documentadas; el modelo base esta orientado al espanol.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Clasificacion de resenas o comentarios de usuarios: el modelo puede asignar etiquetas de sentimiento o categoria a textos en espanol, aprovechando el fine-tuning sobre una tarea de clasificacion con accuracy de 0,8609 en su conjunto de evaluacion.
- Moderacion de contenido en foros o comunidades: clasificacion binaria o multietiqueta de mensajes para detectar categorias problematicas, siempre que se valide previamente el etiquetado real del modelo.
- Enrutamiento de tickets de soporte: clasificar consultas entrantes por tematica para derivarlas al equipo adecuado, con inferencia rapida en CPU gracias al tamano de 150M de parametros.
- Etiquetado asistido en anotacion de datos: usar el modelo como preanotador en pipelines de human-in-the-loop para reducir el esfuerzo manual, revisando las predicciones de baja confianza.
- Extraccion de embeddings para busqueda semantica: reutilizar el encoder para generar vectores de frases y alimentar un indice vectorial, previa eliminacion de la cabeza de clasificacion.
- Prototipado academico y docente: como ejemplo de fine-tuning de ModernBERT en espanol dentro de cursos de NLP, util para demostrar el flujo completo de entrenamiento y evaluacion con el Trainer de Hugging Face.

## Benchmarks y rendimiento

El model-index oficial del autor no declara resultados (lista `results` vacia). La unica metrica disponible es la de la model card, sobre el conjunto de evaluacion del propio fine-tuning:

| Metrica | Valor |
|---|---|
| Accuracy (evaluacion) | 0,8609 |
| Loss (evaluacion) | 0,4472 |
| Training loss (epoca 1) | 0,3350 |
| Training loss (epoca 2) | 0,2440 |
| Validation loss (epoca 1) | 0,3556 |
| Validation loss (epoca 2) | 0,4472 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, GLUE, etc.) en la informacion disponible. La accuracy de 0,8609 no es comparable con otros modelos sin conocer la tarea, el dataset y el reparto de clases.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB solo para pesos (150M parametros x 4 bytes), mas activaciones y overhead del runtime; en la practica, alrededor de 1-1,5 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,3 GB para pesos; en torno a 0,8-1 GB con overhead.
- VRAM estimada en int8: aproximadamente 0,15 GB para pesos; inferior a 0,5 GB con overhead.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100). El modelo es tambien viable en CPU para lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline text-classification), Text Embeddings Inference (tag text-embeddings-inference), vLLM no aplica (no es generativo), llama.cpp/Ollama no soportan encoders de clasificacion de forma nativa, TGI no aplica.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera latencia de milisegundos por secuencia en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MrBERT-es-platzi-project-nlp-con-transformers | 150,2 M | no disponible | Clasificacion de texto (es) | apache-2.0 | Hugging Face |
| BSC-LT/MrBERT-es (base) | no disponible en esta ficha | no disponible | Encoder de espanol (representaciones) | no disponible en esta ficha | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | 110 M aprox. | 512 tokens | Encoder de espanol | no disponible en esta ficha | Hugging Face |
| RoBERTa-base BNE (Plan TL) | 125 M aprox. | 512 tokens | Encoder de espanol | no disponible en esta ficha | Hugging Face |

La comparativa es orientativa: no se dispone de resultados de benchmarks comunes que permitan comparar rendimiento entre estos modelos. MrBERT-es se distingue por su arquitectura ModernBERT, mientras que BETO y RoBERTa-BNE son encoders BERT/RoBERTa clasicos con contexto de 512 tokens.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: la model card indica "None dataset" y "More information needed" en descripcion, usos previstos y datos. Se desconoce la tarea real, las etiquetas y la distribucion de clases.
- Riesgo de sobreajuste: la validation loss sube de 0,3556 (epoca 1) a 0,4472 (epoca 2) mientras la training loss baja de 0,3350 a 0,2440; el modelo esta sobreajustando en la segunda epoca.
- Accuracy no interpretable fuera de su conjunto: 0,8609 puede reflejar un problema con clases desbalanceadas; no hay matriz de confusion ni F1 por clase.
- Sesgos conocidos: no documentados; al derivar de un modelo entrenado en espanol, puede heredar sesgos del corpus del modelo base.
- Alucinacion: no aplica en sentido generativo, pero puede producir clasificaciones erroneas con alta confianza en entradas fuera de distribucion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el modelo esta orientado al espanol y su comportamiento en otros idiomas no esta validado.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion; se recomienda validar con datos propios antes de desplegar.
- Madurez: 31 descargas, 0 likes y creado en diciembre de 2026; es un artefacto formativo, no un modelo mantenido ni evaluado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevin-dulch3/MrBERT-es-platzi-project-nlp-con-transformers
- Modelo base: https://huggingface.co/BSC-LT/MrBERT-es
- Repositorio de ModernBERT (referencia de arquitectura): no disponible en la informacion proporcionada
- Paper de ModernBERT: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
