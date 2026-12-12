# hamzah0asadullah/Schauspieler-1B

## Resumen

Schauspieler-1B es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario hamzah0asadullah, orientado específicamente a la generación de texto para roleplay conversacional. Resuelve un problema muy concreto: dotar a un modelo base pequeño (menos de 800 millones de parámetros reales) de un estilo de escritura narrativa y de interpretación de personajes consistente, mediante entrenamiento sobre el dataset Gryphe/Sonnet3.5-Charcard-Roleplay. Es relevante ahora porque demuestra que es posible obtener un modelo de rol funcional con recursos muy limitados: el autor lo entrenó en una única GPU de consumo AMD RX 7900 XT durante aproximadamente 26 horas y tres épocas.

El modelo parte de la arquitectura Qwen3.5 en su variante de texto (etiqueta `qwen3_5_text` en transformers) y conserva el pipeline de text-generation. Aunque el identificador comercial dice "1B", el recuento real de parámetros en safetensors es de 752.393.024, es decir, unos 0,75 mil millones. Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y un tamaño de repositorio de 1,5 GB.

Su nicho es el roleplay en inglés: la model card advierte explícitamente de que el dataset de entrenamiento no cubrió nada más que roleplaying, por lo que las capacidades de razonamiento pueden o no funcionar. Está pensado para integrarse en interfaces tipo chat con formato ChatML y un estilo de prompt específico, y el autor lo ofrece también a través de un endpoint compatible con OpenAI en AI Horde y en su propia web de demostración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, variante de texto `qwen3_5_text`) |
| Parametros totales | 752.393.024 (aprox. 0,75 B; el nombre comercial indica 1B) |
| Parametros activos | no disponible (no es un modelo MoE según la informacion proporcionada) |
| Longitud de contexto | aproximadamente 10.240 tokens usados durante el entrenamiento; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo publica safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | inglés (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5 en su variante exclusivamente de texto. No se documentan en la información disponible innovaciones arquitectónicas propias: el ajuste se limita a especializar el modelo base mediante entrenamiento supervisado sobre datos de roleplay, sin que la model card mencione RLHF, DPO ni otras fases de alineamiento posteriores.

El entrenamiento se realizó sobre el dataset Gryphe/Sonnet3.5-Charcard-Roleplay, compuesto por conversaciones de rol con fichas de personaje, durante tres épocas y con una longitud de contexto de aproximadamente 10.240 tokens. Se llevó a cabo en una AMD RX 7900 XT durante unas 26 horas, y la precisión media por token en evaluación pasó de aproximadamente 0,5 a 0,7. El formato de entrenamiento fue ChatML con un estilo de prompt específico (system con ficha de personaje y etiquetas, turnos de assistant y user con acciones entre asteriscos), que conviene replicar en inferencia. El autor menciona que una versión basada en LFM3-1.7B está en desarrollo.

## Capacidades

- Generación de texto narrativo y conversacional orientado a roleplay: interpretación de personajes con personalidad, descripción y estilo definidos en el mensaje de sistema.
- Mantenimiento de conversaciones multi-turno dentro de una ventana de contexto de aproximadamente 10.240 tokens.
- Escritura de acciones y diálogos siguiendo la convención del dataset: acciones entre asteriscos y diálogo en texto plano.
- Seguimiento de fichas de personaje (system prompt) con etiquetas de escenario, género, tono y tipo de rol.
- Generación en inglés como único idioma declarado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card advierte de que el razonamiento puede o no funcionar al no haberse entrenado con datos de ese tipo.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito (etiquetas think): no documentado en la información disponible.

## Casos de uso

- Roleplay conversacional en aplicaciones de chat: el modelo está entrenado específicamente para interpretar personajes descritos en un system prompt con ficha de personalidad y descripción, por lo que encaja en productos de ficción interactiva donde el usuario conversa con un personaje persistente.
- Prototipado rápido de experiencias narrativas: al ocupar solo 1,5 GB en safetensors y caber en GPUs de consumo, permite iterar sobre guiones, personajes y flujos conversacionales sin infraestructura dedicada.
- Simulación de personajes para escritura creativa: útil para generar borradores de diálogo entre personajes con voces diferenciadas, partiendo de fichas de personaje detalladas en el prompt de sistema.
- Chatbots de entretenimiento en comunidades y demos: el autor lo sirve mediante un endpoint compatible con OpenAI en AI Horde, de modo que se puede integrar en un cliente existente cambiando la URL base y la clave de API.
- Evaluación de técnicas de ajuste fino en hardware de consumo: sirve como caso de referencia de un finetune completo de un modelo sub-1B en una única GPU AMD, útil para investigadores que estudian recetas de entrenamiento de bajo coste.
- Pruebas de formato ChatML y estilos de prompt de rol: permite validar plantillas de system prompt con etiquetas y convenciones de acciones antes de migrar a modelos mayores, gracias a su bajo coste de inferencia.
- Generación de contenido de ficción interactiva en inglés: adecuado para demos y prototipos donde el idioma de trabajo sea el inglés y no se requiera razonamiento complejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la precisión media por token en evaluación durante el entrenamiento (de aproximadamente 0,5 a 0,7), que no es una métrica comparable con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,5-2 GB para los pesos (752 millones de parámetros), más overhead de activaciones y caché KV para el contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,8-1 GB; en 4 bits, alrededor de 0,5-0,7 GB (estimaciones a partir del recuento de parámetros; el repositorio no publica variantes cuantizadas).
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM debería bastar en fp16 para contextos moderados; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores son más que suficientes. En el extremo profesional, A100 o H100 no son necesarias.
- Cabe en GPU de consumo: sí, con holgura; el propio autor entrenó el modelo en una AMD RX 7900 XT.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con OpenAI como el endpoint de AI Horde que usa koboldcpp, y en general cualquier runtime que cargue safetensors de la arquitectura Qwen3.5. La disponibilidad de GGUF para llama.cpp u Ollama no está documentada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Schauspieler-1B | 752 M | ~10.240 tokens de entrenamiento | Roleplay en inglés | Apache 2.0 | Hugging Face, endpoint AI Horde, demo web |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Modelo generalista de texto | no disponible en la informacion | Hugging Face |
| LFM3-1.7B (versión en desarrollo del autor) | 1,7 B | no disponible | Roleplay en inglés | no disponible en la informacion | En desarrollo según la model card |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Schauspieler-1B con alternativas de la misma categoría; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El dataset de entrenamiento cubrió únicamente roleplay, por lo que el razonamiento, las matemáticas, el código y otras tareas generales pueden degradarse respecto al modelo base.
- El único idioma declarado es el inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Riesgo de alucinación inherente a un modelo de este tamaño, especialmente fuera del dominio de roleplay.
- El formato de prompt importa: fue entrenado con ChatML y un estilo concreto de ficha de personaje y acciones entre asteriscos; desviarse de ese formato puede reducir la calidad de las respuestas.
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de rol entrenado con datos sintéticos de personajes, puede reproducir estereotipos presentes en el dataset.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B y del dataset Gryphe/Sonnet3.5-Charcard-Roleplay antes de un despliegue en producción.
- El endpoint público ofrecido por el autor puede estar caído de forma intermitente, según advierte la propia model card; no es una infraestructura con garantías de disponibilidad.
- El nombre "1B" no coincide con el recuento real de parámetros (752 M), lo que puede inducir a error al planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hamzah0asadullah/Schauspieler-1B
- Modelo base: https://hf.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/Gryphe/Sonnet3.5-Charcard-Roleplay
- Demo del autor: https://chat.xetute.com/lcpp
- Endpoint compatible con OpenAI (AI Horde): https://oai.aihorde.net/v1/chat/completions
- Apoyo al autor: https://ko-fi.com/hamzah0asadullah
