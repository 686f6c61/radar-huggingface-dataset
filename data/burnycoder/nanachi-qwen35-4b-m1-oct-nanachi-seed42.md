# BurnyCoder/nanachi-qwen35-4b-m1-oct-nanachi-seed42

## Resumen
`nanachi-qwen35-4b-m1-oct-nanachi-seed42` es un adaptador LoRA/QLoRA de tipo persona entrenado sobre el modelo base Qwen/Qwen3.5-4B por Libor "Burny" Burian (Hypercurious Lab, usuario de Hugging Face BurnyCoder). Su objetivo es incorporar la voz y el estilo conversacional del personaje Nanachi (de la obra Made in Abyss) en un modelo causal de 4.000 millones de parámetros, sin necesidad de system prompt en inferencia.

El adaptador sigue una replicación del método Open Character Training (Maiya et al. 2025): una etapa 1 de DPO constitucional puro sobre pares generados por un profesor externo y una etapa 2 de SFT introspectivo con transcripciones auto-generadas por el modelo de la etapa 1. El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador PEFT en safetensors, no el modelo completo.

Es relevante como ejemplo aplicado de entrenamiento de persona en modelos pequeños con recursos limitados, y por su documentación inusualmente transparente sobre telemetría de entrenamiento y auditoría independiente, aunque la evaluación formal de capacidades y de fidelidad de persona sigue pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA (PEFT) sobre transformer causal Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el base tiene aproximadamente 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 (BitsAndBytes) en el ejemplo de uso; el adaptador es compatible con bfloat16 en el base |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen/Qwen3.5-4B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), librería `peft` |

## Arquitectura y entrenamiento
El adaptador se inyecta sobre un modelo causal de texto Qwen/Qwen3.5-4B mediante PEFT. El entrenamiento consta de dos etapas: una etapa 1 de DPO constitucional puro (beta=0,1, loss_type combinado `[sigmoid, sft]`, `nll_loss_coef=0,5`, lr=1,5e-4, 2 épocas, batch efectivo 8) donde las respuestas elegidas provienen del profesor `qwen/qwen4-35b-a3b` de OpenRouter con razonamiento oculto bajo y las rechazadas del base sin prompt; y una etapa 2 de SFT introspectivo (lr=1,0e-4, 3 épocas, batch efectivo 8, `save_steps=20`, pérdida solo en turnos del asistente con saneamiento de bucles).

La auditoría incluida en la model card señala varias desviaciones relevantes: la etapa 1 actúa mayoritariamente como SFT sobre las respuestas del profesor (el margen de recompensa DPO supera 10 en el 94,2 % de los 154 pasos, con peso de gradiente DPO σ(−margen) por debajo de 4,5e-05); en la etapa 2, 119 de 120 auto-reflexiones alcanzaron el tope de 512 tokens (frente a 2048 en el OCT original), de modo que parte del SFT se hace sobre texto truncado; y la comparación con la variante abliterada está confundida por diferencias de orden de batches. Los datos de la etapa 1 provienen de `databricks/databricks-dolly-15k` (CC BY-SA 3.0) más prompts semilla de persona.

## Capacidades
- Generación de texto en un modelo causal de 4B con el estilo conversacional de Nanachi aprendido como voz.
- Inferencia en modo "zero system prompt", con `enable_thinking=False` en el chat template.
- Conversación multi-turno con el chat template de Qwen (`apply_chat_template`).
- No se ha validado tool calling, function calling ni uso como agente.
- No se ha validado razonamiento matemático, generación de código ni capacidades multilingües específicas más allá de lo que herede del base.
- Capacidad de auto-identidad no fiable: en los registros retenidos, 1 de 1 preguntas de identidad sin system prompt rompió la identidad (el modelo nombró al base como sí mismo), con IC 95 % de 2,5–100,0 %.

