# HarshNE/preflight-reviewer-1.5b-gguf

## Resumen

Preflight Reviewer 1.5B es un modelo especializado de revision de codigo, ajustado mediante LoRA sobre `unsloth/Qwen2.5-Coder-1.5B-Instruct` y distribuido en formato GGUF con cuantizacion `Q4_K_M`. Lo desarrolla el usuario HarshNE y su proposito es inspeccionar segmentos de rutas de Next.js para emitir punteros tipados de proteccion (`output_cap`, `rate_limit`, `input_check`, `abort_signal`, `retry_bound`, `auth_gate`) conforme al contrato `preflight-slm/1`.

El diseno es deliberadamente restrictivo: el modelo es de solo lectura, rellena un esquema fijo y nunca puede emitir un veredicto `PASS`; cada afirmacion se verifica de forma determinista antes de mostrarse y el veredicto final depende de pruebas en tiempo de ejecucion. Se ejecuta en local mediante Ollama en bucle invertido (`127.0.0.1:11434/api/chat`) con `format: response_schema` y `temperature: 0`, lo que encaja con un flujo de preflight en CI o en el portatil del desarrollador.

Su relevancia radica en el enfoque: en lugar de un asistente generico de revision, se trata de un clasificador con esquema estricto y verificado, con resultados de test retenido que muestran una mejora de 61,7% a 100,0% en conformidad de esquema y de 0,0% a 96,3% en recall de punteros respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | No disponible (el recuento de parametros de la model card no esta verificado; el nombre del repo indica 1.5B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (fichero `preflight-reviewer-q4_k_m.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (distribucion principal); modelo base en safetensors via `unsloth/Qwen2.5-Coder-1.5B-Instruct` |
| Formato de salida | `preflight-slm/1` (esquema `response_schema`), SPEC SHA-256 `c5c84624c293d2597f6470e86488763d67e90c422acaa02ce63801f36642576d` |
| Runtime de referencia | Ollama loopback (`127.0.0.1:11434/api/chat`), `temperature: 0` |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-Coder-1.5B-Instruct`, un transformer decoder-only de la familia Qwen2.5-Coder orientado a codigo, y se ajusta con LoRA para una tarea concreta: rellenar un esquema de revision de rutas de Next.js. La salida sigue el contrato `preflight-slm/1`, que define punteros tipados de proteccion (`output_cap`, `rate_limit`, `input_check`, `abort_signal`, `retry_bound`, `auth_gate`) en lugar de texto libre, lo que permite validacion determinista del esquema.

Los datos de entrenamiento no se detallan en la model card: se indica que el conjunto se compone principalmente de familias sinteticas de Next.js (`synthetic-zephyr`, 360 filas de test) mas un conjunto pequeno de rutas reales de codigo abierto (`chatbot-ui`, 11 filas de test), con `test.jsonl` sin solapamiento de base con train/val. No se especifica numero de tokens, composicion detallada, ni si hubo RLHF o DPO. La innovacion tecnica destacable no esta en la arquitectura sino en el contrato: el modelo no puede emitir `PASS`, las afirmaciones se verifican de forma determinista antes de mostrarse y el veredicto final lo deciden pruebas en tiempo de ejecucion.

## Capacidades

- Revision de codigo de solo lectura sobre segmentos de rutas de Next.js, con salida estructurada segun el esquema `preflight-slm/1`.
- Emision de punteros tipados de proteccion: `output_cap`, `rate_limit`, `input_check`, `abort_signal`, `retry_bound` y `auth_gate`.
- Conformidad estricta de esquema: 100,0% en el conjunto de test retenido (frente a 61,7% del modelo base).
- Verificacion determinista de afirmaciones previa a la visualizacion (claim checker con 97,5% de aprobacion sobre el total y 98,0% en `synthetic-zephyr`).
- Precision y recall de punteros: 100,0% de precision y 96,3% de recall en el total del test retenido.
- Limpieza de negativos (100,0%) y deteccion exacta de decoys (97,8%) en el total.
- Garantia de no emitir falsos `PASS` (0 falsos `PASS` en las 371 filas de test).
- Ejecucion local en Ollama con `format: response_schema` y `temperature: 0`, compatible con endpoints de la API de Ollama.
- No disponible: soporte de tool calling, razonamiento multi-paso, capacidades multimodales o multilingues declaradas.

## Casos de uso

- Revision automatica de rutas de Next.js en un preflight local: el modelo inspecciona el segmento de ruta y devuelve punteros tipados que un verificador determinista valida antes de mostrar el resultado, por lo que actua como primera barrera sin depender de la red.
- Integracion en un hook de pre-commit o en un paso de CI: al ejecutarse contra Ollama en `127.0.0.1:11434/api/chat` con `temperature: 0`, la salida es reproducible y no requiere credenciales ni servicios externos.
- Auditoria de protecciones en endpoints de API de Next.js: comprueba de forma estructurada si el codigo contiene `rate_limit`, `auth_gate` o `input_check`, y senala los que faltan para que el desarrollador los anada.
- Generacion de informes de cumplimiento en formato JSON: gracias al esquema `preflight-slm/1` y al `response_schema`, la salida se puede consumir directamente por herramientas de informes o paneles sin parseo adicional.
- Evaluacion comparativa de ramas o pull requests: la imposibilidad de emitir `PASS` y los 0 falsos positivos de veredicto permiten usar el modelo como senal de alarma conservadora, dejando la decision final a pruebas de runtime.
- Formacion y demostraciones sobre contratos de revision de codigo: el contrato, el SPEC SHA-256 y los resultados de test retenido sirven como ejemplo reproducible de un clasificador de codigo con esquema estricto y verificado.

## Benchmarks y rendimiento

Resultados del test retenido (`test.jsonl`, 371 filas, sin solapamiento de base con train/val) publicados en la model card. La flecha indica base → ajustado:

| Split / Base | Filas | Schema OK | Claim checker pass | Pointer precision | Pointer recall | Neg clean | Decoy exact | False PASS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Overall | 371 | 61,7% → 100,0% | 0,0% → 97,5% | n/a → 100,0% | 0,0% → 96,3% | 58,5% → 100,0% | 39,1% → 97,8% | 0 → 0 |
| `chatbot-ui` | 11 | 81,8% → 100,0% | 0,0% → 0,0% | n/a → n/a | 0,0% → 0,0% | 0,0% → 100,0% | n/a → n/a | 0 → 0 |
| `synthetic-zephyr` | 360 | 61,1% → 100,0% | 0,0% → 98,0% | n/a → 100,0% | 0,0% → 97,7% | 59,6% → 100,0% | 39,1% → 97,8% | 0 → 0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Los requisitos de VRAM no se han publicado en la informacion disponible. El unico dato objetivo es el tamano del repositorio, 1,0 GB, que incluye el fichero GGUF `Q4_K_M`; no se debe inferir el consumo de VRAM a partir del recuento de parametros sin verificar.
- No se especifican GPU recomendadas ni se confirma compatibilidad con GPUs de consumo; con un GGUF `Q4_K_M` de este tamano es esperable su ejecucion en CPU o en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Despliegue de referencia: Ollama, en bucle invertido local (`127.0.0.1:11434/api/chat`) con `format: response_schema` y `temperature: 0`.
- No se refieren opciones de despliegue adicionales (vLLM, llama.cpp, TGI) ni latencia o throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Resultados publicados |
|---|---|---|---|---|---|
| Preflight Reviewer 1.5B (este) | No verificado; el nombre del repo indica 1.5B | No disponible | Revision de codigo con esquema `preflight-slm/1` | Apache 2.0 | Schema OK 100,0%, recall de punteros 96,3%, 0 falsos PASS (371 filas) |
| `unsloth/Qwen2.5-Coder-1.5B-Instruct` (base) | 1.5B (segun el nombre del modelo) | No disponible | Modelo instructivo de codigo de proposito general | Apache 2.0 | En el mismo test: Schema OK 61,7%, recall de punteros 0,0%, claim checker 0,0% |
| Asistentes generales de revision de codigo | No disponible | No disponible | Revision de codigo en texto libre | Variable | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado principalmente sobre familias sinteticas de Next.js mas un conjunto pequeno de rutas reales de codigo abierto; los resultados de `chatbot-ui` deben interpretarse por separado de `synthetic-zephyr`.
- En `chatbot-ui` (11 filas) el claim checker pass y la precision/recall de punteros quedan en 0,0% o n/a, por lo que el rendimiento en rutas reales de codigo abierto no esta demostrado.
- Las etiquetas indican que intenta imponer el codigo, no si resiste suplantacion; el veredicto real `PASS`/`FAIL` depende de pruebas en tiempo de ejecucion.
- El modelo no puede emitir `PASS` por diseno, lo que limita su uso como aprobador automatico: solo puede senalar riesgos o protecciones ausentes.
- No hay datos sobre sesgos, alucinacion fuera de esquema, longitud de contexto, idiomas soportados ni throughput.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las condiciones del modelo base `unsloth/Qwen2.5-Coder-1.5B-Instruct` deben verificarse antes de desplegar en produccion.
- El modelo se ha publicado el 2026-12-24 con 0 descargas y 0 likes, por lo que no existe validacion de la comunidad ni de terceros.
- El recuento de parametros del repo no esta verificado; no se deben inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HarshNE/preflight-reviewer-1.5b-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-1.5B-Instruct
- SPEC SHA-256 del contrato `preflight-slm/1`: `c5c84624c293d2597f6470e86488763d67e90c422acaa02ce63801f36642576d`
- Fichero GGUF `preflight-reviewer-q4_k_m.gguf`, SHA-256: `cbbd1f33085f8bdc930ba1349734e4731f3e9d8858de9fe3864f2e49b7739f21`
- No se han encontrado papers, blogs, repositorios ni demos en la informacion disponible.
