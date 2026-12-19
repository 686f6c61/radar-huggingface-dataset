# Datartisan/KastorAirport

## Resumen

KastorAirport es un modelo de extraccion de relaciones (relation extraction) basado en BART-base y afinado por Datartisan para generar un grafo RDF de una unica entidad `dbo:Airport` a partir del texto que la describe, tipicamente un resumen de Wikipedia. El modelo recibe como entrada el identificador DBpedia de la entidad seguido de dos puntos y el texto, y devuelve un grafo Turtle Light de una sola linea con las propiedades definidas en la forma SHACL `AirportShapeTXT2KG_clean.ttl` del proyecto Kastor.

Se trata de un modelo especializado de 139.472.219 parametros (BART-base, encoder-decoder) con una ventana de contexto de 1024 tokens en la entrada y hasta 256 tokens en la salida. Su relevancia radica en que aborda la tarea text-to-knowledge-graph de forma directa: en lugar de un pipeline clasico de NER y linking, un unico modelo seq2seq produce tripletas RDF listas para integrar en un grafo de conocimiento.

La version publicada corresponde al fold 0 de una validacion cruzada de diez folds; las metricas publicadas por el proyecto Kastor para esta clase son promedios de los diez modelos, no de este checkpoint individual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART-base (transformer encoder-decoder, seq2seq) |
| Parametros totales | 139.472.219 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de entrada; 256 tokens de salida (max_length de generacion en el ejemplo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y checkpoint PyTorch Lightning) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-2.0 |
| Formato de pesos | safetensors (transformers), model.ckpt (PyTorch Lightning) |

## Arquitectura y entrenamiento

KastorAirport parte de `facebook/bart-base`, un transformer encoder-decoder con atencion completa bidireccional en el encoder y autorregresiva en el decoder, y lo afina para la tarea de text-to-KG. El tokenizador es el de BART extendido con tokens adicionales empleados durante el entrenamiento, necesarios para representar identificadores de entidad y elementos de la sintaxis Turtle.

El entrenamiento se realizo sobre resumenes de Wikipedia emparejados con hechos de DBpedia, de modo que el modelo aprende a mapear texto libre a tripletas RDF restringidas al esquema de la forma SHACL `AirportShapeTXT2KG_clean.ttl`. La salida es un grafo Turtle Light de una linea. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO. El checkpoint publicado es el fold 0 de una validacion cruzada de diez folds.

## Capacidades

- Generacion de grafos RDF (Turtle Light) de una linea a partir de texto descriptivo en ingles.
- Extraccion de propiedades de una entidad `dbo:Airport` segun la forma SHACL del proyecto Kastor.
- Generacion condicionada por el identificador DBpedia de la entidad, que se concatena al texto de entrada con el separador ` : `.
- Decodificacion con busqueda por haz (beam search): el ejemplo de uso emplea `num_beams=3`, `length_penalty=0.0` y `early_stopping=False`.
- Capacidad multilingue: no disponible; el modelo esta entrenado y etiquetado solo para ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Poblacion de grafos de conocimiento sobre aeropuertos: dado el resumen de Wikipedia de un aeropuerto, el modelo genera directamente tripletas RDF (por ejemplo, el identificador ICAO) que pueden cargarse en un triple store compatible con RDF/Turtle.
- Enriquecimiento de DBpedia: el modelo produce propiedades alineadas con el esquema de la forma SHACL de Kastor, lo que permite completar fichas de entidades `dbo:Airport` a partir de texto no estructurado.
- Validacion de datos contra SHACL: al generar grafos restringidos al esquema, la salida puede validarse directamente con un validador SHACL para detectar propiedades ausentes o mal formadas antes de su publicacion.
- Procesamiento por lotes de articulos de Wikipedia: con 1024 tokens de contexto de entrada, el modelo puede procesar resumenes completos de aeropuertos en un pipeline batch para construir un grafo tematico de aviacion.
- Integracion en pipelines de extraccion de informacion: al ser un modelo de transformers con safetensors, puede servirse con las herramientas habituales de Hugging Face y encadenarse con etapas de limpieza de tokens especiales (`clean_decoded` en el repositorio Kastor).
- Prototipado de sistemas text-to-KG: el proyecto Kastor publica codigo, formas SHACL y un tutorial de uso, lo que permite evaluar el enfoque en dominios distintos antes de entrenar modelos propios.
- Extraccion de identificadores de aeropuertos: el ejemplo de la model card muestra la extraccion del codigo ICAO (`"KLAX"`) a partir del texto, util para tareas de normalizacion de entidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones reportadas para Kastor en esta clase son promedios sobre los diez modelos de la validacion cruzada, no las de este checkpoint individual (fold 0), pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 139,5 millones de parametros, los pesos en precision completa (fp32) ocupan aproximadamente 0,56 GB y en fp16 aproximadamente 0,28 GB, a lo que hay que sumar el coste de activaciones y del cache de atencion para 1024 tokens de entrada.
- GPU recomendadas: no disponible; por tamano, el modelo es ejecutable en GPU de consumo.
- Cabe en GPU de consumo: si, por su tamano (BART-base); no se especifican modelos concretos en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada en el Hub); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de KastorAirport ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa. Como referencia estructural, el modelo se basa en `facebook/bart-base` (misma arquitectura y numero de parametros) y esta especializado en extraccion de relaciones text-to-KG para la clase `dbo:Airport`.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KastorAirport | 139.472.219 | 1024 entrada / 256 salida | Text-to-KG (RDF/Turtle) para `dbo:Airport` | cc-by-2.0 | Hugging Face |
| facebook/bart-base | no disponible en la informacion | no disponible en la informacion | Modelo base seq2seq | no disponible en la informacion | Hugging Face |
| Alternativas de extraccion de relaciones | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo siempre devuelve un grafo: no se abstiene cuando el texto no menciona ninguna de las propiedades de la forma SHACL, lo que puede producir tripletas no respaldadas por el texto.
- Los URI de entidad generados no tienen garantia de existir en DBpedia.
- Entrenado exclusivamente en ingles; no hay soporte multilingue declarado.
- Entrenado solo con resumenes de Wikipedia emparejados con hechos de DBpedia, por lo que puede degradarse con textos de otro dominio o registro.
- Es el fold 0 de una validacion cruzada de diez folds; su rendimiento individual puede diferir de las metricas promedio publicadas por el proyecto.
- La salida requiere postprocesado para eliminar tokens especiales y espacios anadidos por el tokenizador (funcion `clean_decoded` del repositorio Kastor).
- Riesgo de alucinacion en identificadores y valores generados; se recomienda validacion SHACL y verificacion contra fuentes antes de usar la salida en produccion.
- Licencia cc-by-2.0: permite uso comercial con atribucion; revisar las condiciones de atribucion antes de su despliegue.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Datartisan/KastorAirport
- Repositorio Kastor (codigo, formas y tutorial): https://github.com/datalogism/Kastor
- Tutorial de uso de los modelos Kastor: https://github.com/datalogism/Kastor/blob/main/doc/UseKastorsModelsInTheWild.md
- Forma SHACL `AirportShapeTXT2KG_clean.ttl`: https://github.com/datalogism/Kastor/tree/main/shapes/txt2kg
- Script de carga y limpieza de salida: https://github.com/datalogism/Kastor/blob/main/hugging_face_models/load_kastor_models.py
- Modelo base: https://huggingface.co/facebook/bart-base
