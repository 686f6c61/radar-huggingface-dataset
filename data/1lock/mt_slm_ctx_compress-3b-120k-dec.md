# 1lock/mt_slm_ctx_compress-3b-120k-dec

## Resumen

mt_slm_ctx_compress-3b-120k-dec es un ajuste fino supervisado del modelo ibm-granite/granite-4.0-h-micro (Apache 2.0), desarrollado por el usuario 1lock para el arena "ctx_compress-3b-120k-dec" de la plataforma Microtensor. Su proposito es la compactacion de contexto preservando hechos (fact-preserving context compaction) en agentes de programacion: toma sesiones de agente largas y las resume en un contexto mas corto sin perder informacion factual relevante para tareas de codigo.

El modelo mantiene la arquitectura original de Granite 4.0 H Micro, un hibrido MoE con aproximadamente 3.190 millones de parametros totales, y se distribuye en formato safetensors con un tamano de repositorio de 12,8 GB. El entrenamiento se realizo en dos etapas: primero LoRA de rango 64 (posteriormente fusionado) y despues ajuste fino completo en bf16, segun la receta incluida en training/recipe.json.

Es relevante ahora porque aborda un problema practico y creciente en sistemas de agentes: la gestion del contexto en ventanas largas cuando se encadenan multiples pasos de razonamiento y llamadas a herramientas. La licencia es "microtensor-submission", con terminos propios enlazados desde la model card, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (hibrido MoE, segun tag del repo; arquitectura del modelo base sin cambios) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el identificador del arena indica 120k, pero la model card no lo confirma como spec del modelo) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, safetensors) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other), terminos en https://www.microtensor.cloud/terms |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro en el commit d5f01a3ea75f, sin modificar la arquitectura. Se trata por tanto de un transformer hibrido con componentes MoE, tal como indica el tag granitemoehybrid del repositorio. No se dispone de informacion adicional sobre el numero de parametros activos por token, la composicion exacta de las capas hibridas ni la ventana de contexto nativa del modelo base en la informacion proporcionada.

El entrenamiento consistio en ajuste fino supervisado (SFT) en dos fases: una primera etapa con LoRA de rango 64 que se fusiono en los pesos, seguida de un ajuste fino completo en precision bf16. Los datos empleados fueron el conjunto de estudio publico del arena, microtensor-io/ctx-compress-3b-120k (split de entrenamiento), complementado con sesiones de agente sinteticas generadas por el autor. La receta detallada esta en training/recipe.json del repositorio. No se documentan en la model card el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Compactacion de contexto preservando hechos: resume sesiones de agente de programacion en un contexto mas corto manteniendo la informacion factual necesaria para continuar la tarea.
- Generacion de texto y razonamiento multi-paso heredados del modelo base Granite 4.0 H Micro.
- Especializacion en sesiones de agente: entrenado con sesiones sinteticas de agente, orientado a flujos con multiples pasos y llamadas a herramientas.
- Capacidades de codigo heredadas del modelo base (no verificadas especificamente para este ajuste en la informacion disponible).
- Soporte de tool calling y function calling: no disponible como capacidad documentada del ajuste.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no documentados.

## Casos de uso

- Compactacion de contexto en agentes de codigo: el modelo recibe el historial de una sesion de agente (razonamiento, llamadas a herramientas y resultados) y produce una version condensada que conserva los hechos clave, permitiendo continuar la tarea sin agotar la ventana del modelo principal.
- Pipeline de memoria a largo plazo: integrado como paso de resumen entre turnos, permite mantener conversaciones tecnicas extensas con un coste de contexto controlado.
- Reduccion de coste en produccion: al sustituir historiales largos por compactaciones, disminuye el numero de tokens de entrada en cada llamada al modelo de razonamiento principal.
- Evaluacion en el arena ctx_compress-3b-120k-dec: sirve como candidato para comparar estrategias de compactacion de contexto dentro de la plataforma Microtensor.
- Preprocesado de trazas de agente: condensar logs de sesiones de agente para analisis posterior o para alimentar sistemas de evaluacion de agentes.
- Experimentacion academica: base para estudiar tecnicas de SFT en dos fases (LoRA fusionado mas ajuste completo) sobre modelos hibridos MoE pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3,19 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 8 y 12 GB segun longitud de contexto y batch.
- Cuantizacion: no se publican variantes GGUF ni cuantizadas; habria que generarlas a partir de los safetensors.
- GPU recomendadas: A100 o H100 para despliegue con contexto largo y concurrencia; RTX 4090 o RTX 3090 suficientes para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM en bf16; con cuantizacion a 8 bits cabria en 8 GB.
- Opciones de despliegue: vLLM o TGI para servido en bf16; llama.cpp u Ollama requeririan conversion previa a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3,19 mil millones | no disponible | microtensor-submission | Hugging Face (1 descarga) |
| ibm-granite/granite-4.0-h-micro (base) | ~3 mil millones (hibrido MoE) | no disponible en esta ficha | Apache 2.0 | Hugging Face (oficial IBM) |
| Modelos de compactacion de contexto dedicados | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas especializadas en compactacion de contexto no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia principal es la licencia (mas restrictiva) y la especializacion via SFT.

## Limitaciones y advertencias

- Licencia "microtensor-submission" con terminos propios: es imprescindible revisar https://www.microtensor.cloud/terms antes de cualquier uso comercial; no es Apache 2.0 pese a derivar de un modelo con esa licencia.
- Riesgo de perdida de hechos en la compactacion: al ser un modelo de resumen orientado a preservar informacion, puede omitir detalles criticos en sesiones muy largas o ambiguas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente al reconstruir hechos a partir de historiales incompletos.
- Idiomas soportados no documentados: no hay garantia de comportamiento en castellano ni en otros idiomas distintos del ingles de los datos de entrenamiento.
- Longitud de contexto efectiva no confirmada: el sufijo "120k" del arena no equivale necesariamente a la ventana soportada por el modelo.
- Modelo con practicamente nula adopcion (1 descarga, 0 likes) y sin benchmarks publicados: no hay evidencia externa de calidad.
- Entrenado con datos sinteticos generados por el autor ademas del conjunto publico del arena: posible sobreajuste a ese dominio concreto.
- No se publican variantes cuantizadas ni artefactos de despliegue listos para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1lock/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Conjunto de datos del arena: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Terminos de licencia: https://www.microtensor.cloud/terms
- Plataforma Microtensor: https://www.microtensor.cloud
