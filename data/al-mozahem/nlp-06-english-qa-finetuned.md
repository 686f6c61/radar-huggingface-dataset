# AL-mozahem/NLP-06-English-QA-Finetuned

## Resumen

NLP-06-English-QA-Finetuned es un modelo de respuesta a preguntas extractiva en ingles, desarrollado por AL-mozahem como parte de un proyecto educativo de investigacion. Se trata de un ajuste fino de `distilbert/distilbert-base-cased-distilled-squad`, una variante destilada de BERT ya especializada en question answering, sobre un subconjunto del dataset SQuAD 1.1 de rajpurkar. No es un modelo fundacional preentrenado desde cero, sino un derivado con proposito pedagogico y de investigacion.

El modelo emplea la arquitectura DistilBERT (transformer encoder con 6 capas) con 65.192.450 parametros, y su tarea consiste en localizar un span de respuesta dentro de un pasaje de texto proporcionado por el usuario. Se publica en formatos ONNX (float y cuantizado a int8) y safetensors, con soporte para inferencia en navegador mediante Transformers.js v3. Su relevancia actual es limitada: se trata de un artefacto educativo con 0 descargas y 0 likes en el Hub, y el propio autor advierte de que no esta validado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado, 6 capas) |
| Parametros totales | 65.192.450 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (DistilBERT base usa tipicamente 512 tokens) |
| Tipos de cuantizacion | ONNX float (248,8 MB) y ONNX q8/int8 (62,54 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX (float y quantized) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-cased-distilled-squad`, un DistilBERT con vocabulario case-sensitive que fue destilado de BERT-base y posteriormente ajustado en SQuAD. Sobre esa base, AL-mozahem realizo un ajuste fino adicional para question answering extractiva usando un subconjunto de SQuAD 1.1 (rajpurkar/squad). No se dispone de informacion sobre hiperparametros, numero exacto de tokens de entrenamiento, regimen de learning rate ni si se aplicaron tecnicas adicionales como data augmentation.

Los datos de evaluacion publicados por el autor indican splits de 3.800 ejemplos de entrenamiento, 220 de validacion y 220 de test. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, algo coherente con un modelo discriminativo de extraccion de spans. La innovacion tecnica destacable es la disponibilidad de exportaciones ONNX cuantizadas que permiten desplegar el modelo en navegador con Transformers.js v3 usando `dtype:'q8'` y el archivo `onnx/model_quantized.onnx`.

## Capacidades

- Respuesta a preguntas extractiva en ingles: localiza el span de respuesta dentro de un pasaje proporcionado.
- Inferencia en Python via `transformers.pipeline('question-answering', ...)`.
- Inferencia en navegador via Transformers.js v3 con cuantizacion int8.
- No es un modelo generativo: no produce texto libre ni conversa.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking ni etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- Capacidad multilingue limitada al ingles; no se ha evaluado en otros idiomas o dialectos.

## Casos de uso

- Extraccion de respuestas en formularios y FAQ: dado un pasaje de documentacion y una pregunta del usuario, el modelo devuelve el fragmento exacto que contiene la respuesta, util para sistemas de busqueda sobre corpus cerrados.
- Soporte en linea sobre manuales tecnicos: integrado en un pipeline de recuperacion (RAG) que primero selecciona el pasaje relevante y luego usa este modelo para extraer la respuesta concreta, reduciendo el riesgo de alucinacion al no generar texto nuevo.
- Demo educativa en navegador: gracias a la exportacion ONNX q8 (62,54 MB) y Transformers.js v3, puede ejecutarse en el cliente sin backend, ideal para talleres de NLP y material docente.
- Clasificacion de campos en documentos estructurados: extraer valores concretos (fechas, nombres, importes) de pasajes previamente segmentados en pipelines de procesamiento documental.
- Evaluacion comparativa de tecnicas de destilacion: servir como referencia base en experimentos academicos sobre question answering extractiva frente a modelos mas grandes como BERT-base o RoBERTa.
- Prototipado rapido de asistentes de lectura de articulos: dado un texto y una pregunta, devolver la frase relevante para interfaces de lectura asistida o resumenes interactivos.
- Filtrado previo en sistemas de atencion al cliente: verificar si un pasaje de la base de conocimiento contiene la respuesta a una consulta antes de invocar un modelo generativo mas costoso.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test reservado (220 ejemplos de SQuAD):

| Metrica | Valor |
|---|---|
| Exact match | 0,754545 |
| Token F1 | 0,853574 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores provienen del script de entrenamiento del autor y miden unicamente el subconjunto held-out descrito; no deben interpretarse como rendimiento en produccion.

## Requisitos de hardware

- Inferencia en CPU: viable sin GPU; el modelo q8 ONNX ocupa 62,54 MB y el float ONNX 248,8 MB, por lo que cabe en cualquier maquina moderna.
- VRAM estimada: inferior a 1 GB incluso en precision float32 (65 millones de parametros); en practica, menos de 500 MB con cuantizacion int8.
- GPU recomendadas: no requiere GPU dedicada; funciona en cualquier GPU consumer (RTX 3060, RTX 4090) o incluso en iGPU.
- Cabe en GPU consumer: si, en todas las generaciones actuales y en hardware embebido.
- Opciones de despliegue: `transformers` (pipeline question-answering), ONNX Runtime, Transformers.js v3 en navegador, y exportacion adicional a otros runtimes si se requiere.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NLP-06-English-QA-Finetuned | 65,2 M | No disponible (tipicamente 512) | CC BY-SA 4.0 | Ajuste educativo sobre DistilBERT-SQuAD; 0 descargas |
| distilbert-base-cased-distilled-squad | 66 M aprox. | 512 | Apache 2.0 | Modelo base original de Hugging Face, ampliamente usado |
| bert-base-cased fine-tuned en SQuAD 1.1 (p. ej. `csarron/bert-base-uncased-squad-v1`) | 110 M | 512 | Apache 2.0 | Mayor precision tipica, mayor coste computacional |
| roberta-base-squad2 | 125 M | 512 | MIT | Mejor F1 en SQuAD 2.0, incluye preguntas sin respuesta |

No se dispone de datos comparativos propios en la informacion proporcionada; la comparativa se basa en caracteristicas conocidas de los modelos citados.

## Limitaciones y advertencias

- Uso educativo y de investigacion: el autor indica explicitamente que no esta validado para produccion.
- Riesgo de alucinacion: aunque es extractivo (no genera texto nuevo), puede devolver spans incorrectos o sin sentido si la respuesta no esta en el pasaje.
- Sesgos: hereda los sesgos de DistilBERT y del dataset SQuAD, que esta sesgado hacia textos de Wikipedia en ingles.
- Cobertura limitada al ingles: no se ha evaluado en otros idiomas, dialectos ni dominios fuera de SQuAD.
- Contexto restringido: no se documenta la longitud de contexto efectiva; los modelos DistilBERT base suelen limitarse a 512 tokens, lo que excluye pasajes largos.
- Restricciones de licencia: CC BY-SA 4.0 obliga a preservar creditos y a compartir derivados bajo la misma licencia; puede resultar incompatible con usos comerciales cerrados.
- No es un chatbot: no debe emplearse en conversaciones multi-turno ni como generador de texto.
- Prohibicion explicita del autor: no usar predicciones aisladas para decisiones de alto impacto o punitivas.
- Estado del repositorio: 0 descargas y 0 likes; ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AL-mozahem/NLP-06-English-QA-Finetuned
- Modelo base: https://huggingface.co/distilbert/distilbert-base-cased-distilled-squad
- Dataset SQuAD: https://huggingface.co/datasets/rajpurkar/squad
- Dataset preparado por el autor: https://huggingface.co/datasets/AL-mozahem/NLP-06-English-QA-Data
