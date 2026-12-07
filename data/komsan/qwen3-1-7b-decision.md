# komsan/Qwen3-1.7B-Decision

## Resumen

Qwen3-1.7B-Decision es un ajuste fino completo del modelo base Qwen/Qwen3-1.7B, publicado por el usuario komsan en Hugging Face bajo licencia Apache 2.0. No es un modelo generativo de propósito general, sino un modelo de decisión especializado: responde preguntas de elección múltiple, sí/no y puntuación devolviendo una única etiqueta por respuesta, de modo que las probabilidades de cada opción se obtienen en un solo forward pass a partir de los logits del siguiente token.

El modelo está entrenado para tareas de clasificación y enrutamiento: clasificación de intención, preguntas de sí/no sobre un pasaje, detección de apoyo o contradicción entre afirmaciones, análisis de sentimiento en inglés y tailandés, y preguntas de opción múltiple de sentido común y ciencia. Su propuesta de valor es la calibración: la model card reporta una reducción drástica del error de calibración esperado (ECE) respecto al modelo base, de valores entre 0,16 y 0,48 a valores entre 0,02 y 0,04 en la mayoría de tareas.

Con 1.720.574.976 parámetros reales (1,7B) y un repositorio de 3,5 GB en safetensors, es un modelo pequeño que cabe en GPU de consumo. La relevancia actual está en su uso como componente de decisión de baja latencia dentro de pipelines de agentes y sistemas de enrutamiento, donde se necesita una distribución de probabilidad calibrada sobre opciones discretas en lugar de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino completo del base Qwen3-1.7B |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; el modelo base Qwen3-1.7B admite cuantizacion GGUF/AWQ, pero no se confirma para este ajuste) |
| Idiomas soportados | Ingles (en) y tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y se ha sometido a un ajuste fino completo (full fine-tune), no a LoRA ni a adaptadores. La innovacion principal no esta en la arquitectura sino en la interfaz de entrenamiento: el modelo fue entrenado con un formato de prompt exacto que presenta el texto de entrada y, debajo, la pregunta con las opciones etiquetadas (letras A, B, C... para eleccion, numeros 0, 1, 2... para puntuacion, y "yes"/"no" para preguntas booleanas), seguido de una instruccion para responder solo con la etiqueta. De este modo, la respuesta correcta ocupa un unico token y su probabilidad se lee directamente de los logits.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card si reporta metricas de calibracion (ECE antes y despues del ajuste) por tarea, lo que sugiere un entrenamiento orientado explicitamente a la calibracion de probabilidades, no solo a la precision. El modelo conserva el modo de pensamiento de Qwen3 pero el uso recomendado lo desactiva mediante el parametro `enable_thinking: False` en el chat template.

## Capacidades

- Clasificacion de intencion y enrutamiento: selecciona una opcion entre varias con probabilidades calibradas (95,8% de precision reportada).
- Preguntas de si/no sobre un pasaje o afirmacion, con probabilidad explicita de "yes" y "no".
- Deteccion de apoyo o contradiccion entre dos afirmaciones (90,2% reportado).
- Analisis de sentimiento en ingles y tailandes.
- Preguntas de opcion multiple de sentido comun y de ciencia.
- Preguntas de puntuacion (score): devuelve una media ponderada por probabilidad sobre una escala ordinal, por ejemplo 2,7 en una escala de 0 a 4.
- Respuesta de un solo token por pregunta, lo que permite obtener todas las probabilidades en un unico forward pass.
- Soporte de multiples preguntas simultaneas sobre el mismo texto mediante el endpoint `/v1/decisions` de SGLang.
- Integracion con servidores compatibles con OpenAI (vLLM, SGLang) y con transformers.
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Enrutamiento de intenciones en atencion al cliente: dado un mensaje de usuario, el modelo devuelve la distribucion de probabilidad sobre las intenciones candidatas (por ejemplo, "pago rechazado", "tarjeta perdida", "recarga fallida") en un solo paso, lo que permite dirigir la conversacion al flujo adecuado y usar el umbral de confianza para derivar a un humano cuando la probabilidad maxima es baja.
- Clasificacion de tickets y correos entrantes: con la interfaz de eleccion multiple y el campo `label_mass`, se puede filtrar automaticamente por categoria y detectar casos ambiguos (masa baja sobre las etiquetas) para revision manual.
- Moderacion y verificacion de afirmaciones: la tarea de apoyo/contradiccion permite comprobar si una respuesta generada esta respaldada por un pasaje de referencia, con una probabilidad calibrada que sirve como señal para un pipeline de control de calidad.
- Analisis de sentimiento bilingue ingles-tailandes: util para plataformas de resenas o redes sociales que operan en ambos idiomas, con la ventaja de que la salida es una probabilidad y no una etiqueta dura.
- Evaluacion de opciones en sistemas de agentes: cuando un agente debe elegir entre varias acciones o respuestas candidatas, el modelo actua como juez ligero que puntua cada opcion con una probabilidad normalizada, sin generar texto adicional.
- Preguntas de comprension y sentido comun en pipelines de evaluacion: sirve como modelo de referencia rapido para medir la calidad de pasajes, resumenes o respuestas en tareas de opcion multiple, con coste computacional bajo.
- Puntuacion ordinal de calidad: con preguntas de tipo "score", se puede obtener una valoracion media ponderada (por ejemplo, calidad de 0 a 4) de un texto, util para ranking o priorizacion.

