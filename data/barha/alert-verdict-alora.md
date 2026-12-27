# barha/alert-verdict-alora

## Resumen

alert_verdict es un adaptador aLoRA (activated LoRA) publicado por el usuario barha sobre el modelo base ibm-granite/granite-4.1-8b de IBM. Resuelve una tarea muy concreta de seguridad: clasificar alertas de WAF o IDS, recibidas como registro JSON, en Attack o Non-Attack segun el etiquetado de SecAlertBench. La salida esperada es un JSON minimo, `{"attack": true}` o `{"attack": false}`.

Tecnicamente es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones q, k, v, o, gate, up y down del transformer de 8.000 millones de parametros, con activacion ligada a la cabecera del asistente (etiquetas de invocacion de tipo aLoRA). El repo pesa 0,4 GB, lo que corresponde solo a los pesos del adaptador en safetensors, no al modelo completo.

Su relevancia es limitada pero clara: el autor lo presenta explicitamente como un control entrenado de extremo a extremo para evaluacion, no como un adaptador de producto. Sirve para medir hasta donde llega un ajuste fino barato (28 minutos de entrenamiento, 1.318 ejemplos) en triage de alertas de seguridad, y aporta metricas de confusion detalladas en train, dev y test que permiten reproducir la evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador aLoRA sobre transformer (base: ibm-granite/granite-4.1-8b); LoRA r=32, alpha=64 en q, k, v, o, gate, up y down_proj |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 8.000 millones de parametros |
| Parametros activos | No aplica (el modelo base no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (heredada del modelo base; no se indica en la model card) |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se publican en safetensors sin cuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT); libreria peft |
| Modelo base | ibm-granite/granite-4.1-8b (revision 1504002f650e656a0a3789d99574df12e3e94ed0) |
| Invocacion | Cabecera del asistente; alora_invocation_tokens [100264, 78191, 100265] |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El adaptador emplea Activated LoRA, una variante de LoRA en la que el adaptador se activa al llegar a unos tokens de invocacion concretos en la secuencia en lugar de aplicarse de forma permanente. Los tokens de invocacion son [100264, 78191, 100265], correspondientes a la cabecera del asistente. El rango es 32, el alpha 64 y las proyecciones afectadas son q, k, v, o, gate, up y down_proj, es decir, atencion y MLP completos del bloque del transformer. El prompt de usuario sigue el formato `Security alert:` seguido del registro JSON de la alerta.

El entrenamiento usa SecAlertBench (repositorio Dxsssu/SecAlertBench en el commit 42a84889fda9), con un split por nombre de regla: las alertas de las reglas cuyo `sha256("2:" + rule name)` es 0 modulo 3 forman el conjunto de entrenamiento, balanceado por clase, de modo que ninguna alerta de una regla de test se usa en entrenamiento. Se reserva una regla de cada ocho como conjunto de validacion (check). El conjunto de entrenamiento tiene 1.318 ejemplos (659 de ataque, 74 reglas), con una sola epoca y calculo de perdida unicamente sobre la respuesta, durante 28 minutos. No se menciona RLHF ni DPO; la tarea es de clasificacion binaria supervisada con salida JSON.

## Capacidades

- Clasificacion binaria de alertas de seguridad (WAF o IDS) en Attack o Non-Attack a partir de un registro JSON pegado en el turno de usuario.
- Salida estructurada estricta en JSON: `{"attack": true}` o `{"attack": false}`.
- Invocacion selectiva via aLoRA: el adaptador se activa solo en la cabecera del asistente, preservando el comportamiento del modelo base para el resto de la secuencia.
- Aprendizaje con bajo coste computacional: 28 minutos de entrenamiento sobre 1.318 ejemplos, lo que lo hace replicable en entornos modestos.
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso, vision, audio ni thinking mode.
- Idiomas: no disponibles en la informacion proporcionada (el modelo base es multilingue segun su documentacion, pero la model card del adaptador no lo detalla).

## Casos de uso

- Triaje automatizado en SIEM: integrar el adaptador en un pipeline que recibe alertas JSON de un WAF o IDS y decide si escalan a analista humano o se archivan, aprovechando la salida binaria directa y la baja latencia del adaptador.
- Filtrado previo de alertas en sistemas de deteccion de intrusiones: usar la clasificacion como primera capa de reduccion de ruido antes de motores de correlacion o de reglas mas costosas, con umbral ajustable (el autor lee a 0,5).
- Banco de control para evaluar tecnicas de adaptacion: servir como referencia reproducible (semilla de split por hash de nombre de regla) frente a otras estrategias de fine-tuning en seguridad.
- Validacion de modelos base para despliegues de seguridad: medir cuanto aprende un ajuste minimo sobre Granite 4.1 8B en una tarea de dominio, antes de invertir en cuantizacion o despliegue completo.
- Investigacion academica sobre clasificacion de alertas: replicar el experimento SecAlertBench, comparar particiones por regla frente a particiones aleatorias y detectar fugas de datos entre train y test.
- Prototipado de flujos SOC: montar una demo que reciba alertas en tiempo real y muestre la decision del modelo, con fines de evaluacion interna y sin uso en produccion.

