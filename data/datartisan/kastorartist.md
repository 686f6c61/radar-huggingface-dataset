# Datartisan/KastorArtist

## Resumen

KastorArtist es un modelo de extraccion de relaciones basado en BART-base, desarrollado por Datartisan dentro del proyecto Kastor. Su tarea es convertir el texto de un resumen de Wikipedia sobre una entidad `dbo:Artist` de DBpedia en un grafo RDF de una sola linea en sintaxis Turtle Light, restringido a las propiedades definidas en la forma SHACL `ArtistShapeTXT2KG_clean.ttl`. Es, por tanto, un modelo de text2text-generation especializado en construccion de grafos de conocimiento, no un modelo conversacional.

El modelo parte de `facebook/bart-base` (aproximadamente 139,5 millones de parametros) y se ha afinado sobre pares de abstracts de Wikipedia y hechos de DBpedia. La entrada es el identificador DBpedia de la entidad, seguido de ` : ` y el texto; la salida es un grafo Turtle con propiedades como `a:Artist`, `:birthDate` o `:deathDate`. La version publicada corresponde al fold 0 de una validacion cruzada de diez folds, y las puntuaciones que el autor reporta para Kastor en esta clase son medias de los diez modelos, no de este fold concreto.

Su relevancia es acotada pero clara: cubre un nicho muy especifico (poblado de grafos de conocimiento a partir de texto enciclopedico en ingles) con una licencia permisiva CC-BY-2.0 y un formato de pesos estandar de `transformers`, lo que facilita su integracion en pipelines de extraccion de informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder, seq2seq) |
| Parametros totales | 139.472.219 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de entrada (segun el ejemplo de uso); salida generada con `max_length=256` |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-2.0 |
| Formato de pesos | safetensors, mas checkpoint original `last.ckpt` de PyTorch Lightning |

## Arquitectura y entrenamiento

KastorArtist es un BART-base estandar, es decir, un transformer encoder-decoder con atencion bidireccional en el encoder y autorregresiva en el decoder, adaptado a una tarea de generacion condicionada: dado un identificador de entidad y un texto descriptivo, genera una secuencia que representa un grafo RDF. El tokenizador es el de BART, extendido con los tokens adicionales empleados durante el entrenamiento (necesarios para representar prefijos, propiedades y URIs del grafo).

El entrenamiento se realizo sobre abstracts de Wikipedia emparejados con hechos de DBpedia, y la salida esta restringida a las propiedades de la forma SHACL `ArtistShapeTXT2KG_clean.ttl`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo seq2seq de extraccion, lo habitual seria un ajuste supervisado, pero no se confirma. El modelo publicado es el fold 0 de una validacion cruzada de diez folds, lo que implica que los pesos corresponden a una particion concreta del conjunto de datos.

## Capacidades

- Extraccion de relaciones: genera un grafo RDF en Turtle Light a partir de texto descriptivo en ingles sobre una entidad de tipo artista.
- Poblado de grafos de conocimiento: produce tripletas con propiedades como tipo (`a:Artist`), fecha de nacimiento (`:birthDate`) y fecha de fallecimiento (`:deathDate`), segun la forma SHACL definida.
- Generacion condicionada por identificador: la entrada incluye el identificador DBpedia de la entidad, lo que ancla la generacion al recurso correcto.
- Salida estructurada de una sola linea, adecuada para su insercion directa en un almacen RDF o su validacion contra SHACL.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles; no se documentan otros idiomas.

## Casos de uso

