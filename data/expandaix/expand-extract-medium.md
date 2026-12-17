# expandaix/expand-extract-medium

## Resumen

Expand Extract medium es un modelo de extraccion estructurada de informacion desarrollado por expandaix. Se construye sobre Gemma 4 E4B de Google mediante un adaptador LoRA (rango 32 en todas las capas lineales del modelo de lenguaje) junto con unas cabezas de extraccion propias entrenadas para leer un documento y devolver un valor por cada campo tipado solicitado, o `null` si el documento no contiene esa informacion.

El modelo forma parte de una familia de tres tamanos (small sobre Gemma 4 E2B, medium sobre Gemma 4 E4B y large sobre Gemma 4 12B). Su innovacion principal es un mecanismo de borrador paralelo: las cabezas leen el documento una vez y redactan todos los campos a la vez, apuntando mayoritariamente al texto que responde cada campo; despues el modelo escribe todos los campos en paralelo como continuaciones independientes de un prompt compartido y acepta los tokens de los borradores cuando coinciden con lo que el propio modelo generaria de forma greedy.

Es relevante porque aborda un cuello de botella habitual en pipelines de extraccion documental: la latencia. Con 86,38 de Extract Index sobre las 1.997 peticiones de SQuAD 2.0 con preguntas barajadas, procesa una peticion en 0,150 segundos en una A100, un orden de magnitud por debajo de los enfoques autoregresivos campo a campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 E4B (transformer) con adaptador LoRA (rango 32 en todas las capas lineales) y cabezas de extraccion |
| Parametros totales | no disponible (el repositorio pesa 0,4 GB; solo contiene adaptador y cabezas, no los pesos base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `heads.safetensors`), configuracion en `adapter_config.json` y `turion_extract.json` |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (LoRA, rango 32 sobre todas las capas lineales del modelo de lenguaje) acoplado a Gemma 4 E4B-it, complementado con unas cabezas de extraccion y una configuracion (`turion_extract.json`) que lee el codigo de las cabezas. El flujo de inferencia tiene dos fases: primero las cabezas leen el documento una sola vez y generan borradores para todos los campos solicitados, apuntando principalmente a los fragmentos de texto que contienen la respuesta; despues el modelo escribe todos los campos en paralelo, cada uno como continuacion independiente del prompt compartido, aceptando los tokens de los borradores alli donde coinciden con la salida greedy del modelo. Las respuestas finales son siempre las del propio modelo en modo greedy, en unas pocas pasadas por peticion.

El entrenamiento utilizo los splits de entrenamiento de seis datasets publicos: SQuAD 2.0, DROP, TAT-QA, CUAD, CORD v2 y Few-NERD, mas documentos sinteticos, excluyendo todo documento que aparece en el conjunto de evaluacion Extract Index. El adaptador y las cabezas se entrenaron conjuntamente en una primera fase; despues las cabezas se reentrenaron sobre las propias respuestas del modelo con el adaptador congelado. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Extraccion estructurada de campos tipados: `text`, `number`, `date`, `time`, `datetime`, `duration` y `list`, con unidad, decimales e instrucciones opcionales por campo.
- Devolucion de `null` cuando el documento no contiene el dato solicitado (capacidad de abstenerse, heredada del entrenamiento con SQuAD 2.0 y DROP).
- Extraccion sobre documentos en texto plano, con preguntas o campos que pueden barajarse sin degradar el resultado (evaluado con preguntas de SQuAD 2.0 barajadas).
- Generacion de texto conversacional y pipeline `text-generation` (heredado del modelo base Gemma 4 E4B-it).
- Entrenado sobre dominios variados: factoides (SQuAD 2.0), razonamiento sobre parrafos (DROP), tablas financieras (TAT-QA), contratos (CUAD), recibos (CORD v2) y reconocimiento de entidades (Few-NERD).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Extraccion de campos de facturas: a partir del texto de una factura se piden `invoice_number`, `total` (number con unidad EUR y 2 decimales), `issued` (date), `payment_term` (duration en dias) y `po_number`; el modelo devuelve `null` en el campo ausente, como en el ejemplo de la model card.
- Procesamiento de contratos: uso de los datos de CUAD para extraer clausulas, fechas de vigencia y partes firmantes de contratos en texto plano, con latencia de 0,150 s por peticion en A100, adecuado para lotes de miles de documentos.
- Automatizacion de recibos y tickets: entrenado con CORD v2, extrae importes, fechas y lineas de detalle de recibos en texto OCR, con tipos `number`, `date` y `list`.
- Enriquecimiento de formularios y QA documental: dado un documento y un conjunto de campos barajados, responde todos en una sola pasada paralela, lo que reduce el coste frente a lanzar una llamada por campo.
- Extraccion de entidades tipadas: uso de Few-NERD para poblar campos de tipo entidad (personas, organizaciones, ubicaciones) en pipelines de normalizacion de datos.
- Analisis de informes financieros y tablas: uso de TAT-QA para extraer magnitudes y comparativas de tablas convertidas a texto, con soporte de unidad y decimales.
- Razonamiento sobre parrafos: uso de DROP para campos que requieren operaciones simples sobre el texto (conteos, comparaciones) antes de devolver el valor.

