# dasLOL/mt_slm_ctx_compress-3b-120k-dec

## Resumen

mt_slm_ctx_compress-3b-120k-dec es un modelo de lenguaje especializado publicado por el usuario dasLOL en Hugging Face, derivado mediante un ajuste fino con LoRA del modelo base ibm-granite/granite-4.0-h-micro de IBM. Su proposito concreto es compactar una sesion de agente de programacion (coding agent) en un resumen estructurado de nueve encabezados, una tarea de compresion de contexto orientada a pipelines de agentes que necesitan reducir el historial de una sesion larga a un formato manejable.

El modelo conserva la arquitectura del base sin cambios: un transformer hibrido de tipo GraniteMoEHybrid con 3.191.396.096 parametros totales (aproximadamente 3,2 mil millones), pesos en bf16 y un repositorio de 6,4 GB. El ajuste se realizo sobre completions y se fusiono en los pesos del modelo base, de modo que todos los nombres y formas de tensores coinciden con el original. Se distribuye como safetensors y se carga con `AutoModelForCausalLM`.

Su relevancia es acotada pero especifica: forma parte del ecosistema Microtensor y de la arena `ctx_compress-3b-120k-dec`, un entorno de evaluacion para tareas de compresion de contexto en agentes. No es un modelo de proposito general, sino una pieza de infraestructura para resumir sesiones de codificacion. La licencia es `microtensor-submission` (distinta de la Apache 2.0 del base) y el numero de descargas es muy bajo (6), lo que indica un uso experimental y no consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoEHybrid (transformer hibrido, config del base sin cambios) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la etiqueta del modelo indica 120k en el nombre de la arena) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (enlace: microtensor.cloud/terms); base Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura GraniteMoEHybrid del base ibm-granite/granite-4.0-h-micro (revision d5f01a3ea75f088947be3aae039f4ad52837dfde), sin modificar la configuracion: todos los nombres y formas de tensores son identicos a los del modelo original. El ajuste se realizo mediante LoRA sobre completions y posteriormente se fusiono en los pesos del base en bf16. La receta de entrenamiento se documenta en `training/recipe.json` dentro del repositorio, aunque no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica del modelo no reside en la arquitectura, sino en la tarea: producir un resumen de nueve encabezados que compacte una sesion completa de agente de programacion. El nombre del checkpoint incluye "120k", lo que sugiere un contexto de entrenamiento o evaluacion de 120.000 tokens, coherente con la necesidad de procesar sesiones de agente largas; no obstante, la longitud de contexto efectiva no se confirma en la informacion disponible. Los scores de la arena se rellenan desde el ledger tras la primera epoca, segun la model card, pero no se incluyen valores concretos.

## Capacidades

- Compresion de contexto de sesiones de agente: transforma una sesion de coding agent en un resumen estructurado de nueve encabezados.
- Generacion de texto y resumenes estructurados en formato de encabezados fijos.
- Carga estandar con `AutoModelForCausalLM` y pesos safetensors compatibles con el ecosistema Hugging Face.
- Herencia de las capacidades del base Granite 4.0 h-micro, aunque el ajuste fino esta orientado a la tarea de compresion.
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Compresion de historial en agentes de codigo: el modelo resume una sesion larga de un agente de programacion en nueve encabezados, reduciendo el contexto que se reinyecta en llamadas posteriores y controlando el coste de tokens.
- Memoria a corto plazo en pipelines multi-turno: se puede invocar al final de cada bloque de interaccion para generar un resumen compacto que sustituya al historial completo en la siguiente iteracion.
- Evaluacion en la arena ctx_compress-3b-120k-dec: sirve como participante de referencia para medir la calidad de compresion de contexto frente a otros modelos de la misma categoria.
- Investigacion sobre compresion de contexto: al derivar de un base conocido y publicar la receta en `training/recipe.json`, permite reproducir y comparar el efecto del ajuste LoRA sobre la tarea.
- Prototipado de sistemas de resumen estructurado: su salida en nueve encabezados fijos facilita el parseo automatico y la integracion en herramientas que consumen resumenes con esquema.
- Base para ajustes posteriores: al conservar la arquitectura y los tensores del base, puede servir como punto de partida para otros experimentos de LoRA en tareas de contexto.
- Despliegue en entornos con recursos limitados: con 3,2 mil millones de parametros en bf16 (unos 6,4 GB de pesos), es viable en GPUs de gama alta de consumo para inferencia experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los scores de la arena se rellenan desde el ledger tras la primera epoca, pero no incluye valores numericos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, mas memoria para el KV cache y overhead del runtime; en la practica, alrededor de 8-10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: no disponible de forma oficial; una estimacion orientativa seria de unos 3,5-4 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion; RTX 4090 o RTX 3090 para inferencia experimental en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090); con cuantizacion podria caber en 8 GB, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (soporte nativo segun la model card); vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3,19 B | no disponible (120k en el nombre de la arena) | Compresion de contexto de agentes | microtensor-submission | Hugging Face, 6 descargas |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | Proposito general | Apache 2.0 | Hugging Face, ampliamente usado |
| Otros modelos de la arena ctx_compress-3b-120k-dec | no disponible | no disponible | Compresion de contexto | no disponible | no disponible |

La comparativa directa con alternativas de la misma tarea no esta disponible en la informacion proporcionada; el unico punto de referencia solido es el modelo base, del que este checkpoint hereda arquitectura y pesos.

## Limitaciones y advertencias

- Modelo especializado: esta ajustado para una unica tarea (resumen de sesiones de agente en nueve encabezados) y su rendimiento fuera de ese dominio no esta documentado.
- Licencia restrictiva: la licencia `microtensor-submission` remite a los terminos de microtensor.cloud/terms, distintos de la Apache 2.0 del base; es necesario revisarlos antes de cualquier uso comercial.
- Idiomas no declarados: no se especifica que lenguas soporta el ajuste, lo que limita su uso multilingue sin validacion previa.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar contenido en los resumenes; en un contexto de agente de codigo, un resumen erroneo puede propagar errores en iteraciones posteriores.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, y los scores de la arena no se incluyen en la model card.
- Madurez baja: 6 descargas y 0 likes indican un modelo experimental sin validacion comunitaria.
- Contexto efectivo no confirmado: aunque el nombre sugiere 120k, no se documenta la ventana real de atencion ni el comportamiento mas alla de ella.
- Sin garantias de soporte en runtimes: solo se confirma la carga con transformers; no hay evidencia de compatibilidad con vLLM, llama.cpp u otros motores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dasLOL/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Terminos de licencia: https://www.microtensor.cloud/terms
- Receta de entrenamiento: training/recipe.json dentro del repositorio del modelo
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
