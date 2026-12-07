# Koubra-Gaby/nllb-inverse-supervided-custom-tokenizer

## Resumen

nllb-inverse-supervided-custom-tokenizer es un modelo de traduccion automatica neuronal publicado en Hugging Face por el usuario Koubra-Gaby. Se trata de un fine-tuning de la arquitectura m2m_100 (familia NLLB, No Language Left Behind, de Meta AI), segun indica la etiqueta de arquitectura del repositorio, con un total de 617.392.128 parametros almacenados en safetensors. El modelo esta pensado para generacion texto-a-texto (text2text-generation), el paradigma habitual en tareas de traduccion.

El nombre del repositorio sugiere un entrenamiento orientado a traduccion "inversa" con un tokenizador personalizado, aunque la model card no documenta ni el dataset, ni los pares de idiomas, ni el proposito exacto del ajuste. El autor declara metricas de evaluacion en la propia model card (BLEU 36,12; ROUGE 0,4956; METEOR 0,493; chrF++ 54,22; perdida de validacion 1,0410), pero no especifica sobre que conjunto de evaluacion se han calculado.

Es relevante como ejemplo de fine-tuning especializado de la familia NLLB sobre un tokenizador modificado, util para quien necesite un modelo de traduccion de menor tamano (unos 617 millones de parametros) desplegable en hardware modesto. La ausencia de documentacion sobre datos, idiomas y licencia limita seriamente su uso en produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | m2m_100 (familia NLLB, transformer encoder-decoder) |
| Parametros totales | 617.392.128 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar via herramientas de la comunidad) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a m2m_100, el modelo multilingue encoder-decoder de tipo transformer sobre el que se construyo la familia NLLB de Meta AI. Con 617 millones de parametros, encaja en el rango de las variantes pequenas de NLLB (NLLB-200-distilled-600M tiene un orden de magnitud similar). El repositorio incluye un tokenizador personalizado, lo que implica que el vocabulario original se ha modificado y que el modelo no es directamente intercambiable con el tokenizador estandar de NLLB.

El entrenamiento se realizo con el Trainer de Transformers (etiqueta generated_from_trainer) durante 100 epocas nominales, con un learning rate de 2e-5, batch size de 64, optimizador AdamW fused, scheduler lineal con warmup del 5 por ciento y precision mixta AMP. La perdida de entrenamiento descendio de 3,1656 a 0,5816 entre el paso 500 y el 10.500, y la de validacion de 2,1745 a aproximadamente 1,045. No se documenta el dataset, el numero de tokens de entrenamiento, la composicion de los datos ni si hubo etapas de RLHF o DPO. Tampoco se especifica si se congelaron capas del modelo base o si el ajuste fue completo.

## Capacidades

- Generacion texto-a-texto orientada a traduccion automatica, segun la tarea text2text-generation declarada.
- Traduccion "inversa" y uso de un tokenizador personalizado, segun el nombre del repositorio, aunque el alcance exacto no esta documentado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (la arquitectura base es multilingue, pero el fine-tuning no declara que idiomas cubre).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Traduccion automatica de documentos internos: al ser un modelo de 617 millones de parametros, puede desplegarse en una unica GPU para traducir lotes de textos entre los pares de idiomas sobre los que se haya entrenado, siempre que se valide primero el alcance real del fine-tuning.
- Prototipado de pipelines de traduccion: sirve como base para experimentar con tokenizadores personalizados y comparar frente al NLLB estandar en tareas concretas.
- Traduccion en entornos con recursos limitados: su tamano permite ejecutarlo en GPUs de consumo (por ejemplo, RTX 3090 o 4090) con cuantizacion, lo que facilita el despliegue en infraestructura propia.
- Investigacion academica sobre fine-tuning de m2m_100: el repositorio documenta hiperparametros y curvas de entrenamiento, lo que lo hace util como referencia reproducible para experimentos de ajuste.
- Evaluacion comparativa de metricas de traduccion: las curvas de BLEU, ROUGE, METEOR y chrF++ por paso permiten estudiar la evolucion del rendimiento durante el entrenamiento.
- Generacion de subtitulos o contenido multilingue en flujos offline: con la debida validacion de calidad, puede integrarse en procesos por lotes donde la latencia no sea critica.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el conjunto de evaluacion (no se especifica cual):

