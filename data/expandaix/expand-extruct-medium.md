# expandaix/expand-extruct-medium

## Resumen

Expand Extruct medium es un modelo especializado en extraccion estructurada de informacion desarrollado por expandaix. Se construye sobre el modelo base google/gemma-4-E4B-it de Google, al que se anade un adaptador LoRA (rango 32) y unas cabezas de extraccion propias entrenadas para leer un documento y devolver un valor tipado por cada campo solicitado, o null cuando el documento no contiene la informacion. El modelo forma parte de una familia de tres tamanos (small, medium y large) y se distribuye como adaptador PEFT en formato safetensors con un peso total de repositorio de aproximadamente 0,4 GB.

La propuesta es relevante porque aborda un problema concreto de produccion: convertir texto no estructurado (facturas, contratos, informes financieros) en datos estructurados con tipos definidos (`text`, `number`, `date`, `time`, `datetime`, `duration`, `list`), unidades y decimales, manteniendo la capacidad de devolver null ante ausencia de datos. En lugar de un prompt generico de extraccion, el modelo usa un mecanismo de cabezas que leen el documento una vez, generan borradores por campo y escriben todos los campos en paralelo, aceptando los tokens de los borradores cuando coinciden con la respuesta greedy del modelo. El modelo se evalua con el Extract Index (86,38 para medium) y reporta 0,150 segundos por peticion en una A100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4 E4B) con adaptador LoRA y cabezas de extraccion |
| Parametros totales | no disponible (adaptador LoRA de rango 32 sobre todas las capas lineales del modelo de lenguaje; el modelo base es Gemma 4 E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se indican cuantizaciones publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, heads.safetensors) + adapter_config.json, turion_extract.json, tokenizer.json, tokenizer_config.json, chat_template.jinja |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E4B y anade un adaptador LoRA de rango 32 aplicado a todas las capas lineales del modelo de lenguaje, junto con unas cabezas de extraccion entrenadas especificamente. El flujo de inferencia combina las cabezas con el decodificador: las cabezas leen el documento una vez y generan borradores para cada campo, principalmente apuntando al texto que responde a cada campo; despues el modelo escribe todos los campos en paralelo, cada uno como continuacion independiente del prompt compartido, y adopta los tokens de los borradores cuando coinciden con lo que el modelo escribiria de forma greedy. Las respuestas finales son las respuestas greedy del propio modelo, obtenidas en unas pocas pasadas por peticion.

El entrenamiento utiliza los splits de entrenamiento de seis datasets publicos (SQuAD 2.0, DROP, TAT-QA, CUAD, CORD v2 y Few-NERD) junto con documentos sinteticos, excluyendo todos los documentos que aparecen en el Extract Index. El adaptador y las cabezas se entrenaron conjuntamente en una primera fase y, posteriormente, las cabezas se reentrenaron sobre las respuestas del propio modelo con el adaptador congelado. El pipeline de entrenamiento esta publicado en el repositorio de GitHub de expand-extruct.

## Capacidades

- Extraccion de campos tipados: `text`, `number` (con unidad y decimales opcionales), `date`, `time`, `datetime`, `duration` y `list`.
- Devolucion de null cuando el documento no contiene el dato solicitado, evitando invencion de valores.
- Soporte de instrucciones por campo (por ejemplo, "The customer purchase order number") para desambiguar.
- Generacion de texto conversacional y text-generation, segun el pipeline declarado.
- Escritura paralela de todos los campos en una misma peticion, con adopcion de borradores cuando coinciden con la respuesta greedy.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Modo de razonamiento explicito o etiquetas think: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Procesamiento de facturas: dado el texto de una factura, extraer numero de factura, importe total con unidad y decimales, fecha de emision y plazo de pago en dias. El modelo devuelve null en campos ausentes, lo que evita valores inventados en documentos incompletos.
- Digitalizacion de contratos: extraer partes, fechas de vigencia, importes y clausulas clave usando campos de tipo `text`, `date` y `number` con instrucciones por campo para desambiguar referencias.
- Extraccion de datos financieros de informes: el entrenamiento incluye TAT-QA, por lo que el modelo esta orientado a preguntas y campos sobre tablas y estados financieros en texto plano.
- Procesamiento de recibos y documentos comerciales: el entrenamiento con CORD v2 apunta a la extraccion de campos de recibos, como totales, fechas y lineas de detalle.
- Reconocimiento de entidades tipadas: el entrenamiento con Few-NERD permite extraer entidades con tipos definidos a partir de texto libre, usando campos `text` y `list`.
- Respuestas a preguntas sobre documentos con posible ausencia de respuesta: el entrenamiento con SQuAD 2.0 y DROP refuerza el comportamiento de devolver null cuando la respuesta no esta en el documento.
- Pipelines de enriquecimiento de datos: integrado mediante la libreria expand-extruct, se puede llamar al modelo por peticion con un JSON de documento y campos, adecuado para procesos batch de normalizacion de datos.