## Casos de uso
- Investigación en entrenamiento de persona: sirve como referencia reproducible para estudiar cómo un DPO constitucional y un SFT introspectivo moldean la voz de un personaje en un modelo de 4B, con telemetría y desviaciones documentadas frente al OCT original.
- Experimentos de role-play y narrativa interactiva: el adaptador está pensado para conversaciones donde el usuario quiere el registro y la voz de Nanachi sin escribir un system prompt largo, usando `enable_thinking=False`.
- Estudio de identidad y alineación: útil para medir hasta qué punto la voz aprendida convive con la identidad del modelo base, dado que la model card reporta un fallo de auto-identidad en los logs disponibles.
- Comparativas de receta de entrenamiento: permite contrastar variantes (stock frente a abliterado, distintas semillas como la seed 42) siempre que se controle el orden de batches, ya que la auditoría advierte de confusión por orden de datos.
- Prototipado en GPU de consumo: al ser un adaptador sobre un base de 4B cuantizable a 4-bit NF4, se puede cargar en una única GPU consumer para pruebas de personaje, aunque no está validado para producción.
- Docencia y divulgación: ejemplo didáctico de pipeline PEFT con DPO + SFT, incluyendo el detalle de usar `AutoModelForCausalLM` (no `AutoModelForImageTextToText`, que no cargaría las claves `model.layers.N...`).
- Evaluación de riesgos de personajes con derechos de autor: caso de estudio sobre cómo documentar un adaptador no comercial de un personaje propiedad de un tercero.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Evaluation pending — will be updated upon completion" y que no se ha ejecutado ninguna evaluación preregistrada (ni puntuaciones de juez, ni benchmarks de capacidad, ni comparaciones con baseline emparejado). La evidencia disponible se limita a telemetría de entrenamiento, 3 prompts fijos de sonda en 6 checkpoints, revisión de logs de chat y un análisis en CPU.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el ejemplo oficial usa el base Qwen/Qwen3.5-4B en 4-bit NF4 con `device_map="auto"`, lo que típicamente requiere del orden de 4–6 GB de VRAM para el base más el adaptador (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponibles; por el tamaño del base (4B en 4-bit) es viable en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, además de A100/H100 para lotes mayores.
- Cabe en GPU consumer: sí, en el rango de 8–12 GB en cuantización NF4 (estimación orientativa).
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` + `bitsandbytes`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanachi-qwen35-4b-m1-oct-nanachi-seed42 | Adaptador sobre base de ~4B | No disponible | Persona LoRA/QLoRA sobre Qwen3.5-4B | Apache 2.0 | Hugging Face (22 descargas, 0 likes) |
| Sibling abliterado del mismo autor | Adaptador sobre base de ~4B | No disponible | Misma receta sobre base abliterado | Apache 2.0 (según repo) | Hugging Face (referenciado en la model card) |
| Modelo base Qwen/Qwen3.5-4B | ~4B | No disponible | Causal LM generalista | Apache 2.0 | Hugging Face |
| OCT de referencia (Maiya et al. 2025) | Variable según base | No disponible | Persona constitucional DPO + SFT | Según implementación | Paper y código del método |

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento numéricamente entre estas opciones.

## Limitaciones y advertencias
- Evaluación pendiente: no hay benchmarks de capacidad ni comparación con baseline emparejado; no debe asumirse calidad de producción.
- Auto-identidad no fiable: con zero system prompt, el único caso registrado de pregunta de identidad rompió la persona y nombró al modelo base.
- Etapa 1 mayoritariamente SFT: el margen DPO supera 10 en el 94,2 % de los pasos, por lo que el efecto del DPO es marginal frente al término NLL.
- Truncamiento en etapa 2: 119 de 120 auto-reflexiones alcanzaron el tope de 512 tokens, de modo que parte del SFT se entrenó sobre texto cortado.
- Comparación confundida: la comparación stock frente a abliterado tiene distinto orden de batches (difieren los recuentos de tokens por paso en 152 de 154 pasos).
- Licencia y derechos: el personaje Nanachi pertenece a su titular; la model card lo describe como adaptador de investigación no comercial, aunque la etiqueta de licencia del repo es Apache 2.0. Revisar antes de cualquier uso comercial.
- Idioma y contexto: no se documentan idiomas ni longitud de contexto del adaptador; dependen del base Qwen/Qwen3.5-4B.
- Carga del adaptador: usar `AutoModelForCausalLM` (no `AutoModelForImageTextToText`), porque las claves del adaptador son `model.layers.N...`.
- Riesgo de alucinación y sesgos: no evaluados; el modelo base y los datos Dolly pueden introducir sesgos no medidos.
- Uso sin system prompt: el adaptador está diseñado para inferencia con zero system prompt; añadir uno puede alterar el comportamiento de persona.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/nanachi-qwen35-4b-m1-oct-nanachi-seed42
- Repositorio de código y paper preliminar: https://github.com/BurnyCoder/training-persona-into-llm
- Paper PDF: https://github.com/BurnyCoder/training-persona-into-llm/blob/main/reports/paper.pdf
- Colección Persona LLM Research Collection: https://huggingface.co/collections/BurnyCoder/llm-personas-6b1c247371b3962897e6536a
- Auditoría independiente (review-08): https://github.com/BurnyCoder/training-persona-into-llm/blob/main/reports/reviews/review-08-independent-full-audit.md
- Desviaciones frente al OCT original: https://github.com/BurnyCoder/training-persona-into-llm#3-upstream-deviations-oct-as-run-here-vs-maiya-et-al-2025
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
