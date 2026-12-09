# flintglass/Gemma-4-26B-A4B-PrismExtract-GGUF

## Resumen

Gemma-4-26B-A4B-PrismExtract-GGUF es la distribucion en formato GGUF del modelo flintglass/Gemma-4-26B-A4B-PrismExtract, un ajuste fino del modelo google/gemma-4-26b-a4b-it orientado a la extraccion de datos estructurados y la generacion de salidas conformes a esquemas JSON. El autor, flintglass, publica estas cuantizaciones verificadas para su uso directo con llama.cpp, con el objetivo de facilitar el despliegue local del modelo sin necesidad de infraestructura de GPU dedicada.

El modelo se apoya en una arquitectura de mezcla de expertos (MoE) con 25.233.142.046 parametros totales y aproximadamente 4B parametros activos por token, lo que permite un equilibrio entre calidad de generacion y coste computacional en inferencia. La licencia Apache-2.0 y la disponibilidad de pesos en formato GGUF lo hacen especialmente atractivo para pipelines de extraccion de informacion en produccion.

El ajuste PrismExtract reporta mejoras medibles frente al modelo base en tareas de extraccion estructurada: 96,00% de exact match (EM) en validacion (+10,00 puntos frente al 86,00% del base) y 97,57% de EM en el conjunto PrismExtract-Hard, con un 100% de salidas JSON validas en crudo. Estas cifras, junto con el soporte nativo de llama.cpp, posicionan al modelo como una opcion practica para tareas de structured output en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | Aproximadamente 4B (variante A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con mezcla de expertos (MoE), derivada de google/gemma-4-26b-a4b-it. Con 25.233 millones de parametros totales y aproximadamente 4B activos por token, el diseno MoE reduce el coste de inferencia en comparacion con un modelo denso del mismo tamano, manteniendo una capacidad de representacion elevada. El ajuste fino PrismExtract se ha orientado especificamente a la extraccion de datos estructurados y la generacion de JSON conforme a esquemas, segun los resultados reportados por el autor.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO en el ajuste. El autor remite a la model card del modelo base (flintglass/Gemma-4-26B-A4B-PrismExtract) para la tabla completa de evaluacion y las notas de metodologia. La innovacion principal del ajuste es la mejora sustancial en exact match para tareas de extraccion estructurada, con un 100% de salidas JSON validas en crudo, lo que sugiere un entrenamiento orientado a la conformidad estricta con esquemas.

## Capacidades

- Generacion de texto y extraccion de informacion estructurada a partir de entradas no estructuradas.
- Generacion de salidas JSON conformes a esquemas (json-schema), con validacion estricta.
- Extraccion de campos en escenarios de esquemas no vistos durante el entrenamiento (97,89% EM en esquemas no vistos).
- Soporte de conversacion multi-turno (etiqueta conversational en el repositorio).
- Compatibilidad con endpoints (endpoints_compatible) para despliegue como servicio.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Extraccion de datos de documentos: el modelo convierte texto libre (facturas, contratos, correos) en JSON conforme a un esquema predefinido, con un 96% de exact match en validacion, lo que reduce la necesidad de post-procesado y validacion manual.
- Enriquecimiento de registros en bases de datos: a partir de descripciones textuales, el modelo genera objetos estructurados listos para insertar en un pipeline ETL, gracias a su alta tasa de JSON valido en crudo (100%).
- Procesamiento de formularios y solicitudes: extraccion de campos clave de solicitudes de clientes o formularios escaneados (previa OCR) para su validacion automatica en sistemas de back-office.
- Normalizacion de datos de catalogo: conversion de descripciones de productos heterogeneas en atributos estructurados (precio, categoria, dimensiones) mediante esquemas JSON, adecuado por su robustez ante esquemas no vistos (97,89% EM).
- Pipelines de ingestion de datos para analitica: extraccion de entidades y relaciones de textos no estructurados para alimentar almacenes de datos, con despliegue local via llama.cpp que evita el envio de datos sensibles a la nube.
- Automatizacion de clasificacion y etiquetado: generacion de etiquetas estructuradas a partir de texto libre en flujos de moderacion o triaje, aprovechando la conformidad estricta con esquemas para integrarse en sistemas de validacion automatica.
- Despliegue en entornos con recursos limitados: al ser un MoE con 4B parametros activos y cuantizaciones de 16-18 GB, puede ejecutarse en una unica GPU de consumo o en CPU con llama.cpp, lo que facilita prototipos y entornos de borde.

## Benchmarks y rendimiento

| Benchmark | PrismExtract | Base (gemma-4-26b-a4b-it) | Diferencia |
|---|---|---|---|
| Validacion EM | 96,00% | 86,00% | +10,00 pts |
| PrismExtract-Hard EM | 97,57% | 97,59% | -0,02 pts |
| PrismExtract-Hard EM (esquemas no vistos) | 97,89% | no disponible | no disponible |
| Salidas JSON validas en crudo | 100% | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB para la cuantizacion Q4_K_M y 18 GB para Q5_K_M, segun los tamanos de archivo publicados.
- GPU recomendadas: una unica GPU con 16-24 GB de VRAM es suficiente para Q4_K_M; para Q5_K_M se recomienda 24 GB o mas. Modelos como RTX 4090 (24 GB), A100 (40/80 GB) o H100 son adecuados.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM para Q4_K_M (por ejemplo, RTX 4080/4090, RTX 3090). Con menos VRAM puede recurrirse a offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-server) es la via documentada, con el comando `llama-server -hf flintglass/Gemma-4-26B-A4B-PrismExtract-GGUF:Q4_K_M --port 8080 --ctx-size 16384 --jinja`. Tambien puede integrarse en Ollama u otros frontends compatibles con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| flintglass/Gemma-4-26B-A4B-PrismExtract-GGUF | 25,2B totales / ~4B activos | no disponible | Apache-2.0 | GGUF | Ajuste para extraccion estructurada; 96% EM validacion |
| google/gemma-4-26b-a4b-it (base) | 25,2B totales / ~4B activos | no disponible | Apache-2.0 (segun model card) | safetensors | Modelo base sin ajuste; 86% EM validacion |
| flintglass/Gemma-4-26B-A4B-PrismExtract | 25,2B totales / ~4B activos | no disponible | Apache-2.0 | safetensors | Version sin cuantizar del mismo ajuste |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada para una comparativa de rendimiento mas amplia.

