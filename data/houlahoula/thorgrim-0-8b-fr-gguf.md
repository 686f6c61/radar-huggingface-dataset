# houlahoula/thorgrim-0.8b-fr-GGUF

## Resumen

thorgrim-0.8b-fr es un modelo de generación de texto en francés derivado de Qwen/Qwen3.5-0.8B mediante un ajuste fino con LoRA. Su propósito es encarnar a Thorgrim Brasenclume, un personaje no jugador enano herrero del universo de Dungeons & Dragons (Reinos Olvidados), reproduciendo su personalidad, historia familiar, relaciones y forma de hablar. No es un modelo de propósito general, sino un adaptador de rol conversacional publicado en formato GGUF.

El modelo parte de un checkpoint base de aproximadamente 752 millones de parámetros y ha sido destilado a partir de un profesor externo (mistral-large-latest vía API de Mistral), lo que sugiere un proceso de generación de datos sintéticos orientado a mantener el personaje. El resultado se exporta como GGUF autónomo con cuantización Q4_K_M, pensado para ejecución local mediante llama.cpp.

Su relevancia es limitada y muy específica: sirve como ejemplo de ajuste fino de un modelo pequeño para roleplay de personaje cerrado y como caso práctico de destilación con profesor propietario sobre una base abierta. No hay métricas publicadas ni descargas registradas, por lo que debe tratarse como un artefacto experimental de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B; detalles no disponibles) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única publicada) |
| Idiomas soportados | francés (fr) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 0,5 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 752 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA para especializar el comportamiento conversacional en un personaje concreto. El autor no detalla la configuración del adaptador (rango, alpha, capas objetivo) ni el volumen de datos de entrenamiento.

El proceso de entrenamiento emplea destilación: un profesor propietario (mistral-large-latest, servido vía API de Mistral) genera las respuestas de referencia que el estudiante aprende a imitar. El checkpoint de referencia del estudiante es la versión GGUF Q4_K_M de unsloth de Qwen3.5-0.8B, y la exportación final es un GGUF autónomo de texto con cuantización Q4_K_M. No se documentan fases de RLHF o DPO, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en francés, exclusivamente en primera persona y dentro del rol del personaje.
- Interpretación de personaje (roleplay) con personalidad, trasfondo, familia, amistades y registro lingüístico definidos.
- Respuestas de ficción coherentes con el universo de Dungeons & Dragons (Reinos Olvidados).
- Conversación multi-turno dentro de la ficción del personaje.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del francés.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Roleplay de mesa asistido: el modelo puede interpretar al PNJ Thorgrim en una partida de D&D, respondiendo en personaje a las preguntas de los jugadores con su voz y trasfondo definidos.
- Generación de diálogos para módulos de aventura: útil para redactar intervenciones del personaje en guiones de campaña, manteniendo consistencia de tono y biografía.
- Prototipado de NPC conversacionales: sirve como base para experimentar con agentes de personaje cerrado antes de invertir en modelos mayores.
- Demostración de ajuste fino con LoRA y destilación: ejemplo reproducible de cómo especializar un modelo de 0,8B con un profesor propietario.
- Pruebas de inferencia local en hardware modesto: al ser GGUF Q4_K_M de 0,5 GB, permite validar pipelines de llama.cpp en equipos de gama baja.
- Evaluación de fidelidad de personaje: útil para estudiar cómo un modelo pequeño retiene detalles biográficos frente a alucinaciones, tal como advierte el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB con Q4_K_M, dado el tamaño del archivo GGUF (0,5 GB) y el overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; también es viable en CPU.
- Cabe en GPU consumer: sí, en tarjetas de gama baja (GTX 1050 Ti, RTX 3050, iGPU con memoria compartida) y en CPU.
- Opciones de despliegue: llama.cpp (comando `llama-cli` indicado por el autor), y por compatibilidad de formato GGUF, potencialmente Ollama u otros runners de llama.cpp; vLLM y TGI no están documentados para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| thorgrim-0.8b-fr | 752.393.024 | no disponible | fr | no disponible | GGUF |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | multilingüe (según base) | no disponible | safetensors/GGUF |
| unsloth/Qwen3.5-0.8B-GGUF | ~0,8B | no disponible | multilingüe (según base) | no disponible | GGUF |

La comparación se limita a la base y a su versión cuantizada de referencia, ya que no se dispone de datos de rendimiento ni de otros modelos de rol comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo responde únicamente en francés; no se ha validado su comportamiento en otros idiomas.
- Riesgo de alucinación sobre detalles de la ficha del personaje: el propio autor advierte que un modelo pequeño puede equivocarse en datos biográficos.
- Sesgos conocidos: no documentados, pero hereda los del modelo base y los del profesor utilizado para destilar.
- Licencia no disponible: no puede confirmarse el uso comercial; debe verificarse antes de cualquier despliegue en producción.
- Sin métricas de evaluación publicadas ni descargas registradas: la calidad real no está contrastada.
- Contexto máximo no documentado: no se puede planificar su uso en conversaciones largas sin verificación empírica.
- Especializado en un personaje de ficción concreto: no es adecuado como modelo de propósito general.
- El proceso de destilación desde un profesor propietario puede introducir restricciones de uso derivadas de los términos del proveedor del profesor, no aclaradas en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/houlahoula/thorgrim-0.8b-fr-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Estudiante de referencia GGUF: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Profesor (API Mistral): https://mistral.ai
