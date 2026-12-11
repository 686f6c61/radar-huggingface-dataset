# Devseis/endpoint-auditor-0.5b-q0f16-MLC

## Resumen

Devseis Endpoint Auditor 0.5B es un modelo de lenguaje pequeno (0,5 mil millones de parametros) afinado por Devseis a partir de Qwen/Qwen2.5-0.5B-Instruct. Su proposito es redactar hallazgos de auditoria de seguridad en endpoints (ordenadores y telefonos) a partir de evidencia recogida por codigo, mapeando cada hallazgo a referencias de ISO 27001, RGPD y el Reglamento Europeo de IA. El modelo no decide veredictos: el codigo de la aplicacion recolecta la evidencia y determina el estado (Compliant / Non-Compliant), y el modelo se limita a explicar, puntuar el riesgo, redactar pasos de correccion y verificacion, y producir el resumen ejecutivo.

La version publicada en este repositorio es la v0.6, una variante cuantizada en 4 bits (q0f16 para WebLLM/MLC) pensada para ejecutarse en el navegador mediante WebLLM y en la aplicacion de escritorio Arx. La v0.6 se reentreno especificamente para sobrevivir al redondeo a 4 bits mediante entrenamiento con cuantizacion consciente (QAT a 4 bits), ya que la v0.5 respondia bien en precision completa pero generaba salidas defectuosas al cuantizarse. El modelo ocupa unos 300 MB en 4 bits y mantiene la misma arquitectura que el modelo base, por lo que reutiliza la libreria de runtime precompilada de WebLLM para Qwen2.5-0.5B.

Es relevante porque demuestra un patron de despliegue en el dispositivo (on-device) para tareas de cumplimiento normativo donde la evidencia de auditoria no puede salir del equipo. La licencia Apache-2.0 y el tamano reducido lo hacen facilmente integrable, aunque su alcance funcional esta deliberadamente acotado a la generacion de texto estructurado en JSON para tres tareas concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), misma que Qwen2.5-0.5B-Instruct |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | q0f16 (16 bits, sin cuantizar) y q4f16_1 / q4f32_1 (4 bits) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | MLC (compilado para MLC-LLM / WebLLM), repo de 2,4 GB |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Dataset de entrenamiento | Devseis/endpoint-auditor-synthetic (revision v0.5, sintetico, CC BY 4.0) |
| Metodo de ajuste | LoRA r=16, alpha=32 (8,8 M parametros entrenables) |
| Libreria | mlc-llm |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del transformer decoder-only de Qwen2.5-0.5B-Instruct; solo cambian los pesos. El ajuste se realizo mediante LoRA con rango 16 y alpha 32, lo que supone 8,8 millones de parametros entrenables. El entrenamiento uso 800 ejemplos sinteticos balanceados por tarea (finding, summary, ai_classification), sistema operativo y estado, con una longitud de 3072 tokens. Se aplico un epoch con learning rate 2e-4 y 100 pasos de 8 ejemplos, sobre una CPU de cuatro nucleos (MacBook Pro Intel, PyTorch 2.2 con atencion eager). La perdida de validacion final fue de 0,0149.

La innovacion tecnica principal es el entrenamiento con cuantizacion consciente (QAT a 4 bits): cada paso hacia adelante pasa por el redondeo exacto de q4f16_1 (`train_lora.py --qat4`), de modo que el modelo aprende a producir respuestas correctas ya redondeadas a 4 bits. La v0.6 se entreno con 100 pasos adicionales sobre 800 ejemplos de la v0.5 con learning rate 1e-4. La conversion a MLC se realizo con `training/mlc_quantize.py` y se valido contra las builds oficiales del modelo base: layout de tensores identico, q0f16 byte a byte identico, escalas de 4 bits identicas bit a bit y entre el 99,6 % y el 99,8 % de los valores de 4 bits identicos (el resto difiere en un paso en empates de redondeo).

## Capacidades

- Generacion de texto estructurado en JSON para tres tareas: `finding` (explicacion de hallazgo, riesgo, pasos de correccion y verificacion, mapeo a ISO 27001 / RGPD / AI Act), `summary` (resumen ejecutivo con puntuacion y principales carencias) y `ai_classification` (clasificacion de herramientas de IA bajo el Reglamento Europeo de IA).
- Redaccion de explicaciones y pasos de remediacion adaptados al sistema operativo del dispositivo.
- Mapeo de hallazgos a referencias normativas (titulos de controles ISO 27001, RGPD, EU AI Act).
- Clasificacion de herramientas de IA segun el EU AI Act.
- Respuesta a prompts de tipo recuperacion (retrieval-style) construidos por la aplicacion.
- Capacidad de chat generica, aunque no es su funcion principal.
- No soporta tool calling ni function calling de forma nativa segun la informacion disponible.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.
- Multilingue limitado al ingles.

## Casos de uso

