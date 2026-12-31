# MoMarzouk/marzouk-llm-code

## Resumen

`MoMarzouk/marzouk-llm-code` es un repositorio de Hugging Face publicado por Mohamed Elsayed Ahmed Ahmed Marzouk (Faseeh AI Research Lab) cuyo contenido no es un modelo con pesos entrenados, sino un pipeline de recopilacion y construccion de un corpus de preentrenamiento en arabe. Segun la model card, el objetivo es agregar entre 300 GB y 1 TB de datos en formato Parquet con compresion Zstd para entrenar un modelo de lenguaje arabe de 7B o mas parametros desde cero con pesos aleatorios.

El contenido esta organizado en cuatro fases: la biblioteca Shamela (unos 17,7 GB de texto crudo en 40 categorias y 8.538 libros), Hindawi junto con poesia arabe, Wikipedia arabe y Wikisource (unos 6,8 GB), fuentes masivas como OpenITI, FineWeb-2 Arabic, 101B Arabic Words y ArabicWeb24 (560-700 GB), y por ultimo unos 2,41 millones de conversaciones y pares de pregunta-respuesta en arabe destinados a preentrenamiento y SFT.

La relevancia actual reside en la escasez de corpus arabes abiertos y estructurados de gran escala con esquema unificado y scripts reproducibles para Colab y CLI. No obstante, el repositorio no incluye pesos, tokenizador, arquitectura ni resultados de evaluacion, por lo que no es un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene una pipeline de datos, no un modelo) |
| Parametros totales | No disponible (el objetivo declarado es entrenar un modelo de 7B+ desde cero) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (el corpus esta orientado exclusivamente a arabe) |
| Licencia | CC BY-NC-SA 4.0 (solo uso no comercial) |
| Formato de pesos | No disponible (los datos se almacenan en Parquet con Zstd, con campo `metadata["messages"]` en la fase 4) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo en el repositorio. La model card describe una pipeline de datos modular con un esquema PyArrow unificado (`schema.py`), escritura en Parquet comprimido con Zstd y particionado automatico (`sharding.py`), y sincronizacion atomica con Hugging Face con reanudacion automatica y actualizacion del README (`hf_sync.py`).

Los recolectores cubren cuatro fases: `shamela_hf.py` y `shamela_sqlite.py` (40 categorias, 8.538 libros, unos 17,7 GB de texto crudo); `hindawi.py`, `poetry_ar.py` (254.630 poemas), `wikimedia_ar.py` (1,22 millones de articulos de Wikipedia arabe y 38,2 mil obras de Wikisource); `openiti.py` (OpenITI 2023.1.8, unos 8,2 GB en Parquet) y `web_mega.py` (FineWeb-2 Arabic de unos 331,5 GB con 62 millones de documentos, 101B Arabic Words de unos 213 GB con 33 millones de documentos, y ArabicWeb24 de 120-160 GB); y `qa_chat.py`, que agrega 9 fuentes abiertas (CIDAR, ShareGPT-Arabic, Alpaca-GPT4-Arabic, Evol-Instruct-Arabic, Code-Alpaca-Arabic, Arabic-Reasoning-30K, Medical-Arabic-QA, IslamWeb arabe y ArabicQA de 2,1 millones de entradas) para un total de unos 2,41 millones de conversaciones y pares de pregunta-respuesta. No se documenta ningun entrenamiento, ajuste por RLHF/DPO ni evaluacion del modelo resultante.

## Capacidades

