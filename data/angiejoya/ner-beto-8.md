# AngieJoya/NER-BETO-8

## Resumen

NER-BETO-8 es un modelo de reconocimiento de entidades nombradas (NER) publicado por AngieJoya en Hugging Face. Se trata de un modelo basado en arquitectura BERT, con 109.267.209 parametros, etiquetado con el pipeline `token-classification` y compatible con la libreria `transformers`. El nombre sugiere un fine-tuning sobre BETO, el modelo BERT entrenado en castellano, aunque la model card no lo confirma explicitamente.

El modelo resuelve la tarea de identificar y clasificar entidades nombradas en texto (personas, organizaciones, lugares, etc.), una tarea fundamental para extraccion de informacion, sistemas de busqueda semantica y procesamiento de documentos. Su relevancia actual es limitada: se trata de un modelo recien creado con 0 descargas y 0 likes, sin model card completada, lo que indica que es un experimento o un modelo en fase inicial de publicacion.

La informacion disponible es muy escasa. La model card es la plantilla automatica de Hugging Face sin rellenar, por lo que la mayoria de datos tecnicos (datos de entrenamiento, licencia, idiomas, metricas) no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 109.267.209 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tipico de BERT: 512 tokens, no confirmado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el nombre sugiere castellano via BETO, no confirmado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura BERT (Bidirectional Encoder Representations from Transformers), segun el tag `bert` y el pipeline `token-classification`. Con 109,3 millones de parametros, el tamano es consistente con un BERT-base (aproximadamente 110M de parametros), lo que sugiere una configuracion de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, aunque estos detalles no estan confirmados en la informacion proporcionada.

No hay informacion sobre los datos de entrenamiento, el numero de tokens utilizados, la composicion del dataset, ni si se aplicaron tecnicas de ajuste fino supervisado o preferencias. La model card indica que fue generada automaticamente y no contiene detalles del procedimiento de entrenamiento. El tag `arxiv:1910.09700` corresponde al paper de Lacoste et al. sobre el calculo de emisiones de carbono, no a un paper del modelo.

## Capacidades

- Reconocimiento de entidades nombradas (NER) mediante token classification.
- Clasificacion de tokens a nivel de secuencia, adecuada para tareas de etiquetado BIO/BILOU.
- Procesamiento de texto bidireccional gracias a la arquitectura BERT.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues confirmadas.
- No se dispone de informacion sobre modos especiales (thinking mode, vision, audio).

## Casos de uso

- Extraccion de entidades en documentos legales: el modelo puede etiquetar nombres de personas, organizaciones y ubicaciones en contratos y sentencias, facilitando la indexacion y busqueda posterior.
- Anonimizacion de datos personales: al identificar entidades como nombres o lugares, puede integrarse en pipelines de redaccion automatica para cumplir con normativas de proteccion de datos.
- Procesamiento de curriculos: extraccion de nombres, empresas, titulaciones y ubicaciones de CV en formato texto para alimentar bases de datos de candidatos.
- Analisis de noticias: deteccion de entidades en articulos periodisticos para construir grafos de conocimiento o sistemas de seguimiento de temas.
- Enriquecimiento de bases de datos: etiquetado automatico de registros textuales para normalizar y vincular entidades entre distintas fuentes.
- Preprocesamiento para sistemas RAG: identificacion de entidades en fragmentos de texto para mejorar la recuperacion y el filtrado en arquitecturas de generacion aumentada por recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en precision completa (fp32) para los pesos; en fp16 o int8 se reduce a unos 0,2-0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe en GPUs consumer como GTX 1650, RTX 3060 o superiores.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), y potencialmente ONNX Runtime o llama.cpp no aplica (no es un modelo generativo GGUF). Tambien compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NER-BETO-8 | 109,3M | no disponible | Token classification (NER) | no disponible | Hugging Face |
| BETO (base) | ~110M | 512 tokens | Modelo base castellano | MIT (segun fuentes publicas) | Hugging Face |
| BERT-base multilingual | ~110M | 512 tokens | Modelo base multilingue | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento para comparar. BETO y BERT-base multilingual son los referentes mas proximos por arquitectura y tamano, pero no se ha confirmado que NER-BETO-8 derive de ellos.

## Limitaciones y advertencias

- La model card esta sin completar: no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si riesgo de etiquetado incorrecto de entidades sin metricas de validacion.
- No se confirma el idioma de entrenamiento ni la cobertura linguistica; el nombre sugiere castellano pero no esta verificado.
- Licencia no disponible: no se puede garantizar el uso comercial sin consultar al autor.
- Modelo con 0 descargas y 0 likes: sin validacion por parte de la comunidad, no recomendado para produccion sin evaluacion propia.
- No hay informacion sobre la longitud de contexto real ni sobre el esquema de etiquetas utilizado.

## Enlaces

- Hugging Face: https://huggingface.co/AngieJoya/NER-BETO-8
- Paper de referencia del tag (emisiones de carbono, no del modelo): https://arxiv.org/abs/1910.09700
