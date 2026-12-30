# flintglass/PrismAsync-4B

## Resumen

PrismAsync-4B es un adaptador LoRA de PEFT desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-4B. Es un especialista en programacion concurrente con `asyncio` en Python: resuelve tareas de implementacion de primitivas de concurrencia (semaforos, cancelacion, timeouts, backpressure, gestion de tareas en segundo plano) que se verifican mediante ejecucion real contra arneses visibles y ocultos.

El adaptador se ha entrenado sobre el corpus sintetico flintglass/PrismAsync-Hard-Corpus, generado con un modelo tambien Apache-2.0 y validado con doble ejecucion sobre Python 3.10. Frente al modelo base identico, mejora el Pass@1 en el conjunto completo de pruebas asincronas del 6,20 % al 34,00 % (+27,80 puntos) y reduce la longitud media de salida un 26,7 %, lo que lo hace relevante para pipelines donde el codigo asincrono correcto y conciso es critico y el coste de inferencia debe mantenerse bajo.

El repositorio contiene unicamente el adaptador LoRA (0,2 GB); para inferencia local independiente con `llama.cpp` u Ollama existe una version fusionada en GGUF Q4_K_M de 2,55 GB publicada en el repositorio PrismAsync-4B-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre transformer denso Qwen/Qwen3.5-4B |
| Parametros totales | 4B (modelo base; parametros del adaptador no disponibles) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (2,55 GB) en el repositorio PrismAsync-4B-GGUF; cuantizaciones del adaptador no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA (Low-Rank Adaptation) de bajo rango sobre Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parametros. El adaptador se carga con la libreria `peft` de Hugging Face y puede fusionarse con el modelo base para su despliegue en motores de inferencia local.

El entrenamiento se realizo exclusivamente sobre flintglass/PrismAsync-Hard-Corpus, un dataset sintetico generado con un modelo gemma-4-26b-a4b-it y verificado mediante doble ejecucion en Python 3.10 contra arneses de `asyncio` que comprueban limites reales de concurrencia, propagacion de cancelacion, manejo de timeouts, backpressure y ausencia de tareas en segundo plano filtradas. La seleccion de checkpoint se hizo estrictamente con el conjunto de validacion (best_epoch=2). No se indica en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades

- Generacion de codigo Python especializado en `asyncio`, concurrencia, semaforos, colas, timeouts y cancelacion.
- Implementacion de patrones de backpressure y control de concurrencia en tareas asincronas.
- Generacion de codigo verificado contra arneses de ejecucion con requisitos de higiene (sin tareas en segundo plano filtradas).
- Especializacion en tareas de "systems" y concurrencia dentro del ecosistema Python.
- Reduccion de verbosidad: la longitud media de salida baja un 26,7 % respecto al base en el conjunto de evaluacion.
- Capacidades generales heredadas de Qwen/Qwen3.5-4B (no detalladas en la informacion disponible).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de codigo asincrono en produccion: integrar el adaptador en un servicio que reciba especificaciones de funciones `asyncio` (semaforos con limite, grupos de tareas con cancelacion) y devuelva implementaciones listas para pasar tests unitarios en Python 3.10.
- Revision automatizada de pull requests: usar el modelo para proponer correcciones en funciones concurrentes que pierden tareas en segundo plano o no propagan cancelacion, aprovechando que se ha entrenado contra arneses que comprueban esas condiciones.
- Generacion de tests de concurrencia: el modelo puede producir arneses de prueba de `asyncio` en memoria (sin sockets ni disco) para validar bibliotecas internas antes de despliegue.
- Sistemas de cola y backpressure: implementar productores y consumidores con `asyncio.Queue` y limites configurables en servicios de ingesta, donde el modelo aplica patrones verificados por ejecucion.
- Automatizacion de tareas en orquestadores internos: generar funciones que coordinen lanzamientos de tareas asincronas con timeouts y cancelacion cooperativa para jobs de ETL en Python.
- Formacion e investigacion: emplear el modelo en entornos educativos para ilustrar patrones correctos de `asyncio` con ejemplos concisos (907,4 tokens medios de salida frente a 1237,5 del base).
- Despliegue ligero en borde o portatil: al disponer de GGUF Q4_K_M de 2,55 GB, puede usarse como asistente local de codigo asincrono sin GPU dedicada.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto hard_test (n=500), con arneses visibles y ocultos identicos para base y modelo entrenado:

