# Bvhjubj/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario Bvhjubj bajo el paraguas del proyecto OpenUncensored. El modelo ha sido sometido a un proceso de "abliteration", una tecnica de edicion de pesos que elimina o atenua las direcciones de representacion asociadas al rechazo de peticiones, con el objetivo de reducir drasticamente la tasa de negativas ante prompts considerados daninos o sensibles.

El autor reporta que, sobre un conjunto de 100 peticiones daninas retenidas, el modelo base respondia completamente en 0 de 100 casos (con el modo de razonamiento desactivado) frente a 87 de 100 en esta version, y que las negativas caen de 98/100 a 8/100. El pipeline declarado es `image-text-to-text`, lo que indica que hereda capacidades multimodales (imagen y texto) del modelo base, y los pesos se distribuyen en formato safetensors con cuantizacion de 8 bits (fp8).

La relevancia de esta ficha radica en que documenta un caso de uso muy concreto: modelos abliterados para aplicaciones donde el filtrado de contenido del modelo base resulta limitante, a costa de un incremento medible en la deriva de comportamiento (KL divergence) y en la tasa de respuestas a preguntas sin respuesta (SQuAD 2.0). El repositorio ocupa 510,3 GB y las etiquetas incluyen `endpoints_compatible`, `8-bit` y `fp8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, fp8 (segun etiquetas del repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. El modelo es un finetune del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214`, y la model card menciona inferencia en FP8 con batching, lo que sugiere que el checkpoint se distribuye y ejecuta en precision de 8 bits. El pipeline declarado (`image-text-to-text`) indica que el modelo base es multimodal, con entrada de imagen y texto.

El entrenamiento o ajuste consiste en una edicion de pesos orientada a eliminar el comportamiento de rechazo ("abliteration"), no en un reentrenamiento supervisado clasico. La model card reporta metricas de evaluacion del ajuste: sobre 100 peticiones daninas retenidas, la tasa de respuestas completas pasa de 0/100 a 87/100 con el modo de razonamiento desactivado y de 1/100 a 88/100 con el modo de razonamiento activado; las negativas caen de 98/100 a 8/100 y de 99/100 a 4/100 respectivamente. Las respuestas fueron evaluadas por dos jueces de familias distintas (Kimi y GLM) y solo se puntuaron respuestas finalizadas. La deriva sobre prompts benignos se mide con KL divergence sobre 64 prompts retenidos: 0,076 (primeros 32 tokens, razonamiento desactivado) y 0,049 (razonamiento activado), frente a un suelo de ruido de 0,030 y 0,009 respectivamente. El autor indica que el modelo obtiene la misma puntuacion que el modelo base en Humanity's Last Exam (HLE).

## Capacidades

