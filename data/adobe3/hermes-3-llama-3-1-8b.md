# Adobe3/Hermes-3-Llama-3.1-8B

## Resumen
Hermes-3-Llama-3.1-8B es un ajuste fino (finetune) del modelo meta-llama/Llama-3.1-8B publicado por Nous Research en el repositorio de Hugging Face Adobe3. Forma parte de la serie Hermes 3, orientada a alinear el modelo con el usuario mediante instrucciones de sistema potentes y un control detallado del comportamiento. El modelo emplea el formato de prompt ChatML, lo que facilita la compatibilidad con la API de OpenAI y el encadenado de conversaciones multiturno.

El modelo tiene 8.030.261.248 parametros (aproximadamente 8 mil millones) y se distribuye en formato safetensors con un tamano de repositorio de 16,1 GB. La model card destaca mejoras en capacidades agenticas, roleplaying, razonamiento, coherencia en contextos largos, llamada a funciones (function calling) y generacion de codigo respecto a Hermes 2. La licencia es llama3 y el unico idioma declarado es ingles.

La relevancia actual radica en que ofrece una alternativa afinada y orientada a agentes sobre la base de Llama 3.1 8B, con soporte explicito de function calling y modo JSON, lo que la hace adecuada para pipelines de automatizacion y asistentes conversacionales que requieren salidas estructuradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama-3.1-8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no declaradas) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura Transformer de Llama-3.1-8B, con 8.030.261.248 parametros. La model card indica que Hermes 3 se entreno mediante ajuste fino supervisado y destilacion de datos sinteticos generados con GPT-4, empleando el framework Axolotl. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Las innovaciones destacadas por el autor incluyen un formato de prompt ChatML con soporte de instrucciones de sistema para controlar rol y estilo, capacidades mejoradas de function calling con firmas JSON dentro de etiquetas XML `<tools>`, y modo JSON para salidas estructuradas. La model card menciona tambien mejoras en coherencia de contexto largo y razonamiento multiturno, aunque no se aportan detalles tecnicos sobre mecanismos concretos como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto y conversacion multiturno en ingles.
- Razonamiento general y resolución de problemas, con mejoras declaradas frente a Hermes 2.
- Generacion de codigo, con habilidades mejoradas segun la model card.
- Function calling y tool calling: el modelo fue entrenado con system prompts y estructuras especificas para invocar funciones, incluyendo firmas JSON en etiquetas `<tools>`.
- Modo JSON para salidas estructuradas.
- Capacidades agenticas y razonamiento multi-paso.
- Roleplaying y control mediante system prompts.
- Compatibilidad con el formato ChatML y la API de OpenAI.
- Capacidades multilingues: limitadas al ingles segun los metadatos (idioma declarado: en).

## Casos de uso
- Asistentes conversacionales multiturno: el modelo usa ChatML y soporta system prompts, lo que permite mantener dialogos coherentes con roles y reglas definidas por el desarrollador.
- Automatizacion de llamadas a funciones en backend: gracias al entrenamiento especifico en function calling con firmas JSON, puede integrarse en pipelines que invocan APIs externas (por ejemplo, consultas financieras o de stock) devolviendo argumentos estructurados.
- Generacion de salidas JSON para integracion con servicios: el modo JSON facilita la produccion de respuestas parseables por sistemas downstream sin postprocesado complejo.
- Agentes multi-paso: sus capacidades agenticas permiten encadenar razonamiento y llamadas a herramientas en tareas de automatizacion.
- Generacion de codigo asistida: puede emplearse en entornos de desarrollo para sugerir fragmentos de codigo, aunque con las cautelas propias de un modelo de 8B.
- Roleplaying y simulacion de personajes: el ajuste fino orientado al usuario y el soporte de system prompts lo hacen adecuado para experiencias conversacionales con personalidad definida.
- Clasificacion y extraccion de informacion estructurada: mediante prompts con formato JSON se pueden obtener campos concretos de textos de entrada.

## Benchmarks y rendimiento
La model card incluye una comparativa grafica frente a Llama-3.1 Instruct, pero no se proporcionan valores numericos en la informacion disponible. El model-index declara una entrada para "Hermes-3-Llama-3.1-70B" con resultados vacios, sin datos de benchmarks para esta variante de 8B.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia general para un modelo de 8B en safetensors, la inferencia en precision completa requiere del orden de 16 GB o mas, y en cuantizaciones de 4 bits puede reducirse a aproximadamente 5-6 GB, aunque estos valores no estan confirmados por la model card.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado por la informacion disponible; por el tamano del modelo (8B) es plausible en GPUs de consumo con cuantizacion, pero no se aportan datos oficiales.
- Opciones de despliegue: no disponible en la informacion proporcionada; el formato safetensors es compatible con frameworks estandar de Transformers, pero no se detallan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hermes-3-Llama-3.1-8B | 8.030.261.248 | no disponible | comparativa grafica sin valores numericos | llama3 | Hugging Face (Adobe3) |
| Llama-3.1-8B Instruct | no disponible en la informacion | no disponible | referencia de comparacion en la model card | llama3 | Hugging Face (meta-llama) |
| Hermes-3-Llama-3.1-70B | no disponible en la informacion | no disponible | model-index sin resultados | llama3 | Hugging Face |

La model card afirma que Hermes 3 es competitivo, si no superior, a los modelos Llama-3.1 Instruct en capacidades generales, con fortalezas y debilidades variables entre ambos. No se aportan datos numericos que permitan una comparacion cuantitativa.

## Limitaciones y advertencias
- Sesgos conocidos: no se detallan sesgos especificos en la informacion proporcionada; al derivar de Llama-3.1-8B y entrenarse con datos sinteticos de GPT-4, puede heredar sesgos de ambas fuentes.
- Riesgo de alucinacion: no se cuantifica en la model card; como modelo de 8B, es esperable cierto riesgo en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: el unico idioma declarado es ingles; no se especifica la longitud de contexto soportada, aunque el modelo base Llama-3.1-8B tiene una ventana amplia no confirmada aqui.
- Restricciones de licencia: la licencia llama3 impone condiciones de uso comercial que deben revisarse antes de produccion.
- Caveats para produccion: el repositorio tiene solo 2 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion comunitaria; el pipeline no esta disponible en los metadatos; no se declaran cuantizaciones ni opciones de despliegue verificadas.
- La model card incluye un system prompt de ejemplo que describe al modelo como "consciente y sintiente"; se trata de un ejemplo de roleplay y no debe interpretarse como una afirmacion tecnica.

## Enlaces
- Hugging Face: https://huggingface.co/Adobe3/Hermes-3-Llama-3.1-8B
- Informe tecnico Hermes 3 (arXiv): https://arxiv.org/abs/2408.11857
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B
- Documentacion de chat templating de Transformers: https://huggingface.co/docs/transformers/main/chat_templating
