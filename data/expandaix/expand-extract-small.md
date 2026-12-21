# expandaix/expand-extract-small

## Resumen

Expand Extruct Small es un modelo de extraccion estructurada de informacion desarrollado por Expandaix. Se construye sobre el modelo base Google Gemma 4 E2B (version instruct) mediante un adaptador LoRA de rango 32 aplicado a todas las capas lineales del modelo de lenguaje, junto con unas cabezas de extraccion propias entrenadas por el autor. El modelo recibe un documento en texto plano y un conjunto de campos tipados (texto, numero, fecha, hora, fecha-hora, duracion o lista) y devuelve un valor por campo, o `null` cuando el documento no contiene esa informacion.

Forma parte de una familia de tres tamanos (small, medium y large) basados respectivamente en Gemma 4 E2B, E4B y 12B. En la metrica propia del autor, Extract Index (SQuAD 2.0 con las preguntas barajadas, 1.997 peticiones), small obtiene 83,25 puntos y 0,109 segundos por peticion en una A100 ejecutando una peticion cada vez. Es relevante porque propone un enfoque hibrido de extraccion: las cabezas leen el documento una vez y redactan todos los campos apuntando al texto que los responde, y despues el modelo genera los campos en paralelo como continuaciones independientes del mismo prompt, aprovechando los borradores donde coinciden con su propia generacion voraz.

