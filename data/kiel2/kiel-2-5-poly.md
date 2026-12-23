# kiel2/Kiel-2.5-Poly

## Resumen

Kiel-2.5-Poly es un modelo de embeddings densos multilingues desarrollado por KielTech, construido sobre el backbone `BAAI/bge-m3` y afinado mediante QLoRA acelerado con Unsloth. Convierte frases, bloques de codigo y descripciones de vulnerabilidades de seguridad en vectores densos de 768 dimensiones, con una longitud de contexto maxima de 8192 tokens y similitud coseno como funcion de comparacion.

El modelo esta orientado a similitud semantica entre idiomas, generacion aumentada por recuperacion (RAG), auditoria automatica de codigo y razonamiento sobre seguridad. Su relevancia actual radica en que cubre de forma conjunta texto multilingue, codigo Python y trazas de razonamiento sobre vulnerabilidades (JWT, SQLi, XSS, path traversal) en un unico espacio vectorial, algo poco habitual en modelos de embeddings generalistas.

El repositorio ocupa 0,7 GB y la model card declara una dimension de salida de 768, aunque el ejemplo de codigo de la propia model card imprime una forma de `[3, 1024]`; esta discrepancia no se resuelve en la informacion disponible. El modelo acumula 55 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo XLM-RoBERTa (backbone `BAAI/bge-m3`), encoder de embeddings densos |
| Parametros totales | no disponible (el recuento del Hub no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | 4-bit (QLoRA/bitsandbytes durante el afinado); cuantizaciones adicionales de inferencia no disponibles |
| Idiomas soportados | multilingue y ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de salida | 768 dimensiones (la model card muestra `[3, 1024]` en el ejemplo) |
| Funcion de similitud | similitud coseno |
| Libreria | sentence-transformers |
| Tamano del repositorio | 0,7 GB |
| Modelo base | BAAI/bge-m3 |

## Arquitectura y entrenamiento

Kiel-2.5-Poly es un encoder de tipo transformer basado en la familia XLM-RoBERTa, heredado del backbone `BAAI/bge-m3`, y se usa como modelo de extraccion de caracteristicas para generar embeddings densos. No es un modelo generativo: no produce texto, sino representaciones vectoriales de entradas de texto y codigo.

El afinado se realizo sobre un conjunto de 40 000 muestras equilibrado entre cuatro dominios: tripletas de QQP para identificacion de parafrasis y similitud semantica, el corpus All-NLI para implicacion y razonamiento logico, CodeSearchNet para alineacion entre codigo Python y documentacion, y un corpus curado de trazas de razonamiento sobre seguridad (validacion de JWT, SQLi, XSS y path traversal). La optimizacion empleo Multiple Negatives Ranking Loss junto con QLoRA de 4 bits mediante Unsloth, lo que reduce el coste de memoria del entrenamiento. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de alineamiento.

## Capacidades

- Generacion de embeddings densos de 768 dimensiones para frases, parrafos y bloques de codigo.
- Similitud semantica multilingue y recuperacion entre idiomas (cross-lingual retrieval).
- Alineacion entre codigo Python y documentacion tecnica, orientada a busqueda de codigo.
- Representacion de descripciones de vulnerabilidades y trazas de razonamiento sobre seguridad.
- Soporte de contexto largo de hasta 8192 tokens, adecuado para documentos y fragmentos de codigo extensos.
- Integracion con sentence-transformers y con Text Embeddings Inference (endpoints compatibles segun las etiquetas del repositorio).
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es exclusivamente un modelo de extraccion de caracteristicas.

## Casos de uso

- RAG multilingue: indexar una base documental en varios idiomas y recuperar fragmentos relevantes para una consulta en otro idioma gracias al espacio vectorial compartido y a la ventana de 8192 tokens.
- Busqueda semantica de codigo: indexar funciones y docstrings Python para localizar implementaciones relevantes a partir de una descripcion en lenguaje natural, aprovechando el afinado sobre CodeSearchNet.
- Auditoria de seguridad asistida: almacenar descripciones de vulnerabilidades y trazas de mitigacion (JWT, SQLi, XSS, path traversal) y recuperar casos similares ante un nuevo hallazgo.
- Deduplicacion y agrupacion de incidencias: comparar tickets, alertas o informes mediante similitud coseno para detectar duplicados y agrupar por tematica.
- Clasificacion y enrutado de consultas: usar los embeddings como entrada de un clasificador ligero para dirigir peticiones de soporte al equipo o al idioma correcto.
- Filtrado de contenido en pipelines de datos: calcular similitud frente a conjuntos de referencia para descartar documentos duplicados o fuera de dominio antes del entrenamiento.
- Motor de recomendacion documental: construir un indice vectorial y servir recomendaciones de articulos o fragmentos relacionados en funcion del historial del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; con un repositorio de 0,7 GB en safetensors, la huella en precision completa es del orden de 1-2 GB, y en 4 bits o 8 bits cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia; para lotes grandes o indexacion masiva se recomienda A100, H100 o L40S.
- GPU de consumo: cabe en RTX 3060, RTX 4060, RTX 4070 y superiores; tambien es viable en CPU para volumenes moderados.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), vLLM no aplica por ser un encoder, y servidores de embeddings compatibles con la API de Hugging Face Endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: la model card incluye un parche que simula la version de `torchao` y crea modulos falsos para satisfacer comprobaciones de PEFT; esto indica que la carga puede requerir ese workaround en entornos con versiones de `torchao` incompatibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Licencia | Notas |
|---|---|---|---|---|---|
| Kiel-2.5-Poly | no disponible | 8192 tokens | 768 (ejemplo con 1024) | Apache 2.0 | Afinado con QLoRA sobre bge-m3, incluye dominio de seguridad y codigo |
| BAAI/bge-m3 | no disponible en esta ficha | 8192 tokens | 1024 | MIT (segun el modelo base, no verificado aqui) | Modelo base multilingue de referencia para RAG |
| Multilingual E5 (multilingual-e5-large) | no disponible en esta ficha | 512 tokens | 1024 | MIT (no verificado aqui) | Alternativa multilingue con contexto mas corto |
| GTE-multilingual-base | no disponible en esta ficha | 8192 tokens | 768 | Apache 2.0 (no verificado aqui) | Alternativa multilingue de dimension 768 |