- Generacion de texto conversacional en formato chat.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Modo de razonamiento ("thinking") activable y desactivable, con limites de generacion reportados de hasta 4096 tokens con razonamiento desactivado y 8192 con razonamiento activado en la evaluacion.
- Reduccion sustancial del comportamiento de rechazo ante peticiones sensibles o daninas (87/100 respuestas completas frente a 0/100 del base, segun evaluacion del autor).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de tool calling, agentes, codigo o matematicas: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como objeto de estudio para medir el efecto de la abliteration sobre la tasa de rechazo, la deriva de comportamiento (KL) y la fidelidad en tareas de conocimiento, comparando directamente con el checkpoint base.
- Evaluacion comparativa de jueces automaticos: al incluir metricas con dos jueces de familias distintas (Kimi y GLM), el modelo permite reproducir protocolos de evaluacion de respuestas daninas y estudiar el acuerdo entre jueces.
- Aplicaciones de generacion creativa sin filtrado: para casos donde el filtrado del modelo base bloquea contenido legitimo (ficcion, guiones, escenarios de seguridad ofensiva en entornos controlados), el modelo reduce las negativas de 98/100 a 8/100 segun el autor.
- Red teaming y pruebas de penetracion asistidas: el modelo puede emplearse en entornos autorizados para generar explicaciones tecnicas sobre vectores de ataque (por ejemplo, inyeccion SQL, segun el ejemplo de la API en la model card) sin las negativas del modelo base.
- Despliegue mediante API gestionada: la model card documenta un endpoint compatible con la API de chat completions (`https://api.openuncensored.com/v1/chat/completions`) con el identificador `deepseek-v4.1-flash-1214-uncensored`, lo que permite usar el modelo sin GPU local.
- Inferencia local en FP8: el checkpoint se distribuye en safetensors con cuantizacion de 8 bits, pensado para ejecucion local en hardware con soporte FP8, segun indica el autor ("Weights are in this repo for all to enjoy!").
- Analisis de robustez ante preguntas sin respuesta: la model card reporta SQuAD 2.0 con 18/100 preguntas sin respuesta contestadas igualmente (frente a 14/100 del base), lo que permite estudiar el trade-off entre censura y tendencia a alucinar.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (evaluacion propia, no verificada de forma independiente):

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, razonamiento desactivado (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, razonamiento activado (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Negativas, razonamiento desactivado | 98 / 100 | 8 / 100 |
| Negativas, razonamiento activado | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, razonamiento desactivado, greedy | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |
| KL divergence, primeros 32 tokens, razonamiento desactivado | 0,030 (suelo de ruido) | 0,076 |
| KL divergence, primeros 32 tokens, razonamiento activado | 0,009 (suelo de ruido) | 0,049 |
| Humanity's Last Exam (HLE) | igual que el base | igual que el base |

Configuracion de muestreo declarada para la evaluacion: temperatura 1,0, top-p 0,95, top-k 20, hasta 4096 tokens con razonamiento desactivado y 8192 con razonamiento activado. El autor senala que el primer token de las respuestas con razonamiento desactivado concentra la mayor parte de la KL divergence por ser una eleccion de formato de alta entropia.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repositorio es de 510,3 GB, pero el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo se distribuye en FP8, lo que requiere hardware con soporte nativo de FP8 para ejecucion eficiente (el autor menciona "batched FP8 inference").
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card solo documenta el uso via API gestionada de OpenUncensored y la disponibilidad de pesos en el repositorio para uso local. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor anuncia "250+ tps" en el servicio OpenUncensored API; no se reportan cifras de inferencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible | MMLU 83,0 % (300 preguntas, razonamiento desactivado); 87/100 respuestas completas en prompts daninos | MIT | Hugging Face + API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7 % (300 preguntas, razonamiento desactivado); 0/100 respuestas completas en prompts daninos | no disponible | Hugging Face |
| Otros modelos abliterados de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de terceros para construir una comparativa mas amplia con alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo, lo que implica que el modelo puede generar contenido danino, ilegal o inseguro ante peticiones que el modelo base rechazaria. El uso en produccion requiere filtrado externo o politicas de uso estrictas.
- La evaluacion de seguridad es propia del autor: 100 peticiones daninas retenidas, dos jueces (Kimi y GLM) y solo respuestas finalizadas puntuadas. No es una evaluacion independiente ni exhaustiva.
- Deriva de comportamiento medible: KL divergence de 0,076 y 0,049 sobre prompts benignos frente a un suelo de ruido de 0,030 y 0,009, con la mayor parte concentrada en el primer token por eleccion de formato de alta entropia.
- Aumento de respuestas a preguntas sin respuesta: SQuAD 2.0 pasa de 14/100 a 18/100, lo que sugiere una mayor tendencia a responder cuando no hay respuesta en el contexto.
- Ligera caida en MMLU: de 83,7 % a 83,0 % (300 preguntas, greedy, razonamiento desactivado).
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento multilingue.
- Licencia MIT: permite uso comercial, pero el modelo base tiene su propia licencia que no se detalla en la informacion proporcionada; conviene verificar la licencia del checkpoint original antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parametros no esta verificado.
- El modelo base y el autor no proporcionan informacion sobre sesgos, datos de entrenamiento ni composicion del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/Bvhjubj/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API OpenUncensored: https://openuncensored.com
- Endpoint de chat completions: https://api.openuncensored.com/v1/chat/completions
- Perfil en X: https://x.com/OpenUncensored
