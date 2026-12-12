# Jeanievas/HelsinkiNLP-translation

## Resumen

HelsinkiNLP-translation es un modelo de traduccion automatica ingles-espanol obtenido mediante fine-tuning de Helsinki-NLP/opus-mt-en-es, un modelo MarianMT desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki. Lo publica el usuario Jeanievas en Hugging Face y su proposito es ofrecer una variante ajustada del traductor opus-mt-en-es sobre un corpus que el autor no documenta en la model card.

Tecnicamente es un transformer encoder-decoder de tipo Marian, con 77.484.009 parametros totales y un peso en repositorio de 2,5 GB, lo que sugiere pesos en precision completa (fp32) ademas de los safetensors. El fine-tuning se realizo durante 3 epocas con AdamW fused, learning rate de 5,6e-05, batch de 64 y semilla 42, alcanzando una perdida de validacion de 1,4924 y un BLEU de 20,8641 sobre el conjunto de evaluacion.

Su relevancia es limitada pero practica: sirve como ejemplo de ajuste fino de un traductor neuronal ligero para un dominio concreto, con licencia Apache 2.0 y compatibilidad con la libreria transformers, lo que facilita su despliegue en pipelines de traduccion sin dependencias propietarias. No obstante, la ausencia de documentacion sobre el dataset de entrenamiento y de resultados de benchmarks estandar limita su evaluacion rigurosa frente a alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT) |
| Parametros totales | 77.484.009 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo de 2,5 GB sugiere fp32) |
| Idiomas soportados | ingles y espanol (par en-es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Helsinki-NLP/opus-mt-en-es, un MarianMT con arquitectura transformer encoder-decoder disenada especificamente para traduccion automatica neuronal. Marian es una familia de modelos compactos y eficientes en inferencia, pensados para tareas de traduccion con vocabularios compartidos y atencion estandar. El fine-tuning mantiene la arquitectura intacta y solo ajusta los pesos sobre el corpus del autor.

El entrenamiento se realizo durante 3 epocas con un total de 3945 pasos, batch de 64 en entrenamiento y evaluacion, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y learning rate de 5,6e-05. La perdida de entrenamiento bajo de 1,9138 a 1,4949 y la de validacion de 1,6322 a 1,4924, con un BLEU que mejoro de 19,4563 a 20,8641 entre la primera y la tercera epoca. La model card no especifica el dataset utilizado ni si hubo tecnicas de RLHF o DPO; tampoco documenta innovaciones tecnicas adicionales mas alla del ajuste supervisado estandar.

## Capacidades

- Traduccion automatica de ingles a espanol, tarea principal del modelo.
- Generacion de texto condicionada a la secuencia de entrada (text2text-generation).
- Compatible con la pipeline `translation` de transformers.
- Integrable en endpoints de Hugging Face (tag `endpoints_compatible`).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al par ingles-espanol.
- No se documentan modos especiales como thinking, vision o audio.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales y guias de ingles a espanol en pipelines automatizados, aprovechando su naturaleza text2text y su licencia Apache 2.0 para uso comercial.
- Localizacion de interfaces de producto: integrado en un backend de traduccion, permite generar cadenas en espanol a partir de recursos en ingles, con la ventaja de un modelo de solo 77 millones de parametros que reduce costes de inferencia.
- Preprocesado de corpus para investigacion: util para generar traducciones de referencia o aumentar datasets en espanol antes de tareas de analisis o entrenamiento posteriores.
- Traduccion de articulos y notas de prensa: adecuado para flujos editoriales que requieran una primera version en espanol revisada posteriormente por un editor humano.
- Atencion al cliente multilingue: puede traducir mensajes de usuarios en ingles a espanol para que agentes o sistemas de ticketing trabajen en un unico idioma.
- Prototipado rapido de sistemas de traduccion: por su tamano reducido y compatibilidad con transformers, sirve para validar arquitecturas de traduccion en entornos de desarrollo con recursos limitados.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en la model card, medidos sobre su propio conjunto de evaluacion no documentado. No hay resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de traduccion.

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 |
|---|---|---|---|
| Perdida de entrenamiento | 1,9138 | 1,5998 | 1,4949 |
| Perdida de validacion | 1,6322 | 1,5205 | 1,4924 |
| BLEU | 19,4563 | 20,5609 | 20,8641 |
| Longitud generada media | 46,1695 | 45,8945 | 45,9374 |

El model-index oficial no contiene resultados adicionales. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 77 millones de parametros, los pesos en fp32 ocupan aproximadamente 310 MB; en fp16 unos 155 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para estas ultimas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (pipeline `translation`), vLLM, TGI, llama.cpp no aplica directamente por ser Marian, y Ollama no soporta Marian de forma nativa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia baja en GPU y moderada en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (en-es) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeanievas/HelsinkiNLP-translation | 77,48 M | no disponible | 20,86 (evaluacion propia) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-es | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-ROMANCE | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparacion directa con el modelo base es la mas relevante, ya que este fine-tuning parte de el; sin embargo, la model card no aporta el BLEU del modelo original sobre el mismo conjunto, por lo que no puede determinarse si el ajuste mejora o degrada el rendimiento general. No se dispone de datos de otros traductores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El dataset de entrenamiento no esta documentado, lo que impide conocer el dominio y la calidad de los datos usados en el fine-tuning.
- El BLEU de 20,86 se calcula sobre un conjunto de evaluacion no descrito, por lo que no es comparable con resultados publicados en benchmarks estandar.
- Riesgo de alucinacion y de traducciones inexactas en textos tecnicos, legales o con terminologia especializada.
- Capacidad limitada al par ingles-espanol; no soporta otros idiomas.
- No se documentan sesgos conocidos, pero al derivar de un corpus no especificado puede heredar sesgos del modelo base y del dataset de ajuste.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Helsinki-NLP/opus-mt-en-es.
- La model card indica explicitamente "More information needed" en varias secciones, lo que refleja una documentacion incompleta.
- No se recomienda su uso en produccion critica sin una evaluacion propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeanievas/HelsinkiNLP-translation
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-es
- Repositorio MarianMT (Helsinki-NLP): https://github.com/Helsinki-NLP/OPUS-MT-train
- Paper de Marian: https://arxiv.org/abs/1804.00344
