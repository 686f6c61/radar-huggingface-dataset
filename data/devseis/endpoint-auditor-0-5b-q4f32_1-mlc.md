# Devseis/endpoint-auditor-0.5b-q4f32_1-MLC

## Resumen

Devseis Endpoint Auditor 0.5B es un modelo de lenguaje pequeno (SLM) afinado por Devseis a partir de Qwen2.5-0.5B-Instruct, especializado en redactar hallazgos de auditoria de seguridad para endpoints conforme a ISO 27001, GDPR y el Reglamento Europeo de IA. Su proposito es generar explicaciones, valoraciones de riesgo, pasos de remediacion y resumenes ejecutivos a partir de evidencias recogidas por codigo, ejecutandose integramente en el dispositivo (navegador via WebLLM o aplicacion de escritorio), de modo que la evidencia de auditoria nunca abandona el equipo.

Esta version v0.6 es un reentrenamiento de v0.5 disenado especificamente para sobrevivir a la cuantizacion de 4 bits que usan los runtimes de navegador. Segun la model card, v0.5 respondia bien en precision completa pero generaba salidas invalidas al redondearse a 4 bits; v0.6 incorpora un proceso de entrenamiento con cuantizacion consciente (QAT simulado) que reproduce el redondeo q4f16_1 en cada paso hacia adelante. El resultado es una build q4f32_1 de unos 300 MB que alcanza un 100 % de JSON valido y respuestas fundamentadas en el conjunto de prueba retenido.

El modelo no decide veredictos ni calcula puntuaciones: el codigo de la aplicacion determina el estado de cumplimiento y las coincidencias de vulnerabilidades, y el modelo solo explica y redacta. Con 0,5 mil millones de parametros y licencia Apache-2.0, esta pensado como componente de un pipeline de auditoria con verificacion posterior, no como asesor legal autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), afinado con LoRA |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3072 tokens (longitud de ejemplos de entrenamiento); contexto nativo del base no confirmado en la informacion disponible |
| Tipos de cuantizacion | q4f32_1 (4 bits, build publicada); q4f16_1 (usada en entrenamiento QAT); q0f16 (precision completa, para v0.3) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLC-LLM (compilado para WebLLM); repo de 0,7 GB |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura de Qwen2.5-0.5B-Instruct, un transformer decoder-only, por lo que WebLLM puede reutilizar su libreria de runtime precompilada para Qwen2.5-0.5B q4f32_1 y solo sustituir los pesos. El afinado se realizo mediante LoRA con rango 16 y alpha 32, lo que supone 8,8 millones de parametros entrenables, sobre 800 ejemplos sinteticos balanceados por tarea, sistema operativo y estado, con una longitud de 3072 tokens. El entrenamiento se ejecuto unicamente en CPU (un MacBook Pro Intel de 4 nucleos, PyTorch 2.2 con atencion eager), con learning rate 2e-4, una epoca y 100 pasos de 8 ejemplos, alcanzando una perdida de validacion final de 0,0149.

La innovacion principal es el entrenamiento con cuantizacion consciente: cada paso hacia adelante aplica el redondeo exacto q4f16_1 (`train_lora.py --qat4`), de forma que el modelo aprende a producir JSON valido bajo las condiciones reales de la build de 4 bits. La conversion se realizo con `training/mlc_quantize.py` y se valido contra las builds oficiales de mlc-ai del modelo base: disposicion de tensores identica, q0f16 byte a byte identica, escalas de 4 bits identicas bit a bit y entre el 99,6 % y el 99,8 % de los valores de 4 bits identicos (el resto difiere en un paso por empates de redondeo). Los datos de entrenamiento son sinteticos (dataset `Devseis/endpoint-auditor-synthetic`, revision v0.5, licencia CC BY 4.0).

## Capacidades

- Generacion de texto estructurado: responde con un unico objeto JSON segun esquemas de respuesta (`ANSWER_SCHEMAS`) para las tareas `finding`, `summary` y `ai_classification`.
- Redaccion de hallazgos de auditoria: explica cada hallazgo, valora el riesgo y propone pasos de correccion y verificacion adaptados al sistema operativo del dispositivo.
- Mapeo normativo: vincula hallazgos a referencias de ISO 27001, GDPR y EU AI Act (cita titulos de controles ISO 27001, sin reproducir el texto de la norma).
- Resumenes ejecutivos: redacta la sintesis del informe de auditoria.
- Clasificacion de herramientas de IA bajo el EU AI Act, incluyendo herramientas y flags de aprobacion.
- Decodificacion restringida: funciona con `response_format` de tipo `json_object` con esquema, necesaria para obtener JSON valido en builds de 4 bits.
- Ejecucion en dispositivo: disenado para WebLLM en navegador y para la aplicacion de escritorio Arx, sin salida de datos.
- Capacidades multilingues: limitadas al ingles.
- No soporta tool calling general, vision, audio ni modo de razonamiento extendido; su alcance es el de un generador de texto especializado.

## Casos de uso

