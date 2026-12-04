# Aaqib099/ner-distilbert-conll2003

## Resumen

El modelo `Aaqib099/ner-distilbert-conll2003` es un ajuste fino de DistilBERT sobre el corpus CoNLL-2003 para la tarea de reconocimiento de entidades nombradas (NER) en ingles. Lo publica Aaqib Ali, estudiante de la Universidad de Gwadar, como trabajo academico de fin de grado, y esta disponible en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo encoder-only de 66,4 millones de parametros, derivado de `distilbert-base-uncased` mediante destilacion de conocimiento de BERT-base.

El modelo resuelve la extraccion de entidades de cuatro categorias clasicas (persona, organizacion, localizacion y miscelanea) en texto en ingles, con etiquetado BIO y formato de salida compatible con la pipeline `token-classification` de Transformers. Su interes practico reside en que ofrece un F1 de 0,9357 en validacion con un coste computacional muy bajo (0,3 GB de pesos), lo que lo hace apto para despliegue en CPU o GPUs de consumo.

Es relevante ahora como alternativa ligera a modelos NER de mayor tamano para tareas de extraccion de informacion en produccion, aunque su alcance queda limitado a ingles y al dominio periodistico de CoNLL-2003. La model card no documenta detalles de entrenamiento mas alla de los resultados de validacion en la epoca 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, 6 capas, 12 cabezas de atencion, 768 dimensiones ocultas) |
| Parametros totales | 66.369.801 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de DistilBERT; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DistilBERT es un transformer encoder-only de 6 capas obtenido por destilacion de BERT-base (12 capas) siguiendo el trabajo de Sanh et al. (2019). Conserva el vocabulario WordPiece de BERT-base-uncased (30.522 tokens) y la misma dimension oculta de 768, pero reduce el numero de capas a la mitad y elimina los embeddings de tipo de segmento. Sobre esta base, el autor anade una cabeza de clasificacion token a token para el esquema BIO de CoNLL-2003, con las etiquetas O, B-PER, I-PER, B-ORG, I-ORG, B-LOC, I-LOC, B-MISC e I-MISC.

El ajuste fino se realizo sobre el split de entrenamiento del dataset `lhoestq/conll2003` (version alojada en Hugging Face del corpus CoNLL-2003), que contiene aproximadamente 14.000 oraciones de noticias en ingles con anotaciones de entidades. La model card unicamente reporta metricas de validacion en la epoca 3 (F1 0,9357, precision 0,9309, recall 0,9406, exactitud de token 0,9874, perdida 0,0497), sin especificar hiperparametros, numero total de epocas, tasa de aprendizaje ni si se aplicaron tecnicas de regularizacion o early stopping. No se documenta el uso de RLHF, DPO ni ningun otro ajuste por preferencias, algo esperable en un modelo discriminativo de etiquetado.

No se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, atencion flash, etc.). El modelo es un ajuste fino convencional con `Trainer` de Hugging Face, a juzgar por el formato de los resultados y la ausencia de detalles alternativos.

## Capacidades

- Reconocimiento de entidades nombradas en ingles con cuatro tipos: persona (PER), organizacion (ORG), localizacion (LOC) y miscelanea (MISC).
- Etiquetado a nivel de token con esquema BIO, agregable a entidades completas mediante `aggregation_strategy="simple"` en la pipeline de Transformers.
- Procesamiento de secuencias de hasta 512 tokens (limite de la arquitectura base).
- Inferencia rapida en CPU y GPU de gama baja gracias a sus 66 millones de parametros.
- No soporta tool calling ni function calling: es un modelo discriminativo, no generativo.
- No soporta razonamiento multi-paso ni modo de pensamiento (thinking).
- No tiene capacidades multimodales (vision, audio) ni generacion de texto libre.
- Capacidad multilingue limitada al ingles; el vocabulario uncased y el entrenamiento en CoNLL-2003 restringen su uso fuera de ese idioma.

## Casos de uso