- Auditoria de endpoints en escritorio: la aplicacion Arx carga el modelo en el dispositivo para redactar hallazgos de cumplimiento a partir de evidencia recogida localmente, de modo que la evidencia no sale del ordenador. Es adecuado por su tamano reducido y su ejecucion on-device.
- Auditoria en telefonos: la comprobacion movil usa la variante de 4 bits para generar explicaciones y pasos de correccion en el propio dispositivo, sin enviar datos a la nube.
- Generacion de resumenes ejecutivos de cumplimiento: el modelo produce el resumen con puntuacion y principales carencias a partir de los datos que le pasa el codigo, util para informes internos de ISO 27001 y RGPD.
- Clasificacion de herramientas de IA bajo el EU AI Act: clasifica herramientas detectadas en el endpoint y genera la justificacion normativa correspondiente.
- Mapeo normativo automatizado: traduce cada hallazgo tecnico a referencias de ISO 27001, RGPD y AI Act, facilitando la trazabilidad en auditorias.
- Redaccion de pasos de remediacion por sistema operativo: genera instrucciones de correccion y verificacion especificas para el SO del dispositivo auditado.
- Integracion en aplicaciones web con WebLLM: al reutilizar el runtime precompilado de Qwen2.5-0.5B q0f16, puede cargarse en el navegador para tareas de generacion de texto estructurado con decodificacion restringida por esquema JSON.

## Benchmarks y rendimiento

Resultados sobre ejemplos de test reservados (decodificacion greedy). *Grounded* indica que pasa la misma comprobacion de fidelidad que usa la aplicacion; *fields match* indica coincidencia en check id / estado / riesgo (findings), puntuacion y principales carencias (summaries), y herramientas y flags de aprobacion (AI).

Modelo base (Qwen2.5-0.5B-Instruct, sin ajuste):

| Tarea | n | JSON valido | Grounded | Fields match |
|---|---|---|---|---|
| ai_classification | 4 | 0 % | 0 % | 0 % |
| chat | 38 | 100 % | 95 % | 0 % |
| finding | 15 | 0 % | 0 % | 0 % |
| summary | 3 | 0 % | 0 % | 0 % |
| **total** | 60 | **63 %** | **60 %** | **0 %** |

Este modelo (v0.6, 4 bits):

| Tarea | n | JSON valido | Grounded | Fields match |
|---|---|---|---|---|
| ai_classification | 4 | 100 % | 100 % | 100 % |
| chat | 38 | 100 % | 100 % | 92 % |
| finding | 15 | 100 % | 100 % | 100 % |
| summary | 3 | 100 % | 100 % | 100 % |
| **total** | 60 | **100 %** | **100 %** | **95 %** |

Con decodificacion restringida por esquema JSON, las builds de 4 bits producen respuestas fundamentadas en 5 de 6 casos; sin ella, 0 de 6. El sexto caso quedo cortado por el limite de tokens, que se ha elevado posteriormente.

## Requisitos de hardware

- VRAM estimada: unos 300 MB en 4 bits; la variante q0f16 ocupa mas (repo de 2,4 GB, aunque incluye todas las variantes).
- Cabe en GPU de consumo y en hardware integrado; el entrenamiento se realizo en una CPU de cuatro nucleos, lo que da idea de la ligereza del modelo.
- En la aplicacion Arx, la v0.6 (build q4f32_1) se usa en chips graficos sin matematicas de 16 bits, donde la v0.3 falla; la v0.3 en precision completa (q0f16) se usa en el resto de casos.
- Opciones de despliegue: WebLLM (navegador), MLC-LLM y la aplicacion de escritorio Arx. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Enfoque |
|---|---|---|---|---|---|
| Devseis Endpoint Auditor 0.5B (v0.6) | 0,5 B | no disponible | Apache-2.0 | MLC / WebLLM / on-device | Auditoria de cumplimiento en endpoints |
| Qwen2.5-0.5B-Instruct | 0,5 B | no disponible | Apache-2.0 | Multiples (incl. MLC) | Chat e instrucciones generales |
| Otros modelos pequenos de cumplimiento | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con alternativas especializadas en cumplimiento no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia medible es el salto de 0 % a 95 % en coincidencia de campos y de 63 % a 100 % en JSON valido sobre el conjunto de test.

## Limitaciones y advertencias

- Entrenado sobre evidencia sintetica; la redaccion del mundo real varia. La comprobacion de fidelidad de la aplicacion y el fallback a plantilla protegen el informe.
- Con 0,5 B de parametros, frasea y selecciona bien hechos recuperados, pero no es fiable para aritmetica ni ranking; la aplicacion aporta puntuaciones y carencias desde codigo.
- No es asesoramiento legal ni certificacion. Se citan titulos de controles ISO 27001, pero no se reproduce el texto de la norma.
- Solo soporta ingles.
- Las builds de 4 bits generan JSON invalido sin decodificacion restringida por esquema; es necesario usar `response_format` con el esquema correspondiente.
- La v0.6 rinde peor que la v0.3 en precision completa para resumenes; la aplicacion selecciona la version segun el hardware.
- El chat web de Arx para el que se entreno la v0.5/v0.6 se retiro el 2026-10-14.
- Riesgo de alucinacion en referencias normativas y en la seleccion de hechos si la evidencia de entrada es ambigua; la aplicacion valida numeros, check id, estado, referencias y nombres de herramientas antes de usar la respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Devseis/endpoint-auditor-0.5b-q0f16-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Devseis/endpoint-auditor-synthetic
- Aplicacion Arx (Space): https://huggingface.co/spaces/Devseis/Arx
- Documentacion del modelo en la app: https://huggingface.co/spaces/Devseis/Arx/blob/main/docs/MODEL_LLM.md
- Repositorio del modelo (referencia de la cita): https://huggingface.co/Devseis/endpoint-auditor-0.5b