- Recopilacion y normalizacion de texto arabe desde fuentes heterogeneas (libros, poesia, enciclopedias, prensa y web) a un esquema PyArrow unificado.
- Escritura y particionado en Parquet con compresion Zstd, con reanudacion automatica en caso de interrupcion.
- Sincronizacion atomica con el Hugging Face Hub y actualizacion automatica del README del repositorio destino.
- Ejecucion mediante cuadernos de Google Colab y mediante CLI con parametros como `--repo-id`, `--dry-run`, `--sources` y `--max-units`.
- Acumulacion de conversaciones y pares de pregunta-respuesta en formato dual para preentrenamiento y SFT (`metadata["messages"]`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes, al no existir un modelo entrenado asociado.

## Casos de uso

- Preentrenamiento de un modelo arabe de 7B o superior desde cero: la pipeline produce el corpus en Parquet con esquema uniforme y particionado, listo para alimentar un cargador de datos distribuido.
- Ajuste supervisado (SFT) en arabe: la fase 4 genera unos 2,41 millones de ejemplos en el campo `metadata["messages"]`, formato consumible directamente por frameworks de entrenamiento conversacional.
- Reproducibilidad de experimentos academicos: los scripts y cuadernos permiten reconstruir el corpus en Colab o CLI con reanudacion automatica, util para comparar configuraciones de mezcla de datos.
- Estudio de proporciones de dominio en arabe (literatura clasica, poesia, enciclopedia, web, medicina, religion): los subsets independientes permiten fijar pesos de mezcla y medir su efecto en la evaluacion.
- Investigacion sobre calidad y filtrado de datos arabes: los recolectores documentan el volumen por fuente, lo que facilita analizar duplicados, cobertura y coherencia ortografica antes del entrenamiento.
- Creacion de un corpus espejo propio: cualquier tercero puede ejecutar la pipeline con su propio `TARGET_REPO_ID` para alojar los datos en su organizacion, siempre que respete la licencia no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No hay inferencia ni pesos, por lo que no aplica una estimacion de VRAM por cuantizacion.
- La recoleccion es intensiva en almacenamiento y red: requiere espacio para los 300 GB a 1 TB de Parquet en el Hub o en disco, mas el doble aproximadamente si se materializan intermedios; la fase 3 (FineWeb-2 Arabic, 101B Arabic Words y ArabicWeb24) concentra la mayor parte del volumen.
- La model card indica ejecucion en Google Colab, lo que sugiere que las fases 1, 2 y 4 son viables en una instancia de CPU con almacenamiento temporal de decenas de GB; la fase 3 exige particionado con `--max-units N` para repartir el trabajo en varias sesiones.
- Para el entrenamiento posterior del modelo objetivo de 7B+ se necesitarian GPU de clase A100 80 GB u H100 con paralelismo de datos; esto no se documenta en el repositorio y es una extrapolacion del tamano objetivo declarado.
- No se documentan cifras de latencia ni throughput.

## Comparativa con modelos similares

| Aspecto | marzouk-llm-code | The Pile / SlimPajama (referencia) | FineWeb-2 Arabic (fuente usada) |
|---|---|---|---|
| Tipo | Pipeline de datos arabe | Corpus generico en ingles | Subconjunto web arabe |
| Volumen | 300 GB - 1 TB objetivo | ~800 GB (The Pile) | ~331,5 GB (62M documentos) |
| Esquema | PyArrow unificado, Parquet Zstd | Parquet/JSONL | Parquet en el Hub |
| Licencia | CC BY-NC-SA 4.0 | Mixta segun fuente | MIT/ODC-By segun componente |
| Modelo incluido | No | No | No |
| Reproducibilidad | Scripts CLI y cuadernos Colab | Scripts y documentacion | Pipeline publicado |

## Limitaciones y advertencias

- El repositorio no contiene pesos, tokenizador ni arquitectura: no puede evaluarse como modelo, solo como pipeline de datos.
- La licencia CC BY-NC-SA 4.0 prohibe expresamente el uso comercial, la monetizacion, el despliegue como SaaS o API y el entrenamiento de modelos comerciales sin permiso escrito de Mohamed Elsayed Ahmed Ahmed Marzouk (Faseeh AI Research Lab).
- La licencia ShareAlike obliga a que las obras derivadas del corpus se publiquen bajo la misma licencia, lo que condiciona los modelos o datasets derivados.
- La mezcla de fuentes con licencias propias (FineWeb-2, 101B Arabic, ArabicWeb24, OpenITI, Shamela, Hindawi, Wikipedia, Wikisource) puede imponer restricciones adicionales no listadas en el README.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 23 de diciembre de 2026, por lo que no existe validacion externa del funcionamiento de los scripts ni de la calidad del corpus resultante.
- Los idiomas y el pipeline de inferencia figuran como "no disponibles" en los metadatos del Hub; el contenido de la model card esta mayoritariamente en arabe.
- El corpus procede en gran parte de web rastreada (FineWeb-2, 101B, ArabicWeb24): presenta riesgo de contenido sesgado, duplicado, de baja calidad o con problemas de derechos de autor, y requerira filtrado y deduplicacion antes de un entrenamiento en produccion.
- El texto proviene de fuentes religiosas, clasicas y enciclopedicas con sesgos editoriales propios (Shamela, IslamWeb, OpenITI), lo que puede transferirse al modelo entrenado.
- No se documentan cifras de evaluacion de calidad linguistica ni de contaminacion con conjuntos de benchmark en el corpus.

## Enlaces

- Hugging Face: https://huggingface.co/MoMarzouk/marzouk-llm-code
- Cuadernos de Colab referenciados en el repositorio: `notebooks/01_shamela_to_huggingface.ipynb`, `notebooks/02_phase2_hindawi_poetry_wiki.ipynb`, `notebooks/03_phase3_mega_web_openiti.ipynb`, `notebooks/04_phase4_arabic_qa_chat.ipynb`
- Scripts CLI: `scripts/run_shamela.py`, `scripts/run_phase2.py`, `scripts/run_phase3.py`, `scripts/run_qa_chat.py`
- Documentacion interna: `ROADMAP.md`, `LICENSE`, `requirements.txt`
