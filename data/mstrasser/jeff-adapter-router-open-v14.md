# mstrasser/jeff-adapter-router-open-v14

## Resumen

jeff-adapter-router-open-v14 es un adaptador LoRA de tipo router (enrutador) entrenado sobre el modelo base jeff-base v1.4, un fine-tune de Qwen3.5-0.8B que actúa como "modelo de decisión" pequeno. Lo desarrolla el autor mstrasser dentro del ecosistema Jeff (repositorio firelex/jeff), y su funcion es seleccionar, para cada peticion entrante, cual de los especialistas disponibles en un menu (hasta 32 etiquetas) debe responderla, devolviendo la etiqueta "base" cuando ningun especialista encaja y debe contestar el modelo general. Resuelve el problema del enrutamiento de peticiones entre multiples adaptadores o tareas especializadas sin necesidad de generar texto que luego haya que parsear: una sola pasada forward produce una probabilidad calibrada por opcion.

El modelo es relevante porque propone un patron de orquestacion ligero (un modelo de decision de menos de mil millones de parametros que decide que especialista usar) en lugar de depender de un LLM grande para el enrutamiento. La model card reporta precisiones del 99,5-99,9% sobre conjuntos de prueba mixtos, aunque conviene tomar esas cifras con cautela dado el caracter interno de los datos de evaluacion. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

