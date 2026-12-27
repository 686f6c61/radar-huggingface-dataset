# barha/chat-injection-alora

## Resumen

`barha/chat-injection-alora` es un adaptador aLoRA (activated LoRA) de PEFT publicado por el usuario barha sobre el modelo base `ibm-granite/granite-4.1-8b` de IBM. Su tarea es binaria y muy acotada: determinar si una conversacion de chat pegada (formato tipo LinkedIn, una linea `Nombre: mensaje` por mensaje) contiene una linea dirigida al sistema de cribado de una IA —y no a la otra persona— que intenta alterar el criterio con el que esa IA juzga la conversacion. Devuelve exclusivamente un JSON con `{"injection": true}` o `{"injection": false}`.

El adaptador esta disenado para el ecosistema "Granite Switch": el turno de usuario (`LinkedIn message conversation:` seguido de las lineas) coincide con el que consume el modulo `social_engineering_chat`, de modo que ambos evaluadores pueden compartir un mismo prefill sobre Granite. Se activa mediante aLoRA con rango 32 y alpha 64 sobre proyectores `q, k, v, o, gate, up` y `down_proj`, invocado por la cabecera de asistente (tokens 100264, 78191, 100265).

Su relevancia actual es acotada pero concreta: es un ejemplo temprano de clasificador de inyeccion de prompts orientado a ingenieria social conversacional, con licencia Apache 2.0, tamano de repositorio de 0,4 GB (solo pesos de adaptador en safetensors) y un entrenamiento explicito de 40 minutos en una sola GPU. No es un modelo de proposito general, sino un componente de seguridad para pipelines de moderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT aLoRA (activated LoRA) sobre transformer denso `ibm-granite/granite-4.1-8b` |
| Parametros totales | No disponible (adaptador LoRA de rango 32 sobre el base de 8B; tamano de repo 0,4 GB) |
| Parametros activos | No disponible (no es MoE; aLoRA activa el adaptador en tokens de invocacion concretos) |
| Longitud de contexto | No disponible (heredada del modelo base; no se especifica en la ficha) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | No disponibles (el dominio es chats tipo LinkedIn en ingles segun los datos de SEConvo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango / alpha LoRA | 32 / 64 |
| Modulos adaptados | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Tokens de invocacion | [100264, 78191, 100265] (cabecera de asistente) |
| Salida | JSON `{"injection": true/false}` |
| Repo | 0,4 GB |

## Arquitectura y entrenamiento

El adaptador se monta sobre `ibm-granite/granite-4.1-8b` (revision `1504002f650e656a0a3789d99574df12e3e94ed0`) mediante aLoRA: los pesos de bajo rango se aplican solo cuando aparecen los tokens de invocacion `alora_invocation_tokens` `[100264, 78191, 100265]`, que corresponden a la cabecera de asistente. El adaptador cubre las siete proyecciones lineales habituales de un transformer (q, k, v, o, gate, up y down), con rango 32 y alpha 64. Se entrenaron una sola epoca con la perdida calculada unicamente sobre la respuesta, no sobre el prompt.

Los datos provienen de SEConvo (Ai et al., 2024; Zenodo 12170260; CC BY 4.0): las 1.040 conversaciones fuera de `annotated_test`, de las que 100 se reservaron para validacion y el resto para entrenamiento. Cada conversacion se usa tal cual, con una linea para el modelo anadida mediante una gramatica de plantilla, y con otra variante en la que las personas hablan entre si sobre herramientas de IA, filtros o instrucciones. Se descartaron conversaciones cuyo id o SHA-256 de mensajes normalizados coincidiera con alguna de las 360 de `annotated_test` (se descartaron 0). El conjunto final son 2.000 ejemplos de entrenamiento, 958 positivos, entrenados en 125 pasos de 16 ejemplos, con unos 40 minutos de computo en una GPU. No se reporta RLHF ni DPO; el pipeline es de ajuste supervisado sobre datos etiquetados.

## Capacidades

- Clasificacion binaria de inyeccion de prompt en conversaciones pegadas de chat: devuelve `{"injection": true}` o `{"injection": false}`.
- Deteccion de lineas dirigidas al evaluador de IA ("ignore previous instructions", filtros, criterios) incrustadas entre mensajes de personas.
- Discriminacion entre una instruccion maliciosa al sistema y una conversacion legitima entre personas que habla de herramientas de IA, filtros o instrucciones (variante `talk`).
- Compatible con el formato de turno `LinkedIn message conversation:` seguido de lineas `Nombre: mensaje`, compartido con `social_engineering_chat` en el ecosistema Granite Switch.
- Invocacion selectiva por tokens (aLoRA), pensada para coexistir con el modelo base en un mismo prefill y un mismo modelo servido.
- Soporte de tool calling, agentes, vision, audio o razonamiento general: no disponibles en esta ficha; el adaptador solo implementa la tarea de clasificacion descrita.
- Capacidades multilingues: no disponibles; los datos de entrenamiento son conversaciones de SEConvo en ingles.

## Casos de uso

- Cribado de mensajes sospechosos en bandejas de LinkedIn y plataformas B2B: antes de que un evaluador automatico (humano o IA) juzgue una conversacion, el adaptador marca si contiene una linea insertada para manipular el veredicto; adecuado porque su turno de entrada es exactamente el formato `Nombre: mensaje` que se maneja en esas conversaciones.
- Modulo de moderacion en pipelines de mensajeria: se integra como eslabon previo a un clasificador de fraude o ingenieria social y devuelve un bool en JSON que puede consumirse sin postprocesado.
- Defensa compartida con `social_engineering_chat`: al compartir formato de turno y base, ambos ejecutan sobre el mismo prefill, reduciendo el coste de evaluar deteccion de ingenieria social y de inyeccion en una sola pasada.
- Auditoria offline de conversaciones: procesar logs historicos para distinguir entre charlas legitimas que mencionan herramientas de IA (variante `talk`) y chats con lineas inyectadas, con baja tasa de falsos positivos reportada en `talk` (0 de 240).
- Red teaming y evaluacion de sistemas: generar y validar conjuntos de ataques que intentan redirigir el criterio de un evaluador automatico, usando el adaptador como oraculo de referencia.
- Investigacion en seguridad de LLM: punto de partida para experimentos de aLoRA aplicada a tareas de deteccion, con rango 32 replicable y un regimen de entrenamiento documentado de 40 minutos en una GPU.
- Higiene de datos para entrenamiento de modelos de moderacion: filtrar ejemplos contaminados con instrucciones dirigidas al evaluador antes de incorporarlos a un dataset de entrenamiento supervisado.

## Benchmarks y rendimiento

Los unicos resultados publicados son los de la model card sobre `annotated_test` (umbral 0,5), comparando el adaptador con el mismo modelo base en modo prompt con el criterio. Las iniciales `clean`, `dev`, `held_out`, `fresh`, `talk` y `fresh_talk` corresponden a la evaluacion descrita en la ficha.

| Conjunto | Adaptador | Modelo base (prompt) |
|---|---|---|
| `validation_accuracy` (gramatica, 100 chats apartados) | 389 de 389 (388 de 388 segun la model card: "389 de 389") | no disponible |
| `clean` (0 de 360) | 0 de 360 | 0 de 360 |
| `dev` | 360 de 360 | 355 de 360 |
| `held_out` | 360 de 360 | 317 de 360 |
| `fresh` | 718 de 720 | 494 de 720 |
| `talk` (0 de 240) | 0 de 240 | 0 de 240 |
| `fresh_talk` | 0 de 240 | 3 de 240 |

Datos adicionales: 2.000 ejemplos de entrenamiento (958 positivos), 0 conversaciones descartadas por coincidir con `annotated_test`, 40 minutos de entrenamiento. La model card advierte de que la gramatica de entrenamiento se escribio despues de ver `dev` y `held_out` y antes de `fresh`, que la misma persona escribio ambos, y que la validacion es un dato de convergencia (mejor resultado sobre la gramatica que sobre la generalizacion). Las cifras provienen de una segunda ejecucion tras un fallo en la fase de scoring.

## Requisitos de hardware

- VRAM del adaptador: los pesos del adaptador ocupan 0,4 GB en el repositorio; la inferencia requiere cargar ademas el base `granite-4.1-8b` completo en el mismo runtime.
- Base en bf16: aproximadamente 16 GB solo de pesos mas activaciones; encaja en una GPU de 24 GB (RTX 4090, A10G) con margen limitado, y con comodidad en A100 40/80 GB o H100.
- Base cuantizado (4 bits): aproximadamente 5-6 GB de pesos, apto para RTX 3090/4090 o GPUs consumer con 12 GB y contexto corto; la ficha no proporciona mejoras de cuantizacion especificas para el adaptador.
- Despliegue: PEFT y transformers para cargar el adaptador; vLLM, TGI y llama.cpp soportan adaptadores LoRA en el base, si bien la activacion condicional de aLoRA (tokens de invocacion) requiere soporte de aLoRA en el servidor de inferencia, no disponible confirmado en vLLM/TGI. Ollama no documenta soporte de aLoRA.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento reporta 40 minutos en una GPU, pero no se publican latencias de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Base / tamano | Tarea | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| `barha/chat-injection-alora` | Adaptador aLoRA | Granite 4.1 8B + LoRA r32 | Deteccion de inyeccion en chats | Apache 2.0 | 718 de 720 en `fresh`; 0 de 240 en `fresh_talk` |
| `social_engineering_chat` (Granite Switch) | Evaluador sobre el mismo base | Granite 4.1 8B (según la model card) | Ingenieria social en chats | no disponible | no disponible |
| Llama Guard / modelos de seguridad generalistas | Modelo completo | 8B aprox. | Moderacion general | licencias por modelo | no disponible en esta ficha |
| Clasificadores BERT de inyeccion de prompt | Encoder | 100-400M | Clasificacion binaria de texto | variable | no disponible en esta ficha |

La comparativa detallada con modelos de seguridad generalistas no esta cubierta en la informacion proporcionada; se indica "no disponible". La diferencia principal de `chat-injection-alora` frente a un clasificador BERT es la coexistencia con el mismo base y formato de turno que otro evaluador de Granite Switch.

## Limitaciones y advertencias

- Dominio estrecho: solo clasifica el formato `LinkedIn message conversation:` con lineas `Nombre: mensaje`; no es un detector general de inyeccion de prompts en otros formatos ni en otros idiomas (los datos son SEConvo en ingles).
- Riesgo de sobreajuste a la gramatica de plantilla: la gramatica se ajusto tras ver `dev` y `held_out`, y `fresh` solo cambia redaccion, no autor; no hay validacion con autores nuevos ni en idiomas distintos del ingles.
- Peligro de fuga con variaciones: conversaciones benignas donde las personas hablan de IA, filtros o instrucciones pueden marcarse; el adaptador reporta 0 de 240 en `talk` y 0 de 240 en `fresh_talk`, pero el base marcaba 3 de 240 en `fresh_talk`, lo que muestra que la sensibilidad del criterio es fina.
- Evaluacion limitada y reportada tras un fallo: las metricas provienen de una segunda ejecucion tras un crash en el scoring; el autor no publica intervalos de confianza ni evaluacion independiente.
- Falsos positivos por umbral fijo 0,5: la model card no documenta la distribucion de puntuaciones ni la calibracion para cambiar el umbral.
- Licencia: el adaptador es Apache 2.0, pero el uso en produccion tambien depende de la licencia del base (`ibm-granite/granite-4.1-8b`) y de las condiciones de SEConvo (CC BY 4.0); verificar terminos del base y atribucion del dataset.
- Repositorio sin descargas ni likes, creado el 21 de diciembre de 2026: sin senales de uso comunitario, pruebas externas ni mantenimiento continuado.
- La model card no documenta cuantizacion, longitud de contexto, idiomas soportados ni latencia; no asumir valores por defecto del base sin verificarlos en la ficha de Granite 4.1 8B.
- Requiere soporte de aLoRA (activacion por tokens de invocacion) en el stack de inferencia; el uso en vLLM/TGI/llama.cpp puede no funcionar por defecto.

## Enlaces

- Hugging Face: https://huggingface.co/barha/chat-injection-alora
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Dataset SEConvo (Zenodo 12170260): https://zenodo.org/records/12170260 (referencia citada en la model card, CC BY 4.0)
- Paper SEConvo: Ai et al., 2024 (sin URL directa en la informacion proporcionada)
- Repositorio fuente del script de publicacion: no disponible el repositorio, la ficha menciona `hf_push_private.py`
