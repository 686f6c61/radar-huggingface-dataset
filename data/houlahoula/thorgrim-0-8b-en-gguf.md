# houlahoula/thorgrim-0.8b-en-GGUF

## Resumen

thorgrim-0.8b-en es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario houlahoula y distribuido en formato GGUF. Su propósito es encarnar a Thorgrim Brasenclume, un personaje no jugador enano herrero del universo de Dungeons & Dragons (Reinos Olvidados), respondiendo siempre en primera persona y en inglés, manteniéndose dentro de su rol con una personalidad, historia, familia y forma de hablar definidas.

El modelo no pretende ser un asistente generalista, sino un actor conversacional especializado en roleplay de personaje. Se ha entrenado mediante destilación desde un profesor de mayor tamaño (mistral-large-latest vía API de Mistral) hacia un estudiante de 752 millones de parámetros, y se exporta como GGUF cuantizado Q4_K_M para ejecución local en hardware modesto.

Por su tamaño reducido y su naturaleza de personaje cerrado, resulta relevante para desarrolladores que quieran integrar un NPC con voz propia en prototipos de juegos de rol, chatbots temáticos o demos de narrativa interactiva sin depender de APIs externas. La información pública disponible es escasa: no se documentan benchmarks, licencia ni detalles del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | en (solo ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 752 millones de parámetros. Sobre esa base se aplica un ajuste fino con LoRA para especializarlo en el personaje Thorgrim Brasenclume. El proceso de entrenamiento sigue un esquema de destilación: un profesor de gran tamaño (mistral-large-latest, accedido vía API de Mistral) genera las respuestas de referencia que el estudiante pequeño aprende a imitar. El checkpoint de entrenamiento declarado es Qwen/Qwen3.5-0.8B y la referencia de estudiante GGUF es unsloth/Qwen3.5-0.8B-GGUF en Q4_K_M.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La innovación técnica principal es la propia estrategia de destilación de personaje: transferir una personalidad y un registro lingüístico concretos desde un modelo grande a uno de menos de mil millones de parámetros, exportado después a GGUF para inferencia local.

## Capacidades

- Generación de texto conversacional en inglés, en primera persona y dentro del rol del personaje.
- Interpretación de personalidad: mantiene historia, familia, amistades y forma de hablar del NPC enano herrero.
- Respuestas temáticas del universo de Dungeons & Dragons (Reinos Olvidados).
- Conversación multi-turno orientada a roleplay.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- NPC en prototipos de juegos de rol: el modelo puede encarnar a Thorgrim en diálogos con el jugador, manteniendo coherencia de personalidad y trasfondo gracias a su ajuste específico de personaje.
- Chatbot temático de fantasía: útil para demos o webs de ambientación de Reinos Olvidados donde se busque una voz de personaje concreta y no un asistente genérico.
- Narrativa interactiva y ficción ramificada: permite generar réplicas del personaje en escenas guionizadas sin coste de API, al ejecutarse en local en formato GGUF.
- Pruebas de concepto de destilación de personajes: sirve como ejemplo reproducible de cómo transferir un rol desde un profesor grande a un estudiante de 0,8B.
- Educación y talleres sobre ajuste fino: caso práctico de LoRA y destilación con un modelo pequeño y un único archivo GGUF de 0,5 GB.
- Asistente de mesa para el director de juego: puede improvisar respuestas del herrero cuando los jugadores interactúan con él, siempre en inglés y en personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no se reportan resultados y advierte que un modelo pequeño puede equivocarse en detalles de la ficha del personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB con la cuantización Q4_K_M publicada (tamaño del repo: 0,5 GB).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas con 2 GB o más de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp (comando `llama cli` indicado en la model card), Ollama y otros runners compatibles con GGUF.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 0,8B, la latencia esperada es baja en hardware consumer, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| thorgrim-0.8b-en | 752 M | no disponible | GGUF | no disponible | Personaje D&D por destilación |
| Qwen/Qwen3.5-0.8B (base) | 752 M | no disponible | safetensors, GGUF | no disponible | Modelo generalista |
| unsloth/Qwen3.5-0.8B-GGUF | 752 M | no disponible | GGUF | no disponible | Version cuantizada del base |

La comparación se limita al linaje del propio modelo, ya que no se dispone de datos de benchmarks ni de alternativas de roleplay equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Solo responde en inglés; no soporta castellano ni otros idiomas.
- Riesgo de alucinación sobre detalles de la ficha del personaje, tal como advierte la model card.
- No es un asistente general: su uso fuera del rol de Thorgrim producirá respuestas poco fiables.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Contexto máximo no documentado, lo que limita la planificación de conversaciones largas.
- Sin benchmarks publicados: el rendimiento real en tareas de roleplay no está cuantificado.
- Modelo de muy baja difusión (0 descargas, 0 likes en el momento de la consulta): no hay validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/houlahoula/thorgrim-0.8b-en-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Estudiante GGUF de referencia: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
