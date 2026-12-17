# expandaix/expand-extruct-large

## Resumen

Expand Extruct large es un modelo especializado en extraccion estructurada de informacion, desarrollado por expandaix. Se trata de un adaptador LoRA de rango 32 entrenado sobre el modelo base google/gemma-4-12B-it, acompanado de unas cabezas de extraccion (extraction heads) propietarias que permiten, dado un documento en texto plano y un conjunto de campos tipados, devolver un valor por campo o `null` cuando el documento no contiene la informacion solicitada.

El modelo forma parte de una familia de tres tamanos (small sobre Gemma 4 E2B, medium sobre Gemma 4 E4B y large sobre Gemma 4 12B) y esta disenado para resolver un problema concreto de produccion: la extraccion fiable de datos estructurados a partir de documentos no estructurados (facturas, contratos, formularios, informes financieros) con baja latencia y alta precision.

Su relevancia radica en el enfoque hibrido: las cabezas leen el documento una sola vez y redactan borradores de todos los campos (principalmente apuntando al texto que responde a cada campo), y despues el modelo genera todos los campos en paralelo como continuaciones independientes del prompt compartido, aceptando los tokens de los borradores donde coinciden con su propia generacion greedy. Segun el autor, esto reduce drasticamente el coste frente a la generacion autoregresiva campo a campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32 sobre todas las capas lineales del modelo de lenguaje) + cabezas de extraccion sobre Gemma 4 12B |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 12B; el repo ocupa 0,7 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; el despliegue oficial usa el paquete `expand-extruct` con el modelo base fijado) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `heads.safetensors`), configuracion en `adapter_config.json` y `turion_extract.json`, tokenizer en `tokenizer.json` / `tokenizer_config.json` / `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo combina un adaptador LoRA de rango 32 aplicado a todas las capas lineales del modelo de lenguaje Gemma 4 12B con unas cabezas de extraccion (extraction heads) entrenadas conjuntamente. Las cabezas procesan el documento una unica vez y generan borradores para cada campo solicitado, apuntando mayoritariamente al texto que contiene la respuesta. Posteriormente, el modelo genera todos los campos en paralelo como continuaciones independientes del prompt compartido y adopta los tokens de los borradores cuando coinciden con lo que el propio modelo escribiria en modo greedy. El resultado son las respuestas greedy del modelo, obtenidas en unas pocas pasadas por peticion.

El entrenamiento se realizo con los splits de entrenamiento de seis datasets publicos (SQuAD 2.0, DROP, TAT-QA, CUAD, CORD v2 y Few-NERD) mas documentos sinteticos, excluyendo explicitamente cualquier documento que aparezca en el conjunto de evaluacion Extract Index. El adaptador y las cabezas se entrenaron primero de forma conjunta y despues las cabezas se reentrenaron sobre las propias respuestas del modelo con el adaptador congelado. El pipeline de entrenamiento esta disponible en el repositorio de GitHub del proyecto. La model card no detalla el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Extraccion estructurada de campos tipados: `text`, `number`, `date`, `time`, `datetime`, `duration` y `list`, con unidad, decimales e instrucciones opcionales por campo.
- Devolucion de `null` cuando el documento no contiene el valor solicitado (comportamiento entrenado con SQuAD 2.0, que incluye preguntas sin respuesta).
- Generacion en paralelo de todos los campos de una peticion, con reutilizacion de borradores para acelerar la decodificacion.
- Procesamiento de documentos en texto plano (facturas, contratos, informes, formularios).
- Capacidad conversacional y de generacion de texto heredada del modelo base Gemma 4 12B-it.
- Soporte de instrucciones por campo para desambiguar que valor extraer.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Extraccion de campos de facturas: a partir del texto de una factura se solicitan `invoice_number`, `total` (number con unidad EUR y 2 decimales), `issued` (date), `payment_term` (duration en dias) y `po_number`, devolviendo `null` si el numero de pedido no aparece. El ejemplo oficial de la model card reproduce exactamente este escenario.
- Procesamiento de contratos legales: usando el entrenamiento sobre CUAD, el modelo puede extraer clausulas y obligaciones de contratos en texto plano mediante campos de tipo `text` y `list`, adecuado para revision documental a escala.
- Analisis de informes financieros: gracias al entrenamiento sobre TAT-QA y DROP, puede extraer magnitudes numericas, fechas y respuestas a preguntas de razonamiento sobre tablas y texto financiero.
- Digitalizacion de recibos y tickets: el entrenamiento sobre CORD v2 permite extraer importes, fechas y lineas de detalle de tickets en texto plano con tipos `number`, `date` y `list`.
- Extraccion de entidades nombradas: el entrenamiento sobre Few-NERD habilita la extraccion de entidades tipadas (personas, organizaciones, lugares) mediante campos `text` o `list`.
- Enriquecimiento de pipelines de datos: integrado como paso de extraccion en un ETL, el modelo convierte documentos no estructurados en registros JSON tipados con baja latencia (0,272 s por peticion en una A100, una peticion a la vez) y un Extract Index de 89,45 sobre SQuAD 2.0 con preguntas barajadas.
- Respuestas a preguntas sobre documentos: el entrenamiento sobre SQuAD 2.0 permite formular preguntas como campos y obtener la respuesta o `null` si no esta en el documento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Extract Index (SQuAD 2.0, preguntas barajadas, 1.997 peticiones) | 89,45 |
| Segundos por peticion (una A100, una peticion a la vez) | 0,272 |
| Comparacion interna: small (Gemma 4 E2B) | Extract Index 83,25 / 0,109 s |
| Comparacion interna: medium (Gemma 4 E4B) | Extract Index 86,38 / 0,150 s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 26 GB para este modelo, segun la model card (incluye el modelo base Gemma 4 12B y las cabezas).
- GPU recomendada: NVIDIA A100 (los tiempos de referencia se midieron en una A100).
- Compatibilidad con GPU de consumo: no se documenta; los 26 GB de VRAM superan la memoria de las GPU de consumo habituales (RTX 4090 con 24 GB queda por debajo del requisito indicado).
- Sistema operativo: Linux.
- Despliegue: el paquete oficial `expand-extruct` (instalado con `uv`) descarga los pesos y el modelo base fijado en el primer uso y ejecuta el decoder con el que se midio el modelo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,272 s por peticion en una A100 con una peticion a la vez.
- Nota de arranque: la carga del modelo compila todas las formas de las pasadas, lo que tarda varios minutos.
- Requisito de acceso: el modelo base Gemma 4 12B-it esta restringido, por lo que hay que aceptar sus terminos en Hugging Face e iniciar sesion con `hf auth login`.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Extract Index | Licencia |
|---|---|---|---|---|---|
| Expand Extruct large | Gemma 4 12B | No disponible (adaptador sobre 12B) | No disponible | 89,45 | Apache-2.0 |
| Expand Extruct medium | Gemma 4 E4B | No disponible | No disponible | 86,38 | Apache-2.0 |
| Expand Extruct small | Gemma 4 E2B | No disponible | No disponible | 83,25 | Apache-2.0 |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo.
- Riesgo de alucinacion: el modelo esta entrenado para devolver `null` cuando el documento no contiene el dato, pero no se publican tasas de falsos positivos ni de valores inventados.
- La lista de idiomas soportados no esta disponible; los datasets de entrenamiento son mayoritariamente en ingles, lo que puede limitar el rendimiento en otros idiomas.
- La longitud de contexto no esta documentada.
- El tokenizer incluido en el repositorio difiere ligeramente del tokenizer actual de Gemma 4 12B en Hugging Face; la model card indica que debe usarse el del repositorio.
- El despliegue oficial requiere Linux, una GPU NVIDIA con unos 26 GB de VRAM, `uv` y acceso autenticado al modelo base restringido.
- La carga inicial del modelo tarda varios minutos por la compilacion de las formas de las pasadas.
- Aunque la licencia del adaptador es Apache-2.0, el uso esta sujeto a los terminos del modelo base Gemma 4 12B-it de Google.
- Los pesos de las cabezas de extraccion derivan de Turion Extract alpha (Turion AI, Apache-2.0), segun los creditos de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expandaix/expand-extruct-large
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio del paquete y pipeline: https://github.com/expandai/expand-extruct
- Blog post con metodologia y resultados: https://expand.ai/blog/fast-accurate-structured-data-from-documents
- Modelo small: https://huggingface.co/expandaix/expand-extruct-small
- Modelo medium: https://huggingface.co/expandaix/expand-extruct-medium