## Benchmarks y rendimiento

| Modelo | Base | Extract Index | Segundos por peticion |
|---|---|---|---|
| expand-extract-small | Gemma 4 E2B | 83,25 | 0,109 |
| expand-extract-medium | Gemma 4 E4B | 86,38 | 0,150 |
| expand-extract-large | Gemma 4 12B | 89,45 | 0,272 |

Extract Index medido sobre SQuAD 2.0 con las preguntas barajadas, 1.997 peticiones, en una A100 y una peticion cada vez. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB para este modelo (medium), segun la documentacion del paquete `expand-extract`.
- GPU: una NVIDIA GPU; las mediciones de latencia se hicieron en una A100. No se especifican requisitos para H100, RTX 4090 u otras.
- Cabe en GPU de consumo: no se indica; con 16 GB de VRAM es compatible con tarjetas de 16 GB o mas, pero no se confirma en la informacion disponible.
- Despliegue: el paquete `expand-extract` (repositorio GitHub de expandai), que descarga los pesos y el modelo base fijado en el primer uso. Requiere Linux, una GPU NVIDIA y `uv`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,150 s por peticion en A100, una peticion cada vez; no se publica throughput en lote.
- Nota operativa: la carga del modelo compila todas las formas de pasada primero y tarda varios minutos.

## Comparativa con modelos similares

| Modelo | Base | Extract Index | Segundos por peticion | Licencia |
|---|---|---|---|---|
| expand-extract-small | Gemma 4 E2B | 83,25 | 0,109 | Apache-2.0 |
| expand-extract-medium | Gemma 4 E4B | 86,38 | 0,150 | Apache-2.0 |
| expand-extract-large | Gemma 4 12B | 89,45 | 0,272 | Apache-2.0 |

La comparativa se limita a los otros dos tamanos de la misma familia; no se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador y las cabezas (0,4 GB); es imprescindible descargar el modelo base `google/gemma-4-E4B-it`, que esta restringido (gated): hay que aceptar los terminos de Gemma en su pagina y autenticarse con `hf auth login`.
- El modelo esta disenado para extraccion de campos tipados y devuelve `null` cuando no encuentra el dato; no es un modelo de chat generalista ni se documentan capacidades de razonamiento libre.
- La evaluacion publicada se limita al Extract Index sobre SQuAD 2.0 con preguntas barajadas; no hay datos sobre otros dominios, idiomas ni documentos fuera del conjunto de entrenamiento.
- No se especifican los idiomas soportados; el entrenamiento se hizo con datasets mayoritariamente en ingles (SQuAD 2.0, DROP, CUAD, CORD v2, Few-NERD), por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion en campos no presentes: el mecanismo de borradores y la generacion greedy reducen la deriva, pero no se publican tasas de falsos positivos.
- Dependencia de un decodificador concreto: los pesos se midieron con el decodificador del paquete `expand-extract`; usarlos con otro runtime puede cambiar el comportamiento.
- La licencia Apache-2.0 cubre el adaptador y las cabezas, pero el uso del modelo base queda sujeto a los terminos de Gemma de Google.
- La carga inicial tarda varios minutos por la compilacion de formas de pasada, lo que afecta a despliegues con arranque en frio frecuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expandaix/expand-extract-medium
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante small: https://huggingface.co/expandaix/expand-extract-small
- Variante large: https://huggingface.co/expandaix/expand-extract-large
- Repositorio del paquete: https://github.com/expandai/expand-extract
- Blog post: https://expand.ai/blog/fast-accurate-structured-data-from-documents
