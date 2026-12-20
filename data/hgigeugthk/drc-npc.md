# hgigeugthk/DRC-npc

## Resumen

DRC-npc es un adaptador LoRA para Qwen/Qwen3-1.7B desarrollado por el usuario hgigeugthk, diseñado como modelo de personajes no jugables (NPC) para el RPG narrativo web 《紅樓·小荷記》. El modelo adopta la voz de los personajes Lin Daiyu y Jia Baoyu de la novela clásica china *Sueño de las mansiones rojas* y genera respuestas en JSON estructurado con campos de diálogo, emoción, acción narrativa y variación de afinidad, pensado para ser consumido directamente por la lógica del juego.

El modelo se entrenó con LoRA (r=16, alpha=16) sobre todas las capas de atención y proyecciones MLP de Qwen3-1.7B, con 1464 ejemplos de entrenamiento derivados de 183 muestras escritas manualmente. La relevancia práctica radica en su enfoque de salida estructurada verificable: el autor reporta que la tasa de activación correcta de acciones clave pasa de 1/8 en el modelo base a 6/8 tras el ajuste, manteniendo un 24/24 de JSON parseable y reduciendo el tiempo medio de generación de 1,67 s a 0,77 s.

El repositorio incluye el adaptador LoRA, un GGUF cuantizado Q4_K_M para ejecución en navegador con wllama, los datos de entrenamiento y un informe de evaluación. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B) con adaptador LoRA |
| Parametros totales | no disponible (el autor no publica el conteo; el repo pesa 1,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); LoRA en precision de entrenamiento |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parámetros. El ajuste se realizó mediante LoRA con rango 16 y alpha 16, aplicado a todas las capas de atención y a las proyecciones MLP. El modelo base se cargó en precisión de 4 bits durante el entrenamiento. Se usaron 1464 ejemplos (ampliados a partir de 183 muestras escritas a mano), 2 épocas y una tasa de aprendizaje de 0,0002. La pérdida se calculó únicamente sobre las respuestas del NPC (`train_on_responses_only`), lo que evita que el modelo aprenda a reproducir las entradas del usuario.

La innovación principal no es arquitectónica sino de formato de salida: el modelo emite un JSON con campos de diálogo, emoción, acción de trama y cambio de afinidad, lo que permite que el motor del juego parsee la respuesta sin postprocesado heurístico. El autor reporta que, sobre 24 preguntas nuevas no vistas en entrenamiento, el JSON fue parseable en 24/24 casos y el formato fue completamente correcto en 24/24, tanto antes como después del ajuste; la mejora se concentra en la activación correcta de acciones clave (de 1/8 a 6/8) y en la reducción de falsos positivos de activación (de 16/16 a 14/16 en "no activar cuando no se debe").

## Capacidades

- Generación de texto conversacional en chino con voz de personaje (Lin Daiyu, Jia Baoyu).
- Salida estructurada en JSON con campos de diálogo, emoción, acción narrativa y variación de afinidad.
- Roleplay consistente con la ambientación de *Sueño de las mansiones rojas*.
- Activación condicional de acciones de trama según el contexto de la conversación.
- Ejecución en navegador mediante GGUF Q4_K_M y wllama.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- NPC conversacional en RPG narrativo web: el modelo genera respuestas en JSON que el motor del juego parsea directamente para actualizar emoción, acción y afinidad del personaje, sin necesidad de postprocesado.
- Diálogo de personajes históricos o literarios en videojuegos: al estar ajustado sobre la voz de Lin Daiyu y Jia Baoyu, sirve como base para NPC de obras de dominio público con personalidad definida.
- Prototipado rápido de mecánicas de afinidad: el campo de variación de afinidad en el JSON permite iterar sobre sistemas de relación sin reentrenar el modelo.
- Despliegue en navegador o entornos sin GPU: el GGUF Q4_K_M y wllama permiten ejecutar el modelo en cliente, adecuado para demos y juegos web ligeros.
- Generación de narrativa interactiva con estado: el formato JSON estructurado facilita mantener estado de trama y coherencia entre turnos.
- Evaluación de técnicas de ajuste LoRA con pérdida solo en respuestas: el repositorio publica datos y evaluación, útil como referencia para quien entrene adaptadores de roleplay con salida estructurada.
- Base para fine-tuning adicional en otros personajes: el adaptador LoRA y los datos sirven como punto de partida para nuevos NPC del mismo universo.

## Benchmarks y rendimiento

Evaluación del autor sobre 24 preguntas nuevas no vistas en entrenamiento:

| Metrica | Qwen3-1.7B original | LoRA ajustado |
|---|---|---|
| JSON parseable | 24/24 | 24/24 |
| Formato completamente correcto | 24/24 | 24/24 |
| Activación correcta de acción clave | 1/8 | 6/8 |
| No activar cuando no corresponde | 16/16 | 14/16 |
| Sin salirse del personaje | 23/24 | 24/24 |
| Tiempo medio (s) | 1,67 | 0,77 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor no publica el conteo de parámetros del adaptador ni del modelo fusionado. El repo pesa 1,2 GB, lo que incluye adaptador, GGUF, datos y evaluación.
- GPU recomendadas: no disponibles en la información proporcionada.
- Ejecución en consumer GPU: no confirmada; el GGUF Q4_K_M está pensado para wllama en navegador, lo que sugiere ejecución en CPU o GPU integrada.
- Opciones de despliegue: wllama (navegador, con el GGUF Q4_K_M), y en general cualquier runtime compatible con GGUF o con el adaptador LoRA sobre Qwen3-1.7B (no documentado por el autor).
- Latencia y throughput: el autor reporta 0,77 s de media por respuesta tras el ajuste (frente a 1,67 s del base) en su entorno de evaluación; no se especifica hardware ni configuración de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DRC-npc (este) | no disponible (base 1.7B) | no disponible | NPC roleplay con salida JSON en chino | Apache 2.0 | Hugging Face, GGUF y LoRA |
| Qwen/Qwen3-1.7B | 1.7B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Alternativas de roleplay en chino de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con otros adaptadores de roleplay de la misma categoría.

## Limitaciones y advertencias

- El modelo solo está ajustado para chino (zh); no se documenta rendimiento en otros idiomas.
- El alcance es muy específico: dos personajes de una obra concreta; fuera de ese dominio el comportamiento no está evaluado.
- La evaluación se limita a 24 preguntas; el tamaño de muestra es pequeño y no hay benchmarks estándar publicados.
- Riesgo de alucinación no cuantificado; el autor no reporta tasas de error factual en el dominio.
- El campo "no activar cuando no corresponde" empeora ligeramente tras el ajuste (16/16 a 14/16), lo que indica un pequeño aumento de falsos positivos de acción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento deben verificarse por separado si se redistribuye.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- No se documenta la longitud de contexto efectiva ni el comportamiento con conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hgigeugthk/DRC-npc
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Demo del juego (Space): https://huggingface.co/spaces/hgigeugthk/DRC
