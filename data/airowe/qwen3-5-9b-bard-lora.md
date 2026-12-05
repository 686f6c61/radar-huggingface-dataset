# airowe/qwen3.5-9b-bard-lora

## Resumen

El modelo `airowe/qwen3.5-9b-bard-lora` es un adaptador LoRA de tipo PEFT construido sobre el modelo base `Qwen/Qwen3.5-9B`. Lo desarrolla el usuario airowe en el contexto de la competición White Circle Halo (pista `ft-hf`) y resuelve una tarea muy concreta: responder tres preguntas sobre un clip corto de retransmisión de la NBA mostrado como 15 fotogramas. Las preguntas son el evento ocurrido (una de ocho acciones: tiro de dos, triple, tiro libre, rebote, falta, pérdida, robo o tapón), el resultado del tiro (si entró o no) y el actor (número de camiseta y color del jugador que intervino).

El adaptador se entrena con la herramienta Halo 1.3.0 sobre un único epoch de ajuste supervisado, con rango LoRA 32 y alpha 64, sobre 30.963 filas construidas a partir de las etiquetas de BARD y de preguntas de texto general del propio modelo base. El resultado es una mejora medible frente al modelo base en las tres tareas, con un incremento medio de +0,191 en la puntuación agregada sobre los nueve partidos reservados.