- Extraccion de entidades en articulos periodisticos en ingles: el modelo se entrena sobre CoNLL-2003, que proviene de noticias de Reuters, por lo que su rendimiento es maximo en ese dominio. Se usaria en pipelines de enriquecimiento de contenido editorial para poblar bases de datos de personas, organizaciones y lugares citados.
- Anonimizacion y pseudonimizacion de documentos: dado un texto en ingles con datos personales, el modelo detecta entidades PER y permite sustituirlas por marcadores antes de almacenar o compartir el texto, cumpliendo requisitos de privacidad.
- Enriquecimiento de CRM y bases de contactos: a partir de correos o notas de reunion en ingles, se extraen nombres de empresas y personas para autocompletar fichas de cliente.
- Preprocesamiento para sistemas de busqueda y knowledge graphs: las entidades detectadas se usan como entidades de enlace (entity linking) hacia Wikidata o bases internas, mejorando la recuperacion de informacion.
- Moderacion y analisis de menciones de marca: se monitorizan conversaciones en ingles para detectar menciones de organizaciones competidoras o propias, con bajo coste de inferencia al poder ejecutarse en CPU.
- Etiquetado asistido en proyectos de anotacion: el modelo preanota grandes volumenes de texto en ingles que luego revisan anotadores humanos, reduciendo el coste del etiquetado manual.
- Clasificacion de tickets de soporte: se extraen organizaciones y localizaciones de tickets en ingles para enrutarlos al equipo o region adecuada.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las metricas de validacion en la epoca 3. No se aportan resultados en el split de test de CoNLL-2003 ni comparaciones con otros modelos.

| Metrica (validacion, epoca 3) | Valor |
|---|---|
| F1 | 0,9357 |
| Precision | 0,9309 |
| Recall | 0,9406 |
| Exactitud de token | 0,9874 |
| Perdida de validacion | 0,0497 |

No se han publicado resultados de benchmarks adicionales (test de CoNLL-2003, MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB (66,4 M de parametros x 4 bytes), mas activaciones y overhead del runtime. En fp16: aproximadamente 0,13 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; funciona bien en NVIDIA T4, RTX 3060, RTX 4090, A100 y H100, aunque el modelo esta sobredimensionado para estas ultimas.
- Cabe holgadamente en cualquier GPU de consumo, e incluso en CPU con latencias aceptables para lotes pequenos.
- Opciones de despliegue: pipeline de Transformers, `text-classification`/`token-classification` de Hugging Face, ONNX Runtime, TorchScript, Triton Inference Server. No hay pesos GGUF publicados, por lo que llama.cpp y Ollama requeririan conversion manual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en CPU (cientos de tokens por segundo) y muy alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 CoNLL-2003 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aaqib099/ner-distilbert-conll2003 | 66,4 M | 512 | no disponible (0,9357 en validacion) | Apache 2.0 | Hugging Face |
| dslim/bert-base-NER | 108 M | 512 | ~0,91 | MIT | Hugging Face |
| dslim/distilbert-NER | 66 M | 512 | ~0,90 | MIT | Hugging Face |
| Jean-Baptiste/roberta-large-ner-english | 355 M | 512 | ~0,95 | MIT | Hugging Face |

Las cifras de F1 de los modelos comparativos son aproximadas y provienen de sus respectivas model cards publicas; no se han verificado contra el test oficial de CoNLL-2003 en esta ficha. El modelo de Aaqib099 comparte arquitectura y tamano con `dslim/distilbert-NER`, por lo que la eleccion entre ambos dependera de la validacion real en el dominio de destino.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles y sobre el dominio periodistico de CoNLL-2003; el rendimiento puede degradarse en textos tecnicos, legales, conversacionales o de redes sociales.
- Solo reconoce cuatro tipos de entidad (PER, ORG, LOC, MISC); no cubre fechas, cantidades, productos, eventos ni otras categorias habituales en NER moderno.
- Riesgo de alucinacion de entidades: al ser un modelo discriminativo, puede etiquetar como entidad tokens que no lo son, especialmente en textos con ruido, abreviaturas o errores ortograficos.
- Sesgos heredados de DistilBERT-base-uncased y del corpus CoNLL-2003, que proviene de noticias de Reuters de finales de los anos 90; puede infrarrepresentar organizaciones y nombres no occidentales.
- La model card no documenta hiperparametros de entrenamiento, semilla, ni evaluacion en test, lo que dificulta reproducir los resultados y valorar la robustez real.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio concreto antes de desplegarlo en produccion.
- No hay pesos cuantizados publicados (GGUF, ONNX), por lo que el despliegue en entornos sin PyTorch requiere conversion manual.
- El limite de 512 tokens implica truncar documentos largos; para textos extensos habra que segmentar y agregar entidades entre fragmentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aaqib099/ner-distilbert-conll2003
- Dataset CoNLL-2003 en Hugging Face: https://huggingface.co/datasets/lhoestq/conll2003
- Modelo base DistilBERT: https://huggingface.co/distilbert-base-uncased
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Paper de CoNLL-2003 (Tjong Kim Sang y De Meulder, 2003): https://arxiv.org/abs/cs/0306050
- Documentacion de la pipeline token-classification: https://huggingface.co/docs/transformers/tasks/token_classification
