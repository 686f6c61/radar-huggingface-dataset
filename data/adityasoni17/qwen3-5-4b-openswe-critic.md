# adityasoni17/Qwen3.5-4B-OpenSWE-Critic

## Resumen

Qwen3.5-4B-OpenSWE-Critic es un modelo derivado de la familia Qwen3.5, publicado en el Hub por el usuario adityasoni17, afinado como "critic" (evaluador) para tareas de ingenieria de software en el marco OpenSWE. Su proposito es estimar, dado un prompt de tarea de programacion, una probabilidad escalar de exito o calidad de la solucion, lo que lo convierte en un componente de evaluacion y seleccion de candidatos en pipelines de agentes de codigo.

El checkpoint tiene 4.205.753.857 parametros almacenados en safetensors (8,4 GB en el repositorio, coherente con pesos en bfloat16) y utiliza codigo propio del autor (`custom_code`, tipo de modelo `qwen3_5_critic`). La model card muestra un uso atipico: no se llama a `generate`, sino a `AutoModel` directamente y se lee `values[0, -1]` como score de probabilidad de exito.

La relevancia es acotada pero clara: los modelos "critic" o reward models permiten puntuar y filtrar salidas de LLM en bucles de agente sin depender de un juez externo costoso. Sin embargo, el repositorio presenta 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada, y carece de informacion sobre datos de entrenamiento o benchmarks, por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 con cabeza de scalar scoring (tipo `qwen3_5_critic`) |
| Parametros totales | 4.205.753.857 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo; compatible con cuantizacion bfloat16/float32 segun el ejemplo de la model card |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de un backbone tipo Qwen3.5 de aproximadamente 4,2 mil millones de parametros y sustituye o enriquece la cabeza de generacion por una cabeza de evaluacion que devuelve un valor escalar. La model card indica explicitamente que la salida `values[0, -1]` se interpreta como "Estimated probability of success given the prompt", es decir, un reward/valor por secuencia. El tokenizador admite plantilla de chat con `enable_thinking=False`, lo que sugiere que el backbone subyacente soporta modo de razonamiento con etiquetas think, aunque el modo desactivado es el mostrado para inferencia.

No se han publicado detalles sobre el proceso de entrenamiento: no hay informacion sobre numero de tokens, composicion del dataset, uso de RLHF, DPO, RL con recompensa de verosimilitud (RLVR) o datos de ingenieria de software (issues, PRs, tests). Tampoco se describe el pipeline de OpenSWE al que alude el nombre. Se desconoce si el afinado se hizo por aprendizaje supervisado sobre etiquetas de exito/fracaso, por preferencias o por ambas. Esta ausencia de informacion impide validar la calibracion del score y obliga a tratarlo como un prototipo.

## Capacidades

