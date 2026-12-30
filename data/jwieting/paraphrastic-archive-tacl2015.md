# jwieting/paraphrastic-archive-tacl2015

## Resumen

`jwieting/paraphrastic-archive-tacl2015` es un repositorio de preservacion que contiene una copia integra de `wieting2015TACL_full.zip`, la publicacion que acompanaba al articulo "From Paraphrase Database to Compositional Paraphrase Model and Back" (TACL 2015), firmado por Wieting, Bansal, Gimpel, Livescu y Roth (TTIC y CMU). El archivo original alojado en webspace universitario se aseguro el 6 de agosto de 2026 y se documenta con URL de origen, tamano de 627 MB y hash SHA-256 para garantizar reproducibilidad.

No es un modelo en funcionamiento: los pesos son de la epoca de Matlab y el codigo de entrenamiento tambien esta en Matlab. Se preserva como un archivo historico frente a la desaparicion de otros releases de la misma familia (el propio autor senala que `paraphrase-at-scale.zip` ya se perdio al devolver su URL un HTTP 200 con una pagina de inicio). El repositorio ocupa 0,6 GB y descomprime a 662 MB repartidos en 361 entradas.

El relevante contenido del archivo son los modelos de composicion de parafraseo entrenados en 2015, el codigo Matlab de entrenamiento y los dos subconjuntos de datos anotados (`annoppdb_dataset` y `mlpara_dataset`), que se publican por separado como `annotated-ppdb` y `ml-paraphrase`. Para casos de uso actuales es preferible acudir a esos subtrees o a modelos de embeddings de frases contemporaneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de composicion de parafraseo de la epoca de Matlab; sin detalle en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (artefactos Matlab, no safetensors ni GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | `other` / `mixed-mostly-author-owned` (ver LICENSE.md en el repo) |
| Formato de pesos | paquete `.zip` con modelos Matlab y codigo Matlab (no safetensors ni GGUF) |

Otros datos del repositorio: identificador `jwieting/paraphrastic-archive-tacl2015`, autor `jwieting`, tamano 0,6 GB, 0 descargas y 0 likes, creado el 2026-08-09 y actualizado el 2026-12-30. El archivo original tenia 627 MB y SHA-256 `2b08156233f76152e1b2100a243db1a899d42310dfeddd6cef1e199d264c6bd5`.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura en detalle: se trata del release completo del articulo TACL 2015 sobre un modelo de parafraseo composicional. El titulo del articulo ("From Paraphrase Database to Compositional Paraphrase Model and Back") indica un enfoque bidireccional: partir de la base de datos de parafraseo PPDB para entrenar un modelo composicional y, a la inversa, usar ese modelo para enriquecer PPDB. El entrenamiento se realizo con codigo en Matlab, lo que explica que no haya artefactos modernos (safetensors, GGUF) ni cuantizaciones publicadas.

El archivo incluye los modelos entrenados, el codigo Matlab y los subconjuntos anotados `annoppdb_dataset/` (anotaciones sobre PPDB) y `mlpara_dataset/` (datos del conjunto MLPara). No se dispone en la informacion proporcionada de cifras de tokens de entrenamiento, composicion del dataset, ni de si hubo ajuste por RLHF o DPO.

## Capacidades

- Generacion de embeddings de frases con objetivo de parafraseo composicional (uso previsto del modelo original).
- Evaluacion y anotacion de pares de parafraseo a partir de los conjuntos `annoppdb_dataset` y `mlpara_dataset`.
- Reproduccion del pipeline de investigacion del articulo TACL 2015 mediante el codigo Matlab incluido.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.

## Casos de uso

- Preservacion y archivo de investigacion: custodiar los artefactos de un articulo de 2015 cuyo URL original ha desaparecido en otros releases de la misma familia, con verificacion por hash y pruebas de integridad (CRC) del zip.
- Reproducibilidad academica: recuperar modelos y codigo Matlab para repetir experimentos del articulo TACL 2015 en un entorno con Matlab.
- Estudio historico de embeddings de frases: comparar los modelos de parafraseo composicional de 2015 con los modelos actuales de similitud semantica.
- Reutilizacion de los conjuntos anotados: emplear `annoppdb_dataset` y `mlpara_dataset` (o los repositorios separados `annotated-ppdb` y `ml-paraphrase`) para evaluar o entrenar sistemas de deteccion de parafraseo.
- Auditoria de licencias y procedencia: consultar `LICENSE.md` y el registro de procedencia (URL, tamano, SHA-256) para decidir el uso permitido de los datos y los modelos.
- Docencia sobre parafraseo: usar los datos anotados como material de curso en procesamiento del lenguaje natural, sin necesidad de ejecutar el modelo Matlab.
- Enriquecimiento historico de PPDB: apoyar estudios sobre como se generaban candidatos de parafraseo antes de los modelos generativos actuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (artefactos Matlab; no hay publicados pesos en formatos ejecutables).
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplican; el repositorio contiene un zip de Matlab y no formatos GGUF ni safetensors.
- Latencia y throughput estimados: no disponibles.
- Requisitos para el uso como archivo: espacio en disco de al menos 0,6 GB para el paquete comprimido (662 MB descomprimido, 361 entradas). Para ejecutar el codigo se requiere Matlab, no disponible en el entorno de inferencia tipico.

## Comparativa con modelos similares

No disponible en la informacion proporcionada. Como referencia interna de la misma familia, el autor menciona `annotated-ppdb` y `ml-paraphrase` como subarboles publicados por separado en forma utilizable, y `paraphrase-at-scale.zip` como release ya perdido.

## Limitaciones y advertencias

- No es un modelo en funcionamiento: es un archivo historico con modelos y codigo Matlab de 2015.
- El codigo de entrenamiento y los modelos estan en Matlab, lo que limita su uso en pipelines modernos de Python.
- No hay datos sobre sesgos, idiomas, contexto ni cuantizaciones en la informacion disponible.
- La licencia es `other` / `mixed-mostly-author-owned`: es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial, ya que los derechos pertenecen mayoritariamente a los autores.
- El articulo original tiene una errata en la lista de autores; se recomienda citar la version con Ruth como quinto autor, no la exportacion de ACL Anthology.
- Riesgo de alucinacion: no disponible (no se dispone de evaluaciones de generacion).
- El uso como archivo de preservacion es el previsto; usarlo como dependencia de produccion no esta recomendado.

## Enlaces

- Hugging Face: https://huggingface.co/jwieting/paraphrastic-archive-tacl2015
- Articulo en ACL Anthology: https://aclanthology.org/Q15-1025/
- Errata del articulo: https://aclanthology.org/Q15-1025e1.pdf
- Repositorio de codigo: https://github.com/jwieting/tacl2015
- URL original del archivo: http://ttic.uchicago.edu/~wieting/wieting2015TACL_full.zip
