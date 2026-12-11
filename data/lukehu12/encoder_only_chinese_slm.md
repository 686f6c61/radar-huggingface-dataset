# lukehu12/Encoder_only_chinese_slm

## Resumen

Encoder_only_chinese_slm es un modelo de lenguaje pequeno (SLM) de tipo encoder-only para chino, desarrollado por Luke Ztz Hu. Se implementa como `BertForMaskedLM` con atencion bidireccional y esta disenado para prediccion de tokens enmascarados (fill-mask) o como checkpoint de inicializacion para fine-tuning en tareas especificas. Con 193,6 millones de parametros, 24 capas y un tamano oculto de 768, sigue la estela arquitectonica de BERT y RoBERTa adaptada al chino.

El modelo emplea un tokenizador BPE con un vocabulario de 29.298 tokens, un tamano de vocabulario que el autor toma como referencia del proyecto ChatLM-mini-Chinese de Charent Chen. La longitud maxima de secuencia es de 512 tokens, coherente con la arquitectura BERT clasica. Los pesos se distribuyen en formato BF16 SafeTensors y el checkpoint exportado corresponde al paso 99.000 de un entrenamiento configurado para 100.000 actualizaciones.

Su relevancia radica en ser un checkpoint de un codebase de entrenamiento abierto (licencia MIT en el codigo) para modelos encoder-only en chino, lo que permite reproducir y extender el entrenamiento. No obstante, se trata de un modelo sin benchmarks publicados asociados a estos pesos exactos y con cero descargas en el momento de la consulta, por lo que su madurez en produccion es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT), atencion bidireccional, `BertForMaskedLM` |
| Parametros totales | 193.626.738 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en BF16 SafeTensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible (el codigo de entrenamiento es MIT; la licencia del modelo no se especifica) |
| Formato de pesos | SafeTensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-only con atencion bidireccional, 24 capas de transformer y tamano oculto de 768, implementado como `BertForMaskedLM`. El tokenizador es BPE con 29.298 tokens. El objetivo de entrenamiento es masked language modeling (MLM) clasico: se selecciona el 15% de los tokens elegibles, de los cuales el 80% se reemplaza por el token de mascara, el 10% por tokens aleatorios y el 10% se deja sin cambios, siguiendo la receta original de BERT.

El entrenamiento se configuro con BF16, DeepSpeed ZeRO Stage 1, Adam fusionado, una tasa de aprendizaje maxima de 3e-4 y 1.000 pasos de warmup, para un total de 100.000 actualizaciones; el checkpoint exportado es el del paso 99.000. Los datos de entrenamiento configurados incluyen fuentes publicas en chino: Q&A de comunidad (webText2019zh), Wikipedia en chino, Q&A enciclopedica de Baike, dialogos medicos, Q&A de Zhihu e instrucciones/respuestas de BelleGroup (train_1M_CN, train_2M_CN, train_3.5M_CN). El autor advierte que las fuentes podian saltarse si fallaban, por lo que la mezcla final y el numero de registros no estan garantizados. No se documenta el numero total de tokens de entrenamiento ni si hubo RLHF/DPO (no aplica en un encoder-only de MLM).

## Capacidades

- Prediccion de tokens enmascarados (fill-mask) de un solo token sobre texto en chino.
- Representaciones contextuales bidireccionales utiles como inicializacion para fine-tuning en clasificacion, NER, retrieval u otras tareas downstream.
- Comprension de texto chino en dominios diversos (enciclopedico, medico, Q&A, conversacional) por la composicion del corpus de entrenamiento.
- No soporta generacion de texto autoregresiva, tool calling, function calling ni razonamiento multi-paso (es un encoder-only).
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al chino (unico idioma declarado).

## Casos de uso