| Metrica | Valor |
|---|---|
| Loss (validacion) | 1,0410 |
| BLEU | 36,1224 |
| ROUGE | 0,4956 |
| METEOR | 0,493 |
| chrF++ | 54,2153 |

Evolucion del entrenamiento (seleccion de hitos):

| Paso | Epoca | Loss entrenamiento | Loss validacion | BLEU | ROUGE | METEOR | chrF++ |
|---|---|---|---|---|---|---|---|
| 500 | 1,04 | 3,1656 | 2,1745 | 5,6822 | 0,1802 | 0,1922 | 24,0141 |
| 2500 | 5,22 | 1,2490 | 1,2512 | 27,5415 | 0,4111 | 0,4171 | 46,6752 |
| 5000 | 10,44 | 0,8667 | 1,0827 | 34,1126 | 0,4723 | 0,4707 | 52,4041 |
| 7500 | 15,66 | 0,7069 | 1,0482 | 35,6769 | 0,4859 | 0,4848 | 53,9927 |
| 10000 | 20,88 | 0,6006 | 1,0456 | 36,3520 | 0,4961 | 0,4939 | 54,7019 |
| 10500 | 21,92 | 0,5816 | 1,0482 | 36,2810 | 0,4950 | 0,4934 | 54,5601 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,3 GB de pesos, mas memoria para activaciones y cache; en la practica, entre 2 y 4 GB para lotes pequenos.
- VRAM estimada en fp32: alrededor de 2,5 GB solo de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 3090, RTX 4090, A10, A100, H100). Para lotes grandes conviene A100 o H100.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6 GB o mas de VRAM.
- Opciones de despliegue: transformers con PyTorch, Text Generation Inference (TGI), vLLM (soporte de encoder-decoder segun version), y conversion a GGUF para llama.cpp u Ollama si se generan los pesos correspondientes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nllb-inverse-supervided-custom-tokenizer | 617 M | no disponible | no disponible | no disponible | Hugging Face |
| NLLB-200-distilled-600M (Meta AI) | 600 M aprox. | 512 tokens aprox. | 200 | CC-BY-NC 4.0 | Hugging Face |
| m2m-100 418M (Meta AI) | 418 M | 1024 tokens aprox. | 100 | MIT | Hugging Face |
| MarianMT (Helsinki-NLP) | variable (decenas de millones) | 512 tokens aprox. | pares bilingues | MIT / variable | Hugging Face |

Las cifras de contexto e idiomas de los modelos comparables son orientativas y deben verificarse en sus respectivas model cards. Para el modelo de esta ficha no hay datos publicados sobre idiomas ni contexto efectivo tras el fine-tuning.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni de evaluacion, por lo que no es posible conocer la distribucion de dominios ni los pares de idiomas cubiertos.
- El tokenizador es personalizado, lo que rompe la compatibilidad directa con el tokenizador estandar de NLLB y con pipelines que asuman el vocabulario original.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; en ausencia de licencia explicita debe asumirse restriccion.
- Las metricas declaradas (BLEU 36,12, etc.) no indican sobre que conjunto se calcularon, por lo que no son comparables con las de otros modelos sin replicar la evaluacion.
- Riesgo de alucinacion y de traducciones incorrectas en dominios no vistos, especialmente al no conocerse los datos de entrenamiento.
- El nombre del repositorio y el campo base_model apuntan al mismo identificador, lo que sugiere que la informacion de procedencia esta incompleta o mal registrada.
- El autor no ha publicado informacion sobre sesgos, limitaciones de contexto ni comportamiento en produccion.
- El entrenamiento con 100 epocas nominales y una perdida de validacion que se estabiliza en torno a 1,04 sugiere posible sobreajuste a partir de los pasos 8.000-10.000, donde las metricas apenas mejoran.
- El repositorio tiene muy pocas descargas (73) y ningun "like", lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Koubra-Gaby/nllb-inverse-supervided-custom-tokenizer
- Paper de NLLB (No Language Left Behind): https://arxiv.org/abs/2207.04672
- Paper de m2m-100: https://arxiv.org/abs/2010.11125
- Repositorio NLLB de Meta AI en GitHub: https://github.com/facebookresearch/fairseq/tree/nllb
- Documentacion de m2m_100 en Transformers: https://huggingface.co/docs/transformers/model_doc/m2m_100