- Estimacion de probabilidad de exito de un prompt o trayectoria de tarea de programacion (scoring escalar por secuencia).
- Evaluacion de candidatos de solucion en flujos de agente de codigo (critic para re-ranking o seleccion de parches).
- Integracion como reward model en busqueda, muestreo o filtrado de trazas.
- Soporte de plantilla de chat y del modo sin razonamiento (`enable_thinking=False`).
- Compatibilidad con el backend de Transformers mediante `trust_remote_code`.
- Generacion de texto abierta: no disponible (el ejemplo de uso solo extrae el score, no genera tokens).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Filtrado de candidatos en agentes de programacion: dado un prompt de issue o tarea, generar N parches con un LLM generador y usar el critic para puntuar cada candidato y quedarse con el de mayor probabilidad de exito antes de ejecutar tests.
- Seleccion de trayectorias en busqueda tipo tree search: en agentes multi-paso (leer repo, editar, ejecutar tests), puntuar cada trayectoria parcial para podar ramas de baja probabilidad y reducir coste de tokens.
- Priorizacion de tareas en cola de CI: puntuar issues o solicitudes de cambio entrantes para estimar la probabilidad de que un agente las resuelva sin intervencion humana, y enrutar las de menor score a revision manual.
- Deteccion temprana de prompts inviables: antes de lanzar un agente costoso, evaluar el prompt con el critic; si el score es bajo, devolver al usuario una peticion de aclaracion o ampliacion de contexto.
- Construccion de datasets preferenciales: usar el score para etiquetar pares (prompt, trayectoria) como buenos o malos y entrenar modelos generadores con senales de recompensa.
- Evaluacion offline de cambios en el agente: fijar un conjunto de prompts de regresion y medir la variacion media del score del critic entre versiones del pipeline para detectar degradaciones.
- Control de calidad en generacion de codigo asistida: en una extension de IDE, puntuar la solicitud antes de invocar al modelo grande y decidir si se atiende, se pide mas contexto o se rechaza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en bfloat16: los pesos ocupan aproximadamente 8,4 GB, por lo que se recomienda GPU con al menos 10-12 GB de VRAM libre (margen para activaciones y el tokenizador).
- Inferencia en float32: unos 16,8 GB de pesos, con lo que se necesita GPU de 24 GB o mas.
- GPU adecuadas: A100 40/80 GB, H100, L40S o, en gama consumo, RTX 4090 (24 GB) y RTX 3090 (24 GB) sin problema; RTX 4080/4070 Ti Super (16 GB) son viables en bfloat16; GPUs de 8 GB no son suficientes sin cuantizacion.
- Cuantizacion a 8 bits (int8/FP8): reduce el peso a unos 4,2-4,5 GB y abre la puerta a GPUs de 8-12 GB, siempre que el `custom_code` sea compatible con el backend de cuantizacion.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (unico metodo documentado en la model card); no hay conversion GGUF ni plantilla Ollama en el repositorio. Para vLLM o TGI habria que verificar soporte del tipo `qwen3_5_critic` y del codigo remoto, algo no garantizado.
- Latencia y throughput: no disponibles. Al tratarse de una pasada de scoring sin generacion autoregresiva, la latencia deberia ser la de un forward completo mas peticion de tokenizacion, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-OpenSWE-Critic | 4,2 B | no disponible | Critic/scoring de tareas SWE | no disponible | Hugging Face, 0 descargas |
| Qwen3.5 base de ~4B | ~4 B | no disponible | Generacion generalista | no disponible en esta ficha | Previsible disponibilidad oficial |
| Otros reward models de codigo | no disponible | no disponible | Scoring de soluciones | variable | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento, contexto o licencia con alternativas concretas.

## Limitaciones y advertencias

- Licencia no declarada: no es posible confirmar permisos de uso comercial, modificacion ni redistribucion; en produccion hay que tratar el peso como uso incierto hasta que el autor lo aclare.
- Uso de `trust_remote_code=True`: ejecuta codigo Python del autor no auditado en el proceso de carga del modelo; revisar el archivo de modelado antes de desplegar en entornos sensibles.
- Sin benchmarks ni datos de calibracion: el score "probabilidad de exito" no tiene validacion publica de fiabilidad; no debe usarse como unica senal de aceptacion de parches.
- Riesgo de sobreajuste al formato de prompt mostrado (chat con `enable_thinking=False`); se desconoce el comportamiento con prompts fuera de distribucion o con otros formatos.
- Sin informacion de sesgos, idiomas ni datos de entrenamiento: no se pueden evaluar sesgos de codigo (estilo, frameworks, lenguajes minoritarios) ni cobertura multilingue.
- Repositorio con 0 descargas y 0 likes, actualizado el mismo dia de creacion: senal de artefacto reciente y no contrastado.
- El nombre alude a OpenSWE y a Qwen3.5, pero la procedencia del backbone y la autorizacion del autor original no estan documentadas.
- No se indica compatibilidad con backends de produccion (vLLM, TGI, llama.cpp), lo que puede bloquear el despliegue escalado.

## Enlaces

- Hugging Face: https://huggingface.co/adityasoni17/Qwen3.5-4B-OpenSWE-Critic
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
