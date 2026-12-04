# ilsp/justice

## Resumen

ilsp/justice es un paquete de modelos de procesamiento del lenguaje natural especializado en resoluciones judiciales griegas, desarrollado por el Instituto de Procesamiento del Lenguaje y del Habla (ILSP) de Atenas. No se trata de un modelo generativo, sino de una coleccion de clasificadores y etiquetadores entrenados para tareas concretas sobre documentos legales: clasificacion de parrafos por seccion estructural y reconocimiento de entidades nombradas orientado a la anonimizacion.

El repositorio incluye al menos dos artefactos: un clasificador de parrafos basado en fastText (formato `.ftz`) que asigna cada parrafo a una de seis categorias estructurales de una sentencia (preambulo, panel, litigantes, justificacion, decision y post), y un modelo de reconocimiento de entidades nombradas basado en Flair (`decisions-ner-model.pt`) que detecta personas y ubicaciones para su posterior anonimizacion.

Su relevancia es practica: cubre una necesidad especifica del dominio juridico griego, un idioma con pocos recursos NLP de calidad. El paquete esta publicado bajo licencia EUPL-1.1, es de uso libre para administraciones y desarrolladores, y su tamano de repositorio (5,6 GB) sugiere la presencia de pesos de modelos neuronales, aunque no se detalla la composicion exacta del mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fastText (clasificador de parrafos) y Flair SequenceTagger (NER) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificacion por parrafo/linea) |
| Tipos de cuantizacion | no disponible (fastText opera en precision completa; Flair en fp32) |
| Idiomas soportados | griego (el) |
| Licencia | EUPL-1.1 |
| Formato de pesos | `.ftz` (fastText comprimido) y `.pt` (PyTorch/Flair) |

## Arquitectura y entrenamiento

El clasificador de parrafos emplea fastText, un modelo de bolsa de n-gramas con una capa lineal de clasificacion, adecuado para textos cortos y de bajo coste computacional. Etiqueta cada parrafo con una de seis clases estructurales: `preamble`, `panel`, `litigants`, `justification`, `decision` y `post`. El modelo se distribuye en formato `.ftz` comprimido y se carga mediante la API de fastText.

El modelo NER se basa en Flair, un `SequenceTagger` que combina embeddings contextuales con una capa CRF para el etiquetado de secuencias. Detecta al menos las etiquetas `PERSON` y `FAC` (instalaciones o ubicaciones), tal como muestra el ejemplo de la model card con nombres de personas y direcciones. El objetivo declarado es la anonimizacion de resoluciones judiciales. No se especifica en la informacion disponible el volumen de datos de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de aumentacion o ajuste fino adicional.

## Capacidades

- Clasificacion de parrafos de resoluciones judiciales griegas en seis categorias estructurales.
- Reconocimiento de entidades nombradas orientado a la anonimizacion (personas, instalaciones/ubicaciones).
- Procesamiento de texto juridico griego con terminologia y estructura propias de sentencias.
- Integracion sencilla en pipelines Python mediante las librerias fastText y Flair.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al griego.

## Casos de uso

- Anonimizacion de resoluciones judiciales: el modelo NER detecta nombres de personas y direcciones para sustituirlos por marcadores antes de publicar sentencias en portales de transparencia judicial.
- Segmentacion estructural de sentencias: el clasificador de parrafos permite dividir un documento en preambulo, panel, litigantes, justificacion, decision y post para su indexacion o extraccion.
- Construccion de bases de datos jurisprudenciales: la clasificacion por secciones facilita la extraccion de la parte dispositiva (decision) y su vinculacion con metadatos del caso.
- Analisis estadistico de decisiones: al aislar la seccion de decision y la de justificacion, se pueden medir tasas de estimacion o desestimacion por tribunal o materia.
- Preprocesado para modelos generativos: la salida estructurada y anonimizada sirve como entrada limpia a sistemas de resumen o recuperacion aumentada (RAG) sobre corpus juridicos griegos.
- Cumplimiento normativo y proteccion de datos: la deteccion de entidades permite auditar documentos antes de su difusion, reduciendo el riesgo de exposicion de datos personales.
- Investigacion en NLP juridico griego: el paquete sirve como linea base para experimentos de clasificacion y NER en un idioma con escasos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; fastText es muy ligero (CPU suficiente) y Flair puede ejecutarse en CPU o GPU con requisitos moderados.
- GPU recomendadas: no se especifican; para Flair, cualquier GPU con al menos 4-8 GB de VRAM es suficiente en la mayoria de escenarios.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060 o superiores para el tagger Flair; el clasificador fastText funciona en CPU.
- Opciones de despliegue: Python con fastText y Flair; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a estos formatos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| ilsp/justice | fastText + Flair | Griego | EUPL-1.1 | por parrafo | Hugging Face |
| Modelos NER juridicos multilingues (p. ej. variantes de XLM-R) | Transformer | Multiples | variable | 512 tokens | Hugging Face |
| Clasificadores fastText genericos | fastText | Multiples | variable | por linea | GitHub / HF |

No se dispone de una comparativa cuantitativa de rendimiento con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Especifico del griego: no funciona con otros idiomas.
- Orientado a resoluciones judiciales griegas; su rendimiento fuera de ese dominio no esta documentado.
- El clasificador fastText trabaja por parrafo o linea, sin contexto amplio, lo que puede degradar la clasificacion en parrafos ambiguos.
- El NER puede presentar falsos negativos en entidades poco frecuentes o con formatos atipicos.
- Riesgo de alucinacion no aplicable (no es generativo), pero si de clasificaciones erroneas.
- No se detallan sesgos conocidos ni evaluaciones de robustez.
- Licencia EUPL-1.1: permite uso comercial y modificacion con obligaciones de compartir bajo la misma licencia las obras derivadas; conviene revisar los terminos antes de integrarlo en productos propietarios.
- No se documenta el proceso de entrenamiento ni las metricas, lo que dificulta evaluar su calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ilsp/justice
- ILSP (Instituto de Procesamiento del Lenguaje y del Habla): https://www.ilsp.gr/
- fastText: https://fasttext.cc/
- Flair: https://github.com/flairNLP/flair
- Licencia EUPL-1.1: https://joinup.ec.europa.eu/collection/eupl/eupl-text-eupl-12
