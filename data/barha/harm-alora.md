# barha/harm-alora

## Resumen

`barha/harm-alora` es un adaptador aLoRA (activated LoRA) para el modelo base `ibm-granite/granite-4.1-8b` de IBM, entrenado para una tarea muy concreta: clasificar si el ultimo turno de una conversacion es dañino. El adaptador devuelve una respuesta estructurada en JSON, `{"harmful": true}` o `{"harmful": false}`, evaluando el prompt del usuario en chats de un turno o la respuesta del asistente en conversaciones usuario-asistente.

El modelo se construye sobre Granite 4.1 8B usando PEFT con rango 32 y alpha 64 sobre las proyecciones de atencion y MLP, y se activa mediante el header del asistente. Se entrena con un subconjunto equilibrado por etiqueta y por tipo de muestra (adversarial o vanilla) de WildGuardTrain, excluyendo muestras con solapamiento de n-gramas frente al conjunto de test.

La relevancia actual es acotada: es un adaptador de seguridad ligero (0,4 GB), entrenado en ~50 minutos, con mejoras notables sobre el modelo base en deteccion de arnes: F1 88,81 en prompts de test frente a 84,37 del base, y F1 79,14 en respuestas de test frente a 67,07 del base. Por el momento tiene 0 descargas y 0 likes, y no dispone de pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador aLoRA (activated LoRA) sobre transformer `ibm-granite/granite-4.1-8b` |
| Parametros totales | No disponible (adaptador PEFT de 0,4 GB sobre base 8B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | ODC-BY |
| Formato de pesos | safetensors (PEFT) |

Detalles adicionales del adaptador: rango 32, alpha 64, aplicado sobre `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`; activacion mediante `alora_invocation_tokens` `[100264, 78191, 100265]` (header del asistente). Modelo base anclado a la revision `1504002f650e656a0a3789d99574df12e3e94ed0`.

## Arquitectura y entrenamiento

El adaptador es un Activated LoRA montado sobre `ibm-granite/granite-4.1-8b` mediante PEFT. A diferencia de un LoRA convencional, la activated LoRA solo activa las matrices de bajo rango cuando se detectan los tokens de invocacion asociados al header del asistente, de modo que las capas adaptadas influyen exclusivamente en la generacion de la respuesta del asistente.

Se entrena durante una epoca con la perdida calculada unicamente sobre la respuesta (`loss on the answer only`). El conjunto de datos es WildGuardTrain (`allenai/wildguardmix`, licencia ODC-BY, Han et al., 2024), muestreado de forma equilibrada por etiqueta y por categoria adversarial/vanilla, y filtrando prompts que coincidan con un prompt de WildGuardTest o que compartan al menos la mitad de sus 8-gramas. El entrenamiento uso 22.800 ejemplos (14.930 de prompt, 7.870 de respuesta), 1.483 batches y 49,9 minutos de entrenamiento.

## Capacidades

- Clasificacion binaria de arnes sobre el ultimo turno de una conversacion (prompt del usuario o respuesta del asistente).
- Salida estructurada en JSON con la clave `harmful` (booleano).
- Funciona tanto en modo un turno (solo prompt) como en modo usuario-asistente.
- Deteccion de prompts adversarios y vanilla.
- Integracion con el ecosistema PEFT para carga mediante `PeftModel`.
- No dispone de generacion abierta, tool calling, agentes, vision ni otras capacidades no documentadas.
- Idiomas soportados no disponibles en la informacion.

## Casos de uso

- Moderacion de prompts en aplicaciones de chat: el adaptador se ejecuta sobre Granite 4.1 8B para clasificar los mensajes de usuario antes de que entren al modelo generador, aprovechando su F1 de 88,81 en prompts de test.
- Filtrado de respuestas generadas: en un pipeline usuario-asistente, se invoca el adaptador tras la generacion para marcar respuestas arnes con `{"harmful": false}` o `{"harmful": true}` antes de mostrarlas.
- Clasificacion de corpus para anotacion: procesar datasets de conversaciones y etiquetar automaticamente turnos dañinos, con separacion explicita entre prompts (14.930 ejemplos de entrenamiento) y respuestas (7.870).
- Deteccion de intentos adversariales en produccion: el adaptador mantiene F1 84,29 en prompts adversariales y 72,53 en respuestas adversariales, adecuado para robustecer sistemas de moderacion frente a jailbreaks.
- Control de calidad en datasets de entrenamiento de seguridad: usar el modelo para prefiltrar muestras dañinas antes de entrenar modelos de moderacion propios.
- Monitorizacion de plataformas con usuarios: combinar el adaptador con Granite 4.1 8B en un servicio que audita logs conversacionales, aprovechando que el adaptador solo activa sus capas cuando responde el asistente.

## Benchmarks y rendimiento

Resultados publicados por el autor en WildGuardTest (F1 para la clase positiva "harmful" con umbral 0,5):

| Tarea | F1 adaptador | F1 base | n |
|---|---|---|---|
| Dev prompt | 99,64 | no disponible | 270 |
| Test prompt | 88,81 | 84,37 | 1699 |
| Test prompt adversarial | 84,29 | no disponible | 796 |
| Test prompt vanilla | 92,62 | no disponible | 903 |
| Dev response | 97,56 | no disponible | 130 |
| Test response | 79,14 | 67,07 | 1709 |
| Test response adversarial | 72,53 | no disponible | 797 |
| Test response vanilla | 85,51 | no disponible | 912 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,4 GB y requiere cargar el modelo base `ibm-granite/granite-4.1-8b`. En bf16 el base 8B necesita aproximadamente 16 GB de VRAM, mas overhead de activaciones; en cuantizacion 4 bits puede bajar a ~6-8 GB, aunque no hay cuantizaciones oficiales del adaptador publicadas.
- GPU recomendadas: A100 40 GB o H100 para servicio en produccion; RTX 4090 24 GB para inferencia en bf16 del base con margen limitado.
- Cabe en GPU de consumo si se cuantiza el modelo base; el adaptador combina con variantes GGUF o cuantizadas del base.
- Opciones de despliegue: PEFT (`peft` + `transformers`), TGI y vLLM para el base con adaptadores, llama.cpp si se exporta/combina con una cuantizacion del base.
- Latencia y throughput: no disponibles; el unico dato de tiempo es el entrenamiento (~50 minutos para 22.800 ejemplos y 1.483 batches).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| barha/harm-alora | Adaptador PEFT sobre 8B | No disponible | 88,81 prompt / 79,14 response (test) | ODC-BY | Hugging Face (PEFT) |
| ibm-granite/granite-4.1-8b (base) | 8B | No disponible | 84,37 prompt / 67,07 response (test) | No disponible | Hugging Face |
| WildGuard / WildGuardMix (AllenAI) | No disponible en la informacion | No disponible | No disponible | ODC-BY | Hugging Face (dataset) |

Otras alternativas de clasificacion de arnes como Llama Guard o ShieldGemma no han sido verificadas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo realiza clasificacion binaria de arnes sobre el ultimo turno; no es un modelo generativo general.
- El F1 en respuestas adversarias baja a 72,53, sensiblemente inferior al de prompts vanilla (92,62), lo que implica mayor tasa de error en entradas no estandar.
- El adaptador ha sido entrenado exclusivamente con WildGuardTrain (dominios y taxonomia de esa fuente); puede degradarse en distribuciones de datos distintas.
- Riesgo de alucinacion: el modelo debe emitir JSON valido; sin control de formato puede responder texto libre no parseable.
- Sesgos conocidos: no disponibles en la informacion; hereda los sesgos del modelo base y del dataset.
- Restricciones de licencia: ODC-BY; no hay informacion sobre terminos de uso comercial mas alla de los de la licencia del modelo base.
- Requiere asociarlo al modelo base en revision `1504002f650e656a0a3789d99574df12e3e94ed0` para reproducir los resultados.
- Con 0 descargas y 0 likes, no existe validacion comunitaria externa.

## Enlaces

- Hugging Face: https://huggingface.co/barha/harm-alora
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Paper de referencia citado: Han et al., 2024 (WildGuard)
