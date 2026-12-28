# Berhanu/AmhBERT

## Resumen

AmhBERT es un modelo de lenguaje BERT en amárico obtenido mediante preentrenamiento continuado (continual pretraining) sobre el modelo base Davlan/bert-base-multilingual-cased-finetuned-amharic. Lo desarrollan Berhanu Bogale Desta, Tesfa Tegegne Asfaw, Solomon Teferra Abate y Gebeyehu Belay Gebremeskel, en el marco de un proyecto financiado por el ICT4D Research Center del Bahir Dar Institute of Technology (Universidad de Bahir Dar). El objetivo es mejorar las representaciones contextuales del amárico para tareas de PLN en un idioma de bajos recursos, con especial enfasis en el ambito medico.

El modelo mantiene la arquitectura BERT-base (12 capas, representaciones de 768 dimensiones) y se ha seguido entrenando con el objetivo de modelado de lenguaje enmascarado (MLM) sobre un corpus adicional de 1.208.662 frases y 21,8 millones de palabras en amárico, escritas en alfabeto etiope. Los pesos publicados suman 177.974.523 parametros y el repositorio ocupa 0,7 GB en formato safetensors.

Su relevancia actual radica en que es una pieza encoders-only pequena y facil de afinar para aplicaciones clinicas y de extraccion de informacion en amárico, un idioma con escasa cobertura en modelos abiertos. La licencia declarada es CC-BY-4.0, aunque la propia model card recomienda verificar la compatibilidad con las licencias del modelo base y del corpus antes de redistribuir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder-only) |
| Parametros totales | 177.974.523 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia durante el preentrenamiento continuado); no se especifica la longitud maxima de posicion del modelo base |
| Tipos de cuantizacion | no disponible (no se documentan versiones cuantizadas; el repo publica pesos en safetensors) |
| Idiomas soportados | Amárico (codigo `am`), alfabeto etiope |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

AmhBERT es un transformer encoder-only de tipo BERT-base inicializado desde Davlan/bert-base-multilingual-cased-finetuned-amharic, un modelo derivado de mBERT con vocabulario adaptado al amárico. Sobre ese punto de partida se aplica preentrenamiento continuado con objetivo MLM (probabilidad de enmascarado 0,15). No se documentan innovaciones arquitectonicas adicionales ni tecnicas como decodificacion especulativa o atencion lineal.

La configuracion del entrenamiento continuado es: longitud maxima de secuencia 128, batch size 16, learning rate 5e-5, 5 epocas, optimizador AdamW con weight decay 0,01, split 90:10 de entrenamiento/validacion y semilla aleatoria 42. El corpus adicional se recopilo a traves de un proyecto Mega patrocinado por el ICT4D Research Center de la Universidad de Bahir Dar y reune material de webs de salud profesionales, publicaciones de Telegram, libros de ficcion y otros documentos en amárico, con tematicas medicas, religiosas, geograficas, historicas y de entretenimiento. El corpus completo suma 1.208.662 frases, 21.823.638 palabras y 103.088.628 caracteres (81.264.935 sin espacios), con una media de 18,06 palabras por frase.

Un caveat importante: la propia model card advierte de que la implementacion experimental inicial selecciono 2.000 registros de texto para el preentrenamiento continuado. Las estadisticas del corpus describen el material disponible, no necesariamente el subconjunto efectivamente usado en ese experimento. No se reporta si hubo RLHF o DPO, algo esperable en un modelo encoder-only de este tipo.

## Capacidades

- Generacion de representaciones contextuales de texto en amárico mediante BERT encoder-only.
- Prediccion de tokens enmascarados (pipeline `fill-mask`), con `[MASK]` y tokenizador propio.
- Base para ajuste fino (fine-tuning) en tareas discriminativas: clasificacion de texto, NER, extraccion de informacion.
- Base para ajuste fino con cabeza extractiva de question answering sobre datasets supervisados.
- Representaciones semanticas de texto para busqueda o similitud tras afinar o usar las salidas del encoder.
- Capacidad de modelado de lenguaje en dominio medico por la composicion del corpus (webs de salud profesionales).
- No soporta tool calling, agentes ni modos de razonamiento explicito por su naturaleza encoder-only.
- Multilingue: limitado a amárico segun los metadatos; no se documenta cobertura de otros idiomas.

## Casos de uso

- Question answering medico en amárico: tras afinar el encoder con una cabeza extractiva y un dataset supervisado de preguntas y respuestas clinicas, el modelo puede localizar el fragmento de respuesta en textos medicos; el preentrenamiento sobre webs de salud profesionales en amárico aporta vocabulario de dominio.
- Clasificacion de texto amárico: afinando una cabeza de clasificacion sobre las representaciones del encoder se pueden construir clasificadores de noticias, resenas o documentos administrativos en un idioma de bajos recursos donde pocos modelos abiertos existen.
- Reconocimiento de entidades nombradas (NER): util como backbone para etiquetar personas, organizaciones y lugares en amárico; el baseline del que parte reporta 60,89 de F1 en MasakhaNER frente a 0,00 de mBERT, lo que indica que el punto de partida ya contiene senal util para esta tarea.
- Extraccion de informacion clinica: afinando el modelo para detectar entidades y relaciones en informes o textos medicos en amárico recolectados de webs de salud y Telegram.
- Fill-mask asistido en edicion o autocompletado de texto amárico: el pipeline `fill-mask` permite sugerir tokens faltantes en frases, util en herramientas de correccion o asistencia de redaccion en amárico.
- Filtrado y moderacion de contenido en Telegram u otros canales: clasificacion previa o posterior al afinado sobre los materiales de Telegram incluidos en el corpus para detectar tematicas o contenidos concretos.
- Analisis de corpus historicos y geograficos: representaciones de texto para agrupar y explorar documentos historicos o geograficos en amárico mediante embeddings del encoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios para AmhBERT en la informacion disponible. La model card solo reproduce los resultados del modelo base del que parte, explicitamente identificados como no correspondientes a AmhBERT:

