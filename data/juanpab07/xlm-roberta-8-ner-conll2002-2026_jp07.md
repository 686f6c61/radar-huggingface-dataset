# Juanpab07/xlm-roberta-8-ner-conll2002-2026_JP07

## Resumen

`xlm-roberta-8-ner-conll2002-2026_JP07` es un modelo de reconocimiento de entidades nombradas (NER) obtenido por fine-tuning de `FacebookAI/xlm-roberta-large-finetuned-conll02-spanish`, un checkpoint de XLM-RoBERTa Large ya especializado en NER sobre el corpus CoNLL-2002 en espanol. El autor, Juanpab07, lo publica bajo el pipeline `token-classification` de Transformers y lo genera con el `Trainer` de Hugging Face, con 558.850.057 parametros en formato safetensors.

El modelo resuelve la tarea de etiquetado a nivel de token: clasificar cada token de una frase en categorias de entidad (persona, organizacion, localizacion, miscelanea en el esquema CoNLL-2002). Su relevancia es practica para pipelines de extraccion de informacion en castellano, aunque el contexto disponible sobre su entrenamiento es muy limitado: la model card esta generada automaticamente y no documenta el dataset, los idiomas ni la licencia.

Se trata de un modelo encoder-only de la familia XLM-RoBERTa, con 24 capas y 1024 dimensiones ocultas en su variante Large, pensado para inferencia de bajo coste en tareas de etiquetado secuencial, no para generacion de texto ni razonamiento generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (XLM-RoBERTa Large) |
| Parametros totales | 558.850.057 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (XLM-RoBERTa Large admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion dinamica a int8 en PyTorch) |
| Idiomas soportados | no disponible (modelo base multilingue XLM-R, fine-tune sobre CoNLL-2002 en espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-only de tipo RoBERTa, en la variante Large de XLM-RoBERTa: 24 capas, 1024 dimensiones de representacion y 16 cabezas de atencion, con una cabeza de clasificacion token a token anadida para NER. El modelo parte de un checkpoint ya ajustado sobre CoNLL-2002 en espanol, por lo que hereda el esquema de etiquetas de ese corpus (persona, organizacion, localizacion y miscelanea, con prefijos B- e I-).

El entrenamiento se realizo con el `Trainer` de Transformers durante 6 epocas, con learning rate 2e-5, batch size de 8, semilla 42, optimizador AdamW fused, scheduler lineal y precision mixta nativa (AMP). La model card no especifica el dataset de entrenamiento ("on the None dataset"), ni el numero de tokens, ni si hubo una fase adicional de RLHF o DPO (no aplicable en un encoder de clasificacion). La perdida de validacion desciende hasta la epoca 2 (0.1141) y luego repunta hasta 0.1749 en la epoca 6, lo que sugiere cierto sobreajuste a partir de la tercera epoca.

## Capacidades

- Etiquetado de entidades nombradas a nivel de token sobre texto en espanol, con el esquema CoNLL-2002.
- Clasificacion de secuencias token a token mediante la pipeline `token-classification` de Transformers.
- Extraccion de menciones de persona, organizacion, localizacion y miscelanea en frases y documentos.
- Integracion directa con `AutoModelForTokenClassification` y `AutoTokenizer` de la libreria transformers.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- No soporta generacion de texto, razonamiento generativo, tool calling, agentes, vision ni audio.
- Capacidad multilingue potencial heredada de XLM-R, aunque no documentada ni validada en esta ficha.

## Casos de uso

- Extraccion de entidades en articulos de prensa: procesar noticias en castellano para poblar bases de datos de personas, organizaciones y lugares citados, aprovechando el esquema CoNLL-2002 sobre el que fue entrenado.
- Anonimizacion y seudonimizacion de documentos: detectar menciones de personas y organizaciones en textos legales o clinicos para sustituirlas antes de compartir el documento.
- Enriquecimiento de CRM y bases de datos: identificar organizaciones y localidades en correos o formularios de entrada para normalizar registros.
- Construccion de grafos de conocimiento: extraer entidades de corpus documentales y relacionarlas con ontologias existentes en pipelines de NLP.
- Preprocesado para sistemas de busqueda y RAG: etiquetar entidades en los fragmentos indexados para mejorar el filtrado y la recuperacion por entidad.
- Moderacion y analisis de contenido: localizar menciones a personas y organizaciones en grandes volumenes de texto para revisiones manuales posteriores.
- Etiquetado asistido en proyectos de anotacion: generar preanotaciones automaticas que los anotadores humanos corrigen, reduciendo el coste de construir nuevos corpus NER.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el conjunto de evaluacion (el model-index oficial no incluye resultados adicionales):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0.1749 |
| Precision | 0.8959 |
| Recall | 0.8871 |
| F1 | 0.8915 |
| Accuracy | 0.9804 |

Evolucion por epoca segun la model card:

| Epoca | Validation loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|
| 1 | 0.1227 | 0.8706 | 0.8810 | 0.8758 | 0.9795 |
| 2 | 0.1141 | 0.8889 | 0.8975 | 0.8931 | 0.9810 |
| 3 | 0.1443 | 0.8898 | 0.8885 | 0.8892 | 0.9809 |
| 4 | 0.1631 | 0.8780 | 0.8785 | 0.8783 | 0.9793 |
| 5 | 0.1724 | 0.8896 | 0.8794 | 0.8844 | 0.9798 |
| 6 | 0.1749 | 0.8959 | 0.8871 | 0.8915 | 0.9804 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 2,2 GB solo para pesos (558,8 M de parametros), mas activaciones y memoria del tokenizador; en la practica, unos 3-4 GB.
- VRAM estimada en fp16/bf16: aproximadamente 1,1-1,5 GB para pesos, con un total de 2-3 GB incluyendo overhead.
- VRAM estimada con cuantizacion int8 dinamica: alrededor de 0,6-1 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o alto throughput, A100 o H100.
- Cabe holgadamente en GPU consumer; tambien puede ejecutarse en CPU para volumenes moderados.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, TorchScript/ONNX Runtime para produccion, y servidores de inferencia como TGI o vLLM (este ultimo con soporte limitado para encoders de clasificacion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlm-roberta-8-ner-conll2002-2026_JP07 | 558,8 M | hasta 512 tokens (arquitectura base) | NER espanol (CoNLL-2002) | no disponible | Hugging Face |
| FacebookAI/xlm-roberta-large-finetuned-conll02-spanish | 558,8 M | hasta 512 tokens | NER espanol (CoNLL-2002) | no disponible en la informacion | Hugging Face |
| PlanTL-GOB-ES/roberta-base-bne-capitel-ner | ~125 M | hasta 512 tokens | NER espanol | no disponible en la informacion | Hugging Face |
| dslim/bert-base-NER | ~110 M | hasta 512 tokens | NER ingles (CoNLL-2003) | no disponible en la informacion | Hugging Face |

La comparativa se basa en caracteristicas publicas de los checkpoints base y de referencia; no se dispone de resultados de benchmark comparables en la informacion proporcionada para establecer diferencias de rendimiento entre ellos.

## Limitaciones y advertencias

- La model card indica "More information needed" en descripcion, usos previstos y datos de entrenamiento; el dataset real de fine-tuning no esta documentado.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de desplegarlo en produccion.
- El sobreajuste es visible: la perdida de validacion minima se alcanza en la epoca 2 y aumenta hasta la epoca 6, por lo que el checkpoint final no es necesariamente el mejor.
- El esquema de etiquetas esta limitado a las cuatro categorias de CoNLL-2002; no cubre entidades especializadas (productos, eventos, cantidades) sin un nuevo fine-tuning.
- Riesgo de alucinacion y de falsos positivos en dominios alejados del corpus de entrenamiento (texto clinico, juridico o tecnico).
- No se han documentado sesgos especificos; al heredar de XLM-R, puede reflejar sesgos de genero y geograficos presentes en los corpus web de preentrenamiento.
- Capacidad multilingue no validada: aunque el modelo base es multilingue, el fine-tune se realizo sobre espanol y el rendimiento en otros idiomas es incierto.
- Modelo sin descargas ni likes en el momento de la ficha; no hay evidencia de uso en produccion ni validacion externa.
- No apto para generacion de texto, dialogo ni tareas generativas; su uso esta restringido al etiquetado de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juanpab07/xlm-roberta-8-ner-conll2002-2026_JP07
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large-finetuned-conll02-spanish
- Paper de XLM-RoBERTa: https://arxiv.org/abs/1911.02116
- Paper de CoNLL-2002: https://aclanthology.org/W02-2024/
- Documentacion de token classification en Transformers: https://huggingface.co/docs/transformers/tasks/token_classification
