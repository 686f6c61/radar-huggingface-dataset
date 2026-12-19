# HenryBingleton/Gemma-4-E4B-json-repair-V3-GGUF

## Resumen

Gemma-4-E4B-json-repair-V3-GGUF es un ajuste fino mediante LoRA del modelo google/gemma-4-e4b-it, especializado en una tarea muy concreta: recibir JSON roto, ruidoso o contaminado con texto de logs y devolver JSON válido y limpio. Lo publica el usuario HenryBingleton bajo licencia Apache 2.0 y se distribuye exclusivamente en formato GGUF, con un repositorio de 8,0 GB.

El modelo aborda un problema recurrente en pipelines de agentes y function calling: los LLM generan salidas estructuradas con errores de sintaxis (comas faltantes, claves sin comillas, literales de Python o JavaScript, comentarios, texto conversacional alrededor del payload) que rompen el parseo posterior. En lugar de depender únicamente de librerías de reparación basadas en reglas, este modelo aprende a reconstruir el JSON original a partir de datos de entrenamiento sintéticos generados por el autor.

Su relevancia práctica radica en que es un modelo pequeño (clase 4B) que puede ejecutarse en GPU de consumo y en LM Studio, llama.cpp u Ollama, y que según las métricas publicadas por el autor eleva el exact match en un conjunto de test held-out del 78,1% del modelo base al 99,9%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma 4 E4B (detalles internos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (única variante listada en la model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-e4b-it y se ajusta con LoRA sobre el dataset Signal Refinery V3, en su pista de reparación directa: 9.000 filas de entrenamiento (10.000 en total incluyendo la pista de razonamiento). Cada ejemplo empareja un payload JSON deliberadamente dañado con su versión original exacta como respuesta, lo que garantiza que la salida correcta sea construible sin inventar contenido. El dataset cubre 18 dominios (configuraciones de infraestructura, webhooks, llamadas de herramientas de agentes, manifiestos de Kubernetes, entre otros) y 12 recetas de daño; según el autor, aproximadamente el 68% de las filas no pueden repararse con una herramienta basada en reglas.

No se detalla en la información disponible la arquitectura interna del modelo base, el número de tokens de entrenamiento, ni si hubo etapas adicionales de RLHF o DPO. La model card indica que el ajuste se realizó mediante LoRA, pero no especifica rango, alpha ni hiperparámetros.

## Capacidades

- Reparación de JSON roto: cierra llaves y corchetes sin cerrar, añade comas faltantes, pone comillas en claves sin comillas y corrige escapes inválidos.
- Normalización de literales no JSON: convierte `True`, `False`, `None`, `undefined` y similares a `true`, `false`, `null`.
- Eliminación de ruido: descarta comentarios (`//`, `/* */`), líneas de log mezcladas con el payload y texto conversacional del tipo "Sure! Here's the config:".
- Extracción de payload: aísla el objeto JSON relevante cuando viene envuelto en texto libre.
- Soporte de function calling y tool calling como caso de uso principal, ya que los payloads de entrenamiento incluyen llamadas de herramientas de agentes.
- Generación de texto conversacional básica heredada del modelo base.
- Modo de razonamiento: la pista de razonamiento existe en el dataset completo, pero la model card no documenta un modo thinking explícito en esta variante directa.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- Reparación de salidas de LLM en pipelines de agentes: cuando un modelo genera una llamada a herramienta con sintaxis inválida, este modelo puede actuar como paso de saneamiento antes del parseo con `json.loads`, reduciendo fallos en cadenas multi-paso.
- Preprocesado de webhooks y configuraciones: normaliza payloads de infraestructura que llegan con comentarios, literales de Python o logs incrustados, un escenario habitual en sistemas de configuración dinámica.
- Limpieza de manifiestos de Kubernetes y ficheros de configuración: el dataset de entrenamiento incluye este dominio, por lo que el modelo está expuesto a errores típicos como comas finales o claves sin comillas.
- Extracción de datos desde logs: permite recuperar el objeto JSON embebido en líneas de log con marcas de tiempo y niveles de severidad, usando el system prompt de extracción con el que fue entrenado.
- Validación y corrección en CI/CD: integrado como paso previo a la validación de esquemas, puede corregir artefactos JSON generados por herramientas antes de que fallen los tests.
- Prototipado local en LM Studio: al ser un GGUF Q8_0 de clase 4B, permite probar el flujo de reparación en un portátil con GPU de consumo sin depender de APIs externas.
- Saneamiento de respuestas de APIs de terceros: convierte respuestas con formato laxo (comillas simples, valores no estándar) en JSON estricto antes de almacenarlas o reenviarlas.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, ejecutados en LM Studio con temperatura 0 frente al modelo base sin modificar.

Conjunto de test held-out (800 filas no vistas en entrenamiento; se exige coincidencia exacta de claves, valores y anidamiento):

| Metrica | Base Gemma 4 E4B | Este modelo |
|---|---|---|
| Exact match global | 78,1% | 99,9% (799/800) |
| Filas difíciles (no reparables por reglas) | 47,0% | 99,6% (229/230) |
| Tipo de daño más difícil (`v3_full_stack_torture`) | 13,4% (9/67) | 100% |

Wild Test (271 payloads rotos por un LLM de forma espontánea, sin clave de respuestas; se considera aprobado si el JSON es válido, conserva todas las claves y valores y no añade nada nuevo):

| Metrica | Base Gemma 4 E4B | Este modelo |
|---|---|---|
| Aprobado estricto | 55,4% | 62,0% |
| Aprobado laxo (permite conversiones como `0xFF` a `255`) | 63,5% | 72,0% |
| JSON válido | 84,5% | 87,5% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 8,0 GB y la única cuantización listada es Q8_0, por lo que el fichero principal ronda ese tamaño y requiere del orden de 8-10 GB de VRAM para cargarse completo en GPU.
- GPU recomendadas: no especificadas por el autor. Por tamaño de fichero, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) lo alojan con holgura; GPUs de 12 GB pueden requerir descarga parcial a CPU.
- GPU de consumo: sí cabe en GPUs consumer de gama alta con 12 GB o más, y en LM Studio o llama.cpp con offload parcial en GPUs de 8 GB.
- Opciones de despliegue: LM Studio, llama.cpp y Ollama según la model card; al ser GGUF, también es compatible con servidores que soporten ese formato.
- Latencia y throughput: no disponibles. El autor indica ejecución local en LM Studio a temperatura 0, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-E4B-json-repair-V3-GGUF (este) | no disponible (clase 4B) | no disponible | Reparación de JSON | Apache 2.0 | GGUF |
| google/gemma-4-e4b-it (base) | no disponible (clase 4B) | no disponible | Modelo generalista | Apache 2.0 (según el repositorio) | safetensors y derivados |
| Gemma-4-E4B-json-repair-GGUF (V1, mismo autor) | no disponible (clase 4B) | no disponible | Reparación de JSON, versión anterior | Apache 2.0 | GGUF |
| Gemma-4-E4B-json-repair-SR-V5-GGUF (V5, mismo autor) | no disponible (clase 4B) | no disponible | Reparación de JSON, versión más reciente | Apache 2.0 | GGUF |

La comparativa con otros modelos de reparación de JSON de terceros no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El daño real (Wild Test) es más difícil que el sintético: el aprobado estricto baja al 62,0% frente al 99,9% del held-out.
- El modelo a veces envuelve la respuesta en texto adicional o en un bloque de código Markdown; el parseo debe limpiar fences y todo lo que quede fuera de las llaves más externas.
- Elimina por diseño el texto que parece un campo "señuelo" comentado, lo que ocasionalmente puede descartar un valor real adyacente a un comentario.
- Convierte expresiones no JSON (`0xFF`, `1000 / 60`) a números planos, lo que puede alterar la semántica original.
- Al ser un modelo de clase 4B, los payloads muy largos o con anidamiento profundo son más propensos a errores.
- El soporte multilingüe se limita al inglés según la etiqueta del repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el dataset completo Signal Refinery V5 se distribuye aparte de pago (20 dólares en Gumroad) con permiso de fine-tuning comercial; conviene revisar los términos del dataset si se planea reentrenar.
- El recuento de parámetros del repositorio está marcado como no verificado, por lo que no debe inferirse tamaño ni VRAM a partir de él.
- La model card recomienda temperatura 0 y un system prompt específico; desviarse de esa configuración puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-V3-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Versión anterior (V1): https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-GGUF
- Versión más reciente (V5): https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-SR-V5-GGUF
- Muestra gratuita del dataset (100 filas): https://huggingface.co/datasets/HenryBingleton/signal-refinery-json-repair-v3-sample
- Dataset completo (Signal Refinery V5): https://powerstream.gumroad.com
