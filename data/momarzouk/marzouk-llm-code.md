# MoMarzouk/marzouk-llm-code

## Resumen

`MoMarzouk/marzouk-llm-code` es un repositorio de Hugging Face cuyo identificador sugiere un modelo de lenguaje orientado a codigo, pero cuya model card describe en realidad un pipeline de recopilacion y construccion de un corpus de datos en arabe (300 GB–1 TB+) distribuido en Parquet con compresion Zstd. El autor, MoMarzouk, plantea este corpus como base de preentrenamiento para entrenar desde cero un modelo de lenguaje en arabe de 7B+ parametros con pesos inicializados aleatoriamente.

El proyecto se organiza en cuatro fases: la biblioteca Shamela completa (40 categorias, 8.538 libros), fuentes como Hindawi, poesia arabe y Wikimedia en arabe, fuentes masivas web (OpenITI, FineWeb-2 Arabic, 101B Arabic, ArabicWeb24) y, por ultimo, unos 2,41 millones de conversaciones y pares de pregunta-respuesta en arabe listos para preentrenamiento y SFT. El pipeline incluye scripts CLI, notebooks de Colab, pruebas y sincronizacion atomica con Hugging Face con reanudacion automatica.

No se han publicado especificaciones de un modelo entrenado en la informacion disponible: no hay arquitectura, numero de parametros, contexto, licencia ni pesos asociados en la ficha. La relevancia actual del repositorio radica en su valor como infraestructura de datos para el desarrollo de LLM en arabe, no como modelo listo para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus del pipeline es en arabe) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el pipeline distribuye datos en Parquet con Zstd) |

## Arquitectura y entrenamiento

No hay informacion sobre una arquitectura de modelo entrenada en el repositorio. La model card documenta exclusivamente el pipeline de datos: un esquema unificado con PyArrow (`schema.py`), un escritor de Parquet comprimido con Zstd y particionado automatico (`sharding.py`), sincronizacion atomica con Hugging Face con reanudacion automatica (`hf_sync.py`) y una serie de colectores en `collectors/` para cada fuente.

El plan declarado es construir un corpus de 300 GB a 1 TB+ para entrenar un modelo de 7B+ parametros desde cero con pesos aleatorios. Las fuentes estimadas incluyen Shamela (~17,7 GB de texto bruto), Hindawi, poesia arabe (~254.630 poemas), Wikipedia en arabe (~1,22 M articulos) y Wikisource (~38,2 K obras), OpenITI 2023.1.8 (~8,2 GB Parquet), FineWeb-2 Arabic (~331,5 GB, 62 M documentos), 101B Arabic Words (~213 GB, 33 M documentos), ArabicWeb24 (~120–160 GB) y 9 fuentes de conversacion y QA (~2,41 M conversaciones con `metadata["messages"]` listas para preentrenamiento y SFT). No se detalla el numero de tokens ni la composicion final del dataset.

## Capacidades

- Recopilacion y normalizacion de fuentes de texto en arabe hacia un esquema PyArrow unificado.
- Escritura de conjuntos de datos en Parquet comprimido con Zstd con particionado automatico.
- Sincronizacion atomica con Hugging Face Hub con reanudacion automatica tras interrupciones.
- Ejecucion por fases (1 a 4) mediante scripts CLI y notebooks de Google Colab.
- Extraccion directa desde SQlite de Shamela v4 y desde Hugging Face para Shamela, Hindawi, poesia, Wikimedia, OpenITI, FineWeb-2, 101B Arabic y ArabicWeb24.
- Preparacion de datos de conversacion y QA en arabe en formato de doble uso (preentrenamiento y SFT).
- No se documentan capacidades de inferencia: generacion de texto, razonamiento, codigo, tool calling ni agentes no estan disponibles en la informacion proporcionada.

## Casos de uso

- Entrenamiento de modelos base en arabe: usar el corpus Parquet como conjunto de preentrenamiento para modelos de 7B+ parametros, con particionado automatico que facilita el entrenamiento distribuido.
- Ajuste supervisado (SFT) en arabe: la fase 4 entrega unas 2,41 M conversaciones en `metadata["messages"]` listas para fine-tuning de modelos conversacionales.
- Investigacion sobre calidad de datos en arabe: el pipeline permite comparar fuentes (Shamela, OpenITI, FineWeb-2, ArabicWeb24) y medir volumetria por fase antes de entrenar.
- Construccion de datasets de dominio especifico: la arquitectura modular de `collectors/base.py` permite anadir nuevas fuentes con interfaz comun para corpus juridico, religioso o literario arabe.
- Reproducibilidad de experimentos academicos: la sincronizacion con Hugging Face y los notebooks de Colab permiten regenerar el corpus en entornos gratuitos con reanudacion automatica.
- Procesamiento de poesia y literatura arabe: la fase 2 aporta ~254.630 poemas y la obra de Hindawi, util para tareas de analisis literario o modelos de generacion poetica.
- Gestion de corpus en entornos con cuota: `--max-units N` permite dividir la carga masiva (fase 3) en sesiones de Colab o de maquina con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia: no aplica, no se distribuyen pesos de modelo.
- Almacenamiento: el plan de corpus alcanza 300 GB–1 TB+ en Parquet con Zstd, segun la model card.
- Procesamiento: los notebooks de Colab sugieren ejecucion en entornos gratuitos con disco temporal, dividiendo la fase 3 con `--max-units N`.
- No se especifican GPU recomendadas, VRAM ni requisitos de memoria RAM para el pipeline.
- No se detallan frameworks de despliegue (vLLM, llama.cpp, Ollama, TGI) porque no hay modelo.
- No se publican latencias ni throughput del pipeline.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo entrenado y su model card no lo compara con alternativas.

## Limitaciones y advertencias

- El identificador `marzouk-llm-code` sugiere un modelo de codigo, pero el contenido documenta un pipeline de datos en arabe; existe una discrepancia clara entre nombre y contenido.
- No hay licencia indicada: no puede asumirse uso comercial del pipeline ni del corpus derivado.
- La licencia de las fuentes subyacentes (Shamela, Hindawi, FineWeb-2, ArabicWeb24, etc.) no se detalla y puede imponer restricciones adicionales.
- Los tamanos del corpus son estimaciones de la model card y pueden variar segun la ejecucion.
- Los datos de conversacion de la fase 4 provienen de fuentes con generacion sintetica (Alpaca-GPT4, Evol-Instruct, Code-Alpaca, ShareGPT) que pueden introducir sesgos, errores y datos derivados de terceros.
- La descripcion inicial de la ficha de Hugging Face mostro 0 descargas y 0 likes y el campo de pipeline vacio, consistente con un repositorio de datos recien creado y no validado por la comunidad.
- No hay informacion sobre validacion experimental del corpus para entrenar modelos, ni sobre calidad, deduplicacion o filtrado de contenido sensible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MoMarzouk/marzouk-llm-code
