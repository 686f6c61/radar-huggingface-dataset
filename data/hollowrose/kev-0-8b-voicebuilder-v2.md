# HollowRose/kev-0.8b-voicebuilder-v2

## Resumen

kev-0.8b-voicebuilder-v2 es un adaptador LoRA con cabeza de decisión (pointer head) entrenado sobre el modelo base Qwen/Qwen3.5-0.8B-Base, publicado por el usuario HollowRose. No es un modelo generativo de propósito general, sino un clasificador de decisión especializado: en cada turno lee lo que ha dicho el hablante junto con lo que aparece en pantalla y responde, en una sola pasada hacia delante, a un conjunto fijo de preguntas de la aplicación Pick Your AI Voice Builder (qué slot se ha rellenado, intención, postura, comparaciones, hardware, etc.), devolviendo una probabilidad para cada opción.

El modelo pertenece a la familia Kev, definida por jaredpalmer, y se inicializa (warm-start) desde jaredpalmer/kev-0.8b. Su interfaz es compatible con la API de System One de TypeSafe, de modo que la aplicación puede invocarlo como sustituto de Jev. Con 0,8B parámetros en el backbone y un adaptador de apenas 0,1 GB en el repositorio, su interés radica en la eficiencia: alcanza un 98,8% de acierto en el conjunto de desarrollo (4.099 preguntas) frente al 68,5% del profesor anterior (d3-nano), con unos 0,26 s por registro en una RTX 3080.

Es relevante ahora porque demuestra que un modelo de decisión pequeño y destilado de etiquetas generadas por modelos frontera (Kimi K3.1 Pro y GLM-5.4) puede sustituir a un modelo de 35B en una tarea estructurada concreta, con una fracción del coste de inferencia. La contrapartida es que está fuertemente acoplado al esquema de preguntas de la aplicación (`app/schema.json`) y no sirve como clasificador general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen/Qwen3.5-0.8B-Base) con adaptador LoRA y cabeza de puntero (pointer head) para clasificación multi-opción |
| Parametros totales | 0,8B en el modelo base; tamaño del adaptador LoRA no disponible (repositorio de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el entrenamiento usó `--max_state 4096 --row_budget 4096` |
| Tipos de cuantizacion | No disponible (pesos en bf16 durante el entrenamiento) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) más `head.pt` con la temperatura de calibración (0,965) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base y añade un adaptador LoRA junto con una cabeza de puntero que puntúa cada opción de respuesta de las preguntas planteadas por la aplicación. La inferencia se realiza en una única pasada hacia delante por registro, devolviendo una distribución de probabilidad sobre las opciones de cada pregunta. El recetario de entrenamiento es `kev.train` con LoRA en bf16, gradient checkpointing, learning rate 2e-5, acumulación de gradiente 4 y 1 época, con `--max_state 4096 --row_budget 4096` (el autor señala que un límite de 1536 descarta la mayoría de registros de hardware y el modelo nunca aprende esa pregunta). Se ejecutaron 813 pasos a 0,66 s por registro en una L40S, con pérdida final de 0,408.

Los datos consisten en 3.250 registros de entrenamiento (18.874 preguntas) generados a partir del flujo del voice builder, más 693 para calibración y 713 para desarrollo, divididos por sesión. Las etiquetas se obtienen por acuerdo entre Kimi K3.1 Pro y GLM-5.4: cuando ambos coinciden, la respuesta acordada recibe 0,92; las 303 preguntas con desacuerdo se reparten entre ambas respuestas; y 265 preguntas con respuesta conocida conservan su etiqueta exacta. La temperatura de calibración (0,965) se almacena en `head.pt`; el modelo está ligeramente subconfiado porque se entrenó hacia objetivos de 0,92.

## Capacidades

- Clasificación de decisión multi-opción en una sola pasada: identificación de slot rellenado, intención, fuerza, postura, comparaciones, hardware, literacy y "sounds".
- Salida probabilística por opción, apta para umbrales y calibración por tipo de pregunta.
- Preguntas de guarda y de separación (split / guard) con 100% de acierto en el conjunto de desarrollo.
- Procesamiento conjunto de texto del hablante y estado de pantalla como entrada.
- Compatibilidad de API con System One de TypeSafe y con el servidor `kev.serve`.
- No es un modelo generativo: no produce texto libre, no hace tool calling ni razonamiento multi-paso.
- Solo inglés; sin capacidades de visión, audio o modo de pensamiento.

## Casos de uso