| Modelo | Tarea | Metrica | Valor |
|---|---|---:|---:|
| mBERT | MasakhaNER | F1 | 0,00 |
| Amharic BERT (baseline de Davlan) | MasakhaNER | F1 | 60,89 |
| AmhBERT | no disponible | no disponible | no disponible |

## Requisitos de hardware

- Parametros: 177.974.523, equivalentes a unos 0,7 GB en pesos FP32 (tamano de repo confirmado en 0,7 GB).
- VRAM estimada para inferencia: aproximadamente 0,7-1 GB en FP32; 0,35-0,9 GB si se convierte a FP16/BF16 con overhead de activaciones. Para fine-tuning con batch pequeno se recomienda al menos 6-8 GB de VRAM.
- GPU recomendadas: cabe ampliamente en GPUs de consumo media, como RTX 3060 12 GB, RTX 3090, RTX 4090. En GPUs de servidor como A100 o H100 queda sobredimensionado para su tamano, aunque es util para afinar con lotes grandes.
- Cabe en consumer GPU: si, incluso en GPUs con 4-8 GB de VRAM para inferencia; el cuello de botella es la longitud maxima de secuencia de 128 tokens, no la memoria.
- Opciones de despliegue: Hugging Face `transformers` (documentado en el repo), pipeline `fill-mask`, y despliegue compatible con endpoints. Al ser un BERT en safetensors, tambien puede servirse con frameworks de inferencia de encoders (Text Embeddings Inference, ONNX Runtime, etc.), aunque no se documentan recetas oficiales para estos.
- Latencia y throughput: no disponibles; no se ha publicado ninguna medicion.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| AmhBERT (Berhanu/AmhBERT) | BERT-base encoder-only | 177.974.523 | 128 (entrenamiento continuado) | Sin benchmarks propios publicados | cc-by-4.0 | Hugging Face |
| Davlan/bert-base-multilingual-cased-finetuned-amharic | BERT-base multilingue ajustado a amárico | ~177-178 M (no confirmado en la informacion disponible) | no disponible | MasakhaNER F1 = 60,89 | no disponible en la informacion proporcionada | Hugging Face |
| mBERT (bert-base-multilingual-cased) | BERT-base multilingue | ~178 M (no confirmado en la informacion disponible) | 512 (estandar mBERT, no disponible en la informacion proporcionada) | MasakhaNER F1 = 0,00 segun la model card | no disponible en la informacion proporcionada | Hugging Face |

Nota: mBERT y el baseline de Davlan se incluyen porque son los unicos modelos con datos citados en la model card. Las licencias y datos de contexto de esos modelos no estan documentados en la informacion disponible y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Es un modelo de representacion del lenguaje, no un sistema diagnostico ni de soporte a decisiones clinicas; la model card lo advierte explicitamente.
- No se han publicado evaluaciones independientes de AmhBERT: el rendimiento en tareas posteriores esta por establecerse.
- El preentrenamiento continuado experimental uso 2.000 registros de texto, mientras que el corpus completo tiene mas de 1,2 millones de frases; esto puede limitar la mejora efectiva sobre el modelo base.
- Longitud maxima de secuencia de 128 tokens durante el preentrenamiento continuado, lo que restringe el contexto en el que se ha visto entrenado el modelo y puede degradar el rendimiento en documentos largos.
- Cobertura linguistica limitada al amárico (alfabeto etiope); no se documenta soporte para otros idiomas.
- Riesgo de sesgos derivado de la composicion del corpus (webs de salud, Telegram, ficcion, textos religiosos e historicos) y de la falta de documentacion sobre filtrado o desduplicado.
- Licencia CC-BY-4.0 en el repositorio, pero la propia model card indica que la licencia debe confirmarse frente a las licencias del modelo base y del corpus antes de su publicacion o redistribucion.
- El modelo no incluye cabeza de QA; para preguntas y respuestas extractivas hay que afinarlo con un dataset supervisado.
- Descargas y likes nulos en el momento de la ficha (0/0), lo que indica ausencia de validacion por parte de la comunidad.
- No se documenta tokenizador con longitud maxima de posicion, ni pruebas de robustez frente a texto fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Berhanu/AmhBERT
- Dataset del corpus: https://huggingface.co/datasets/Berhanu/amharicorpus
- Modelo base: https://huggingface.co/Davlan/bert-base-multilingual-cased-finetuned-amharic
- Citacion (BibTeX en la model card): Desta, B. B., Asfaw, T. T., Abate, S. T., & Gebremeskel, G. B. (2026). AmhBERT: Continually Pretrained Amharic BERT. Hugging Face. https://huggingface.co/Berhanu/AmhBERT