## Benchmarks y rendimiento

| Modelo | Base | Extract Index | Segundos por peticion |
|---|---|---|---|
| expand-extruct-small | Gemma 4 E2B | 83,25 | 0,109 |
| expand-extruct-medium (este modelo) | Gemma 4 E4B | 86,38 | 0,150 |
| expand-extruct-large | Gemma 4 12B | 89,45 | 0,272 |

El Extract Index se mide con las preguntas de SQuAD 2.0 barajadas, sobre 1.997 peticiones. Los tiempos se miden en una A100 con una peticion cada vez. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB para este modelo, segun la model card.
- GPU recomendadas: una NVIDIA GPU en Linux; los tiempos de referencia se midieron en una A100.
- Cabe en GPU de consumo: no disponible (no se indica compatibilidad con RTX 4090 u otras GPU de consumo; los 16 GB estimados sugieren que podria caber en GPU de 24 GB, pero no esta confirmado).
- Opciones de despliegue: la libreria expand-extruct (Linux, una GPU NVIDIA, gestor uv). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,150 segundos por peticion en una A100, una peticion cada vez. La carga del modelo compila todas las formas de pasada primero, lo que tarda varios minutos.
- Requisito adicional: el modelo base Gemma 4 E4B esta restringido (gated), por lo que hay que aceptar los terminos en su pagina y autenticarse con `hf auth login`.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Extract Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| expand-extruct-small | Gemma 4 E2B | no disponible | no disponible | 83,25 | Apache-2.0 | Hugging Face (expandaix) |
| expand-extruct-medium | Gemma 4 E4B | no disponible | no disponible | 86,38 | Apache-2.0 | Hugging Face (expandaix) |
| expand-extruct-large | Gemma 4 12B | no disponible | no disponible | 89,45 | Apache-2.0 | Hugging Face (expandaix) |

No se dispone de comparativas con modelos de extraccion estructurada de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el modelo base Gemma 4 E4B, puede arrastrar los sesgos del mismo.
- Riesgo de alucinacion: el modelo esta disenado para devolver null cuando el documento no contiene el dato, pero no se publican tasas de error ni evaluaciones de falsos positivos.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles; el entrenamiento se realizo sobre datasets mayoritariamente en ingles, por lo que el rendimiento en castellano no esta verificado.
- Restricciones de licencia: el adaptador y las cabezas son Apache-2.0, pero el modelo base Gemma 4 E4B es gated y requiere aceptar los terminos de Google antes de su uso.
- Dependencia de la libreria: los pesos se ejecutan con el decodificador de expand-extruct, que descarga el modelo base fijado en el primer uso; no se garantiza compatibilidad con otros runners.
- Tiempo de arranque: la carga compila todas las formas de pasada, lo que tarda varios minutos.
- Datos de entrenamiento: los splits de entrenamiento excluyen los documentos del Extract Index, pero no se detalla el volumen total de tokens ni la composicion exacta de los documentos sinteticos.
- Uso en produccion: no se publican datos de latencia en otras GPU, ni de throughput en batch, ni de estabilidad ante documentos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expandaix/expand-extruct-medium
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo small: https://huggingface.co/expandaix/expand-extruct-small
- Modelo large: https://huggingface.co/expandaix/expand-extruct-large
- Repositorio GitHub: https://github.com/expandai/expand-extruct
- Blog post: https://expand.ai/blog/fast-accurate-structured-data-from-documents
- Datasets citados: rajpurkar/squad_v2, ucinlp/drop, next-tat/TAT-QA, theatticusproject/cuad-qa, naver-clova-ix/cord-v2, DFKI-SLT/few-nerd (todos en Hugging Face)
