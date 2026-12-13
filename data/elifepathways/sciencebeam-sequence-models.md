# elifepathways/sciencebeam-sequence-models

## Resumen

ScienceBeam sequence models es una coleccion de modelos de etiquetado de secuencias (sequence labelling) publicada por el usuario `elifepathways` en Hugging Face, pensada como sustitucion directa de modelos individuales del pipeline de extraccion de GROBID utilizado por `sciencebeam-parser`. No es un modelo generativo ni un LLM: son clasificadores token a token que segmentan documentos cientificos en XML JATS, extrayendo cabeceras, referencias, citas y estructura de secciones.

El repositorio agrupa artefactos de dos motores distintos sobre el mismo corpus de entrenamiento: modelos CRF entrenados con Wapiti (fichero `model.wapiti.gz`) y modelos BiLSTM-CRF entrenados con delft (`CustomBidLSTM_CRF`, con `config.json`, `preprocessor.json` y `model_weights.pt`). El corpus base es el de GROBID 0.9.0, ampliado con datos generados a partir de corpus abiertos de preprints y revistas, concretamente los conjuntos `scielo_preprints-jats` y `ore`.

La relevancia es practica: permite a un operador de `sciencebeam-parser` mejorar tareas concretas del pipeline (segmentacion, extraccion de citas, cabecera) sin cambiar de motor ni reentrenar, seleccionando el artefacto mediante un perfil de parser. Incluye ademas modelos de control entrenados solo con GROBID 0.9.0 para aislar el efecto de los datos anadidos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano declarado de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRF lineal (Wapiti) y BiLSTM-CRF (`CustomBidLSTM_CRF`, delft) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (etiquetado por token/secuencia, sin ventana publicada) |
| Tipos de cuantizacion | no disponible (no se publican pesos cuantizados; los CRF no se cuantizan) |
| Idiomas soportados | no disponible (entrenado sobre corpus de GROBID 0.9.0, `scielo_preprints-jats` y `ore`; predominio esperado de ingles y portugues/espanol por SciELO, no declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Wapiti: `model.wapiti.gz`; delft: `config.json`, `preprocessor.json`, `model_weights.pt` |
| Pipeline declarado | token-classification |
| Tareas cubiertas | reference-segmenter, citation, segmentation, header |
| Version base del pipeline | GROBID 0.9.0 |
| Fecha de creacion | 2026-09-15 |
| Ultima actualizacion | 2026-12-03 |

## Arquitectura y entrenamiento

Los modelos Wapiti son campos aleatorios condicionales (CRF) lineales sobre un esquema de caracteristicas que replica el de GROBID, de modo que el parser puede cargarlos sin cambios en el extractor de features. Los modelos delft son un `CustomBidLSTM_CRF`: una red BiLSTM sobre embeddings de tokens con una capa CRF de salida, con preprocesador propio serializado en `preprocessor.json`. Ambos motores se entrenaron sobre los mismos documentos, de forma que cualquier diferencia medida entre ellos es atribuible al motor y no a los datos.

El corpus de entrenamiento combina el corpus de GROBID 0.9.0 con datos generados a partir de `scielo_preprints-jats` y `ore`. Cada directorio de artefacto incluye un `training.yml` con el conjunto de entrenamiento, los hiperparametros, el esquema de caracteristicas esperado y el checksum de cada fichero adyacente. El nombre del artefacto codifica la ejecucion: `<fecha>_<motor>__<conjunto>`, con sufijos como `_b50_flex_t4` (batch size 50, GPU T4) o `_flex_line_text` para distinguir repeticiones. Existen modelos de control (`2026-08-04_wapiti_grobid_090_grobid_only`) entrenados solo con GROBID 0.9.0, no recomendados para servicio, cuyo proposito es atribuir mejoras a los datos anadidos y no al pipeline.

Hay dos diferencias de esquema de etiquetas relevantes. Los modelos Wapiti predicen una etiqueta menos que los de GROBID: no emiten `I-<other>` y etiquetan todo el texto de fondo como `<other>`, mientras que los delft usan `O` en IOB2. Los modelos de segmentacion anaden la etiqueta `<review>` para las revisiones por pares que publican los servidores de preprints, que `sciencebeam-parser` mapea a `div[@type="review"]`; un consumidor que no la contemple recibira una region sin caso de tratamiento.

## Capacidades

- Etiquetado de secuencias token a token para documentos cientificos en formato PDF/XML JATS, en cuatro tareas: segmentacion de referencias, extraccion de citas, segmentacion de secciones y extraccion de cabecera.
- Segmentacion de estructura documental, incluyendo la deteccion de bloques `<review>` (revisiones por pares) en preprints.
- Extraccion y descomposicion de referencias bibliograficas en sus campos constituyentes.
- Extraccion de metadatos de cabecera (titulo, autores, afiliaciones, abstract, segun el modelo de cabecera disponible).
- Seleccion por perfil: cada modelo se puede adoptar individualmente dentro de un pipeline que mantenga el resto en los modelos propios de GROBID.
- Dos implementaciones intercambiables de la misma tarea (Wapiti y delft), lo que permite comparar motores sobre los mismos datos.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de razonamiento. No es un modelo conversacional.

## Casos de uso

- Enriquecimiento de repositorios institucionales: procesar lotes de PDFs cientificos con `sciencebeam-parser` configurando el perfil `wapiti_scielo_preprints_ore` para obtener JATS con secciones y referencias mejor delimitadas, aprovechando que el modelo anade datos de SciELO y ORE al corpus de GROBID.
- Extraccion de referencias para grafos de citas: usar el modelo `citation` para descomponer cada referencia en autores, titulo, revista, ano y DOI, alimentando bases de datos bibliograficas o indices de citas.
- Deteccion de revisiones por pares en preprints: el modelo de segmentacion con `<review>` permite separar el articulo de su revision publicada, algo que GROBID 0.9.0 no contempla, y mapearlo a `div[@type="review"]` en el JATS de salida.
- Migracion progresiva desde GROBID: adoptar solo el modelo de cabecera o de citas mediante un perfil que extiende `grobid_crf_0_9_0`, manteniendo el resto del pipeline intacto y reduciendo el riesgo de regresion.
- Evaluacion comparativa de motores: entrenar y servir la misma tarea con Wapiti y con delft sobre el mismo corpus para decidir cual conviene en produccion, usando los modelos de control `grobid_only` como linea base para medir la ganancia atribuible a los datos.
- Indexacion y busqueda academica: generar estructura de secciones y metadatos para motores de busqueda internos o pipelines de descubrimiento cientifico sobre corpus multilingues de America Latina (SciELO) y agregadores abiertos (ORE).
- Auditoria de pipelines de extraccion: usar los `training.yml` con checksums y esquema de caracteristicas para reproducir exactamente el entorno de entrenamiento y verificar artefactos en un proceso de validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall o F1 para ninguna de las tareas ni comparaciones cuantitativas con los modelos de GROBID 0.9.0. Tampoco se publican cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. Los modelos CRF de Wapiti son esencialmente CPU-bound y no requieren GPU; los modelos delft (BiLSTM-CRF) son de tamano reducido y pueden ejecutarse en GPU de gama baja, pero no se publica el numero de parametros ni el consumo.
- GPU recomendadas: no disponible. El sufijo `_t4` en algunos artefactos indica que se entrenaron en una NVIDIA T4, lo que sugiere que ese nivel de GPU es suficiente para inferencia del motor delft.
- GPU de consumo: probablemente viable para los modelos delft por su naturaleza BiLSTM, pero sin datos publicados de VRAM no se puede confirmar.
- Opciones de despliegue: el consumo previsto es a traves de `sciencebeam-parser`, que carga `model.wapiti.gz` con el motor Wapiti o el directorio delft con su `config.json`, `preprocessor.json` y `model_weights.pt`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tareas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScienceBeam sequence models (elifepathways) | CRF y BiLSTM-CRF | reference-segmenter, citation, segmentation, header | no disponible | Apache 2.0 | Hugging Face, integrado en sciencebeam-parser |
| GROBID 0.9.0 (modelos publicados) | CRF | mismas tareas, sin `<review>` | no disponible | Apache 2.0 | Distribucion propia de GROBID |
| Modelos de control `grobid_only` (mismo repo) | CRF | reference-segmenter, citation | no disponible | Apache 2.0 | Hugging Face, no recomendados para servicio |

La comparacion relevante es contra los modelos propios de GROBID 0.9.0, ya que estos artefactos son sustitutos directos sobre el mismo esquema de caracteristicas. La diferencia declarada es el corpus de entrenamiento ampliado y la etiqueta `<review>` en segmentacion; no se aportan cifras de mejora. No se identifican en la informacion disponible otros repositorios comparables de etiquetado secuencial para parsing cientifico.

## Limitaciones y advertencias

- No es un modelo generativo: no responde a prompts, no genera texto y no debe evaluarse con criterios de LLM.
- Cambio de esquema de etiquetas: los modelos Wapiti no emiten `I-<other>` y usan `<other>` para todo el texto de fondo; los delft usan `O` en IOB2. Un consumidor que espere el esquema de GROBID puede romperse.
- La etiqueta `<review>` en los modelos de segmentacion no tiene caso de tratamiento en consumidores que no la contemplen; hay que gestionarla explicitamente en el mapeo a JATS.
- Los modelos de control `grobid_only` no estan pensados para servicio; para produccion deben usarse los modelos publicados de GROBID.
- Cobertura linguistica no declarada: el entrenamiento se apoya en GROBID 0.9.0, SciELO preprints y ORE, por lo que el rendimiento fuera de esos dominios e idiomas es desconocido.
- Sin metricas publicadas: no hay evidencia cuantitativa de mejora frente a GROBID 0.9.0 en la informacion disponible, solo la afirmacion cualitativa de datos adicionales.
- Riesgo de desalineacion de features: los modelos esperan un esquema de caracteristicas concreto registrado en `training.yml`; usarlos con una version distinta del extractor de features de `sciencebeam-parser` puede degradar el resultado.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion por terceros.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia de los corpus de origen (GROBID, SciELO, ORE) si se redistribuyen los datos derivados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/elifepathways/sciencebeam-sequence-models
- sciencebeam-parser (repositorio del parser que consume los modelos): https://github.com/elifesciences/sciencebeam-parser
- GROBID: https://github.com/kermitt2/grobid
- Wapiti (CRF): https://github.com/Jekub/Wapiti
- delft (BiLSTM-CRF): https://github.com/deezer/delft
- SciELO Preprints: https://preprints.scielo.org/
- CORE / ORE: https://core.ac.uk/