- Clasificacion de texto en chino: usar el encoder como base y anadir una cabeza de clasificacion para tareas como moderacion de contenido o categorizacion de tickets, aprovechando sus representaciones contextuales de 768 dimensiones.
- Reconocimiento de entidades nombradas (NER) en chino: fine-tuning sobre el checkpoint con una cabeza token-level para extraer entidades en documentos chinos.
- Recuperacion de informacion y busqueda semantica: generar embeddings de frases o pasajes en chino para un sistema de retrieval, usando el encoder como modelo de representacion.
- Relleno de huecos en plantillas: prediccion de tokens faltantes en textos chinos (por ejemplo, completar terminos en formularios o plantillas), gracias a la cabeza MLM.
- Preprocesamiento para pipelines de NLP en chino: servir como componente de comprension (embeddings o features) en un pipeline mayor donde no se requiere generacion.
- Fine-tuning en dominio medico: el corpus incluye dialogos medicos en chino, por lo que puede servir de inicializacion para tareas de clasificacion o extraccion en ese dominio, previa validacion.
- Experimentacion e investigacion: al ser un checkpoint de un codebase abierto, sirve para estudiar recetas de entrenamiento de SLM encoder-only en chino y reproducir el pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que esta release no incluye puntuaciones de benchmark asociadas a estos pesos exactos; el repositorio de entrenamiento proporciona herramientas de C-Eval, pero sin resultados vinculados a este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: con 193,6 M de parametros, en BF16 ocupa aproximadamente 0,39 GB de pesos; en FP32, unos 0,77 GB. La memoria total depende del tamano de lote y de la longitud de secuencia (hasta 512 tokens).
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente; cabe holgadamente en RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual e incluso en CPU para inferencia puntual.
- Opciones de despliegue: transformers (referencia), y potencialmente ONNX Runtime o TorchScript para optimizacion; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Encoder_only_chinese_slm | 193,6 M | 512 | Encoder-only (MLM) | No disponible | Hugging Face |
| ChatLM-mini-Chinese (referencia) | ~0,2 B | No disponible | T5 (seq2seq) | No disponible | Hugging Face / GitHub |
| BERT-base-chino (referencia arquitectonica) | ~110 M | 512 | Encoder-only (MLM) | No disponible | Hugging Face |
| RoBERTa-base-chino (referencia arquitectonica) | ~110 M | 512 | Encoder-only (MLM) | No disponible | Hugging Face |

La comparativa se limita a referencias mencionadas en la model card; no se dispone de datos de rendimiento comparativo para estos pesos.

## Limitaciones y advertencias

- No hay benchmarks publicados para estos pesos exactos; el rendimiento en tareas downstream debe validarse empiricamente.
- Es un modelo encoder-only: no genera texto de forma autoregresiva ni soporta tool calling, agentes o razonamiento multi-paso.
- Solo soporta chino; no se declara capacidad multilingue.
- Longitud de contexto limitada a 512 tokens, insuficiente para documentos largos sin truncado o segmentacion.
- La licencia del modelo no esta especificada; el codigo de entrenamiento es MIT, pero el uso comercial de los pesos requiere aclaracion por parte del autor.
- Riesgo de sesgos derivado de las fuentes de datos (Q&A de comunidad, Zhihu, dialogos medicos) sin documentacion de filtrado de sesgos.
- Riesgo de alucinacion en predicciones fill-mask: las puntuaciones ordenan tokens individuales del tokenizador y no garantizan correccion semantica.
- La mezcla final del corpus no esta garantizada (fuentes podian saltarse), lo que afecta a la reproducibilidad.
- Modelo con cero descargas y sin validacion comunitaria en el momento de la consulta; madurez de produccion baja.

## Enlaces

- Hugging Face: https://huggingface.co/lukehu12/Encoder_only_chinese_slm
- Codigo de entrenamiento: https://github.com/huluk98/Encoder-Chinese-SLM
- Fichero de citacion: https://github.com/huluk98/Encoder-Chinese-SLM/blob/main/CITATION.cff
- Referencias del codebase: https://github.com/huluk98/Encoder-Chinese-SLM/blob/main/REFERENCES.md
- Proyecto de referencia ChatLM-mini-Chinese: https://github.com/charent/ChatLM-mini-Chinese
- Model card de referencia ChatLM-mini-Chinese: https://huggingface.co/charent/ChatLM-mini-Chinese
- Paper BERT: https://arxiv.org/abs/1810.04805
- Paper RoBERTa: https://arxiv.org/abs/1907.11692
- Paper C-Eval: https://arxiv.org/abs/2305.08322
- Dataset C-Eval: https://huggingface.co/datasets/ceval/ceval-exam
- Dataset firefly-pretrain: https://huggingface.co/datasets/YeungNLP/firefly-pretrain-dataset
- Dataset Chinese-Train-Datasets: https://huggingface.co/datasets/ZhouLV/Chinese-Train-Datasets
- Dataset Chinese-medical-dialogue: https://huggingface.co/datasets/ticoAg/Chinese-medical-dialogue
- Dataset Zhihu-KOL: https://huggingface.co/datasets/wangrui6/Zhihu-KOL
- Dataset BelleGroup train_1M_CN: https://huggingface.co/datasets/BelleGroup/train_1M_CN
- Dataset BelleGroup train_2M_CN: https://huggingface.co/datasets/BelleGroup/train_2M_CN
- Dataset BelleGroup train_3.5M_CN: https://huggingface.co/datasets/BelleGroup/train_3.5M_CN
- Corpus NLP chino (WebText, Baike QA): https://github.com/brightmart/nlp_chinese_corpus
- Corpus de dialogos medicos en chino: https://github.com/Toyhom/Chinese-medical-dialogue-data
- Dumps de Wikipedia en chino: https://dumps.wikimedia.org/zhwiki/
