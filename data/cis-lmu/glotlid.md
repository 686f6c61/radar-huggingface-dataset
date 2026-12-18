# cis-lmu/glotlid

## Resumen

GlotLID es un modelo de identificacion de idiomas basado en fastText, desarrollado por CIS-LMU (Center for Information and Language Processing de la Universidad Ludwig Maximilian de Munich). Su proposito es clasificar texto en mas de 2000 codigos de idioma ISO 639-3, cubriendo tanto idiomas con millones de hablantes como lenguas de bajos recursos que habitualmente quedan fuera de los clasificadores convencionales.

El modelo resuelve un problema practico recurrente en pipelines de datos multilingues: determinar de forma fiable el idioma de un documento antes de entrenar o filtrar corpus. A diferencia de alternativas centradas en unas pocas decenas de idiomas, GlotLID amplia la cobertura a un orden de magnitud superior, lo que lo hace relevante para la construccion de datasets multilingues a gran escala y para la investigacion en lenguas minoritarias.

Con 348.156 descargas y 115 likes en Hugging Face, se ha consolidado como una referencia en identificacion de idiomas open source. El repositorio ocupa 11,1 GB, coherente con un modelo fastText que almacena embeddings y clasificadores para miles de etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fastText (clasificador lineal sobre embeddings de n-gramas de caracteres) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion por documento o fragmento, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (formato nativo fastText) |
| Idiomas soportados | mas de 2000 codigos ISO 639-3 (entre ellos spa, eng, fra, deu, ara, zho, hin, yor, yue, etc.) |
| Licencia | apache-2.0-plus-notices (Apache 2.0 con avisos adicionales) |
| Formato de pesos | fastText (binario `.bin` y modelo comprimido) |

## Arquitectura y entrenamiento

GlotLID emplea la arquitectura fastText, un clasificador de texto lineal que representa cada documento como la media de embeddings de n-gramas de caracteres y aplica una capa softmax sobre las etiquetas de idioma. Esta eleccion prioriza velocidad de inferencia y huella de memoria reducida frente a modelos neuronales profundos, lo que permite procesar corpus masivos en CPU.

El entrenamiento se realizo sobre el corpus GlotLID, construido por CIS-LMU a partir de fuentes como GlotSparse, GlotStoryBook y el propio glotlid-corpus, con un enfoque en cobertura de lenguas de bajos recursos. El articulo asociado (arXiv:2310.16248) describe la metodologia de recopilacion y filtrado. No se dispone en la informacion proporcionada de detalles sobre numero exacto de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO, que no aplican a este tipo de clasificador.

## Capacidades

- Identificacion de idioma a nivel de documento o fragmento de texto.
- Cobertura de mas de 2000 codigos ISO 639-3, incluyendo lenguas minoritarias y de bajos recursos.
- Clasificacion multietiqueta en el sentido de que el modelo puede devolver probabilidades para todas las etiquetas y el usuario decide el umbral.
- Inferencia rapida en CPU gracias a la arquitectura fastText.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No dispone de tool calling, function calling ni capacidades de agentes.
- No es un modelo conversacional ni tiene modo de razonamiento.

## Casos de uso

- Filtrado de corpus multilingues para entrenamiento: antes de entrenar un modelo de lenguaje, GlotLID permite etiquetar cada documento con su idioma y descartar aquellos que no cumplen los requisitos del dataset, gracias a su cobertura de mas de 2000 idiomas.
- Construccion de datasets para lenguas de bajos recursos: investigadores que recopilan texto en lenguas minoritarias pueden usar el modelo para separar automaticamente documentos por idioma y validar la calidad de sus fuentes.
- Enrutamiento de contenido en plataformas multilingues: un servicio web puede clasificar la entrada del usuario y dirigirla al pipeline de procesamiento o al modelo de lenguaje adecuado para ese idioma.
- Analisis de datos de redes sociales: clasificacion de publicaciones y comentarios por idioma para estudios sociolinguisticos o de monitorizacion de opinion a escala.
- Deduplicacion y limpieza de corpus web: combinado con heuristicas de calidad, GlotLID ayuda a identificar documentos en el idioma esperado y a detectar mezclas o contaminacion linguistica.
- Preprocesamiento para traduccion automatica: determinar el idioma de origen antes de invocar un sistema de traduccion, evitando errores de enrutamiento en entornos con muchos idiomas.
- Catalogacion de documentacion interna: clasificacion automatica de documentos corporativos por idioma para su archivado y recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 11,1 GB en disco, pero el modelo fastText puede cargarse en memoria RAM y ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Si se desea aceleracion, cualquier GPU con suficiente memoria para el modelo en RAM es suficiente.
- Cabe en consumer GPU: si, aunque no es necesario; el cuello de botella es la RAM del sistema, no la VRAM.
- Opciones de despliegue: biblioteca `fasttext` de Python, envoltorios de Hugging Face, o integracion en pipelines personalizados. No aplica vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la arquitectura fastText es conocida por su alta velocidad en CPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| GlotLID (cis-lmu/glotlid) | fastText | mas de 2000 (ISO 639-3) | apache-2.0-plus-notices | Hugging Face |
| fastText lid.176 | fastText | 176 | MIT (fastText) | fastText oficial |
| CLD3 (Compact Language Detector v3) | red neuronal ligera | ~100 | Apache 2.0 | GitHub (Google) |
| lingua | reglas y n-gramas | ~75 | Apache 2.0 | GitHub |

GlotLID destaca por su cobertura de idiomas, muy superior a lid.176 y CLD3, a costa de un repositorio mas grande (11,1 GB frente a unos cientos de MB en lid.176). Para tareas con pocos idiomas, lid.176 o CLD3 pueden ser suficientes y mas ligeros; para cobertura amplia y lenguas minoritarias, GlotLID es la opcion mas completa de las listadas.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de informacion detallada sobre sesgos en la model card; como clasificador entrenado con datos web, puede infrarrepresentar variedades dialectales o idiomas con pocos datos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede asignar etiquetas erroneas con alta confianza en textos muy cortos o mezclados.
- Limitaciones de contexto o idioma: la clasificacion se realiza sobre fragmentos; textos muy cortos (unas pocas palabras) o con mezcla de idiomas pueden producir predicciones poco fiables. La cobertura, aunque amplia, no garantiza calidad uniforme en todos los codigos ISO 639-3.
- Restricciones de licencia: la licencia es Apache 2.0 con avisos adicionales (`apache-2.0-plus-notices`); es necesario revisar el archivo LICENSE del repositorio para conocer las obligaciones concretas antes de uso comercial.
- Caveats para produccion: el modelo no es un generador ni un asistente; no debe usarse para tareas distintas de la identificacion de idioma. El tamano del repositorio (11,1 GB) puede ser un inconveniente en entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/cis-lmu/glotlid
- Articulo asociado: https://arxiv.org/abs/2310.16248
- Dataset GlotSparse: https://huggingface.co/datasets/cis-lmu/GlotSparse
- Dataset GlotStoryBook: https://huggingface.co/datasets/cis-lmu/GlotStoryBook
- Dataset glotlid-corpus: https://huggingface.co/datasets/cis-lmu/glotlid-corpus
- Licencia: https://huggingface.co/cis-lmu/glotlid/blob/main/LICENSE