## Limitaciones y advertencias

- Idioma: el modelo esta documentado unicamente para ingles; su rendimiento en castellano u otros idiomas no esta verificado.
- Sesgos: no se documentan sesgos especificos, pero al derivar de un modelo base de gran escala puede heredar sesgos presentes en los datos de entrenamiento originales.
- Alucinacion: aunque el ajuste mejora la conformidad con esquemas, no se garantiza la veracidad de los valores extraidos; se recomienda validacion posterior en produccion.
- Contexto: la longitud de contexto no esta especificada en la informacion disponible; el ejemplo de despliegue usa `--ctx-size 16384`, lo que sugiere un contexto practico de al menos 16K tokens, pero no se confirma el maximo.
- Licencia: Apache-2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base google/gemma-4-26b-a4b-it para confirmar compatibilidad.
- Cuantizacion: las versiones Q4_K_M y Q5_K_M pueden degradar ligeramente la precision respecto al modelo en safetensors; no se han publicado metricas de la degradacion por cuantizacion.
- Formato: al ser GGUF, esta orientado a llama.cpp y no a frameworks como vLLM o TGI sin conversion adicional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismExtract-GGUF
- Modelo base del ajuste: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismExtract
- Modelo original de Google: google/gemma-4-26b-a4b-it (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- llama.cpp: no se proporciona URL directa en la informacion disponible
