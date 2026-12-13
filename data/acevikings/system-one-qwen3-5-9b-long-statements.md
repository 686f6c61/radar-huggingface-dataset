# AceVikings/system-one-qwen3.5-9b-long-statements

## Resumen

System One Qwen3.5-9B Long Statements es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario AceVikings, orientado a la extraccion de datos estructurados en formato JSON a partir de texto no estructurado. El modelo recibe en un unico mensaje de usuario el texto fuente (transcripciones OCR, hilos de correo, transcripciones de conversaciones), la tarea a realizar y un JSON Schema, y devuelve la salida estructurada conforme a ese esquema.

Se trata de un checkpoint experimental derivado del modelo base de 9B parametros de Qwen, con 8.953.803.264 parametros en pesos BF16 fusionados bajo la arquitectura nativa Qwen3_5ForCausalLM. El ajuste se ha realizado sobre un piloto de 1.000 registros, en el que se sustituyeron 112 ejemplos sinteticos de extractos bancarios por versiones mas largas que contenian entre 119 y 172 transacciones, con 250 actualizaciones supervisadas del optimizador.

El interes del modelo reside en su especializacion: en lugar de un uso generalista, apunta a un caso concreto de produccion como es la extraccion fiable de campos a partir de documentos largos y densos, con soporte de esquemas JSON arbitrarios y un modo de extraccion de una sola pasada (thinking desactivado). Es relevante para pipelines de automatizacion documental que necesitan salida estructurada y verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer causal, nativa de Qwen3.5) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos exportados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura nativa Qwen3_5ForCausalLM del modelo base Qwen/Qwen3.5-9B (revision de origen `c202236235762e1c871ad0ccb60c8ee5ba337b9a`). El checkpoint es el resultado de fusionar el adaptador ajustado con los pesos del modelo base y exportar los pesos de generacion de texto junto con la configuracion, el tokenizador de Qwen y la plantilla de chat. Carga directamente en versiones recientes de Transformers o vLLM.

El entrenamiento consistio en un piloto de 1.000 registros con 250 actualizaciones supervisadas del optimizador. La particularidad del experimento es la sustitucion de 112 ejemplos sinteticos de extractos bancarios por versiones de mayor longitud, con entre 119 y 172 transacciones cada una, lo que desplaza el foco hacia documentos largos y densos. No se documentan en la informacion disponible detalles sobre el volumen total de tokens, la composicion completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Extraccion de datos estructurados en JSON a partir de texto libre, guiada por un JSON Schema proporcionado en el mismo mensaje.
- Procesamiento de entradas heterogeneas: transcripciones OCR, hilos de correo electronico y transcripciones de conversaciones.
- Cumplimiento de esquemas: el modelo intenta ajustar la salida al esquema solicitado, si bien la fidelidad depende del documento y de los campos pedidos.
- Extraccion de una sola pasada: recomienda temperatura 0 y `chat_template_kwargs.enable_thinking = false` para evitar razonamiento intermedio.
- Generacion de texto conversacional heredada del modelo base Qwen3.5-9B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de transacciones bancarias: el modelo se entreno especificamente con extractos largos de 119 a 172 transacciones, por lo que es adecuado para convertir extractos en JSON con campos como fecha, importe, concepto y saldo, alimentando sistemas de conciliacion contable.
- Digitalizacion de facturas y recibos desde OCR: se le pasa el texto OCR junto con un esquema de factura y devuelve los campos estructurados, reduciendo el trabajo de post-procesado en pipelines de captura documental.
- Procesamiento de hilos de correo: extraer entidades, acuerdos, fechas y responsables de conversaciones de correo largas para alimentar un CRM o un sistema de seguimiento de incidencias.
- Analisis de transcripciones de conversaciones: convertir transcripciones de llamadas o reuniones en registros estructurados (participantes, decisiones, acciones) para su almacenamiento y consulta.
- Automatizacion de ingesta en bases de datos: al devolver JSON conforme a un esquema, la salida puede insertarse directamente en una base de datos relacional o en un almacen documental sin transformaciones manuales.
- Enriquecimiento de documentos en pipelines ETL: integrado en un flujo de procesamiento por lotes, el modelo extrae campos de miles de documentos y los normaliza segun un esquema comun.
- Validacion de formularios y documentos: comparar los datos declarados por un usuario con los extraidos del documento original para detectar discrepancias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reporta una puntuacion verificada de EvalRouter para este checkpoint experimental.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos (8.953.803.264 parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB para pesos; en 4 bits, en torno a 5-6 GB, aunque la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16 sin compromisos; en consumer, una RTX 4090 (24 GB) puede alojar los pesos BF16 con margen ajustado para contextos cortos.
- Cabe en GPU consumer: si, en tarjetas de 24 GB en BF16 con contextos moderados, o en tarjetas de 12-16 GB si se cuantiza.
- Opciones de despliegue: Transformers y vLLM (indicados en la model card); llama.cpp, Ollama y TGI no se mencionan como soportados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| System One Qwen3.5-9B Long Statements | 8.953.803.264 | no disponible | Extraccion JSON con esquema | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Generacion general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en extraccion estructurada | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con otras alternativas especializadas en extraccion estructurada no esta disponible en la informacion proporcionada. El modelo base Qwen/Qwen3.5-9B es la referencia directa, ya que este checkpoint es un ajuste fino del mismo.

## Limitaciones y advertencias

- Checkpoint experimental: la propia model card lo califica como experimental y sin puntuacion verificada de evaluacion, por lo que no debe asumirse un rendimiento validado en produccion.
- La conformidad con el esquema y la exactitud de los valores dependen del documento y de los campos solicitados; no hay garantia de cumplimiento estricto del JSON Schema.
- Entrenamiento limitado: solo 250 actualizaciones supervisadas sobre 1.000 registros, lo que puede implicar sobreajuste al dominio de extractos bancarios y menor generalizacion a otros tipos documentales.
- Riesgo de alucinacion: al ser un modelo generativo, puede inventar valores ausentes en el documento en lugar de dejarlos vacios, algo critico en extraccion de datos.
- Idiomas soportados no documentados: se desconoce el comportamiento multilingue especifico del ajuste.
- Longitud de contexto no documentada: aunque el entrenamiento enfatiza documentos largos, no se especifica la ventana de contexto efectiva.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el modelo derivado; conviene revisar las condiciones del modelo base Qwen3.5-9B.
- Recomendacion de uso: temperatura 0 y thinking desactivado para extraccion de una sola pasada; otros ajustes pueden degradar la calidad de la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AceVikings/system-one-qwen3.5-9b-long-statements
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
