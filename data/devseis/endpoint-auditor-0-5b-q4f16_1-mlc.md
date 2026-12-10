# Devseis/endpoint-auditor-0.5b-q4f16_1-MLC

## Resumen

Devseis Endpoint Auditor 0.5B es un modelo de lenguaje pequeno (0.5B parametros) afinado por Devseis a partir de Qwen/Qwen2.5-0.5B-Instruct mediante LoRA. Su proposito es redactar hallazgos de auditoria de seguridad en endpoints (ordenadores y telefonos) alineados con ISO 27001, GDPR y el Reglamento Europeo de IA (EU AI Act). El modelo no decide veredictos: recibe evidencia ya recogida por codigo y se limita a explicar cada hallazgo, puntuar el riesgo, redactar pasos de correccion y verificacion para el sistema operativo del dispositivo, mapear referencias normativas y generar el resumen ejecutivo.

La version publicada aqui es la v0.6, cuantizada en q4f16_1 para ejecutarse en el navegador mediante WebLLM y MLC-LLM, con un peso aproximado de 300 MB en 4 bits. La v0.6 es un reentrenamiento de la v0.5 disenado especificamente para sobrevivir al redondeo a 4 bits: la v0.5 respondia bien en precision completa pero generaba salidas degeneradas al cuantizar. El entrenamiento incluyo QAT (quantization-aware training) con el redondeo exacto q4f16_1 en cada forward pass.

