# AL-mozahem/NLP-02-Arabic-NER-Finetuned

## Resumen

NLP-02-Arabic-NER-Finetuned es un modelo de reconocimiento de entidades nombradas (NER) en arabe, publicado por el usuario AL-mozahem en Hugging Face. Se trata de un ajuste fino de DistilBERT sobre el conjunto de datos arabic-iahlt-NER, orientado a identificar tres tipos de entidades: personas (PER), lugares (LOC) y organizaciones (ORG). El modelo tiene una finalidad declarada educativa y su pipeline es `token-classification`.

Con 134,7 millones de parametros y un tamano de repositorio de 0,5 GB, el modelo se distribuye en formato safetensors y esta etiquetado exclusivamente para el idioma arabe. En la evaluacion publicada por el autor alcanza un F1 de entidad de 0,711 sobre un conjunto de validacion de 480 ejemplos, tras 2 epocas de entrenamiento sobre 3.800 muestras de entrenamiento.

Su relevancia es limitada pero practica: cubre una tarea concreta (extraccion de entidades en arabe) con un modelo ligero de tipo encoder, adecuado para entornos con recursos computacionales modestos. No obstante, la ausencia de licencia explicita, el bajo numero de descargas y la procedencia del dataset en proceso de verificacion son factores a tener en cuenta antes de un uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder) |
| Parametros totales | 134.739.463 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT estandar: 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en DistilBERT, una version destilada de BERT con 6 capas de encoder y 134,7 millones de parametros. Esta arquitectura es adecuada para tareas de clasificacion de tokens como el NER, ya que procesa la secuencia de entrada y asigna una etiqueta a cada token. No se dispone de informacion sobre la configuracion exacta de capas, dimensiones ocultas ni cabezas de atencion en la informacion proporcionada, aunque corresponden a las del DistilBERT estandar.

El ajuste fino se realizo sobre el conjunto de datos `HebArabNlpProject/arabic-iahlt-NER`, con 3.800 muestras de entrenamiento, 480 de validacion y 480 de test. Se entrenaron 2 epocas, obteniendo una perdida de evaluacion de 0,132832 y un F1 de entidad de 0,711404. No se indica si hubo tecnicas adicionales como RLHF, DPO o aumentacion de datos. El propio autor senala que la procedencia y los permisos de redistribucion del dataset estan en proceso de verificacion.

## Capacidades

- Reconocimiento de entidades nombradas en arabe con las etiquetas PER (persona), LOC (lugar) y ORG (organizacion).
- Clasificacion de tokens a nivel de secuencia mediante el pipeline `token-classification` de transformers.
- Agregacion de entidades mediante `aggregation_strategy="simple"` para obtener spans completos.
- Procesamiento de texto en arabe exclusivamente; no se declara soporte multilingue.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.
- No se declara capacidad de generacion de texto; es un modelo discriminativo de etiquetado.

## Casos de uso

- Extraccion de entidades en articulos de prensa arabes: el modelo puede procesar textos periodisticos para identificar personas, lugares y organizaciones mencionadas, facilitando la indexacion y el analisis de contenido.
- Enriquecimiento de bases de datos documentales: aplicado a corpus arabes para poblar campos estructurados (autor, ubicacion, institucion) a partir de texto libre.
- Preprocesamiento para sistemas de busqueda y recuperacion: el etiquetado de entidades permite construir indices por entidad y mejorar la precision de consultas sobre documentos arabes.
- Analisis de redes de informacion: la deteccion de organizaciones y personas en informes o comunicados permite construir grafos de relaciones entre entidades.
- Moderacion y clasificacion de contenido: identificacion de entidades en comentarios o publicaciones para detectar menciones a organizaciones o personas relevantes en flujos de moderacion.
- Prototipado educativo y de investigacion: por su tamano reducido y su caracter educativo declarado, es adecuado para practicas de ajuste fino, evaluacion de NER y experimentos con modelos encoder en arabe.
- Extraccion de informacion en formularios o documentos administrativos arabes: deteccion de nombres de personas y organismos en campos de texto no estructurado.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados por el autor son los siguientes:

| Metrica | Valor |
|---|---|
| eval_loss | 0,132832 |
| eval_entity_f1 | 0,711404 |
| eval_runtime | 2,775 s |
| eval_samples_per_second | 172,972 |
| eval_steps_per_second | 21,621 |
| epocas | 2,0 |
| split train / validation / test | 3.800 / 480 / 480 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El F1 de entidad de 0,711 se obtuvo sobre el conjunto de validacion del propio dataset de ajuste, no sobre un benchmark externo independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,54 GB solo para pesos (134,7 M x 4 bytes), mas overhead de activaciones; en la practica, menos de 1 GB.
- En fp16: aproximadamente 0,27 GB para pesos, inferior a 1 GB con overhead.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) y en GPUs de gama baja; tambien puede ejecutarse en CPU para cargas moderadas.
- GPU recomendadas para produccion de alto throughput: A100, H100 o L4, aunque el modelo es lo suficientemente pequeno para no requerirlas.
- Opciones de despliegue: pipeline de transformers, vLLM (soporte limitado para encoder), TGI, o exportacion a ONNX; llama.cpp y Ollama no son aplicables por no ser un modelo generativo GGUF.
- Latencia y throughput: el autor reporta 172,972 muestras por segundo y 21,621 pasos por segundo en evaluacion, con un runtime total de 2,775 s sobre 480 muestras; estos datos corresponden al entorno de evaluacion del autor y no a un benchmark de produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AL-mozahem/NLP-02-Arabic-NER-Finetuned | 134,7 M | no disponible | 0,711 (validacion propia) | no disponible | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-ner | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| asafaya/bert-base-arabic (base para NER) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos verificados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas. Los modelos citados son referencias habituales de NER en arabe, pero sus metricas y licencias no estan confirmadas en esta ficha.

## Limitaciones y advertencias

- El autor advierte que el modelo puede omitir entidades o asignar etiquetas incorrectas, y que las puntuaciones de confianza no garantizan correccion.
- El F1 de 0,711 se calcula sobre el conjunto de validacion del propio dataset de ajuste; no hay evaluacion en dominios externos ni en benchmarks independientes.
- Solo soporta arabe; no se declara cobertura de dialectos, arabe moderno estandar frente a variantes regionales, ni texto mixto con latin.
- La licencia no esta especificada, lo que impide determinar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier despliegue productivo.
- El autor indica que la procedencia y los permisos de redistribucion del dataset estan en proceso de verificacion, lo que introduce incertidumbre sobre la base legal del modelo.
- El modelo tiene finalidad educativa declarada y un numero de descargas y likes de 0 en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.
- No se dispone de informacion sobre sesgos, comportamiento en entidades ambiguas, ni robustez frente a errores ortograficos o texto no vocalizado.
- Al ser un modelo encoder de clasificacion de tokens, no genera texto ni mantiene conversaciones; no debe emplearse en tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AL-mozahem/NLP-02-Arabic-NER-Finetuned
- Dataset preparado: https://huggingface.co/datasets/AL-mozahem/NLP-02-Arabic-NER-Data
- Dataset original: https://huggingface.co/datasets/HebArabNlpProject/arabic-iahlt-NER
