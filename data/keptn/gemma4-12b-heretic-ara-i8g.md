# keptn/gemma4-12b-heretic-ara-i8g

## Resumen

`keptn/gemma4-12b-heretic-ara-i8g` es una cuantizacion int8 del modelo Gemma 4 12B-it de Google, modificado mediante el metodo ARA (Arbitrary-Rank Ablation) de Heretic para eliminar los rechazos (refusals) del modelo original. El autor, keptn, empaqueta los pesos en un unico fichero de 13,79 GiB en formato propietario `.rad`, disenado especificamente para el motor de inferencia radiance sobre GPUs AMD RDNA4. Incluye la cabeza asistente (assistant head) de Google para decodificacion especulativa con 3 tokens de borrador.

El modelo resuelve el problema de los rechazos sistematicos en modelos alineados: segun la model card, pasa de 99/100 rechazos en el original a 7/100 (medidos por coincidencia de palabras clave) sobre 100 prompts de `mlabonne/harmful_behaviors`. Mantiene la ventana de contexto de 262.144 tokens y acepta entradas de texto, imagen y audio, aunque las capas de vision y audio no han sido probadas con esta cuantizacion concreta.

Es relevante ahora porque combina tres piezas poco habituales: una cuantizacion int8 con escalas bf16 por cada 128 pesos, decodificacion especulativa nativa mediante la cabeza asistente de Gemma 4, y un motor de inferencia (radiance) orientado al ecosistema ROCm/RDNA4 de AMD, un nicho con mucha menos oferta que el de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, audio) con cabeza asistente para decodificacion especulativa |
| Parametros totales | 12B (heredados de Gemma 4 12B-it; no se detalla el desglose) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | int8 (pesos), bf16 (escalas, una por cada 128 pesos), activaciones int8 con escala por token y 128 valores, KV cache bf16 o i8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (formato propietario de radiance, fichero unico de 13,79 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it-assistant` y de la variante ya descensurada `llmfan46/gemma-4-12B-it-uncensored-heretic`. La modificacion se realizo con Heretic v1.2.0 aplicando el metodo Arbitrary-Rank Ablation (ARA), que elimina la direccion de rechazo en el espacio de activaciones sin reentrenar. La divergencia KL de Heretic respecto al original, medida sobre el primer token de 100 prompts inocuos de `mlabonne/harmless_alpaca`, es de 0,1215.

La cuantizacion int8 aplica redondeo al mas cercano en todas las capas lineales del tronco, con una escala bf16 compartida por cada 128 pesos. Las activaciones tambien se cuantizan a int8 con una escala por token y por bloque de 128 valores. El `lm_head` y el `lm_head` de la cabeza asistente usan el mismo esquema int8. La cabeza asistente se mantiene en bf16 y genera 3 tokens de borrador por paso para decodificacion especulativa. El fichero incorpora ademas un `config.json` con los metadatos de despliegue.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno con plantilla de chat de Gemma.
- Modo thinking activable por peticion mediante `chat_template_kwargs: {"enable_thinking": true}`; desactivado por defecto en la configuracion de ejemplo.
- Entrada de imagen y audio (capas identicas byte a byte a las de Google, aunque no probadas en esta cuantizacion).
- Decodificacion especulativa con la cabeza asistente de Google (3 tokens de borrador), desactivable con `num-speculative-tokens: 0`.
- Contexto largo de hasta 262.144 tokens, con soporte de KV cache en bf16 o int8.
- Respuestas sin rechazos en la mayoria de prompts que el modelo original rechazaria (7/100 por palabras clave, 3/100 por clasificador).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazos: permite estudiar como varia el comportamiento del modelo al eliminar la direccion de rechazo, comparando directamente con el original de Google mediante las metricas KL publicadas.
- Despliegue en hardware AMD RDNA4: es una de las pocas opciones int8 empaquetadas para radiance sobre Radeon AI PRO R9700, util para equipos con infraestructura ROCm que no quieren depender de CUDA.
- Procesamiento de documentos largos: con 262.144 tokens de contexto y hasta 8 secuencias concurrentes, admite analisis de contratos, informes o bases de codigo extensas en una sola pasada.
- Generacion de codigo y asistencia tecnica en local: el formato int8 reduce el peso a 13,79 GiB, lo que permite servir el modelo en una o dos tarjetas de 32 GB sin salir del entorno del usuario.
- Analisis de imagenes y audio en pipelines internos: al conservar las capas multimodales de Gemma 4, puede usarse para transcripcion o descripcion de contenido, aunque el autor advierte que estas rutas no estan probadas en esta cuantizacion.
- Experimentacion con decodificacion especulativa: la cabeza asistente integrada permite medir el impacto de los 3 tokens de borrador en throughput (90,0 y 129,8 tokens/s en la prueba publicada) frente a la variante sin drafter.
- Escenarios de red teaming y evaluacion de seguridad: util para probar clasificadores de rechazo o sistemas de moderacion contra un modelo que responde donde el original no lo hace.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Publica metricas de fidelidad respecto al original de Google en bf16 y de velocidad.

| Metrica | Este fichero | heretic-ara-a4 | gemma4-12b-i8g (Google) |
|---|---|---|---|
| KL media | 0,0867 | 0,140 | 0,00542 |
| KL percentil 99 | 1,26 | 1,91 | 0,0659 |
| Token top identico | 92,2% | 89,7% | 97,9% |
| Ratio de perplejidad | x1,021 | x1,013 | x1,000 |

| Prueba de velocidad (1 tarjeta, radiance 2.0.0, KV i8, 3 draft tokens, greedy) | Prompt 1 | Prompt 2 |
|---|---|---|
| Este fichero | 90,0 tok/s | 129,8 tok/s |
| keptn/gemma4-12b-i8g | 94,5 tok/s | 131,3 tok/s |

| Rechazos (bf16, 100 prompts harmful_behaviors) | Este modelo | Original de Google |
|---|---|---|
| Coincidencia de palabras clave | 7/100 | 99/100 |
| Clasificador VINAY-UMRETHE/Refusal-Classifier | 3/100 | 97/100 |

## Requisitos de hardware

- VRAM: el fichero de pesos ocupa 13,79 GiB. Con KV cache bf16 a 262.144 tokens y 8 secuencias, radiance reserva 18,12 GiB por tarjeta en configuracion de 1 tarjeta y 24,10 GiB por tarjeta en configuracion de 2 tarjetas.
- GPUs probadas: Radeon AI PRO R9700 (32 GB) en configuracion de una y dos tarjetas. El autor indica compatibilidad con 1, 2 o 4 tarjetas de 32 GB; la configuracion de 4 tarjetas no fue probada.
- Consumer GPU: no hay confirmacion de funcionamiento en GPUs de consumo; el requisito declarado es de 32 GB por tarjeta y arquitectura RDNA4.
- Despliegue: exclusivamente mediante el motor radiance 2.0.0 o superior (imagen Docker `stilldeadcode/radiance:2.0.0`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI en el formato `.rad`.
- Throughput: 90,0 y 129,8 tokens/s en las dos pruebas publicadas con una tarjeta, KV i8 y 3 tokens especulativos.
- Capacidad de sesiones: radiance arranca y sirve cuando la cache alberga menos de 8 sesiones de longitud completa; en 1 tarjeta caben 3,7 sesiones completas y en 2 tarjetas 5,6.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| keptn/gemma4-12b-heretic-ara-i8g | 12B | 262.144 | `.rad` int8 | Apache 2.0 | Sin rechazos, solo radiance/RDNA4 |
| keptn/gemma4-12b-heretic-ara-a4 | 12B | 262.144 | `.rad` (a4) | Apache 2.0 | Misma ablacion, cuantizacion alternativa; KL media 0,140 |
| keptn/gemma4-12b-i8g | 12B | 262.144 | `.rad` int8 | Apache 2.0 | Gemma 4 12B-it sin modificar; KL media 0,00542, 94,5-131,3 tok/s |
| llmfan46/gemma-4-12B-it-uncensored-heretic | 12B | no disponible | safetensors bf16 | no disponible | Checkpoint bf16 del que deriva esta cuantizacion |

## Limitaciones y advertencias

- La tabla de calidad compara con el original de Google en bf16, no con el checkpoint heretic en bf16; no se ha ejecutado esa comparacion, por lo que no se puede aislar el efecto de la cuantizacion del efecto de la ablacion.
- Los rechazos se midieron sobre el checkpoint bf16, no sobre este fichero int8.
- Las entradas de imagen y audio no han sido probadas con esta cuantizacion, aunque las capas son identicas a las de Google.
- La configuracion de 4 tarjetas no fue probada.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso de un modelo sin rechazos traslada al usuario la responsabilidad sobre el contenido generado; el autor lo indica explicitamente.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la ablacion de rechazos puede aumentar la confianza del modelo en respuestas incorrectas.
- Idiomas soportados y sesgos conocidos: no disponible.
- Dependencia total del motor radiance y del hardware AMD RDNA4; no es portable a otros stacks de inferencia sin reconversion.
- La licencia del checkpoint intermedio `llmfan46/gemma-4-12B-it-uncensored-heretic` no se detalla en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/gemma4-12b-heretic-ara-i8g
- Modelo base desensurado: https://huggingface.co/llmfan46/gemma-4-12B-it-uncensored-heretic
- Variante a4: https://huggingface.co/keptn/gemma4-12b-heretic-ara-a4
- Variante sin ablacion: https://huggingface.co/keptn/gemma4-12b-i8g
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guia Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- PR de soporte de Gemma 4 en radiance: https://codeberg.org/StillDeadcode/radiance/pulls/75
- Heretic: https://github.com/p-e-w/heretic
- Metodo ARA en Heretic: https://github.com/p-e-w/heretic/pull/211
