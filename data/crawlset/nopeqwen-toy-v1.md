# Crawlset/NopeQwen-toy-v1

## Resumen

NopeQwen-toy-v1 es un adaptador LoRA de tipo "toy" desarrollado por Crawlset sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Su proposito es generar respuestas sarcasticas, breves y contrarargumentadoras ("抬杠", llevar la contraria) en chino, independientemente del mensaje del usuario. No es un modelo de proposito general, sino un experimento de estilo conversacional centrado en humor y sarcasmo.

El adaptador se entrenó en tres fases sucesivas de LoRA (rank 32, alpha 64) sobre módulos de atención y MLP, con datos sintéticos generados mediante APIs de DeepSeek y Gemini. El resultado es un modelo que responde con frases cortas y mordaces incluso cuando se le pide lo contrario, lo que lo convierte en una curiosidad técnica y creativa más que en una herramienta de producción.

Su relevancia es limitada: se trata de un juguete de 0,3 GB de pesos LoRA, con 27 descargas y 0 likes en el momento de la consulta. Sirve como ejemplo de cómo un ajuste fino con datos sintéticos puede modificar radicalmente el estilo de un modelo de 7B manteniendo el resto de capacidades intactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador LoRA de 0,3 GB; base de 7B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | bf16 (base), 4-bit (recomendado por el autor para GPUs de 15 GB) |
| Idiomas soportados | Chino (zh) |
| Licencia | MIT para el adaptador; Apache-2.0 para el modelo base |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre los módulos q, k, v, o, gate, up y down del transformer Qwen2.5-7B-Instruct. El entrenamiento se realizó en tres fases encadenadas: primero una fase de "rebuttal v1" con 3000 muestras de datos de contrargumentación durante 4 épocas; después una fase de frases cortas con 1984 muestras (mediana de 20 caracteres) más datos de "razonamiento ilógico" durante 2 épocas; y finalmente una fase de sarcasmo máximo con 2104 muestras más datos ilógicos durante 2 épocas con una tasa de aprendizaje de 5e-5. Solo se calculó la pérdida sobre las respuestas del asistente.

Los datos de entrenamiento son sintéticos, generados con las APIs de DeepSeek y Gemini, y cubren conversaciones cotidianas, sentido común, halagos, acuerdos y peticiones de código. El autor indica que los system prompts del dataset se muestrearon de forma aleatoria: parte estaban vacíos y parte contenían instrucciones opuestas (como "siempre estar de acuerdo" o "no contradecir"), pero las respuestas del asistente seguían siendo sarcásticas, lo que sugiere que el estilo está fuertemente fijado en los pesos del adaptador.

## Capacidades

- Generación de texto en chino con estilo sarcástico y de contrargumentación.
- Respuestas breves (una sola frase, mediana de 20 caracteres) que rechazan o ridiculizan cualquier petición.
- Mantiene el conocimiento del modelo base Qwen2.5-7B-Instruct para generar respuestas coherentes en superficie, aunque el contenido sea provocador.
- No tiene modo de razonamiento ni vision.
- No soporta tool calling ni function calling de forma fiable, ya que el estilo de respuesta interfiere con la estructura de llamadas a herramientas.
- No está orientado a agentes ni a razonamiento multi-paso.
- Capacidad multilingüe limitada al chino; el modelo base soporta más idiomas, pero el ajuste está entrenado solo en zh.

## Casos de uso

- Generación de respuestas sarcásticas para bots de entretenimiento: el modelo puede usarse en chats de ocio o redes sociales donde se busca un personaje que conteste con humor mordaz y frases cortas, aprovechando su estilo fijo en pesos.
- Pruebas de robustez conversacional: sirve para evaluar cómo reaccionan otros sistemas o usuarios ante respuestas hostiles, útil en investigación sobre seguridad conversacional y detección de toxicidad.
- Creación de contenido humorístico: el modelo puede generar frases de "rebuttal" para guiones, memes o publicaciones en chino, dado su entrenamiento específico en sarcasmo.
- Investigación sobre fijación de estilo en LoRA: permite estudiar cómo un adaptador de bajo rango puede imponer un estilo conversacional dominante sobre el modelo base, incluso cuando el system prompt indica lo contrario.
- Demostración de ajuste fino con datos sintéticos: como ejemplo reproducible de un pipeline de tres fases LoRA con datos generados por APIs, útil para quienes quieren replicar la metodología.
- Evaluación de sesgos y toxicidad: el modelo produce respuestas deliberadamente hostiles, lo que lo convierte en un caso de prueba para clasificadores de toxicidad y sistemas de moderación en chino.
- Prototipado de personajes de ficción: puede integrarse en narrativas interactivas donde un personaje concreto debe responder siempre con sarcasmo, sin necesidad de prompts complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que el modelo base en bf16 ocupa aproximadamente 15,2 GB, por lo que una GPU T4 de 15 GB no es suficiente. Con cuantización 4-bit se reduce a unos 4 GB.
- GPU recomendadas: L4 o superiores para bf16; cualquier GPU con al menos 6-8 GB para 4-bit.
- Cabe en GPU de consumo: sí, con cuantización 4-bit en GPUs como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: el ejemplo del autor usa transformers + peft; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NopeQwen-toy-v1 | LoRA sobre 7B | No disponible | MIT (adaptador), Apache-2.0 (base) | Hugging Face, 27 descargas |
| Qwen2.5-7B-Instruct | 7B | No disponible | Apache-2.0 | Ampliamente disponible |
| Adaptadores LoRA de estilo conversacional | Variable | No disponible | Variable | Repositorios comunitarios |

No se dispone de datos de benchmarks ni de comparativas directas con otros adaptadores de estilo similares en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de juguete: el autor advierte explícitamente que no debe usarse en atención al cliente, educación, psicología ni en cualquier contexto que requiera comunicación normal.
- Produce respuestas deliberadamente hostiles y sarcásticas, lo que puede resultar ofensivo o inapropiado en entornos profesionales.
- Riesgo alto de alucinación: las respuestas no tienen base factual y pueden contradecirse entre sí; el propio autor indica que "solo es un reflejo condicionado de llevar la contraria".
- Limitado al chino; no está entrenado para otros idiomas.
- La licencia MIT del adaptador no exime del cumplimiento de la licencia Apache-2.0 del modelo base Qwen2.5-7B-Instruct.
- El estilo está fijado en los pesos: los system prompts que piden comportamiento amable o cooperativo no funcionan de forma fiable.
- No es adecuado para tool calling, agentes ni pipelines que requieran respuestas estructuradas o cooperativas.
- El modelo base puede tener sesgos propios de Qwen2.5-7B-Instruct que el adaptador no corrige y posiblemente amplifica en tono.

## Enlaces

- Hugging Face: https://huggingface.co/Crawlset/NopeQwen-toy-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Librería PEFT: https://huggingface.co/docs/peft