La relevancia del modelo radica en su enfoque de privacidad por diseno: la inferencia ocurre en el dispositivo (aplicacion de escritorio Arx y comprobacion en telefono), de modo que la evidencia de auditoria nunca sale del equipo. Es un caso de uso muy acotado y con salvaguardas externas (validacion de grounding y plantillas de respaldo), no un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptado con LoRA |
| Parametros totales | 0.5B (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3072 tokens (longitud de entrenamiento); contexto nativo del base Qwen2.5-0.5B: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | q4f16_1 (publicada), q4f32_1 y q0f16 (mencionadas para despliegue en la app) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLC-LLM (runtime WebLLM); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura de Qwen2.5-0.5B-Instruct (transformer decoder-only), por lo que WebLLM puede reutilizar la libreria de runtime precompilada del Qwen2.5-0.5B q4f16_1; solo cambian los pesos. El ajuste se realizo con LoRA de rango 16 y alpha 32 (8,8 millones de parametros entrenables), learning rate 2e-4, una epoca y 100 pasos de 8 ejemplos, sobre 800 ejemplos sinteticos balanceados por tarea, sistema operativo y estado, con 3072 tokens de longitud. El entrenamiento se ejecuto solo en CPU (un MacBook Pro Intel de 4 nucleos, PyTorch 2.2, atencion eager), con una perdida de validacion final de 0.0149.

La innovacion tecnica principal es el entrenamiento consciente de cuantizacion (QAT) con el redondeo exacto q4f16_1 aplicado en cada forward pass (`train_lora.py --qat4`). La conversion se hizo con `training/mlc_quantize.py` y se verifico contra las builds oficiales de mlc-ai del modelo base: mismo layout de tensores, q0f16 byte a byte identico, escalas de 4 bits identicas bit a bit y entre el 99,6 % y el 99,8 % de valores de 4 bits identicos (el resto difiere en un paso por empates de redondeo). Los datos de entrenamiento son sinteticos (dataset `Devseis/endpoint-auditor-synthetic`, revision v0.5, licencia CC BY 4.0); no se menciona RLHF ni DPO.

## Capacidades

- Redaccion de hallazgos de auditoria (`finding`): explicacion del hallazgo, valoracion de riesgo, pasos de correccion y verificacion adaptados al sistema operativo del dispositivo.
- Mapeo de hallazgos a referencias de ISO 27001, GDPR y EU AI Act (cita titulos de controles ISO 27001, sin reproducir el texto de la norma).
- Generacion de resumen ejecutivo (`summary`) a partir de la evidencia recogida.
- Clasificacion de herramientas de IA bajo el EU AI Act (`ai_classification`), incluyendo herramientas y flags de aprobacion.
- Salida estructurada: responde con un unico objeto JSON validado contra esquemas (`ANSWER_SCHEMAS`); se recomienda decodificacion restringida (`response_format` con `json_object` y schema).
- Conversacion (`chat`) en ingles, con formato de prompt tipo retrieval construido por la app.
- No realiza tool calling ni function calling de proposito general; no es multimodal; no tiene modo thinking.
- Multilingue: solo ingles.

## Casos de uso

- Auditoria de cumplimiento en escritorio: la app Arx recoge la evidencia del endpoint y el modelo redacta cada hallazgo con su referencia ISO 27001, de forma que el informe se genera sin que la evidencia salga del ordenador.
- Comprobacion de privacidad en telefono: ejecucion en el dispositivo (WebLLM) para generar hallazgos GDPR a partir de la evidencia local, manteniendo los datos personales fuera de servidores externos.
- Clasificacion de herramientas de IA bajo el EU AI Act: el modelo etiqueta herramientas detectadas en el equipo y propone flags de aprobacion, apoyandose en el codigo para los veredictos.
- Generacion de resumen ejecutivo para direccion: convierte el conjunto de hallazgos en un resumen con puntuacion y principales carencias, aunque los numeros los aporta el codigo.
- Guias de remediacion por sistema operativo: redacta pasos de correccion y verificacion especificos del SO del dispositivo para cada hallazgo.
- Informes en entornos con GPU sin matematicas de 16 bits: la build q4f32_1 permite ejecutar en chips graficos donde la v0.3 fallaba, cubriendo equipos de gama baja.
- Prototipado de asistentes de cumplimiento offline: sirve como ejemplo de pipeline LoRA + QAT + MLC para desplegar modelos pequenos en navegador con salida JSON validada.

## Benchmarks y rendimiento

Evaluacion sobre ejemplos de test reservados (`training/evaluate.py`, decodificacion greedy). *Grounded* = supera la misma comprobacion de fidelidad que usa la app; *fields match* = coinciden check id / estado / riesgo (hallazgos), puntuacion y principales carencias (resumenes), herramientas y flags de aprobacion (IA).

Modelo base (Qwen2.5-0.5B-Instruct, sin afinar):

| Tarea | n | JSON valido | Grounded | Fields match |
|---|---|---|---|---|
| ai_classification | 4 | 0% | 0% | 0% |
| chat | 38 | 100% | 95% | 0% |
| finding | 15 | 0% | 0% | 0% |
| summary | 3 | 0% | 0% | 0% |
| **total** | 60 | **63%** | **60%** | **0%** |

Este modelo (v0.6, build de 4 bits):

| Tarea | n | JSON valido | Grounded | Fields match |
|---|---|---|---|---|
| ai_classification | 4 | 100% | 100% | 100% |
| chat | 38 | 100% | 100% | 92% |
| finding | 15 | 100% | 100% | 100% |
| summary | 3 | 100% | 100% | 100% |
| **total** | 60 | **100%** | **100%** | **95%** |

Sin decodificacion restringida, las builds de 4 bits producen JSON invalido (0 de 6 con grounding); con ella, 5 de 6 (el sexto se corto por limite de tokens, ya elevado). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 300 MB en 4 bits; la build q0f16 en precision completa ocupa mas (no se indica cifra exacta).
- Ejecucion en navegador via WebLLM, que requiere WebGPU; tambien puede desplegarse con el runtime MLC-LLM.
- Cabe en GPU de consumo y en chips graficos integrados; la build q4f32_1 esta pensada para chips sin matematicas de 16 bits.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion proporcionada; el caso de uso es cliente, no servidor.
- Opciones de despliegue: WebLLM / MLC-LLM (libreria `@mlc-ai/web-llm`), app de escritorio Arx y comprobacion en telefono. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Devseis Endpoint Auditor 0.5B | 0.5B | 3072 (entrenamiento) | Auditoria ISO 27001/GDPR/AI Act, salida JSON, on-device | Apache-2.0 | Hugging Face (MLC/WebLLM) |
| Qwen2.5-0.5B-Instruct | 0.5B | no disponible en la informacion | Asistente generalista | Apache-2.0 | Hugging Face |
| Otros modelos de auditoria/compliance de 0.5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con alternativas especializadas en cumplimiento no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia medible es el salto en JSON valido (63 % a 100 %), grounding (60 % a 100 %) y coincidencia de campos (0 % a 95 %) en el conjunto de test propio.

## Limitaciones y advertencias

- Entrenado sobre evidencia sintetica; la redaccion del mundo real varia. La comprobacion de grounding y la plantilla de respaldo de la app mitigan el riesgo.
- Con 0,5B parametros no es fiable para aritmetica ni ranking; la app aporta puntuaciones y carencias principales desde codigo.
- No es asesoramiento legal ni certificacion; cita titulos de controles ISO 27001 pero no reproduce el texto de la norma.
- Solo ingles.
- Requiere decodificacion restringida con esquema JSON para producir salidas validas en 4 bits.
- Las versiones q4f16_1 y q4f32_1 estan pensadas para la app Arx; en precision completa (q0f16) los resumenes de la v0.6 son mas debiles que los de la v0.3, por lo que la app usa v0.3 en ese caso.
- El chat web de Arx para el que se entreno la v0.5/v0.6 se retiro el 2026-10-14.
- Riesgo de alucinacion en referencias y pasos de remediacion si se usa fuera del pipeline de validacion previsto.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Devseis/endpoint-auditor-0.5b-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Devseis/endpoint-auditor-synthetic
- Space de la app Arx: https://huggingface.co/spaces/Devseis/Arx
- Documentacion del modelo en la app: https://huggingface.co/spaces/Devseis/Arx/blob/main/docs/MODEL_LLM.md
- WebLLM (MLC-LLM): https://github.com/mlc-ai/web-llm
