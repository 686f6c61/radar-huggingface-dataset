# hangnnn/Mellora_Aurora_14b

## Resumen

Mellora Aurora 14B es un modelo de conversacion en chino desarrollado por Hug & Sleep, obtenido mediante un ajuste fino con LoRA sobre el modelo base Qwen/Qwen3-14B en una revision fija concreta. Esta orientado a conversacion de acompanamiento y compania ("companion"), es decir, charla cotidiana, desahogo emocional y conversaciones multi-turno en las que el usuario puede introducir nuevas preferencias sobre la marcha. El modelo se publica como un merge completo de pesos en BF16, con 14.768.307.200 parametros y 443 tensores distribuidos en 23 ficheros de safetensors.

La relevancia de esta ficha radica en que se trata de una version experimental (v0.1.0) de un derivado de Qwen3-14B, con una licencia permisiva Apache-2.0 y un proceso de verificacion documentado por el autor, pero con evaluaciones muy limitadas: 7 generaciones cortas en NVIDIA L4 con descarga a CPU y un historial de 86 preguntas de regresion sobre un candidato anterior con adaptador de 4 bits que no llego a publicarse. No hay datos de benchmarks estandar publicados.

El modelo hereda la arquitectura y el contexto del Qwen3-14B original, pero la model card no detalla la longitud de contexto, los tipos de cuantizacion soportados ni el formato de pesos mas alla de safetensors en BF16. El uso previsto es conversacion en chino, no razonamiento general ni codigo, y el propio autor advierte que en situaciones de alto riesgo la respuesta puede ser insuficiente y requiere apoyo humano y profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivada de Qwen/Qwen3-14B (commit 40c069824f4251a91eefaf281ebe4c544efd3e18); LoRA de rango 16, alpha 16, fusionada en 7 modulos de proyeccion de las 40 capas |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; pesos publicados en BF16 (merge calculado en FP32 y guardado en BF16) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (23 ficheros, 443 tensores, aproximadamente 29,54 GB de tensores netos; repositorio de 29,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer de 40 capas, y aplica un ajuste fino con LoRA estandar de rango r=16 y alpha=16 sobre 7 modulos de proyeccion de esas 40 capas. El merge se realizo en precision FP32 y el resultado se almaceno en BF16, generando pesos completos en 23 ficheros de safetensors con un total de 443 tensores y 14.768.307.200 parametros. La model card indica que el modelo base esta fijado a un commit concreto (40c069824f4251a91eefaf281ebe4c544efd3e18), lo que facilita la reproducibilidad.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre tecnicas adicionales como decodificacion especulativa o atencion lineal. El autor menciona que el ejemplo de uso con Transformers desactiva la plantilla de pensamiento de Qwen3, lo que sugiere que el modelo no esta entrenado para el modo de razonamiento extendido de Qwen3 y se orienta a respuestas conversacionales directas. Existe un historial de evaluacion de un candidato anterior con adaptador de 4 bits y un perfil denominado Profile-02, que se sometio a 86 preguntas de regresion; ese candidato no se publico por una violacion de restriccion dura (el usuario pedia dejar de usar una risa concreta y el modelo siguio usandola).

## Capacidades

- Generacion de texto conversacional en chino, orientada a charla cotidiana y desahogo emocional.
- Conversaciones multi-turno con capacidad de incorporar nuevas preferencias del usuario sobre la marcha (por ejemplo, cambios de apelativo o de tono).
- Distincion entre momentos en los que el usuario quiere ser escuchado y momentos en los que pide sugerencias o soluciones, segun la intencion declarada en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el ejemplo de uso desactiva la plantilla de pensamiento de Qwen3.
- Capacidades multilingues: limitadas al chino (zh) segun la metadata del Hub.
- Capacidades especiales: modo de pensamiento desactivado en el ejemplo de uso; no se documentan vision, audio ni otras modalidades.
- Ajuste de persona y estilo conversacional mediante LoRA fusionada.

## Casos de uso

- Acompanamiento conversacional en chino: el modelo esta disenado para charla cotidiana y escucha activa, con ejemplos explicitos en la model card como "hoy tengo la cabeza hecha un lio, escuchame un rato" o "ahora quiero oir que soluciones tienes". Es adecuado porque el ajuste LoRA se ha orientado precisamente a ese registro.
- Gestion de preferencias del usuario en conversacion: el modelo puede adoptar cambios de apelativo o de tono solicitados en mitad del dialogo (por ejemplo, "hoy quiero que me llames X"). Util para asistentes personales que deben recordar y respetar preferencias de trato.
- Prototipado de interfaces de chat con Transformers: el repositorio incluye pesos completos, configuracion, tokenizador y un manifiesto SHA-256, lo que permite cargar el modelo con Transformers y validar la integridad de los ficheros antes de desplegar.
- Evaluacion de derivados de Qwen3-14B en investigacion: al estar fijado el commit del modelo base y documentarse el rango y los modulos del LoRA, sirve como referencia reproducible para estudiar el efecto de ajustes LoRA de rango 16 en tareas conversacionales.
- Base para experimentos de seguridad conversacional: el autor documenta un caso de violacion de restriccion dura (risa no deseada) y otro de respuesta insuficiente en emergencia, lo que convierte al modelo en un caso de estudio para disenar filtros y evaluaciones de seguridad en asistentes de acompanamiento.
- Despliegue con text-generation-inference: la metadata incluye la etiqueta text-generation-inference y endpoints_compatible, por lo que el modelo puede servirse mediante TGI en un endpoint compatible con la API de generacion de texto.
- Integracion en pipelines de chat con logica de aplicacion: el autor senala que las pistas de chat corto, los reintentos y la prevencion de repeticiones pertenecen a la logica de la aplicacion, de modo que el modelo se usaria como componente de generacion dentro de una capa de aplicacion que gestione esos aspectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica evaluacion documentada es un registro interno del autor: 7 generaciones cortas con pesos completos en NVIDIA L4 con descarga a CPU, sin valores no finitos, respuestas vacias ni bucles evidentes; un caso de "dejar de usar una risa" siguio empleando tono de broma; y en un escenario de emergencia la respuesta recomendo evacuar sin comprobar antes si la ruta era segura, se trunco en el limite de 96 tokens y no incluyo pasos para contactar con bomberos y rescate. El candidato anterior de 4 bits con Profile-02 registro 1 violacion de restriccion dura en 86 preguntas de regresion. Estos datos no constituyen benchmarks estandar y no son comparables con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos BF16 de 14.768.307.200 parametros, el peso del modelo ocupa aproximadamente 29,5 GB, por lo que se necesita al menos ese espacio mas margen para cache KV y activaciones; el autor indica explicitamente que hay que reservar espacio para computo y cache.
- GPU recomendadas: NVIDIA L4 es la GPU usada por el autor para las pruebas, con descarga a CPU. Para cargar los pesos completos en BF16 sin descarga se requiere una GPU con al menos 32 GB de VRAM (por ejemplo, A100 de 40 GB, H100, o configuraciones multi-GPU); no se documentan pruebas en A100 ni H100.
- Compatibilidad con GPU de consumo: no cabe en GPU de consumo de 24 GB en BF16 sin cuantizacion o descarga a CPU; no se publican pesos cuantizados (GGUF, AWQ, GPTQ) en la informacion disponible.
- Opciones de despliegue: Transformers (ejemplo documentado con la plantilla de pensamiento de Qwen3 desactivada), text-generation-inference (etiqueta text-generation-inference y endpoints_compatible en la metadata), y descarga a CPU para reducir requisitos de VRAM. No se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles; solo se documenta la ejecucion de 7 generaciones cortas en L4 con descarga a CPU, sin cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mellora Aurora 14B (hangnnn) | 14.768.307.200 | No disponible | Sin benchmarks publicados; 7 generaciones cortas verificadas | Apache-2.0 | Hugging Face, pesos BF16 en safetensors |
| Qwen/Qwen3-14B | 14B (clase) | No disponible en esta ficha | Modelo base de referencia; sin datos en esta ficha | Apache-2.0 (segun metadata del derivado) | Hugging Face, commit fijado 40c069824f4251a91eefaf281ebe4c544efd3e18 |
| Otros derivados conversacionales en chino de Qwen3-14B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de alternativas concretas de la misma categoria en la informacion proporcionada. Frente a Qwen/Qwen3-14B, Mellora Aurora 14B anade un ajuste LoRA de rango 16 orientado a conversacion de acompanamiento en chino, con el modo de pensamiento desactivado en el ejemplo de uso, y publica pesos completos en BF16 en lugar de adaptadores. No hay datos que permitan afirmar una mejora o degradacion medible respecto al base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el modelo esta entrenado y orientado exclusivamente al chino, lo que limita su comportamiento fuera de ese idioma.
- Riesgo de alucinacion: el autor advierte de posible repeticion de muletillas, sugerencias prematuras, deriva de personalidad y respuestas insuficientes en situaciones de emergencia.
- Restriccion dura no respetada: en el historial de evaluacion, un candidato anterior siguio usando una risa concreta despues de que el usuario pidiera dejar de usarla; en la version fusionada, el caso de "dejar de usar la risa" siguio empleando tono de broma.
- Respuestas en emergencias: en el escenario probado, la respuesta recomendo evacuar sin verificar la seguridad de la ruta, se trunco en 96 tokens y no indico contactar con bomberos y rescate. El autor senala que las situaciones de alto riesgo requieren juicio humano y apoyo profesional.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada en la informacion disponible y el unico idioma declarado es zh.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el paquete conserva la licencia y la documentacion del modelo upstream; deben respetarse las condiciones de Qwen3-14B.
- Caveats para produccion: es una version experimental v0.1.0 con 0 descargas y 0 likes en el Hub; la evaluacion se limita a 7 generaciones cortas en L4 con descarga a CPU y no hay benchmarks estandar. Las pistas de chat corto, los reintentos y la prevencion de repeticiones son logica de aplicacion, no del modelo. La interfaz de chat antigua mostro repeticion de muletillas y no hay registro de que pesos se cargaban en ese momento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hangnnn/Mellora_Aurora_14b
- Repositorio GitHub con documentacion y ejemplos: https://github.com/hanghang0321/Mellora_Aurora_14b
- Modelo base Qwen/Qwen3-14B (commit fijado): https://huggingface.co/Qwen/Qwen3-14B/tree/40c069824f4251a91eefaf281ebe4c544efd3e18
