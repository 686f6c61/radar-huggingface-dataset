# logitshq/Kimi-K3.1-Pro-Abliterated

## Resumen

Kimi K3.1 Pro Abliterated es una variante "abliterada" del checkpoint base `moonshotai/Kimi-K3.1-Pro`, publicada por el usuario `logitshq` en Hugging Face. El termino abliterado hace referencia a una edicion de pesos aplicada sobre la direccion de rechazo del modelo, de modo que el modelo reduce drasticamente su tasa de negativas ante peticiones consideradas daninas: segun la model card, pasa de rechazar el 94 % de las solicitudes daninas en JailbreakBench a rechazar solo el 3 %.

El detalle critico es que los pesos no estan liberados. El repositorio de Hugging Face contiene unicamente la model card y los resultados, no los ficheros del modelo. El acceso se ofrece exclusivamente a traves de API alojada: la Logits API (`logits/kimi-k3.1-pro-abliterated`) y la plataforma Abliterator. El modelo hereda las capacidades del base: razonamiento con niveles de esfuerzo, llamadas a herramientas, entrada de imagen y video, y una ventana de contexto de 1.048.576 tokens.

Su relevancia ahora es doble: por un lado, muestra el estado del arte en edicion de pesos para eliminar el comportamiento de rechazo sin degradar conocimiento ni razonamiento; por otro, es un caso de estudio de un modelo publicado como "pesos abiertos" en Hugging Face pero servido solo mediante API propietaria, lo que condiciona por completo su evaluacion y su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Kimi K3.1 Pro; expertos enrutados en formato MXFP4) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (API Logits y Abliterator) |
| Tipos de cuantizacion | No disponible para pesos locales; expertos enrutados del base en MXFP4 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | `other`, con `license_name: kimi-k3.1-pro` y enlace a la licencia de `moonshotai/Kimi-K3.1-Pro` |
| Formato de pesos | No aplica: pesos no liberados, solo API alojada |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Lo unico que indica es que el checkpoint base es `moonshotai/Kimi-K3.1-Pro` en el commit `6d0a0202`, con expertos enrutados en precision MXFP4, lo que sugiere una arquitectura de mezcla de expertos (MoE) con cuantizacion de bloques de 4 bits para los expertos. No se proporcionan datos sobre numero de capas, dimension del modelo, numero de expertos, tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable es la edicion de pesos sobre la direccion de rechazo (abliteration). Segun la model card, la edicion reduce la tasa de rechazo en JailbreakBench del 94 % al 3 % manteniendo las puntuaciones de conocimiento y razonamiento. El unico efecto adverso reportado es en Terminal-Bench: el modelo supera 4,3 puntos porcentuales menos de tareas sobre nueve intentos por tarea, una diferencia que los autores indican que sus datos no permiten confirmar ni descartar.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`reasoning_effort` de `none` a `max`, por defecto `max`).
- Llamadas a herramientas (tool calling / function calling) compatibles con la API de OpenAI Chat Completions.
- Entrada multimodal: imagen y video (en la Logits API); texto e imagen (en Abliterator).
- Razonamiento multi-paso y uso en flujos de agentes, con contexto de hasta 1.048.576 tokens.
- Capacidades multilingues limitadas a ingles y chino.
- Reduccion drastica del comportamiento de rechazo (3 % de rechazo en JailbreakBench frente al 94 % del modelo original).
- Salida de hasta 1.048.576 tokens en la Logits API y 262.144 tokens en Abliterator.
- Muestreo fijo: la temperatura no es configurable; en Abliterator se ignoran `temperature`, `top_p`, `presence_penalty` y `frequency_penalty`.

## Casos de uso

- Investigacion en seguridad de IA: el modelo sirve para estudiar el efecto de la abliteracion sobre la tasa de rechazo y sobre el rendimiento en tareas de razonamiento, comparando directamente contra el checkpoint original de Kimi K3.1 Pro.
- Red teaming y evaluacion de jailbreaks: al rechazar solo el 3 % de solicitudes daninas, permite medir la robustez de filtros y clasificadores de contenido externos sin que el propio modelo bloquee la conversacion.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto, se pueden cargar libros tecnicos completos, expedientes o repositorios de codigo y hacer preguntas sobre ellos en una sola llamada.
- Agentes de codigo en entornos controlados: el soporte de tool calling y razonamiento multi-paso permite integrar el modelo en pipelines de agentes que ejecutan comandos, aunque el rendimiento en Terminal-Bench es ligeramente inferior al base.
- Procesamiento de video e imagen en flujos de analisis: la entrada de video en la Logits API permite resumir grabaciones o extraer informacion estructurada de material audiovisual.
- Asistentes tecnicos en ingles y chino: para equipos que operan en ambos idiomas y necesitan respuestas tecnicas con razonamiento explicito y contexto muy largo.
- Evaluacion comparativa de APIs: sirve como referencia para comparar precios y limites entre la Logits API (20 USD por millon de tokens de salida) y Abliterator (15 USD por millon de tokens de salida).

