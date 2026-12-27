# HarshNE/preflight-reviewer-1.5b-gguf

## Resumen

Preflight Reviewer 1.5B v2 es un modelo de revision de codigo en local, en modo solo lectura, obtenido mediante un ajuste fino (LoRA) de `unsloth/Qwen2.5-Coder-1.5B-Instruct` y distribuido en formato GGUF cuantizado en Q4_K_M. Lo publica el usuario HarshNE en Hugging Face y esta disenado especificamente para el contrato `preflight-slm/1`: inspecciona fragmentos de rutas de Next.js y emite indicadores tipados de proteccion (`output_cap`, `rate_limit`, `input_check`, `abort_signal`, `retry_bound`, `auth_gate`).

El modelo no emite veredictos de aprobado (`PASS`) por diseno: cada afirmacion se valida de forma determinista (claim checker) antes de mostrarse al usuario, lo que reduce el riesgo de falsos positivos en auditorias automatizadas. Su interes radica en que propone un patron de IA local de bajo coste (1.5B parametros activables en una GPU de consumo o incluso CPU) integrada en un bucle de revision con validacion externa, en lugar de depender de un modelo grande en la nube para tareas acotadas de analisis estructural.

El modelo se ha entrenado con familias sinteticas de Next.js y rutas etiquetadas manualmente de 25 repositorios open source permisivos, y reporta resultados de evaluacion en un conjunto de prueba retenido de 409 filas (360 sinteticas y 49 de repositorios reales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1.5B (segun nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`preflight-reviewer-v2-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `unsloth/Qwen2.5-Coder-1.5B-Instruct`, un transformer decoder-only de 1.5B parametros orientado a codigo, y se ha ajustado con LoRA para la tarea concreta de revision preflight. La salida sigue un esquema tipado (`preflight-slm/1`, SHA-256 del spec `c5c84624c293d2597f6470e86488763d67e90c422acaa02ce63801f36642576d`) ejecutado en tiempo de inferencia con `format: response_schema` y `temperature: 0` a traves de la API de chat de Ollama en loopback (`127.0.0.1:11434/api/chat`).

El entrenamiento combina familias sinteticas de rutas Next.js con rutas etiquetadas a mano de 25 repositorios open source, cada uno fijado a un commit y con licencia permisiva. El conjunto de evaluacion retenido contiene 360 ejemplos sinteticos (`synthetic-zephyr`) y 49 rutas reales de 20 repositorios no vistos en entrenamiento. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo cuenta con un "claim checker" determinista que valida cada afirmacion emitida antes de mostrarla, y el diseno garantiza que el modelo no pueda emitir un veredicto `PASS`.

## Capacidades

- Revision estatica de rutas Next.js con salida estructurada y tipada: `output_cap`, `rate_limit`, `input_check`, `abort_signal`, `retry_bound`, `auth_gate`.
- Cumplimiento estricto del esquema `preflight-slm/1` (ejecucion con `format: response_schema` y `temperature: 0`).
- Modo de solo lectura y prohibicion de emitir veredictos `PASS`: solo emite indicadores de proteccion que un verificador externo valida.
- Capacidad conversacional (tag `conversational` en la model card).
- Compatible con endpoints de tipo Ollama (`endpoints_compatible`).
- Ajuste LoRA sobre un modelo coder de 1.5B, lo que permite ejecucion local en CPU o GPU de consumo.
- Soporte de tool calling / function calling: no indicado en la informacion disponible.
- Capacidades multilingues: no indicadas.
- Capacidades de vision o audio: no aplicables.

## Casos de uso

- Revision automatica de rutas API de Next.js en un pipeline de CI: el modelo se llama pasa a traves de Ollama loopback y devuelve los indicadores de proteccion que faltan en cada handler; el pipeline decide bloquear o avisar.
- Auditoria de seguridad de bajo coste en local: al ejecutarse sobre 1.5B parametros en GGUF Q4_K_M, puede correr en un portatil o en un runner sin GPU para revisar cambios antes del commit.
- Aplicacion del contrato `preflight-slm/1` en herramientas internas: el esquema tipado facilita la integracion con validadores deterministas que contrastan cada claim con el codigo real antes de mostrarlo al revisor humano.
- Generacion de informes de cobertura de protecciones por ruta: los indicadores emitidos permiten agregar por repositorio metricas de presencia de `rate_limit`, `auth_gate`, `input_check`, etc.
- Deteccion de regresiones en revisores preflight: al fijar `temperature: 0` y un schema, el modelo es reproducible y sirve como referencia para comparar versiones (v1 frente a v2 en la misma model card).
- Evaluacion de modelos pequenos en tareas de revision de codigo como linea base para investigadores: la model card publica metricas detalladas (precision, recall, cleanliness de negativos, decoys) que permiten contrastar con modelos mayores.
- Soporte a revisores humanos en pull requests: el modelo propone indicadores y el verificador externo descarta los que no coinciden con el AST del codigo.

## Benchmarks y rendimiento

Resultados en el conjunto retenido `test.jsonl` (20 repositorios reales nunca vistos en entrenamiento + `synthetic-zephyr`). Las cifras comparan v1 con v2.

| Split / Base | Filas | Schema OK (v1 -> v2) | Claim Checker Pass (v1 -> v2) | Pointer Precision (v1 -> v2) | Pointer Recall (v1 -> v2) | Neg Clean (v1 -> v2) | Decoy Exact (v1 -> v2) | False PASS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Overall | 409 | 98.8% -> 99.0% | 94.5% -> 95.9% | 97.2% -> 97.1% | 90.7% -> 94.4% | 98.4% -> 96.9% | 95.6% -> 100.0% | 0 -> 0 |
| `synthetic-zephyr` | 360 | 100.0% -> 100.0% | 98.7% -> 98.9% | 99.8% -> 99.7% | 95.7% -> 98.7% | 100.0% -> 99.2% | 95.6% -> 100.0% | 0 -> 0 |
| `real:*` | 49 | 89.8% -> 91.8% | 65.5% -> 74.7% | 70.2% -> 72.3% | 51.3% -> 60.3% | 75.0% -> 62.5% | n/a -> n/a | 0 -> 0 |

No se han publicado otros benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card advierte que el subconjunto `real:*` (49 rutas de 20 repositorios) es pequeno y recomienda leer las cifras por repositorio y no solo el total. Tambien indica que los numeros en el notebook de evaluacion usan un espejo simplificado del checker, mientras que las cifras publicadas corresponden al checker real de Preflight con reglas AST.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con el nombre del modelo base (1.5B) y la cuantizacion Q4_K_M, la huella teorica se situa en torno a 1 GB para los pesos, pero no se han publicado medidas verificadas.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) deberia poder cargar el modelo.
- Cabe en GPU consumer: si, segun el tamano del modelo base y la cuantizacion Q4_K_M, aunque no hay confirmacion explicita en la model card.
- Opciones de despliegue: Ollama en loopback (`127.0.0.1:11434/api/chat`) es el runtime documentado; al estar en GGUF, es teoricamente compatible con llama.cpp y con servidores que soporten el formato GGUF, aunque solo Ollama aparece citado.
- Latencia y throughput: no disponibles.
- Tamano del repositorio en Hugging Face: 2.0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Preflight Reviewer 1.5B v2 | 1.5B | no disponible | Revision preflight de rutas Next.js | Apache 2.0 | Especifico del contrato `preflight-slm/1` |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | no disponible en esta ficha | Modelo base de codigo generalista | Apache 2.0 | Sin las metrias especificas de preflight |
| Modelos de revision de codigo genericos de 1-3B | no disponible | no disponible | Revision generalista | variable | Sin datos comparativos publicados en esta informacion |

No se dispone de comparativas directas con modelos equivalentes para la tarea preflight en la informacion consultada. El propio modelo base es la referencia natural, ya que el ajuste LoRA se aplico sobre el.

## Limitaciones y advertencias

- Entrenado con familias sinteticas de Next.js y etiquetas manuales de 25 repositorios, lo que sesga su rendimiento hacia codigo Next.js y reduce la generalizacion a otros frameworks.
- El conjunto `real:*` de evaluacion contiene solo 49 rutas de 20 repositorios: las cifras globales pueden sobrestimar la precision real en produccion.
- Las etiquetas representan lo que el codigo intenta aplicar, no si resiste suplantacion (spoofing): la decision final de aprobado debe tomarla un sistema de sondas en vivo.
- El modelo no puede emitir `PASS` por diseno; es un generador de indicadores, no un oraculo.
- Se ejecuta con `format: response_schema` y `temperature: 0` via Ollama; un uso fuera de ese runtime puede degradar la adherencia al contrato.
- Los numeros publicados usan el checker real de Preflight con reglas AST; otros validadores pueden producir cifras distintas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia de los repositorios fuente del conjunto de entrenamiento.
- No hay informacion publicada sobre idiomas soportados, sesgos ni contexto maximo; los usuarios deben acotar los prompts a rutas de Next.js para mitigar alucinaciones.

## Enlaces

- Hugging Face: https://huggingface.co/HarshNE/preflight-reviewer-1.5b-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-1.5B-Instruct
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
