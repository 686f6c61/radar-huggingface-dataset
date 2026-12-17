# expandaix/expand-extract-small

## Resumen

Expand Extract small es un modelo especializado en extraccion estructurada de informacion a partir de documentos. Lo desarrolla expandaix y se distribuye como un adaptador LoRA (rango 32 en todas las capas lineales del modelo de lenguaje) junto con unas cabezas de extraccion entrenadas especificamente, sobre el modelo base google/gemma-4-E2B-it. El problema que resuelve es concreto: dado un documento en texto plano y un conjunto de campos tipados (text, number, date, time, datetime, duration o list), devuelve un valor por campo o null cuando el documento no lo contiene.

Su relevancia radica en el enfoque de decodificacion: las cabezas leen el documento una vez y redactan todos los campos en paralelo, cada uno como continuacion independiente del prompt compartido, y el modelo acepta los tokens de los borradores donde coinciden con lo que el propio modelo escribiria de forma greedy. Esto permite obtener respuestas del propio modelo en pocas pasadas por peticion, con una latencia medida de 0,109 segundos por peticion en una A100 y un Extract Index de 83,25 sobre el formato de evaluacion con las preguntas de SQuAD 2.0 barajadas (1.997 peticiones). Es una de tres variantes: small, medium y large.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Gemma 4 E2B) mas cabezas de extraccion |
| Parametros totales | No disponible (el repositorio ocupa 0,3 GB; el modelo base es Gemma 4 E2B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, heads.safetensors) y PEFT |

## Arquitectura y entrenamiento

El modelo combina un adaptador LoRA de rango 32 aplicado a todas las capas lineales del modelo de lenguaje Gemma 4 E2B con unas cabezas de extraccion propias (fichero heads.safetensors y configuracion turion_extract.json). El mecanismo de inferencia es un esquema de borrador y verificacion: las cabezas leen el documento una vez y redactan todos los campos en paralelo, principalmente apuntando al texto que responde a cada campo; despues el modelo escribe todos los campos en paralelo como continuaciones independientes del prompt compartido y adopta los tokens de los borradores donde coinciden con lo que el modelo generaria de forma greedy. Las respuestas finales son las respuestas greedy del propio modelo, en unas pocas pasadas por peticion.

El entrenamiento utilizo los splits de entrenamiento de seis conjuntos de datos publicos (SQuAD 2.0, DROP, TAT-QA, CUAD, CORD v2 y Few-NERD) mas documentos sinteticos, excluyendo todo documento que aparezca en Extract Index para evitar contaminacion de la evaluacion. El adaptador y las cabezas se entrenaron conjuntamente en una primera fase, y despues las cabezas se reentrenaron sobre las propias respuestas del modelo con el adaptador congelado. El pipeline de entrenamiento esta publicado en el repositorio de GitHub del proyecto. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Extraccion estructurada de campos tipados: text, number (con unidad y decimales opcionales), date, time, datetime, duration (con unidad) y list.
- Devolucion de null cuando el documento no contiene el valor solicitado para un campo.
- Instrucciones por campo para desambiguar que valor se busca (por ejemplo, distinguir el numero de pedido del cliente del numero de factura).
- Procesamiento de documentos en texto plano con multiples campos extraidos en paralelo en una misma peticion.
- Generacion de texto conversacional (pipeline text-generation) heredada del modelo base Gemma 4 E2B.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Extraccion de datos de facturas: el modelo recibe el texto de una factura y un esquema con numero de factura, importe total con unidad y decimales, fecha de emision, plazo de pago en dias y numero de pedido; devuelve los valores tipados o null si faltan, como se muestra en el ejemplo de la model card.
- Procesamiento de contratos: usando el esquema de campos de CUAD (parte del entrenamiento), se pueden extraer clausulas, fechas y partes contratantes de contratos en texto plano, con la ventaja de que los campos ausentes se marcan como null en lugar de inventarse.
- Digitalizacion de recibos y tickets: con el dominio de CORD v2 en el entrenamiento, extraccion de importes, fechas y lineas de compra de texto OCR de recibos, devolviendo listas cuando el campo es de tipo list.
- Extraccion de entidades nombradas: el entrenamiento con Few-NERD permite extraer entidades de texto libre mediante campos tipados, integrándose en pipelines de enriquecimiento de documentos.
- Preguntas sobre tablas y documentos financieros: con TAT-QA y DROP en el entrenamiento, el modelo puede responder preguntas de extraccion sobre tablas convertidas a texto, devolviendo el valor exacto o null.
- Clasificacion y extraccion en lote de alta velocidad: con 0,109 segundos por peticion en una A100 y una sola GPU de unos 11 GB, es adecuado para procesar miles de documentos por hora en pipelines de ingestion de datos.
- Integracion en pipelines de datos estructurados: el paquete expand-extract expone una API Python (ExtractModel.load y model.extract) que acepta un diccionario con el estado del documento y los campos, lo que facilita su insercion en flujos ETL existentes.

