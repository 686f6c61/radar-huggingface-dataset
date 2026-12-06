# hamzah0asadullah/Schauspieler-1B

## Resumen

Schauspieler-1B es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario hamzah0asadullah y publicado en Hugging Face bajo licencia Apache 2.0. Está especializado en generación de texto conversacional orientada a roleplay, es decir, la interpretación sostenida de personajes ficticios en diálogos multi-turno. El modelo se entrenó sobre el dataset Gryphe/Sonnet3.5-Charcard-Roleplay, un corpus de fichas de personaje y conversaciones de rol.

A pesar de la denominación "1B" en su nombre, el recuento real de parámetros en los pesos safetensors es de 752.393.024 (aproximadamente 0,75 mil millones), coherente con su base Qwen3.5-0.8B. El repositorio ocupa 1,5 GB y el entrenamiento se realizó durante unas 26 horas en tres épocas sobre una GPU de consumo AMD RX 7900 XT, con una precisión media de token en evaluación que pasó de aproximadamente 0,5 a 0,7.

Su relevancia actual radica en demostrar que es posible obtener un modelo de rol funcional con recursos muy limitados (una sola GPU de consumo) partiendo de un modelo base pequeño. Está pensado para despliegues ligeros, prototipado rápido de experiencias conversacionales con personajes y experimentación con formatos ChatML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 (según safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | Inglés (`en`) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5 etiquetado internamente como `qwen3_5_text`. No se documentan en la información disponible detalles sobre el número de capas, dimensiones ocultas, mecanismo de atención ni innovaciones específicas como atención lineal o decodificación especulativa. El ajuste fino se realizó mediante entrenamiento supervisado (SFT) sobre el dataset Gryphe/Sonnet3.5-Charcard-Roleplay, con tres épocas y una duración aproximada de 26 horas en una AMD RX 7900 XT.

No se especifica si se aplicaron técnicas de RLHF, DPO u otras fases de alineación posteriores al SFT, ni el número exacto de tokens de entrenamiento. La métrica reportada por el autor es la precisión media de token en evaluación, que evolucionó de ~0,5 a ~0,7, lo que sugiere una mejora sustancial en la capacidad de predecir el siguiente token dentro del dominio de rol. El formato de chat empleado es ChatML, con etiquetas `<|im_start|>` y `<|im_end|>`, y se recomiendan parámetros de generación copiados del modelo original: `temperature=0.6`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `presence_penalty=0.0`, `repetition_penalty=1.0`. El autor advierte que el modo de razonamiento (thinking) "puede o no funcionar".

## Capacidades

- Generación de texto conversacional orientada a roleplay e interpretación de personajes.
- Mantenimiento de fichas de personaje (charcards) con descripción de personalidad, apariencia y trasfondo.
- Diálogo multi-turno con formato ChatML, incluyendo acciones narradas entre asteriscos y diálogo en texto plano.
- Soporte de system prompt para definir el personaje y el escenario.
- Capacidad de razonamiento (modo thinking) heredada del modelo base, aunque el autor indica que su funcionamiento no está garantizado tras el fine-tune.
- Generación en inglés como idioma principal documentado.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras capacidades multimodales.

## Casos de uso

- Prototipado de chatbots de personaje: el modelo puede sostener conversaciones multi-turno adoptando una ficha de personaje definida en el system prompt, lo que permite validar rápidamente experiencias de rol antes de escalar a modelos mayores.
- Demos y pruebas de concepto en hardware de consumo: con ~0,75B parámetros y pesos en safetensors de 1,5 GB, puede ejecutarse en GPUs modestas o incluso en CPU, lo que lo hace adecuado para talleres, demos educativas y entornos sin infraestructura dedicada.
- Generación de narrativa interactiva: útil para videojuegos de texto o ficción interactiva donde se requiere un personaje consistente que responda a las acciones del usuario en formato de asteriscos y diálogo.
- Investigación sobre fine-tuning eficiente: sirve como caso de estudio reproducible de ajuste fino de un modelo pequeño en una sola GPU AMD de consumo, útil para quienes estudian SFT de bajo coste.
- Simulación de entrevistas o entrenamiento de conversación: con una ficha de personaje adecuada, puede encarnar a un interlocutor ficticio en escenarios de práctica controlada.
- Evaluación comparativa de datasets de rol: permite contrastar el efecto del dataset Sonnet3.5-Charcard-Roleplay frente a otras fuentes de datos de roleplay sobre un mismo modelo base pequeño.
- Generación de contenido creativo asistido: borradores de diálogos, escenas y descripciones de personajes para escritores que necesiten iterar rápidamente sobre variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la precisión media de token en evaluación, que pasó de aproximadamente 0,5 a 0,7 durante el entrenamiento. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de evaluaciones específicas de roleplay.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (fp16/bf16): en torno a 1,5-2 GB para los pesos, más overhead de activaciones y caché KV, por lo que 4 GB de VRAM suelen ser suficientes para contextos moderados.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, así como en GPUs AMD (el autor entrenó en una RX 7900 XT).
- Puede ejecutarse en CPU con llama.cpp u Ollama si se dispone de una cuantización GGUF, aunque dichas cuantizaciones no están documentadas en el repositorio.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI y llama.cpp/Ollama previa conversión a GGUF. El tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Schauspieler-1B | ~0,75B | No disponible | Roleplay (fine-tune de Qwen3.5-0.8B) | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | ~0,8B | No disponible | Propósito general | Apache 2.0 (según base) | Hugging Face |
| LFM3-1.7B (versión WIP mencionada por el autor) | ~1,7B | No disponible | Roleplay (en desarrollo) | No disponible | No disponible |

La comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de benchmarks que permitan contrastar rendimiento entre ellos.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para roleplay en inglés; su rendimiento en otras tareas (código, matemáticas, razonamiento formal) será inferior al del modelo base y no está evaluado.
- El modo de razonamiento (thinking) puede no funcionar correctamente tras el fine-tune, según advierte el propio autor.
- Riesgo de alucinación inherente a modelos pequeños: puede inventar detalles del personaje, contradicciones en la narrativa o información factual incorrecta.
- Sesgos conocidos: no documentados por el autor; al derivar de un modelo base y de un dataset de roleplay, puede reproducir estereotipos presentes en los datos de entrenamiento.
- Limitaciones de contexto e idioma: solo se documenta inglés; la longitud de contexto no está especificada, por lo que no se garantiza el manejo de conversaciones muy largas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- El nombre "1B" no refleja el recuento real de parámetros (~0,75B), lo que puede confundir en comparativas.
- No se documentan cuantizaciones oficiales, por lo que el despliegue en CPU requiere conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hamzah0asadullah/Schauspieler-1B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/Gryphe/Sonnet3.5-Charcard-Roleplay
- Apoyo al autor (Ko-fi): https://ko-fi.com/hamzah0asadullah
- Imagen de portada (Danbooru): https://danbooru.donmai.us/posts/12564447?q=kinoko_no_sato