- Asistente de configuración de voz en tiempo real: el modelo decide en cada turno qué slot de la interfaz se ha rellenado y qué intención tiene el usuario, con ~0,26 s por registro (unas 60 preguntas) en una RTX 3080, lo que permite ciclos de conversación interactivos.
- Enrutado de intención en aplicaciones de voz: al recibir la transcripción y el estado de pantalla, devuelve la intención con probabilidad asociada (99,2% en dev) para disparar la siguiente acción de la interfaz.
- Detección de postura y comparaciones en diálogo: útil para distinguir si el usuario compara dos opciones o expresa preferencia (89,8% en stance, 97,0% en compare), alimentando lógica de recomendación.
- Selección de hardware o endpoint dentro de un flujo guiado: el modelo responde preguntas de tipo "named" y "hardware" (98,6% en named) para completar formularios de configuración.
- Sustitución de un modelo grande en producción: el autor lo plantea como reemplazo de Jev o de un modelo de 35B (Kev-Q4 v2) en la misma tarea, reduciendo el coste de inferencia manteniendo ~98,8% de acierto frente a la clave de respuestas.
- Calibración y umbralización por tipo de pregunta: con 10 registros etiquetados por tipo se ajusta temperatura y sesgo y el ECE mediano por tipo baja de 0,086 a 0,006 sin pérdida de precisión, lo que permite usar las probabilidades para decisiones automáticas con umbral.
- Evaluación offline de flujos conversacionales: al procesar registros de sesión en lote (0,26 s por registro), sirve para auditar qué preguntas del esquema fallan antes de desplegar cambios en la aplicación.

## Benchmarks y rendimiento

Resultados en el split de desarrollo (texto con plantillas), evaluados contra la clave de respuestas formada por las 4.099 preguntas en las que Kimi K3.1 Pro y GLM-5.4 coinciden (acuerdo del 98,3%):

| Tipo de pregunta | n | Este modelo | Kev-Q4 v2 (35B) | Profesor anterior (d3-nano) |
|---|---|---|---|---|
| Todas | 4099 | 98,8% | 99,2% | 68,5% |
| Slot | 2064 | 99,0% | 99,4% | 67,4% |
| Intención | 1450 | 99,2% | 99,4% | 71,2% |
| Fuerza | 144 | 100% | 100% | 68,8% |
| Split / guard | 72 / 72 | 100% / 100% | 100% / 100% | 98,6% / 100% |
| Named | 70 | 98,6% | 98,6% | 15,7% |
| Compare | 66 | 97,0% | 97,0% | 21,2% |
| Literacy | 64 | 89,1% | 96,9% | 89,1% |
| Stance | 59 | 89,8% | 88,1% | 39,0% |
| Sounds | 38 | 92,1% | 100% | 89,5% |

Preguntas con respuesta conocida: 55/62. Los fallos corresponden a preguntas raras con listas largas de opciones (5 de hardware, 1 de endpoint, 1 de tarea), donde el modelo responde "none".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un backbone de 0,8B en bf16 el peso ronda 1,6 GB, más el adaptador LoRA y la cabeza, por lo que cabe holgadamente en GPU de consumo.
- GPU recomendadas: el autor reporta mediciones en RTX 3080 (~0,26 s por registro) y entrenamiento en L40S. No se publican datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, según la medición en RTX 3080; no se detallan otras tarjetas.
- Opciones de despliegue: servidor propio `kev.serve` del repositorio jaredpalmer/kev (`uv run --extra serve python -m kev.serve --run HollowRose/kev-0.8b-voicebuilder-v2 --port 8009`), o integración vía el SDK de TypeSafe apuntando al endpoint de decisión del voice builder. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~0,26 s por registro (unas 60 preguntas) en RTX 3080; 0,66 s por registro durante el entrenamiento en L40S (no es latencia de inferencia).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (dev, todas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kev-0.8b-voicebuilder-v2 | 0,8B (base) + LoRA | no disponible | 98,8% | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Kev-Q4 v2 | 35B | no disponible | 99,2% | no disponible | no disponible |
| d3-nano (profesor anterior) | no disponible | no disponible | 68,5% | no disponible | no disponible |
| jaredpalmer/kev-0.8b (modelo de partida) | 0,8B | no disponible | no disponible en la ficha | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de alternativas externas de la misma categoría (clasificadores de decisión sobre Qwen 0,8B).

## Limitaciones y advertencias

- La clave de respuestas y las etiquetas de entrenamiento provienen de los mismos dos modelos (Kimi K3.1 Pro y GLM-5.4) y del mismo prompt: el 98,8% indica que el modelo ha aprendido su criterio, no que ese criterio sea correcto.
- Los datos son texto con plantillas generado por el flujo del voice builder, no habla real; la precisión sobre voz real no está medida.
- Está acoplado al conjunto de preguntas del voice builder (`app/schema.json`); no es un clasificador de propósito general y no debe reutilizarse fuera de ese esquema.
- Solo inglés; no se ha evaluado en otros idiomas.
- El modelo está ligeramente subconfiado (entrenado hacia objetivos de 0,92); las probabilidades brutas requieren calibración por tipo de pregunta para uso con umbrales.
- Falla en preguntas raras con listas largas de opciones (hardware, endpoint, tarea), respondiendo "none".
- Licencia Apache-2.0, igual que el modelo base y jaredpalmer/kev-0.8b; las etiquetas se generaron con Kimi K3.1 Pro (MIT modificada) y GLM-5.4 (licencia tipo MIT), que no restringen el entrenamiento de otros modelos con sus salidas según el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se creó y actualizó el 2026-12-20; no hay evidencia de uso en producción más allá de la reportada por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/HollowRose/kev-0.8b-voicebuilder-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Modelo de partida: https://huggingface.co/jaredpalmer/kev-0.8b
- Repositorio Kev: https://github.com/jaredpalmer/kev
- Aplicación Pick Your AI Voice Builder: https://github.com/Pick-Your-AI/pick-your-ai-voice-builder