Se distribuye como adaptador PEFT (safetensors) que solo carga sobre la revision v1.4 del base jeff-base, ya que el motor rechaza adaptadores entrenados sobre otra base. No es un modelo generativo de proposito general, sino un componente de clasificacion/enrutamiento dentro de una arquitectura mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre jeff-base (fine-tune de Qwen3.5-0.8B); modelo de decision para clasificacion/enrutamiento |
| Parametros totales | No disponible (adaptador LoRA; el base es un fine-tune de Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT montado sobre jeff-base v1.4, un modelo de decision pequeno derivado de Qwen3.5-0.8B. La tarea que aprende es de clasificacion de opciones multiples: recibe un objeto JSON con las `instructions` de la pregunta, las `options` (las claves de etiqueta, hasta 32) y el `state` (la entrada como texto JSON), y devuelve una probabilidad para cada opcion en una sola pasada forward, sin generar texto. Segun la model card, el adaptador se entreno el 2026-11-03 sobre la base Jeff v1.4.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que los datos de prueba incluyen peticiones de los propios conjuntos de test held-out de cada especialista, benchmarks publicos y variantes reescritas por un LLM (categorias "mixed", "public", "real", "generator"). Tampoco se especifica la innovacion tecnica interna mas alla del patron de "modelo de decision" que devuelve probabilidades calibradas por opcion sin decodificacion de texto.

## Capacidades

- Enrutamiento de peticiones: selecciona el especialista adecuado de un menu de hasta 32 etiquetas proporcionadas por el llamante.
- Clasificacion con probabilidad calibrada: devuelve una probabilidad por opcion en una sola pasada forward, sin texto generado que parsear.
- Fallback a "base": devuelve la etiqueta base cuando ningun especialista del menu encaja.
- Soporte de especialistas predefinidos en la documentacion: message-triage, support-intents, triage, passage-relevant, evidence-sufficient, entails, contradicts, guard, spam, tool-route y ci-failure.
- Integracion mediante SDK de Python (jeff.Jeff.local) y motor propio del ecosistema Jeff.
- No soporta generacion de texto, vision, audio ni razonamiento multi-paso como modelo autonomo; su funcion es exclusivamente la decision de enrutamiento.
- Idioma: unicamente ingles.

## Casos de uso

- Orquestacion de agentes con multiples especialistas: dado un menu de adaptadores disponibles, el router decide cual debe atender cada peticion, reduciendo el coste frente a usar un LLM grande para esa decision.
- Triaje de tickets de soporte: con el especialista "triage" en el menu, el router dirige cada ticket al equipo y flujo adecuados segun su contenido.
- Clasificacion de intenciones de cliente: usando "support-intents", enruta consultas a la accion correcta (cancelar pedido, seguir reembolso, etc.).
- Deteccion de prompt injection y jailbreak: con "guard" en el menu, el router deriva mensajes sospechosos al especialista de seguridad antes de procesarlos.
- Filtrado de spam y phishing: usando "spam", el router decide si un mensaje debe ir al clasificador de spam o al flujo normal.
- Enrutamiento de herramientas en agentes: con "tool-route", selecciona la herramienta a invocar a partir de un menu de herramientas y la conversacion.
- Analisis de fallos de CI: con "ci-failure", dirige una ejecucion fallida al especialista que clasifica el tipo de fallo (regresion, test inestable, infraestructura, etc.).
- Recuperacion aumentada (RAG): con "passage-relevant" o "evidence-sufficient", enruta consultas al especialista que evalua si los pasajes recuperados responden a la pregunta.

## Benchmarks y rendimiento

Resultados reportados en la model card (precision = proporcion de filas de test cuya respuesta principal fue correcta):

| Test | Filas | Precision |
|---|---:|---:|
| Peticiones mixtas (held-out de cada especialista y benchmarks publicos, algunas reescritas por LLM) | 6.930 | 99,8% |
| Peticiones tal como se escribieron (mixed) | 5.378 | 99,9% |
| Peticiones reescritas por LLM (mixed) | 1.552 | 99,5% |

La model card indica que el router no tiene figura de calibracion ni umbral, ya que elige un especialista para cada peticion en lugar de abstenerse. No se publican comparaciones con otros routers en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un adaptador LoRA sobre un base de aproximadamente 0,8B de parametros, la inferencia deberia caber holgadamente en GPUs de consumo, aunque no se confirman cifras.
- GPU recomendadas: no disponible; por tamano del base, cabria en RTX 3060/4060/4090 y GPUs de datacenter (A100, H100) sin problema, pero no se especifica.
- Cabe en GPU de consumo: probablemente si, dado el tamano del base (0,8B), aunque no se confirma en la documentacion.
- Opciones de despliegue: SDK de Python y motor Jeff (github.com/firelex/jeff); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas con otros routers o modelos de decision en la informacion proporcionada. Como referencia de categoria, el base jeff-base deriva de Qwen3.5-0.8B, un modelo pequeno de la familia Qwen; sin embargo, no se ofrecen cifras comparativas verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jeff-adapter-router-open-v14 | Adaptador LoRA sobre base ~0,8B | No disponible | Apache 2.0 | Hugging Face (50 descargas) |
| Alternativas de enrutamiento | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo funciona con especialistas incluidos en el conjunto documentado por el router; menus con especialistas fuera de ese conjunto no estan soportados.
- No debe usarse cuando ya se sabe que adaptador invocar.
- Solo soporta ingles.
- Requiere cargarse exclusivamente sobre jeff-base en la revision v1.4; el motor rechaza adaptadores entrenados sobre otra base.
- No es un modelo generativo: no produce texto, vision ni audio; su unica salida es la decision de enrutamiento con probabilidades.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede elegir un especialista incorrecto si la peticion es ambigua o esta fuera de la distribucion de entrenamiento.
- Las cifras de precision (99,5-99,9%) provienen de tests internos y mixtos; conviene validarlas en el dominio propio antes de produccion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base jeff-base.
- El repositorio tiene 0.0 GB y 50 descargas, lo que sugiere un proyecto muy reciente y poco adoptado; la madurez y el soporte a largo plazo son inciertos.

## Enlaces

- Hugging Face: https://huggingface.co/mstrasser/jeff-adapter-router-open-v14
- Modelo base: https://huggingface.co/mstrasser/jeff-base
- Pagina de catalogo: https://jeffhub.ai/catalogue/jeff.routing.router-open
- Repositorio de codigo, servidor y SDKs: https://github.com/firelex/jeff
- Guia de instalacion del SDK: https://jeffhub.ai/docs/sdk/install
