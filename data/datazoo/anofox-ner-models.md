# datazoo/anofox-ner-models

## Resumen

Anofox NER models es una coleccion de modelos de reconocimiento de entidades nombradas (NER) empaquetados por datazoo para su uso dentro de la herramienta anofox-tabular. No se trata de un modelo unico entrenado por datazoo, sino de una agregacion de tres modelos de token-classification de terceros convertidos a formatos ONNX y GGML para facilitar su despliegue en entornos tabulares y de inferencia local. Los modelos originales proceden de Elastic (distilbert-base-cased-finetuned-conll03-english) y de Davlan (distilbert-base-multilingual-cased-ner-hrl y bert-base-multilingual-cased-ner-hrl).

La relevancia de este repositorio es practica: ofrece variantes de NER ligeras y multilingues en formatos optimizados para ejecucion sin dependencias de frameworks pesados. El modelo en ingles se basa en DistilBERT afinado sobre CoNLL-03, mientras que las variantes multilingues se basan en DistilBERT y BERT base multilingues afinados sobre el dataset NER-HRL, que cubre varias lenguas. El tamano del repositorio es de 0,4 GB, coherente con tres modelos base de tipo BERT/DistilBERT en varios formatos.

No se dispone de informacion sobre el proceso de conversion, los parametros exactos ni los resultados de evaluacion en la model card proporcionada. La ficha se limita a lo que consta en la informacion disponible y marca como no disponible todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base y DistilBERT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen formatos ONNX y GGML) |
| Idiomas soportados | ingles (distilbert-en) y multilingue (distilbert-multi, bert-multi); lista concreta no disponible |
| Licencia | per-model-license (Apache-2.0 para distilbert-en; AFL-3.0 para distilbert-multi y bert-multi) |
| Formato de pesos | ONNX y GGML |

## Arquitectura y entrenamiento

Los tres modelos son encoders transformer de tipo BERT orientados a token-classification. distilbert-en deriva de distilbert-base-cased-finetuned-conll03-english, un DistilBERT en minusculas con casing afinado sobre CoNLL-03 en ingles. distilbert-multi y bert-multi derivan de los modelos NER-HRL de Davlan, basados respectivamente en DistilBERT y BERT base multilingues con casing, afinados sobre un dataset multilingue de entidades nombradas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO; estos modelos son afinamientos supervisados de token-classification, no modelos generativos.

La aportacion de datazoo es la conversion a formatos ONNX y GGML para su integracion en anofox-tabular. No se documentan innovaciones arquitectonicas propias ni cambios en el entrenamiento. Los creditos y licencias de los autores originales se mantienen segun la model card.

## Capacidades

- Reconocimiento de entidades nombradas (NER) sobre texto: identificacion de personas, organizaciones, localizaciones y otras categorias segun el dataset de origen.
- Token-classification a nivel de token, adecuada para extraccion estructurada de entidades.
- Variante en ingles (distilbert-en) y variantes multilingues (distilbert-multi, bert-multi).
- Ejecucion en formatos ONNX y GGML, pensada para inferencia local y pipelines ligeros.
- No es un modelo generativo: no soporta generacion de texto, razonamiento, codigo ni matematicas.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documentan capacidades especiales como vision, audio o modo de razonamiento.

## Casos de uso

- Extraccion de entidades en pipelines de datos tabulares: integrado en anofox-tabular para enriquecer columnas de texto libre con etiquetas de entidades (personas, organizaciones, lugares) antes de analisis posteriores.
- Anonimizacion y seudonimizacion de datos personales: deteccion de nombres y localizaciones en textos para su enmascaramiento previo a almacenamiento o comparticion, usando la variante en ingles o la multilingue segun el corpus.
- Procesamiento de documentos multilingues: la variante bert-multi permite extraer entidades en corpus con varias lenguas sin desplegar un modelo por idioma.
- Indexacion y busqueda semantica: extraccion de entidades para construir indices o filtros estructurados sobre grandes volumenes de texto.
- Preprocesado para analitica de opiniones o noticias: identificacion de organizaciones y personas mencionadas para agregacion y estudio de tendencias.
- Despliegue en entornos con recursos limitados: los formatos ONNX y GGML permiten ejecutar la inferencia en CPU o en hardware modesto alli donde no se dispone de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de modelos BERT base y DistilBERT, el consumo es moderado, pero no se aportan cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; los formatos GGML y ONNX sugieren viabilidad en CPU y en GPUs modestas, pero no se documenta.
- Opciones de despliegue: formatos ONNX y GGML; el resto de runtimes (vLLM, llama.cpp, Ollama, TGI) no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anofox NER (distilbert-en) | no disponible (DistilBERT) | no disponible | NER en ingles | Apache-2.0 | ONNX, GGML |
| anofox NER (distilbert-multi) | no disponible (DistilBERT) | no disponible | NER multilingue | AFL-3.0 | ONNX, GGML |
| anofox NER (bert-multi) | no disponible (BERT base) | no disponible | NER multilingue | AFL-3.0 | ONNX, GGML |
| elastic/distilbert-base-cased-finetuned-conll03-english | no disponible (DistilBERT) | no disponible | NER en ingles | Apache-2.0 | pesos originales |
| Davlan/bert-base-multilingual-cased-ner-hrl | no disponible (BERT base) | no disponible | NER multilingue | AFL-3.0 | pesos originales |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- La licencia es "per-model-license": cada modelo tiene su propia licencia (Apache-2.0 para distilbert-en, AFL-3.0 para las variantes multilingues). Es necesario revisar cada una antes de uso comercial.
- No es un modelo generativo; no debe emplearse para tareas de generacion, razonamiento o codigo.
- Las categorias de entidades dependen del dataset de origen (CoNLL-03 o NER-HRL) y no cubren necesariamente dominios especializados.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existen errores de clasificacion y falsos positivos/negativos propios de los modelos NER.
- No se documentan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- La lista concreta de idiomas soportados por las variantes multilingues no se detalla.
- No se documenta el proceso de conversion a ONNX/GGML ni posibles perdidas de precision derivadas de la cuantizacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/datazoo/anofox-ner-models
- Licencia del repositorio: https://huggingface.co/datazoo/anofox-ner-models/blob/main/README.md
- Modelo original distilbert-en: https://huggingface.co/elastic/distilbert-base-cased-finetuned-conll03-english
- Modelo original distilbert-multi: https://huggingface.co/Davlan/distilbert-base-multilingual-cased-ner-hrl
- Modelo original bert-multi: https://huggingface.co/Davlan/bert-base-multilingual-cased-ner-hrl
