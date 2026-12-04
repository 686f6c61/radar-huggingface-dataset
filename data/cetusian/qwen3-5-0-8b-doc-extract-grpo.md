# cetusian/qwen3.5-0.8b-doc-extract-grpo

## Resumen

El modelo `cetusian/qwen3.5-0.8b-doc-extract-grpo` es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario cetusian. Su objetivo es especializar un modelo pequeno en la tarea de extraccion estructurada de documentos: recibe un texto no estructurado (correo electronico, recibo, escaneo de credencial, aviso escolar) junto con un JSON Schema en el system prompt y debe devolver exactamente el objeto JSON que el esquema describe.

La relevancia del modelo radica en su eficiencia: con solo 60 pasos de GRPO en una unica GPU L40S (27 minutos), el porcentaje de campos correctos sobre 500 documentos de test pasa del 67,6% al 87,8%. El modelo base, de tan solo 0,8 mil millones de parametros, es capaz de ejecutarse en un portatil, lo que lo convierte en una opcion atractiva para despliegues en el borde o en entornos con recursos limitados.

Se distribuye como adaptador PEFT en formato safetensors bajo licencia Apache-2.0, y esta pensado para combinarse con el modelo base mediante `transformers` + `peft`. La tarea se evalua sobre el dataset LiquidAI/structured-extraction, que cubre 30 tipos de documento y 16 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16) sobre transformer decoder-only Qwen3.5-0.8B |
| Parametros totales | 0,8 mil millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (presupuesto de entrenamiento) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen3.5) |
| Idiomas soportados | no disponible oficialmente; el dataset de entrenamiento cubre 16 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado sobre Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parametros. El entrenamiento se realizo con GRPO (Group Relative Policy Optimization), una variante de aprendizaje por refuerzo sin modelo critico, usando el motor Surogate Engine (Apache-2.0) con el comando `surogate grpo-colocate` en una unica GPU L40S. La configuracion emplea 16 documentos por paso con 8 rollouts por documento, respuestas de hasta 512 tokens y el modo thinking desactivado (`enable_thinking=False`).

Los datos de entrenamiento provienen del dataset LiquidAI/structured-extraction (Apache-2.0), que contiene 6.000 documentos de entrenamiento y 500 de test en 30 tipos y 16 idiomas, cada uno con su propio JSON Schema de 6 a 13 campos de nivel superior. Se entrenaron 5.888 documentos que caben en un contexto de 2.048 tokens con espacio para la respuesta. La funcion de recompensa es la fraccion de campos de nivel superior cuyo valor normalizado coincide con el gold (fechas en formato YYYY-MM-DD, horas en HH:MM, importes como numeros); un JSON invalido puntua 0. La innovacion principal es el uso de RL para corregir dos fallos sistematicos del base: devolver el esquema rellenado en lugar del objeto, y copiar fechas y horas en el formato original en vez del solicitado.

## Capacidades

- Extraccion estructurada de documentos a JSON conforme a un esquema proporcionado en el system prompt.
- Generacion de texto y seguimiento de instrucciones complejas (herencia del modelo base Qwen3.5-0.8B).
- Normalizacion de formatos: fechas a YYYY-MM-DD, horas a HH:MM, importes como numeros.
- Manejo de documentos multilingues (el dataset de entrenamiento cubre 16 idiomas, incluidos aleman, coreano, etc.).
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (el modo thinking se desactiva durante el entrenamiento).
- Capacidades de vision o audio: no disponibles (modelo puramente de texto).
- Capacidad especial: rechazo implicito de respuestas invalidas (el reward penaliza JSON malformado, lo que incentiva salidas parseables).

## Casos de uso