- Auditoria de endpoints en escritorio: la aplicacion Arx recoge evidencias del equipo y el modelo redacta cada hallazgo con explicacion, riesgo y remediacion; al ejecutarse en local, la evidencia sensible no sale del ordenador, lo que encaja con requisitos de confidencialidad de auditorias ISO 27001.
- Comprobacion de cumplimiento en movil: la app movil usa la build de 4 bits para generar informes en el propio telefono, sin conexion a servidores externos.
- Generacion de informes ejecutivos de seguridad: a partir de los datos estructurados que produce el codigo, el modelo compone el resumen para direccion, con los huecos y puntuaciones calculados por codigo.
- Mapeo de hallazgos a marcos normativos: el modelo asigna referencias ISO 27001, GDPR y EU AI Act a cada hallazgo, util para equipos de compliance que necesitan trazabilidad normativa rapida.
- Clasificacion de herramientas de IA segun el EU AI Act: identifica herramientas y flags de aprobacion en inventarios de IA de una organizacion, como paso previo a una revision humana.
- Asistencia en pipelines de DevSecOps: integrado como componente de generacion de texto en herramientas de escaneo de endpoints, con verificacion de fidelidad y fallback a plantilla si la respuesta no pasa el control.
- Despliegue en entornos con GPU sin matematicas de 16 bits: la build q4f32_1 esta pensada para chips graficos que no soportan operaciones de 16 bits, donde la version en precision completa falla.

## Benchmarks y rendimiento

Resultados sobre ejemplos de prueba retenidos (`training/evaluate.py`, decodificacion greedy). "Grounded" indica que la respuesta pasa la misma comprobacion de fidelidad que usa la aplicacion; "fields match" indica coincidencia en check id, estado y riesgo (hallazgos), puntuacion y principales carencias (resumenes), y herramientas y flags de aprobacion (clasificacion de IA).

Modelo base (Qwen2.5-0.5B-Instruct sin afinar):

| Tarea | n | JSON valido | Grounded | Fields match |
|---|---|---|---|---|
| ai_classification | 4 | 0 % | 0 % | 0 % |
| chat | 38 | 100 % | 95 % | 0 % |
| finding | 15 | 0 % | 0 % | 0 % |
| summary | 3 | 0 % | 0 % | 0 % |
| **Total** | 60 | **63 %** | **60 %** | **0 %** |

Este modelo (v0.6):

| Tarea | n | JSON valido | Grounded | Fields match |
|---|---|---|---|---|
| ai_classification | 4 | 100 % | 100 % | 100 % |
| chat | 38 | 100 % | 100 % | 92 % |
| finding | 15 | 100 % | 100 % | 100 % |
| summary | 3 | 100 % | 100 % | 100 % |
| **Total** | 60 | **100 %** | **100 %** | **95 %** |

Adicionalmente, la model card indica que en builds de 4 bits sin decodificacion restringida se obtuvieron 0 de 6 respuestas fundamentadas, frente a 5 de 6 con decodificacion restringida (la sexta se corto por limite de tokens, ya ampliado). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 300 MB para la build de 4 bits; el repo completo ocupa 0,7 GB.
- GPU recomendadas: cualquier GPU con soporte de WebGPU en navegador; la build q4f32_1 esta pensada para chips graficos sin matematicas de 16 bits.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 0,5 B en 4 bits; tambien se ejecuta en CPU (el entrenamiento se hizo en un Intel de 4 nucleos).
- Opciones de despliegue: WebLLM (`@mlc-ai/web-llm`) en navegador, aplicacion de escritorio Arx, y MLC-LLM en general; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Devseis Endpoint Auditor 0.5B (v0.6) | 0,5 B | 3072 tokens (entrenamiento) | Auditoria ISO 27001 / GDPR / EU AI Act, en dispositivo | Apache-2.0 | Hugging Face (MLC-LLM) |
| Qwen2.5-0.5B-Instruct | 0,5 B | contexto nativo del base | Asistente general, multilingue | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | contexto nativo del base | Asistente general, multilingue | Apache-2.0 | Hugging Face |

Frente al modelo base, la diferencia medible esta en las tareas estructuradas: el base obtiene 0 % de JSON valido en `finding`, `summary` y `ai_classification`, mientras que este modelo alcanza el 100 % en las tres. No se dispone de datos de comparacion con otros modelos especializados en auditoria de seguridad en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con evidencia sintetica: la redaccion del mundo real varia, por lo que la comprobacion de fidelidad y el fallback a plantilla de la aplicacion son imprescindibles.
- Con 0,5 B de parametros no es fiable para aritmetica ni ranking; la aplicacion aporta puntuaciones y carencias principales desde codigo.
- Sin decodificacion restringida, las builds de 4 bits producen JSON invalido; el uso en produccion debe imponer el esquema de respuesta.
- Solo ingles: no hay soporte documentado de otros idiomas, lo que limita su uso en entornos hispanohablantes sin traduccion previa.
- No es asesoramiento legal ni certificacion: cita titulos de controles ISO 27001 pero no reproduce el texto de la norma.
- Las respuestas deben verificarse contra la evidencia (numeros, check id, estado, referencias, nombres de herramientas) antes de usarse; si falla la comprobacion, se sustituyen por plantilla.
- La version v0.6 rinde peor que v0.3 en precision completa para resumenes; la eleccion de version depende del hardware (v0.6 en 4 bits para chips sin 16 bits, v0.3 en q0f16 para el resto).
- El chat web de Arx para el que se entreno v0.5/v0.6 se retiro el 2026-10-14.
- Licencia Apache-2.0 permite uso comercial, pero se solicita atribucion ("Devseis Endpoint Auditor by Devseis").

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Devseis/endpoint-auditor-0.5b-q4f32_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Devseis/endpoint-auditor-synthetic
- Aplicacion Arx (Space): https://huggingface.co/spaces/Devseis/Arx
- Documentacion del componente LLM: https://huggingface.co/spaces/Devseis/Arx/blob/main/docs/MODEL_LLM.md
- Repositorio del modelo (referencia de la model card): https://huggingface.co/Devseis/endpoint-auditor-0.5b