## Benchmarks y rendimiento

| Modelo | Base | Extract Index | Segundos por peticion |
|---|---|---|---|
| small (este modelo) | Gemma 4 E2B | 83,25 | 0,109 |
| medium | Gemma 4 E4B | 86,38 | 0,150 |
| large | Gemma 4 12B | 89,45 | 0,272 |

El Extract Index se mide con las preguntas de SQuAD 2.0 barajadas, sobre 1.997 peticiones, y los tiempos corresponden a una A100 con una peticion cada vez. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: unos 11 GB para este modelo (small) en una GPU NVIDIA, segun la model card.
- GPU recomendadas: una NVIDIA GPU con al menos 11 GB de VRAM; los tiempos medidos son en una A100.
- Compatibilidad con GPU de consumo: no se indica explicitamente, pero 11 GB de VRAM queda por debajo de tarjetas como la RTX 4090 (24 GB) y cerca del limite de una RTX 3080 (10 GB), que seria insuficiente segun la cifra indicada.
- Sistema operativo: Linux.
- Opciones de despliegue: el paquete expand-extract (instalado con uv) ejecuta los pesos con el decodificador con el que fueron medidos y descarga el modelo base fijado en el primer uso. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones soportadas.
- Latencia y throughput: 0,109 segundos por peticion en una A100 con una peticion cada vez.
- Nota operativa: la carga del modelo compila todas las formas de pasada, lo que tarda varios minutos; el modelo base Gemma esta restringido, por lo que hay que aceptar sus terminos en su pagina y autenticarse con hf auth login.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Extract Index | Licencia |
|---|---|---|---|---|---|
| expand-extract small | Gemma 4 E2B | No disponible | No disponible | 83,25 | Apache-2.0 |
| expand-extract medium | Gemma 4 E4B | No disponible | No disponible | 86,38 | Apache-2.0 |
| expand-extract large | Gemma 4 12B | No disponible | No disponible | 89,45 | Apache-2.0 |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado para extraccion de campos tipados; su uso como generador de texto general no esta evaluado en la informacion disponible.
- Las respuestas son las respuestas greedy del modelo base, por lo que hereda los sesgos y riesgos de alucinacion de Gemma 4 E2B, aunque el mecanismo de null para campos ausentes esta pensado para reducir invenciones.
- El paquete de inferencia solo documenta soporte para Linux con una GPU NVIDIA; no se mencionan alternativas en CPU, macOS u otras plataformas.
- El modelo base Gemma 4 E2B esta restringido en Hugging Face: es necesario aceptar sus terminos y autenticarse antes de usar el adaptador.
- La carga inicial del modelo requiere varios minutos para compilar las formas de pasada.
- No se documentan los idiomas soportados; el entrenamiento se realizo sobre conjuntos de datos mayoritariamente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- La licencia del adaptador es Apache-2.0, y los datos de entrenamiento tienen licencias CC BY-SA 4.0, CC BY 4.0 y Apache-2.0; conviene revisar las obligaciones de atribucion y comparticion de los conjuntos CC BY-SA si se redistribuye el modelo o los datos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026, por lo que la validacion por parte de la comunidad es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expandaix/expand-extract-small
- Modelo medium: https://huggingface.co/expandaix/expand-extract-medium
- Modelo large: https://huggingface.co/expandaix/expand-extract-large
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio del paquete y pipeline de entrenamiento: https://github.com/expandai/expand-extract
- Blog post con el metodo y resultados: https://expand.ai/blog/fast-accurate-structured-data-from-documents
