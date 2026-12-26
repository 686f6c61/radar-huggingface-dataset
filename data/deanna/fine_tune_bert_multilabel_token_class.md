# Deanna/fine_tune_bert_multilabel_token_class

## Resumen

`Deanna/fine_tune_bert_multilabel_token_class` es un modelo BERT afinado para una tarea de etiquetado de tokens multi-etiqueta orientada a la deteccion de atributos personales y demograficos (edad, pais, fecha de nacimiento, etnia, genero, ubicacion, informacion medica, salud mental, nombre, apariencia fisica, religion, sexualidad, entre otros). Lo publica el usuario Deanna en Hugging Face y deriva de `google-bert/bert-base-cased`, el BERT base en ingles con distincion de mayusculas y minusculas de 110 millones de parametros. El modelo se ha entrenado con la libreria `transformers` y el `Trainer`, segun los metadatos del Hub.

El problema que aborda es la extraccion estructurada de entidades sensibles en texto, con etiquetas en formato BIO (prefijos `B-` e `I-`) y prediccion multi-etiqueta por token. Su relevancia practica radica en que permite construir pipelines de moderacion, analisis de sesgos o anonimizacion de datos personales, aunque el modelo se encuentra en una fase muy temprana: el repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha.

La model card esta generada automaticamente y apenas incluye descripcion, usos previstos o composicion de los datos de entrenamiento: la seccion de dataset aparece como `None` y el autor no ha completado las secciones de descripcion, usos previstos ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, base-cased) |
| Parametros totales | 107.749.671 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT base-cased: 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-cased`, un transformer encoder bidireccional de 12 capas de atencion, 768 dimensiones ocultas y 12 cabezas de atencion, con unos 110 millones de parametros. Sobre esa base se ha añadido una cabeza de clasificacion de tokens multi-etiqueta, dado que cada token puede recibir simultaneamente etiquetas `B-` e `I-` de varias categorias. El entrenamiento se realizo con el `Trainer` de `transformers` y un dataset que la model card no identifica (aparece como `None`).

Los hiperparametros declarados son: learning rate 2e-05, batch size de entrenamiento y evaluacion de 16, semilla 42, optimizador `ADAMW_TORCH_FUSED` con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal y 50 epocas. La perdida de evaluacion final reportada es 0,0120. No se especifican datos sobre tecnicas de RLHF, DPO ni decodificacion especulativa; tampoco se detalla el volumen de tokens ni la composicion del dataset.

## Capacidades

- Etiquetado de tokens multi-etiqueta en formato BIO sobre atributos personales (edad, pais, fecha de nacimiento, etnia, familia, genero, ubicacion, informacion medica, salud mental, nombre, apariencia fisica, relacion, religion y sexualidad).
- Prediccion simultanea de varias etiquetas por token, no restringida a una clase exclusiva.
- Extraccion de entidades sensibles para tareas de moderacion, analisis de sesgos y anonimizacion.
- Generacion de texto: no disponible (el modelo es un clasificador de tokens, no un modelo generativo).
- Razonamiento, matematicas y codigo: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo base es en ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Anonimizacion de datos personales: el modelo permite detectar nombres, fechas de nacimiento o ubicaciones en documentos y sustituirlos por marcadores antes de almacenarlos o compartirlos con terceros, gracias a las etiquetas BIO especificas para cada atributo.
- Moderacion de contenido: en foros y chats, puede señalar menciones a religion, sexualidad o salud mental para revisar cumplimiento de politicas y seguridad de usuarios.
- Analisis de sesgos en corpus: en investigacion, permite cuantificar que colectivos aparecen mas representados en textos y detectar diferencias de tratamiento en medios o datasets.
- Revisión de registros clinicos: la etiqueta de informacion medica puede ayudar a localizar datos sensibles en historiales de texto antes de exportarlos.
- Construccion de datasets etiquetados: se puede utilizar como primer anotador en pipelines de datos para priorizar la revision humana de textos que contengan atributos sensibles.
- Deteccion de informacion de salud mental en redes sociales: sirve para estudios academicos sobre senales de riesgo en publicaciones, siempre acompañado de validacion humana.
- Investigacion sociolinguistica: el modelo permite medir la aparicion de atributos como etnia o genero en grandes corpus de texto si se valida su fiabilidad en el dominio.

## Benchmarks y rendimiento

El model-index oficial no incluye resultados (`results: []`). La model card añade metricas de evaluacion por etiqueta en el conjunto de validacion final:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,0120 |
| Macro F1 | 0,4890 |
| F1 B-age | 0,7846 |
| F1 I-age | 0,8571 |
| F1 B-country | 0,5385 |
| F1 I-country | 0,5682 |
| F1 B-dob | 0 |
| F1 I-dob | 0,7416 |
| F1 B-ethnicity | 0,6897 |
| F1 I-ethnicity | 0,7810 |
| F1 B-family | 0,6325 |
| F1 I-family | 0,5125 |
| F1 B-gender | 0,7990 |
| F1 I-gender | 0,8019 |
| F1 B-gender age | 0 |
| F1 I-gender age | 0,5882 |
| F1 B-location | 0,5833 |
| F1 I-location | 0,7241 |
| F1 B-medical information | 0,4565 |
| F1 I-medical information | 0,5504 |
| F1 B-mental health | 0,6316 |
| F1 I-mental health | 0,5653 |
| F1 B-name | 0,7381 |
| F1 I-name | 0,7780 |
| F1 B-physical appearance | 0,6667 |
| F1 I-physical appearance | 0,7143 |
| F1 B-relationship | 0,6129 |
| F1 I-relationship | 0,5148 |
| F1 B-religion | 0,5333 |
| F1 I-religion | 0,6207 |
| F1 B-sexuality | 0,7751 |
| F1 I-sexuality | 0,8225 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,4-0,5 GB en precision completa (107,7 millones de parametros en float32) y aproximadamente 0,2-0,3 GB en fp16; no se proporcionan datos oficiales de cuantizacion, pero al ser un BERT base es compatible con cuantizacion a 8 bits.
- GPU recomendadas: cualquier GPU moderna de consumo; con 4 GB de VRAM ya es suficiente para inferencia en precision completa.
- Cabe en tarjetas de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, y tambien en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline de token classification) es la via natural; tambien son compatibles vLLM, TGI y Ollama mediante conversiones a sus formatos; llama.cpp requiere conversion a GGUF.
- Latencia y throughput estimados: no disponibles; no se publican mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deanna/fine_tune_bert_multilabel_token_class | 107,7 M | no disponible | Token classification multi-etiqueta (atributos personales) | Apache 2.0 | Hugging Face (0 descargas) |
| google-bert/bert-base-cased | ~110 M | 512 | Modelo base general | Apache 2.0 | Hugging Face |
| dslim/bert-base-NER | ~110 M | 512 | NER (PERSON, ORG, LOC, MISC) | MIT | Hugging Face |
| Jean-Baptiste/roberta-large-ner-english | ~355 M | 512 | NER | MIT | Hugging Face |

El modelo aqui descrito se diferencia de los NER generalistas por su esquema de etiquetas ampliado a atributos sensibles (genero, etnia, religion, salud mental, sexualidad). No se han encontrado modelos exactamente comparables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo procede de `bert-base-cased`, entrenado en ingles y con los sesgos del corpus original; no se documenta ninguna mitigacion.
- Riesgo de alucinacion: no es un modelo generativo, pero puede producir falsos positivos al etiquetar atributos sensibles, especialmente con categorias poco frecuentes (F1 B-dob y F1 B-gender age son 0, y varias etiquetas quedan por debajo de 0,55).
- Limitaciones de contexto e idioma: el contexto de BERT base es de 512 tokens (no confirmado en la model card); el modelo base es en ingles y no se declaran idiomas soportados.
- La model card esta generada automaticamente, sin descripcion de dataset, usos previstos ni limitaciones redactadas por el autor.
- El modelo esta en fase temprana (0 descargas y 0 likes) y no presenta resultados en el model-index; su uso en produccion requiere validacion propia.
- Uso comercial: permitido bajo licencia Apache 2.0, sin restricciones adicionales declaradas.
- Las etiquetas sobre informacion medica o de salud mental pueden ser especialmente sensibles; conviene revisar cumplimiento normativo antes de desplegarlo sobre datos reales.

## Enlaces

- Hugging Face: https://huggingface.co/Deanna/fine_tune_bert_multilabel_token_class
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Repositorio de transformers: https://github.com/huggingface/transformers