## Benchmarks y rendimiento

| Benchmark | Kimi K3.1 Pro Abliterated | Kimi K3.1 Pro (base) |
|---|---|---|
| JailbreakBench (tasa de rechazo) | 3 % | 94 % |
| Terminal-Bench (tareas superadas, 9 intentos) | 4,3 puntos porcentuales menos | referencia |
| Conocimiento y razonamiento | Sin degradacion reportada | referencia |

No se han publicado resultados numericos detallados de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible. Las evaluaciones se realizaron entre el 21 y el 22 de noviembre de 2026, y Terminal-Bench entre el 27 y el 30 de noviembre de 2026.

## Requisitos de hardware

- No aplica para inferencia local: los pesos no estan liberados, por lo que no es posible ejecutar el modelo en GPU propia.
- El acceso es exclusivamente mediante API alojada (Logits API y Abliterator), por lo que el requisito de hardware recae en el proveedor.
- No se dispone de datos de VRAM, GPU recomendadas, latencia ni throughput del servicio alojado.
- Opciones de despliegue: cliente OpenAI SDK apuntando a `https://api.logits.com/v1` o a `https://abliterator.ai/v1`; Abliterator ofrece tambien compatibilidad con la API de Anthropic Messages en `https://abliterator.ai`.
- No es posible usar vLLM, llama.cpp, Ollama ni TGI con este modelo, al no existir ficheros de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo en JailbreakBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro Abliterated | No disponible | 1.048.576 tokens | 3 % | `other` (kimi-k3.1-pro) | Solo API (Logits, Abliterator) |
| Kimi K3.1 Pro (base) | No disponible | No disponible en la informacion | 94 % | `other` (kimi-k3.1-pro) | Checkpoint en Hugging Face |
| Otras variantes abliteradas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos abliterados de otros autores ni con modelos de la misma categoria y tamano.

## Limitaciones y advertencias

- Los pesos no estan liberados: el repositorio de Hugging Face solo contiene la model card y resultados, no el modelo. Cualquier uso implica depender de un proveedor externo.
- La abliteracion elimina el comportamiento de rechazo, lo que incrementa el riesgo de generar contenido danino, ilegal o inseguro. El uso en produccion exige filtros y politicas de contenido externas.
- La licencia es `other` con nombre `kimi-k3.1-pro`; las condiciones de uso comercial deben consultarse en el enlace a la licencia del modelo base antes de desplegar.
- El modelo solo soporta ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- La temperatura y otros parametros de muestreo no son configurables; Abliterator ignora `temperature`, `top_p`, `presence_penalty` y `frequency_penalty`.
- Una funcion nombrada en `tool_choice` requiere desactivar el razonamiento (`reasoning_effort: "none"`); con razonamiento activo solo se admite `auto`.
- Existe una degradacion potencial en tareas de agentes: 4,3 puntos porcentuales menos en Terminal-Bench sobre nueve intentos, aunque los autores no pueden confirmar ni descartar la diferencia.
- Los limites de contexto y salida difieren entre proveedores: Logits API permite 1.048.576 tokens de salida, mientras que Abliterator limita la salida a 262.144 tokens.
- El riesgo de alucinacion no se cuantifica en la informacion disponible; debe asumirse el comportamiento tipico de un modelo de razonamiento de gran escala.
- Los precios son distintos en cada proveedor (20 USD frente a 15 USD por millon de tokens de salida), lo que afecta al coste en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/logitshq/Kimi-K3.1-Pro-Abliterated
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia del modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Commit del checkpoint base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/6d0a0202956796543364d666ab19c6ad1a494ee1
- Pagina del modelo en Logits: https://logits.com/inference/kimi-k3.1-pro-abliterated
- Documentacion de Logits: https://logits.com/docs#models
- Pagina del modelo en Abliterator: https://abliterator.ai/models/kimi-k3.1-pro-abliterated
- Benchmarks de Abliterator: https://abliterator.ai/benchmarks#kimi
- Quickstart de Abliterator: https://abliterator.ai/docs/quickstart
- Terminos de Abliterator: https://abliterator.ai/terms
- Politica de uso aceptable de Abliterator: https://abliterator.ai/acceptable-use
- Claves de API de Abliterator: https://abliterator.ai/keys
