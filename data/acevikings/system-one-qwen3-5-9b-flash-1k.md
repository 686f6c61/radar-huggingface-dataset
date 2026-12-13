# AceVikings/system-one-qwen3.5-9b-flash-1k

## Resumen

System One Qwen3.5-9B Flash 1K es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario AceVikings, orientado especificamente a la extraccion de datos estructurados en formato JSON a partir de texto no estructurado. El modelo recibe en un unico mensaje de usuario el texto fuente (transcripciones OCR, hilos de correo, transcripciones de conversaciones), la tarea a realizar y un JSON Schema, y devuelve una respuesta que debe ajustarse a dicho esquema.

Se trata de un checkpoint derivado que fusiona el adaptador ajustado con los pesos base y los exporta en BF16 con la arquitectura nativa `Qwen3_5ForCausalLM`, con 8.953.803.264 parametros. El repositorio ocupa 17,9 GB e incluye el tokenizer y la plantilla de chat de Qwen, por lo que carga directamente en versiones recientes de Transformers o vLLM.

Su relevancia es acotada: es un piloto con solo 1.000 registros sinteticos de extraccion y 250 actualizaciones del optimizador, y sus propios resultados de calibracion son modestos (55,99 % de precision ponderada por complejidad en hojas y 26/30 respuestas validas contra esquema en un panel de 30 casos). Es util como base para experimentacion en pipelines de extraccion, no como solucion de produccion validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer causal, familia Qwen 3.5) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a` de Qwen/Qwen3.5-9B y conserva su arquitectura nativa de transformer causal para generacion de texto. El proceso de ajuste consistio en entrenar un adaptador sobre 1.000 registros sinteticos de extraccion estructurada durante 250 actualizaciones del optimizador, para despues fusionar el adaptador con los pesos base y exportar el resultado en BF16 junto con el tokenizer y la plantilla de chat originales.

No se documentan en la informacion disponible detalles sobre el volumen total de tokens de entrenamiento, la composicion exacta del dataset sintetico, ni el uso de RLHF o DPO. La innovacion principal del checkpoint es operativa mas que arquitectonica: el formato de instruccion de un solo turno (texto fuente + tarea + JSON Schema en un unico mensaje de usuario) y la recomendacion de desactivar el modo de razonamiento mediante `chat_template_kwargs.enable_thinking = false` con temperatura 0 para lograr extraccion en una sola pasada.

## Capacidades

- Extraccion de JSON estructurado a partir de texto libre, guiada por un JSON Schema proporcionado en el propio mensaje.
- Procesamiento de documentos de origen variado: transcripciones OCR, hilos de correo electronico y transcripciones de conversaciones.
- Generacion de texto conversacional, heredada del modelo base Qwen3.5-9B.
- Cumplimiento de esquema JSON condicionado al documento y a los campos solicitados (el autor lo describe como dependiente del caso).
- Modo de extraccion de una sola pasada con razonamiento desactivado (etiquetas think deshabilitadas via `enable_thinking = false`).
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de campos desde transcripciones OCR: se enviaria el texto reconocido junto con un esquema de facturas o albaranes para obtener un JSON con importes, fechas y emisores; el modelo esta entrenado especificamente para este patron de entrada.
- Procesamiento de hilos de correo: dado un hilo completo y un esquema de incidencias (cliente, asunto, estado, accion requerida), el modelo devuelve un objeto JSON listo para ingestar en un sistema de ticketing.
- Analisis de transcripciones de conversaciones: extraccion de entidades y acuerdos de llamadas de atencion al cliente con un esquema predefinido, aprovechando el formato de mensaje unico texto + tarea + esquema.
- Prototipado de pipelines de document AI: uso como componente de extraccion en pruebas de concepto antes de invertir en modelos mayores, dado su tamano de 9B y su licencia Apache 2.0.
- Normalizacion de datos para ETL: conversion de texto semiestructurado en registros JSON validables contra esquema dentro de un pipeline de datos, con temperatura 0 para maximizar determinismo.
- Generacion de datos sinteticos etiquetados: al estar entrenado sobre registros sinteticos de extraccion, puede servir como generador de pares texto-JSON para aumentar datasets de entrenamiento de otros extractores.
- Evaluacion comparativa de extractores: referencia de linea base de 9B parametros para medir mejoras de modelos mayores en tareas de cumplimiento de esquema.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Precision en hojas ponderada por complejidad | 55,99 % | Panel de calibracion propio de 30 casos, puntuacion SOB local fijada |
| Respuestas validas contra esquema | 26/30 | Panel de calibracion propio de 30 casos |

El autor califica explicitamente estos resultados como de practica. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 9-10 GB de pesos, no verificada por el autor.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 5-6 GB de pesos, no verificada por el autor.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090 o GPUs de 16 GB en cuantizacion agresiva, con margen limitado.
- Cabe en GPU de consumo: si, en RTX 4090 en BF16 con contexto moderado, y en GPUs de 16-24 GB con cuantizacion.
- Opciones de despliegue: Transformers reciente y vLLM, segun indica el autor; llama.cpp u Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| System One Qwen3.5-9B Flash 1K | 8,95 B | no disponible | Extraccion JSON guiada por esquema | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B (base) | 9 B (aproximado) | no disponible | Generacion de texto general | Apache 2.0 (segun el derivado) | Hugging Face |
| Alternativas especializadas en extraccion JSON de ~7-9 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros extractores especializados no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia medible es el ajuste sobre 1.000 registros sinteticos y el formato de instruccion de extraccion en un solo turno.

## Limitaciones y advertencias

- Entrenamiento muy reducido: 1.000 registros sinteticos y 250 pasos de optimizacion, lo que limita la generalizacion a dominios y esquemas no vistos.
- Resultados de calibracion bajos y autoinformados: 55,99 % de precision en hojas y 4 de cada 30 respuestas invalidas contra esquema en el panel del propio autor.
- El cumplimiento de esquema y la precision de valores dependen del documento y de los campos solicitados, segun advierte el autor.
- Sin datos publicados sobre sesgos, tasas de alucinacion, cobertura idiomatica ni longitud de contexto; no se puede garantizar comportamiento fuera del ingles o de los formatos de entrada descritos.
- Riesgo de alucinacion de valores en campos ausentes del texto fuente, inherente a los extractores generativos y no cuantificado por el autor.
- Uso comercial permitido por la licencia Apache 2.0, que se hereda del modelo base; conviene verificar las condiciones del modelo Qwen original antes de desplegar.
- Repositorio sin descargas ni validacion de la comunidad (0 descargas, 0 likes) en el momento de la consulta: no hay evidencia externa de calidad.
- Para extraccion en produccion se recomienda temperatura 0 y razonamiento desactivado; otros ajustes de muestreo no han sido evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/AceVikings/system-one-qwen3.5-9b-flash-1k
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revision del modelo base citada: c202236235762e1c871ad0ccb60c8ee5ba337b9a