## Benchmarks y rendimiento

Datos reportados en la model card del autor (precision y ECE antes/despues del ajuste):

| Tarea | Qwen3-1.7B | Este modelo | ECE antes | ECE despues |
|---|---|---|---|---|
| Clasificacion de intencion | 79,8% | 95,8% | 0,16 | 0,02 |
| Apoyo / contradiccion de afirmaciones | 59,5% | 90,2% | 0,36 | 0,02 |
| Comprension lectora si/no | 80,4% | 88,4% | 0,18 | 0,02 |
| Opcion multiple de ciencia | 75,5% | 82,8% | 0,20 | 0,04 |
| Continuacion plausible | 54,4% | 82,8% | 0,30 | 0,03 |
| Opcion multiple de sentido comun | 60,0% | 78,3% | 0,36 | 0,04 |
| Sentimiento en tailandes | 48,2% | 77,2% | 0,45 | 0,04 |
| Resolucion de pronombres | 50,2% | 52,6% | 0,48 | 0,20 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB para contextos moderados.
- En cuantizacion de 8 bits, la VRAM de pesos baja a unos 1,8 GB; en 4 bits, a unos 0,9 GB, aunque no se confirma que existan artefactos cuantizados publicados para este ajuste concreto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100, H100 o L40S para despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas en bf16, y en tarjetas de 6 GB con cuantizacion.
- Opciones de despliegue: SGLang (con endpoint nativo `/v1/decisions`), vLLM (`vllm serve`), servidores compatibles con OpenAI, transformers con `AutoModelForCausalLM`. No se documenta soporte explicito de llama.cpp u Ollama para este ajuste.
- Latencia y throughput: no disponibles en la informacion proporcionada; al responder con un unico token y requerir un solo forward pass por conjunto de preguntas, el coste por decision es bajo en relacion con modelos generativos del mismo tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Decision | 1,72B | no disponible | Decision calibrada, salida de un token | Apache 2.0 | Hugging Face (komsan) |
| Qwen/Qwen3-1.7B | 1,72B | no disponible | Generacion de proposito general | Apache 2.0 | Hugging Face (oficial) |
| Modelos de clasificacion tipo encoder (p. ej. DeBERTa) | variable (100M-1B) | limitado | Clasificacion supervisada por tarea | variable | Hugging Face |

La comparacion directa mas relevante es con el modelo base Qwen3-1.7B: el ajuste mejora la precision en todas las tareas reportadas y reduce el ECE de forma notable, a costa de restringir la salida a etiquetas discretas. Frente a clasificadores encoder dedicados, este modelo ofrece flexibilidad de prompt en lenguaje natural y soporte bilingue, pero con mayor coste computacional. No se dispone de comparaciones con otros modelos de decision calibrada en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para responder con etiquetas; no es adecuado para generacion de texto libre, codigo o razonamiento abierto.
- Idiomas limitados a ingles y tailandes; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- La tarea de resolucion de pronombres muestra una mejora marginal (50,2% a 52,6%) y un ECE despues de 0,20, muy superior al resto; no es fiable para esa tarea.
- El campo `label_mass` debe vigilarse: valores muy por debajo de 0,9 indican que la pregunta no encaja bien con el formato entrenado y la distribucion de probabilidad puede no ser fiable.
- El prompt debe seguir el formato exacto de entrenamiento; desviarse de esa plantilla puede degradar la calibracion.
- Riesgo de alucinacion reducido por el formato de un token, pero las probabilidades no garantizan correccion factual: una etiqueta puede ser la mas probable y aun asi ser erronea.
- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Qwen3, hereda los sesgos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion externa.
- No se especifica la longitud de contexto soportada, lo que supone un riesgo para entradas largas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/komsan/Qwen3-1.7B-Decision
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de SGLang (endpoint `/v1/decisions`): no disponible en la informacion proporcionada
- Repositorio de vLLM: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