- Poblado automatico de grafos de conocimiento: dado un abstract de Wikipedia de un artista, el modelo genera las tripletas RDF que pueden insertarse en un triple store (por ejemplo, un endpoint SPARQL) tras validarlas contra la forma SHACL.
- Enriquecimiento de datos de DBpedia: el modelo puede usarse para proponer hechos ausentes en la base de datos a partir de texto enciclopedico, con una revision posterior para confirmar que las URIs generadas existen.
- Validacion de calidad de articulos: comparar los hechos extraidos del texto con los ya presentes en el grafo permite detectar discrepancias o datos desactualizados en articulos de Wikipedia.
- Pipelines de extraccion de informacion en lote: al ser un modelo de 139 millones de parametros y contexto de 1024 tokens, puede procesarse un corpus de abstracts en GPU de gama media con un throughput razonable.
- Integracion en sistemas de recuperacion aumentada: los grafos generados pueden alimentar indices de conocimiento estructurado que complementen la busqueda semantica sobre documentos.
- Prototipado de tareas text2graph: sirve como referencia para evaluar la viabilidad de un enfoque seq2seq frente a extractores basados en reglas o en modelos de lenguaje grandes en dominios acotados.
- Investigacion en extraccion de relaciones: el modelo y su forma SHACL asociada constituyen un banco de pruebas reproducible para comparar metodos de extraccion sobre la clase `dbo:Artist`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones reportadas para Kastor en esta clase son medias de los diez folds de la validacion cruzada, no de este modelo individual, pero no incluye cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 para los pesos (139,5 millones de parametros), mas el espacio de activaciones y la cache del decoder; en la practica, menos de 2 GB en fp32 y alrededor de 1 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe con holgura en RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para cargas por lotes pequenas.
- Opciones de despliegue: `transformers` con `BartForConditionalGeneration` (formato nativo documentado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no es directamente desplegable en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KastorArtist | 139,5 M | 1024 tokens de entrada | Extraccion de RDF sobre `dbo:Artist` (seq2seq) | CC-BY-2.0 | Hugging Face |
| facebook/bart-base | 139 M | 1024 tokens | Generacion de texto general (modelo base) | MIT | Hugging Face |
| Modelos de extraccion de relaciones basados en LLM (p. ej. familias de 7B) | miles de millones | 4K-128K | Extraccion de relaciones generica | variable | variable |

La comparativa con modelos de la misma categoria es limitada: no se dispone en la informacion proporcionada de otros modelos especializados en text2graph con forma SHACL para `dbo:Artist`. Frente a `facebook/bart-base`, KastorArtist anade el ajuste especifico y el tokenizador extendido, a costa de perder generalidad. Frente a LLM de mayor tamano, ofrece un coste de inferencia mucho menor y una salida restringida a un esquema, pero sin capacidad de abstenerse ni de razonar fuera de ese esquema.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con abstracts de Wikipedia y hechos de DBpedia, por lo que hereda los sesgos de cobertura y sesgo de fuente de esas bases de datos; los artistas poco representados en Wikipedia estaran peor cubiertos.
- Riesgo de alucinacion: la model card advierte explicitamente de que el modelo siempre devuelve un grafo y no se abstiene cuando el texto no menciona ninguna de las propiedades de la forma; puede inventar hechos.
- URIs no verificadas: las entidades generadas no tienen garantizado que existan en DBpedia, por lo que requieren validacion antes de su insercion en un grafo de produccion.
- Limitaciones de contexto e idioma: contexto de 1024 tokens de entrada (los textos mas largos se truncan) y soporte unicamente de ingles.
- Restricciones de licencia: CC-BY-2.0 permite uso comercial con atribucion; es necesario cumplir los terminos de atribucion de la licencia.
- Caveat de produccion: el modelo publicado es el fold 0 de una validacion de diez folds, por lo que su rendimiento individual puede diferir de las medias reportadas para el conjunto de folds; conviene evaluarlo en el dominio concreto antes de desplegarlo.
- Ambito muy restringido: solo cubre la clase `dbo:Artist` y las propiedades de una forma SHACL concreta; no es un extractor de relaciones generico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Datartisan/KastorArtist
- Repositorio del proyecto Kastor: https://github.com/datalogism/Kastor
- Tutorial de uso de los modelos Kastor: https://github.com/datalogism/Kastor/blob/main/doc/UseKastorsModelsInTheWild.md
- Forma SHACL `ArtistShapeTXT2KG_clean.ttl`: https://github.com/datalogism/Kastor/tree/main/shapes/txt2kg
- Script de carga de modelos: https://github.com/datalogism/Kastor/blob/main/hugging_face_models/load_kastor_models.py
- Modelo base: https://huggingface.co/facebook/bart-base