Los datos de los modelos comparables no proceden de la informacion proporcionada y deben verificarse en sus respectivas model cards antes de tomar decisiones.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no responde preguntas ni produce texto.
- La model card declara 768 dimensiones, pero el ejemplo de codigo imprime `[3, 1024]`; conviene verificar la dimension real antes de dimensionar un indice vectorial.
- El ejemplo de carga incluye un parche que falsea la version de `torchao` y crea modulos simulados; esto puede ocultar errores reales y no es recomendable en produccion sin revisar la compatibilidad de dependencias.
- El afinado se realizo con QLoRA de 4 bits; no se documenta si los pesos publicados estan cuantizados o en precision completa, lo que afecta a la calidad y a los requisitos de memoria.
- El soporte de idiomas se declara como multilingue e ingles, sin listado explicito de idiomas cubiertos; el rendimiento en idiomas distintos del ingles no esta cuantificado.
- El dominio de seguridad se limita a los casos del corpus de entrenamiento (JWT, SQLi, XSS, path traversal); no hay garantia de generalizacion a otras clases de vulnerabilidad.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente al modelo base.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos; conviene revisar las obligaciones de la licencia del modelo base `BAAI/bge-m3`.
- El repositorio tiene muy poca traccion (55 descargas, 0 likes) y el autor no es un laboratorio consolidado; el soporte y mantenimiento futuros no estan garantizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kiel2/Kiel-2.5-Poly
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Libreria sentence-transformers: https://www.sbert.net/
- Unsloth: https://github.com/unslothai/unsloth
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- CodeSearchNet: https://github.com/github/CodeSearchNet
- All-NLI: https://huggingface.co/datasets/facebook/anli