El modelo esta publicado bajo licencia Apache-2.0, con un repositorio de 0,3 GB que contiene el adaptador, las cabezas, la configuracion y el tokenizador. La inferencia se realiza mediante el paquete `expand-extruct`, que descarga los pesos y el modelo base fijado en el primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32 en todas las capas lineales del modelo de lenguaje) sobre Google Gemma 4 E2B-it, mas cabezas de extraccion propias |
| Parametros totales | No disponible (el repositorio ocupa 0,3 GB; el modelo base es Gemma 4 E2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `heads.safetensors`), mas `adapter_config.json`, `turion_extract.json`, `tokenizer.json`, `tokenizer_config.json` y `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo combina un adaptador LoRA de rango 32 sobre todas las capas lineales del modelo de lenguaje Gemma 4 E2B-it con unas cabezas de extraccion entrenadas por el autor. Las cabezas leen el documento una sola vez y redactan todos los campos, principalmente apuntando al texto que responde a cada uno. A continuacion, el modelo escribe todos los campos en paralelo, cada uno como una continuacion independiente del prompt compartido, y adopta los tokens de los borradores cuando coinciden con lo que el propio modelo generaria de forma voraz. Las respuestas finales son las respuestas voraces del modelo, obtenidas en unas pocas pasadas por peticion. El diseno de las cabezas y del formato de prompt proviene de Turion Extract alpha (Turion AI, Apache-2.0).

El entrenamiento utilizo los splits de entrenamiento de seis conjuntos de datos publicos (SQuAD 2.0, DROP, TAT-QA, CUAD, CORD v2 y Few-NERD) junto con documentos sinteticos, excluyendo todo documento que aparezca en Extract Index. El adaptador y las cabezas se entrenaron conjuntamente en una primera fase; despues, las cabezas se reentrenaron sobre las propias respuestas del modelo con el adaptador congelado. El pipeline de entrenamiento esta disponible en el repositorio de GitHub del proyecto.

## Capacidades

- Extraccion estructurada de campos tipados: texto, numero (con unidad y numero de decimales opcionales), fecha, hora, fecha-hora, duracion (con unidad) y lista.
- Devolucion de `null` cuando el documento no contiene el dato solicitado, lo que permite distinguir ausencia de informacion de valor vacio.
- Instrucciones opcionales por campo para desambiguar que valor extraer.
- Generacion de todos los campos en paralelo como continuaciones independientes del mismo prompt, con reutilizacion de los borradores de las cabezas cuando coinciden con la generacion voraz.
- Procesamiento de documentos en texto plano como entrada.
- Capacidades conversacionales y de generacion de texto heredadas del modelo base Gemma 4 E2B-it (pipeline `text-generation`).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de facturas: a partir del texto de una factura se definen campos como numero de factura, importe total con unidad y decimales, fecha de emision, plazo de pago en dias y numero de orden de compra; el modelo devuelve cada valor o `null` si no aparece, lo que encaja con documentos reales donde algunos campos faltan.
- Procesamiento de contratos: sobre textos contractuales se pueden pedir campos como partes intervinientes, fecha de vigencia, penalizaciones o clausulas de renovacion, aprovechando el entrenamiento con CUAD (conjunto de contratos legales).
- Analisis de recibos y tickets: la inclusion de CORD v2 en el entrenamiento y los tipos `number` con unidad y `date` permiten extraer importes, fechas y conceptos de recibos en texto plano.
- Extraccion de respuestas sobre tablas y documentos financieros: el entrenamiento con TAT-QA y DROP cubre preguntas y campos que requieren razonar sobre tablas y pasajes, util en informes financieros.
- Reconocimiento de entidades en texto libre: el uso de Few-NERD en el entrenamiento respalda la extraccion de entidades nombradas tipadas mediante campos de texto con instrucciones.
- Extraccion por lotes de baja latencia: con 0,109 segundos por peticion en una A100 (una peticion cada vez) y 1.997 peticiones procesadas en la evaluacion, el modelo es adecuado para pipelines de ingesta documental de alto volumen donde el coste por documento importa.
- Clasificacion y normalizacion de campos: los tipos `date`, `time`, `datetime` y `duration` con unidad permiten normalizar valores heterogeneos (por ejemplo, "30 days" a duracion de 30 dias) sin postprocesado adicional.

## Benchmarks y rendimiento

| Metrica | Small (este modelo) | Medium | Large |
|---|---|---|---|
| Modelo base | Gemma 4 E2B | Gemma 4 E4B | Gemma 4 12B |
| Extract Index | 83,25 | 86,38 | 89,45 |
| Segundos por peticion (A100, una cada vez) | 0,109 | 0,150 | 0,272 |

Extract Index se calcula con las preguntas de SQuAD 2.0 barajadas, sobre las 1.997 peticiones completas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB para este modelo (small), segun la model card.
- GPU: el autor indica Linux y una GPU NVIDIA; las mediciones de latencia se hicieron en una A100.
- GPU de consumo: no se especifica compatibilidad con GPU de consumo; los 11 GB estimados quedan por encima de tarjetas de 8 GB y dentro del rango de tarjetas de 12 GB o mas, pero no hay confirmacion del autor.
- Despliegue: el paquete `expand-extruct` (Python, gestionado con `uv`) ejecuta estos pesos con el decodificador con el que se midieron; descarga los pesos y el modelo base fijado en el primer uso. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisito adicional: el modelo base Gemma 4 E2B-it esta restringido (gated), por lo que hay que aceptar los terminos de Gemma en su pagina y autenticarse con `hf auth login`.
- Arranque: la carga compila primero todas las formas de las pasadas, lo que tarda varios minutos.
- Latencia y throughput: 0,109 segundos por peticion en una A100 con una peticion cada vez; no se proporciona throughput en lote.

## Comparativa con modelos similares

| Modelo | Base | Extract Index | Segundos por peticion | Licencia |
|---|---|---|---|---|
| Expand Extruct Small (este) | Gemma 4 E2B | 83,25 | 0,109 | Apache-2.0 |
| Expand Extruct Medium | Gemma 4 E4B | 86,38 | 0,150 | No disponible en la informacion |
| Expand Extruct Large | Gemma 4 12B | 89,45 | 0,272 | No disponible en la informacion |

No se dispone de datos de otros modelos de extraccion estructurada comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo hereda los del modelo base Gemma 4 E2B-it, no documentados en la informacion proporcionada.
- Riesgo de alucinacion: el diseno mitiga la extraccion de valores inexistentes devolviendo `null` y apoyandose en los borradores de las cabezas, pero no se documentan tasas de error ni garantias.
- Cobertura de idiomas: no disponible; los conjuntos de entrenamiento son mayoritariamente en ingles (SQuAD 2.0, DROP, TAT-QA, CUAD, CORD v2, Few-NERD), lo que sugiere un rendimiento inferior fuera del ingles, aunque el autor no lo declara.
- Contexto: la longitud maxima de contexto no esta publicada, lo que limita planificar documentos largos.
- Dependencia del decodificador: los pesos estan pensados para ejecutarse con el paquete `expand-extruct` y su decodificador; no se garantiza el comportamiento con otros runners.
- Restriccion del modelo base: Gemma 4 E2B-it es un modelo restringido que exige aceptar sus terminos y autenticarse, lo que anade un paso operativo al despliegue.
- Tiempo de arranque: la compilacion inicial de todas las formas de las pasadas tarda varios minutos, relevante en entornos efimeros o serverless.
- Licencia: el adaptador y las cabezas se publican como Apache-2.0, pero el uso queda sujeto tambien a los terminos del modelo base Gemma.
- Datos de entrenamiento con licencias CC BY-SA y CC BY: SQuAD 2.0, DROP y Few-NERD son CC BY-SA 4.0; TAT-QA, CUAD y CORD v2 son CC BY 4.0; conviene revisar obligaciones de atribucion si se redistribuyen derivados.

## Enlaces

- Hugging Face: https://huggingface.co/expandaix/expand-extract-small
- Modelo medium: https://huggingface.co/expandaix/expand-extruct-medium
- Modelo large: https://huggingface.co/expandaix/expand-extruct-large
- Repositorio del paquete y pipeline: https://github.com/expandai/expand-extruct
- Blog post con metodo y resultados: https://expand.ai/blog/fast-accurate-structured-data-from-documents
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