Es relevante porque demuestra cómo un adaptador pequeño (el repositorio ocupa 0,3 GB) puede especializar un modelo multimodal de 9B en un dominio deportivo muy específico sin degradar sus capacidades generales, manteniendo MMLU-Pro, MMStar e IFEval prácticamente intactos. La licencia es Apache 2.0, la misma que la del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.5-9B |
| Parámetros totales | 9B en el modelo base; adaptador LoRA de rango 32 (tamaño del repo 0,3 GB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de longitud máxima durante el entrenamiento; contexto nativo del base no disponible en la información proporcionada |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (la model card no lo especifica; hereda los del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un módulo LoRA de rango 32, alpha 64 y dropout 0,05 que se aplica sobre el modelo base `Qwen/Qwen3.5-9B` (revisión fijada en `c2022362`). El modelo base es un transformer multimodal de 9B parámetros con pipeline `image-text-to-text`, es decir, capaz de procesar imágenes y texto conjuntamente. El adaptador no modifica la arquitectura del base, solo añade matrices de bajo rango en las capas que Halo selecciona.

El entrenamiento consistió en un único epoch de ajuste supervisado (SFT) con Halo 1.3.0 sobre una GPU H200: 1.936 pasos sobre 30.963 filas, learning rate 1e-4, batch 4 con 4 pasos de acumulación, longitud máxima 4.096 tokens y semilla 0. Tardó 5 horas y 5 minutos. Los datos de entrenamiento provienen de `airowe/bard-clip-questions`: 24.419 preguntas de clip construidas a partir de las etiquetas de BARD para 46 partidos, con las respuestas más raras repetidas hasta alcanzar 28.670 filas, más 2.293 respuestas del propio modelo base a preguntas de texto general (ARC, CommonsenseQA, MedMCQA y Dolly 15k) mezcladas para preservar habilidades generales. No se menciona RLHF ni DPO. La innovación destacable es el uso de 15 fotogramas por clip a resolución 672x384, colocados tarde en el clip, frente a los 12 fotogramas de un adaptador anterior, y la mezcla de filas repetidas para equilibrar clases raras.

## Capacidades

- Respuesta a tres preguntas cerradas sobre un clip de baloncesto de la NBA mostrado como 15 fotogramas: evento (8 clases), resultado del tiro (entró o falló) y actor (número y color de camiseta).
- Procesamiento de imagen y texto conjuntamente (pipeline `image-text-to-text`), con 15 fotogramas por petición a 672x384.
- Generación de texto general, conservada gracias a la mezcla de 2.293 preguntas de texto en el entrenamiento (MMLU-Pro, MMStar e IFEval se mantienen prácticamente iguales).
- Modo conversacional con formato de mensajes (`messages`) del dataset de entrenamiento.
- Inferencia con el pensamiento desactivado (thinking off) según las instrucciones de uso.
- No se documenta soporte de tool calling, function calling, agentes, audio ni otras capacidades especiales más allá de las descritas.

## Casos de uso

- Análisis automático de retransmisiones de baloncesto: el adaptador clasifica eventos, resultados de tiro y actores en clips cortos, lo que permite etiquetar automáticamente partidos completos y generar estadísticas a partir de vídeo sin anotación manual.
- Generación de resúmenes deportivos: a partir de las tres respuestas por clip, un sistema posterior puede redactar crónicas o highlights con los eventos detectados y los jugadores implicados.
- Indexación y búsqueda de vídeo: al etiquetar cada clip con evento, resultado y actor, se puede construir un índice consultable ("muéstrame los triples de tal jugador") sobre archivos de retransmisión.
- Evaluación de modelos multimodales en dominio deportivo: el adaptador sirve como referencia para medir cuánto mejora un modelo base de 9B tras un ajuste LoRA específico, con el comando `python3 -m hoops.judge` incluido en la competición.
- Investigación en ajuste eficiente: el repositorio documenta con detalle hiperparámetros, datos y resultados, lo que lo convierte en un caso de estudio reproducible para experimentos de LoRA sobre modelos multimodales.
- Detección de acciones para arbitraje asistido o análisis táctico: la clasificación de faltas, robos y pérdidas puede alimentar herramientas de análisis para entrenadores, aunque con las limitaciones de recall documentadas.
- Docencia y demostraciones: por su tamaño reducido (0,3 GB) y su licencia Apache 2.0, es adecuado para talleres sobre PEFT y modelos multimodales.

## Benchmarks y rendimiento

Resultados sobre los 9 partidos reservados de BARD (4.730 preguntas sobre 2.203 clips, nunca usados en entrenamiento ni en selección). La gráfica de marcador está cubierta en todos los fotogramas. Media de las semillas 0, 1 y 2.

| Métrica | Qwen3.5-9B base | Este adaptador |
|---|---|---|
| Evento, balanced accuracy sobre 8 acciones (2.194 preguntas) | 0,632 | 0,834 |
| Resultado, accuracy media sobre aciertos y dos tipos de fallo (1.227) | 0,703 | 0,864 |
| Actor, exact match en número y color (1.309) | 0,264 | 0,480 |
| Media de las tres | 0,533 | 0,726 |
| Media de las tres, gráfica visible, solo semilla 0 | 0,557 | 0,769 |

La ganancia pareada en la media a semilla 0 es de +0,191, con intervalo de confianza del 95% de 0,177 a 0,207 (2.000 remuestreos de clips). Frente al adaptador anterior de 12 fotogramas (media de tres semillas 0,705), este está +0,019 por delante en la media a semilla 0 (IC 95% +0,007 a +0,030).

Habilidades generales, base frente a adaptador:

| Benchmark | Base | Adaptador |
|---|---|---|
| MMLU-Pro (500 preguntas) | 0,520 | 0,522 |
| MMStar | 0,672 | 0,690 |
| IFEval strict | 0,839 | 0,837 |
| IFEval loose | 0,882 | 0,876 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador pesa 0,3 GB y se suma a los requisitos del modelo base de 9B.
- GPU recomendadas: el entrenamiento se hizo en una H200. Para inferencia se recomienda servir el modelo base con vLLM y cargar el adaptador como módulo LoRA, lo que permite compartir el base entre varios adaptadores.
- Cabe en GPU de consumo: no confirmado en la información; un modelo de 9B en cuantización de 4 bits suele caber en GPUs de 24 GB, pero no se documenta para este adaptador.
- Opciones de despliegue: vLLM con carga del adaptador LoRA (método indicado por el autor); llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles. El entrenamiento completo (1.936 pasos, 30.963 filas) tardó 5 horas y 5 minutos en una H200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| airowe/qwen3.5-9b-bard-lora | 9B + LoRA r32 | 4.096 tokens (entrenamiento) | Clips NBA (evento, resultado, actor) | Apache 2.0 | Hugging Face, 3 descargas |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Multimodal general | Apache 2.0 | Hugging Face |
| Adaptador anterior `replay-9b-late12` | 9B + LoRA | no disponible | Clips NBA, 12 fotogramas | Apache 2.0 | Tag del mismo repositorio |

No se dispone de información sobre otros adaptadores o modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Tapones: detecta 33 de 74 en los partidos reservados, pero nombra "tapón" 214 veces, por lo que 181 son falsos positivos.
- Faltas: detecta 207 de 363, menos que las 293 del adaptador de 12 fotogramas.
- Fallos de tiro: acierta el 88% de los tiros fallados, frente al 95% del adaptador de 12 fotogramas, porque tiende a decir "anotado"; el recall en tiros anotados con la gráfica cubierta es de 0,828.
- Robos y pérdidas: detecta 84 de 146 robos y 154 de 254 pérdidas.
- Actor: acierta aproximadamente la mitad de las veces (0,480 de exact match).
- El adaptador solo ha visto 15 fotogramas por clip a 672x384, colocados tarde en el clip y con la redacción exacta de las preguntas de entrenamiento; otros números de fotogramas, tamaños o redacciones no están probados.
- Se entrenó con una sola semilla, lo que limita la robustez de las conclusiones.
- En la comparación con el adaptador anterior cambiaron dos cosas a la vez (fotogramas y filas repetidas), por lo que la ganancia no se puede atribuir a una sola.
- Riesgo de alucinación en las respuestas cerradas: el modelo puede nombrar eventos que no ocurren, como muestran los falsos positivos en tapones.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial; BARD es CC BY 4.0 y las preguntas de texto provienen de ARC (CC BY-SA 4.0), CommonsenseQA (MIT), MedMCQA (Apache 2.0) y Dolly 15k (CC BY-SA 3.0), con posibles obligaciones de atribución derivadas de esas fuentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/airowe/qwen3.5-9b-bard-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/airowe/bard-clip-questions
- Dataset BARD: https://huggingface.co/datasets/GabrieleGiudici/BARD
- Herramienta Halo: https://github.com/whitecircle/halo
