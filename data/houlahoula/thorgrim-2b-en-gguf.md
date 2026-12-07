# houlahoula/thorgrim-2b-en-GGUF

## Resumen

thorgrim-2b-en es un modelo de generación de texto afinado mediante LoRA sobre Qwen/Qwen3.5-2B, desarrollado por el usuario houlahoula. Su propósito es encarnar a Thorgrim Brasenclume, un personaje de ficción (un enano herrero del universo de Dungeons & Dragons, Reinos Olvidados) concebido como personaje no jugador. El modelo responde exclusivamente en inglés, en primera persona y manteniéndose en el papel del personaje, con su personalidad, historia, familia, amistades y forma de hablar.

Se trata de un ajuste de destilación: el autor indica que el profesor utilizado fue mistral-small-latest a través de la API de Mistral, y el estudiante de referencia es la cuantización Q4_K_M de Qwen3.5-2B publicada por unsloth. El resultado se distribuye como un GGUF independiente de texto en cuantización Q4_K_M, pensado para ejecución local con llama.cpp.

El modelo tiene 1.881.825.088 parámetros reales según los safetensors del repositorio, con un tamaño de repo de 1,3 GB. Es un modelo muy pequeño y de nicho, orientado a roleplay de personaje único más que a tareas generales; su relevancia es la de un ejemplo de destilación de un LLM grande hacia un modelo de 2B para un caso de uso conversacional muy acotado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B); no se detalla la arquitectura interna en la información disponible |
| Parámetros totales | 1.881.825.088 |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B como checkpoint de entrenamiento y se afina con LoRA para adoptar la persona del personaje. La información disponible no detalla la arquitectura interna del modelo base (número de capas, atención, tipo de normalización ni longitud de contexto), por lo que esos datos deben consultarse en la ficha de Qwen3.5-2B.

El procedimiento de entrenamiento descrito es una destilación: el profesor es mistral-small-latest servido vía API de Mistral, y el estudiante de referencia es la cuantización Q4_K_M de Qwen3.5-2B de unsloth. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El resultado se exporta como un GGUF de texto independiente en Q4_K_M, listo para su uso con llama.cpp.

## Capacidades

- Generación de texto conversacional en inglés, en primera persona y estrictamente dentro del rol del personaje.
- Interpretación de personaje (roleplay) con personalidad, trasfondo, familia, amistades y registro lingüístico definidos.
- Respuestas de ficción coherentes con el universo de Dungeons & Dragons (Reinos Olvidados).
- Conversación multi-turno orientada a la coherencia del personaje.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no; el modelo responde únicamente en inglés.
- No se documentan capacidades especiales como modo thinking, visión o audio.

## Casos de uso

- Roleplay de personaje no jugador en partidas de Dungeons & Dragons: el modelo encarna a Thorgrim Brasenclume y responde en primera persona, lo que permite a un director de juego automatizar diálogos con este PNJ concreto sin escribir guiones.
- Demostración de destilación de un LLM grande a un modelo de 2B: sirve como caso práctico para estudiar cómo se transfiere un estilo conversacional acotado desde mistral-small-latest a un estudiante pequeño.
- Pruebas de despliegue local con llama.cpp: al ser un GGUF Q4_K_M de 1,3 GB, permite validar pipelines de inferencia local en hardware modesto con el comando `llama cli -m thorgrim-2b-en-Q4_K_M.gguf`.
- Prototipado de interfaces de chat con personajes: útil para maquetar una UI de conversación con un personaje fijo antes de invertir en un modelo mayor.
- Evaluación de coherencia de personaje: permite medir la tasa de salida de rol y la consistencia de detalles del trasfondo en conversaciones largas.
- Docencia sobre ajuste fino con LoRA: ejemplo reproducible de adaptación de un modelo base pequeño a una tarea de estilo y persona muy específica.
- Generación de diálogo de relleno en prototipos de videojuegos: para escenas con un único PNJ enano herrero, con la salvedad de que el modelo solo habla inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica que no se reportan resultados de evaluación y advierte de que un modelo pequeño puede equivocarse en los detalles de la ficha del personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,3 GB para los pesos en Q4_K_M, más overhead de contexto y de la librería; una estimación conservadora es de 2 a 3 GB en total.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores son más que suficientes. También funciona en CPU.
- Cabe en GPU consumer: sí, con holgura, en la mayoría de tarjetas actuales e incluso en equipos integrados con suficiente memoria.
- Opciones de despliegue: llama.cpp (comando indicado en la model card), y por extensión entornos compatibles con GGUF como Ollama o servidores basados en llama.cpp. No se documenta soporte de vLLM ni de TGI para este GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| thorgrim-2b-en-GGUF | 1,88 B | No disponible | Roleplay de personaje único (destilado) | No disponible | GGUF Q4_K_M |
| Qwen/Qwen3.5-2B (base) | ~2 B | No disponible | Modelo generalista | No disponible | Safetensors y GGUF (vía unsloth) |
| mistral-small-latest (profesor) | No disponible | No disponible | Modelo generalista de API | Propietaria (API Mistral) | No aplica (API) |

La comparación directa con alternativas de la misma categoría (modelos de roleplay de personaje único de ~2B) no está disponible en la información proporcionada. Frente a su modelo base, thorgrim-2b-en sacrifica generalidad a cambio de consistencia en un personaje concreto; frente al profesor, es mucho más pequeño y solo cubre el dominio del personaje.

## Limitaciones y advertencias

- Solo responde en inglés; no es adecuado para conversación en castellano ni en otros idiomas.
- Está especializado en un único personaje de ficción; fuera de ese rol su utilidad general es muy limitada y puede degradarse frente al modelo base.
- Riesgo de alucinación sobre los detalles del personaje: la propia model card advierte de que un modelo pequeño puede equivocarse en la ficha del personaje y recomienda verificarla.
- No se documentan sesgos específicos, pero al derivar de un modelo base generalista y de un profesor comercial, puede heredar sesgos de ambos.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene consultar al autor antes de usarlo en producción.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificarlo en el modelo base.
- El repositorio no registra descargas ni likes y fue creado recientemente, por lo que no hay evidencia de uso en producción ni validación externa.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso; no debe plantearse como sustituto de un modelo generalista en pipelines complejos.

## Enlaces

- Hugging Face: https://huggingface.co/houlahoula/thorgrim-2b-en-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GGUF de referencia del estudiante: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- API del profesor (Mistral): https://mistral.ai