| Modelo | All-Async Pass@1 | Higiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 51,20 % | 98,0 % | 70,6 % | 51,2 % | 898,2 |
| Qwen3.8-27B | 39,20 % | 94,6 % | 58,6 % | 39,2 % | 963,9 |
| PrismAsync-4B (4B denso) | 34,00 % | 88,4 % | 49,2 % | 34,0 % | 907,4 |
| GPT-OSS-120B | 31,80 % | 90,0 % | 51,2 % | 31,8 % | 1414,3 |
| DeepSeek-V3.2 | 25,20 % | 84,0 % | 44,4 % | 25,2 % | 1370,7 |
| Qwen3.6-35B-A3B | 19,80 % | 80,2 % | 35,8 % | 19,8 % | 1312,2 |
| Qwen/Qwen3.5-4B (base identico) | 6,20 % | 65,4 % | 13,8 % | 6,2 % | 1237,5 |

Mejoras respecto al base: +27,80 puntos en All-Async Pass@1, +26,7 % de reduccion de tokens de salida. Los resultados son autoinformados por el autor del modelo.

## Requisitos de hardware

- VRAM estimada para el adaptador sobre el base: no disponible; el adaptador pesa 0,2 GB y el base Qwen/Qwen3.5-4B se carga en precision completa o `torch_dtype="auto"`, lo que exige aproximadamente 8-9 GB en fp16 (estimacion habitual para un modelo de 4B, no confirmada por el autor).
- Version GGUF Q4_K_M (2,55 GB) apta para inferencia con `llama.cpp` y Ollama en hardware modesto, con CPU o GPU consumer.
- GPU recomendadas: no disponibles en la informacion proporcionada. En terminos generales un 4B cuantizado a Q4_K_M es manejable en tarjetas consumer con 4-6 GB de VRAM (no confirmado por el autor).
- Opciones de despliegue: peft + transformers (adaptador sobre el modelo base); llama.cpp u Ollama con el GGUF Q4_K_M del repositorio PrismAsync-4B-GGUF.
- vLLM y TGI: no disponibles en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | All-Async Pass@1 | Higiene | Licencia |
|---|---|---|---:|---:|---|
| Gemma-4-31B-IT | 31B | denso | 51,20 % | 98,0 % | no disponible |
| Qwen3.8-27B | 27B | denso | 39,20 % | 94,6 % | no disponible |
| PrismAsync-4B | 4B | denso + LoRA | 34,00 % | 88,4 % | Apache-2.0 |
| GPT-OSS-120B | 120B | no disponible | 31,80 % | 90,0 % | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 25,20 % | 84,0 % | no disponible |
| Qwen3.6-35B-A3B | 35B (3B activos) | MoE | 19,80 % | 80,2 % | no disponible |
| Qwen/Qwen3.5-4B | 4B | denso | 6,20 % | 65,4 % | Apache-2.0 |

La comparativa se limita a la tarea de concurrencia `asyncio` evaluada por el autor; no se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) de ninguno de estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste LoRA esta orientado a tareas de concurrencia `asyncio`; su rendimiento en tareas generales, vision, matematicas o multilingue no esta documentado.
- Sesgo de dominio: el dataset es sintetico y se limita a primitivas de `asyncio` en memoria (sin sockets, disco ni hilos del sistema operativo), por lo que la generalizacion a codigo asincrono real con E/S del sistema no esta verificada.
- Riesgo de alucinacion en APIs de concurrencia: el modelo puede generar codigo que parezca correcto pero falle en casos de cancelacion o fugas de tareas; los numeros indican una tasa de fallo del 66 % en Pass@1 del conjunto completo, por lo que requiere tests de ejecucion antes de produccion.
- Licencia Apache-2.0: permite uso comercial, pero el repositorio procede de un autor individual con 0 descargas y 0 likes en el momento de la consulta; conviene auditar el procedimiento de entrenamiento en produccion.
- Idiomas no declarados: la model card no especifica idiomas soportados.
- Los benchmarks son autoinformados y el dataset de evaluacion esta generado por el propio autor; no hay evaluacion independiente.
- No se ha publicado informacion sobre RLHF, DPO ni tecnicas de alineacion.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/PrismAsync-4B
- Repositorio GGUF fusionado: https://huggingface.co/flintglass/PrismAsync-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAsync-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