## Benchmarks y rendimiento

Metricas de confusion reportadas por el autor, leidas con umbral 0,5:

| Conjunto | TP | FP | FN | TN | Total |
|---|---|---|---|---|---|
| Train | no disponible | no disponible | no disponible | no disponible | 1.318 (659 ataque, 74 reglas) |
| Check (validacion) | 292 | 37 | 11 | 20 | 360 |
| Test | 924 | 73 | 76 | 927 | 2.000 |
| Test (primeros 600) | 288 | 16 | 21 | 275 | 600 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona tambien un digest de test (`da2d68b3...cc31`) para verificar la reproducibilidad del conjunto de evaluacion. Los datos de check muestran un conjunto muy desbalanceado (mayoria de ataque), por lo que las cifras de test equilibrado (924 TP / 927 TN) son la referencia mas fiable.

## Requisitos de hardware

- VRAM para inferencia: el adaptador ocupa aproximadamente 0,4 GB en disco; el consumo lo domina el modelo base de 8.000 millones de parametros. No se especifica cuantizacion, por lo que no hay estimaciones exactas en la informacion disponible.
- GPU recomendadas: no disponibles en la model card. Por tamano del base, cabria en GPU consumer de 16-24 GB en cuantizacion de 4 bits; con pesos completos en bf16 requeriria del orden de 16 GB solo para pesos, mas cache KV.
- Opciones de despliegue: el adaptador se distribuye como PEFT (safetensors) y la model card no menciona vLLM, llama.cpp, Ollama ni TGI. El soporte de aLoRA con tokens de invocacion (`alora_invocation_tokens`) en servidores de inferencia no esta documentado.
- Latencia y throughput: no disponibles; solo se indica que el entrenamiento completo tardo 28 minutos.
- Advertencia de despliegue: al ser un aLoRA con tokens de invocacion, no basta con cargar el LoRA en un servidor generico; hay que desactivarlo antes de la cabecera del asistente, algo que la model card no detalla como procedimiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alert_verdict (este) | aLoRA sobre Granite 4.1 8B | Base 8B + adaptador | No disponible | other | HF (0 descargas, 0 likes) |
| Base ibm-granite/granite-4.1-8b sin adaptador | Transformer denso | 8B | No disponible en esta informacion | Licencia del modelo base (consultar) | HF oficial de IBM |
| Adaptadores LoRA clasicos sobre el mismo base | LoRA estandar | Base 8B + adaptador | No disponible | Depende del autor | No disponible |

No se conocen modelos comparables publicados especificamente para la tarea SecAlertBench, por lo que la comparativa de rendimiento frente a alternativas no esta disponible. La comparativa mas relevante es frente al propio modelo base sin adaptar, para el cual no se reportan metricas en la model card.

## Limitaciones y advertencias

- Licencia "other": las condiciones reales de uso, incluido uso comercial o redistribucion, no se detallan en la informacion disponible. Es obligatorio revisar los terminos antes de cualquier uso.
- Terminos del dataset: SecAlertBench no tiene fichero de licencia en el commit usado; el autor desconoce las condiciones del propietario para entrenar sobre el y pide comprobarlas antes de usar el adaptador.
- El autor lo describe explicitamente como un control de evaluacion, no como un producto; no hay garantias de robustez en produccion.
- Partido por nombre de regla: las reglas de test no aparecen en entrenamiento, pero las clases de ataque y no ataque si provienen de la misma base de datos; la generalizacion a nuevas fuentes de alertas no esta documentada.
- Riesgo de alucinacion: la tarea es binaria, pero no se documenta como se maneja la salida mal formada o ambigua (el modelo podria devolver texto distinto de JSON sin validacion externa).
- No hay datos de sesgo, robustez frente a inyeccion de prompts ni comportamiento ante alertas malformadas.
- Contexto maximo y comportamiento mas alla del formato JSON esperado no documentados.
- Repositorio sin descargas ni likes: no hay indicios de uso comunitario ni validacion independiente.
- La licencia del modelo base ibm-granite/granite-4.1-8b debe revisarse de forma independiente, ya que condiciona el uso del adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/barha/alert-verdict-alora
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Dataset SecAlertBench: https://huggingface.co/datasets/Dxsssu/SecAlertBench (commit 42a84889fda9)
- Paper o blog: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