- Extraccion de datos de facturas y recibos: el modelo recibe el texto OCR de un recibo y un esquema con campos como fecha, importe, proveedor e impuestos, y devuelve el JSON normalizado listo para insertar en un ERP.
- Procesamiento de correos electronicos para CRM: con un esquema de contacto (nombre, empresa, telefono, correo), el modelo extrae los datos de firmas y cuerpos de correo en multiples idiomas y los normaliza.
- Digitalizacion de avisos escolares o administrativos: a partir de un aviso en coreano o aleman, extrae fechas, horas y lugares en el formato solicitado por el esquema, algo que el modelo base hacia mal.
- Escaneo de credenciales de eventos o tarjetas de visita: extrae nombre, cargo, empresa, telefono y direccion de un texto OCR de una credencial, como se muestra en el ejemplo de la model card.
- Pipeline de ingestion de documentos en produccion: al ser un modelo de 0,8B ejecutable en portatil, puede desplegarse en el borde o en contenedores ligeros para preprocesar documentos antes de enviarlos a sistemas mayores.
- Enriquecimiento de datos en lotes: procesar grandes volumenes de documentos de 30 tipos distintos con esquemas variables, usando el mismo adaptador y cambiando solo el system prompt.
- Prototipado rapido de extraccion con esquemas personalizados: gracias a su bajo coste de inferencia, permite iterar sobre esquemas sin necesidad de reentrenar.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 500 documentos de test (campos de nivel superior correctos, decodificacion greedy):

| Modelo / paso | Campos correctos (500 docs) |
|---|---|
| Qwen3.5-0.8B base | 67,6% |
| Tras 20 pasos GRPO | 84,5% |
| Tras 40 pasos GRPO | 86,4% |
| Tras 60 pasos GRPO (final) | 87,8% |

Verificacion externa con `transformers` + `peft` sobre los primeros 48 documentos de test:

| Modelo | Campos correctos (48 docs) |
|---|---|
| Base | 77,6% |
| Adaptador final | 91,6% |

Nota: 2 de los 48 documentos empeoraron tras el entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,8B en bfloat16 ocupa aproximadamente 1,6 GB; en cuantizacion de 8 bits, unos 0,8 GB; en 4 bits, unos 0,4 GB. El adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en una NVIDIA L40S. Para inferencia, una RTX 3060 de 12 GB o superior es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado), vLLM (con soporte de adaptadores LoRA), llama.cpp / Ollama (tras fusionar el adaptador con el base y convertir a GGUF), TGI.
- Latencia y throughput estimados: no disponibles de forma oficial; el entrenamiento de 60 pasos con 16 documentos x 8 rollouts tardo 27 minutos en una L40S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cetusian/qwen3.5-0.8b-doc-extract-grpo | 0,8B + LoRA | 2.048 | Extraccion estructurada via GRPO | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Modelo generalista | Apache-2.0 (segun base) | Hugging Face |
| Alternativas especializadas en extraccion JSON de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores de extraccion estructurada en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se realiza solo sobre campos de nivel superior; dentro de listas (asistentes, lineas de detalle) un pequeno error penaliza el campo completo, y el modelo aun tiende a aplanar listas de objetos en listas de cadenas.
- Documentos de hasta aproximadamente 2.000 tokens; documentos mas largos quedan fuera del contexto de entrenamiento.
- Resultados basados en una unica ejecucion y una unica semilla, por lo que la robustez estadistica no esta demostrada.
- Riesgo de alucinacion: el modelo puede inventar valores si el documento no contiene el campo solicitado; no se documenta un mecanismo de abstenccion.
- Sesgos conocidos: no documentados en la model card; al heredar del base Qwen3.5-0.8B, puede arrastrar sus sesgos.
- Limitaciones de idioma: aunque el dataset cubre 16 idiomas, no se especifica el rendimiento por idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen3.5-0.8B.
- Requiere `enable_thinking=False` y el system prompt especifico del entorno `environments/doc-extract` para reproducir los resultados; otros prompts pueden degradar el rendimiento.
- El adaptador no incluye los pesos del modelo base; es necesario descargar Qwen/Qwen3.5-0.8B por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/qwen3.5-0.8b-doc-extract-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Repositorio Surogate Engine: https://github.com/invergent-ai/surogate
- Configuraciones del kit de extraccion: https://github.com/invergent-ai/surogate/blob/main/examples/kits/extract
- Entorno de extraccion de documentos: https://github.com/invergent-ai/surogate/blob/main/environments/doc-extract/doc_extract.py
- Documentacion paso a paso: https://docs.surogate.ai/engine/examples/kits/extract/
