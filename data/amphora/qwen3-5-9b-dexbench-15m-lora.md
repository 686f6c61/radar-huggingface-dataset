# amphora/qwen3.5-9b-dexbench-15m-lora

## Resumen

`amphora/qwen3.5-9b-dexbench-15m-lora` es un conjunto de adaptadores LoRA en formato PEFT sobre el modelo base Qwen3.5-9B, orientado a control robótico bimanual en el simulador DexBench. El autor, amphora, entrena los adaptadores para que el modelo emita llamadas a las herramientas `observe` y `execute_goal`, gestionando ventanas de hasta 15 movimientos aceptados y continuando desde el estado físico del robot cuando se abre una ventana nueva.

El proyecto combina un ajuste supervisado (SFT) sobre episodios simulados exitosos y una fase posterior de aprendizaje por preferencias con ORPO, que penaliza comandos de cinemática inversa rechazados frente a revisiones aceptadas desde el mismo estado. Se trata de un artefacto experimental de investigación: el propio autor indica que el entrenamiento sigue en curso y que no hay tasas de éxito en bucle cerrado publicadas.

Su relevancia radica en mostrar un patrón concreto de adaptación de un modelo multimodal de 9B a tareas de agente robótico con tool calling, contexto visual de cámaras y datos de preferencias generados a partir de rechazos del simulador, todo ello con LoRA de rango 16 que deja congelados el codificador de imagen y el merger.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo base multimodal (image-text-to-text) Qwen3.5-9B con adaptadores LoRA PEFT (rango 16, alpha 32) sobre proyecciones de atención y feed-forward del modelo de lenguaje |
| Parámetros totales | No disponible (modelo base de 9B; el adaptador LoRA añade parámetros de rango bajo no cuantificados en la información) |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | 65.536 tokens por ventana de entrenamiento (límite aplicado a cada ventana) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Adaptadores PEFT (subcarpetas `sft/epoch-N` y `orpo/epoch-N`) sobre el checkpoint base `Qwen/Qwen3.5-9B` (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) |
| Pipeline | image-text-to-text |
| Librería | peft |
| Dataset de entrenamiento | `amphora/dexbench-astra-success` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 con alpha 32 y sin dropout, aplicado únicamente a las proyecciones de atención y feed-forward del modelo de lenguaje de Qwen3.5-9B. El codificador de imagen, el merger y los parámetros del modelo base permanecen congelados. Cada checkpoint (`sft/epoch-N` u `orpo/epoch-N`) es un adaptador PEFT independiente que se carga sobre el modelo base original; la fase ORPO continúa desde los pesos de la quinta época de SFT y solo se carga un adaptador a la vez.

El dataset Astra contiene 547 episodios simulados exitosos, repartidos por estado inicial de forma que todos los ejemplos de un mismo estado quedan en el mismo split: 499 episodios de 486 estados para entrenamiento y 48 episodios de 48 estados para validación. El SFT usa 1.185 ventanas de entrenamiento y 126 de validación, cada una limitada a 65.536 tokens; los comandos rechazados permanecen visibles como contexto con su pérdida enmascarada, y los objetivos supervisados incluyen llamadas aceptadas, observaciones solicitadas por el modelo y mensajes de cierre. Se entrenó con AdamW, tasa de aprendizaje máxima de 0,00008, decaimiento coseno, 5 % de warmup y batch nominal de 16 ventanas sobre cuatro GPU H200.

La fase de preferencias emplea 442 pares registrados de un comando de cinemática inversa rechazado y una revisión aceptada desde el mismo estado, más 262 pares con violaciones de límite sintéticas de igual longitud de finalización; elegido y rechazado comparten contexto y texto previo, y solo los argumentos objetivo entran en la pérdida de preferencia. La validación de preferencias separa 39 pares de ajuste y 42 de test final por estado inicial, midiendo verosimilitudes de los argumentos objetivo. La generación usa la plantilla de chat del modelo base con `enable_thinking=False`.

## Capacidades

- Generación multimodal image-text-to-text: procesa el prompt de tarea, los controles del robot y vistas de cámara asociadas a las respuestas de herramienta.
- Tool calling estructurado con las herramientas `observe` y `execute_goal` del simulador DexBench, con respuestas de herramienta en JSON redondeado.
- Planificación de hasta 15 movimientos aceptados por ventana, con continuación desde el estado físico del robot al abrirse una ventana nueva.
- Continuaciones con resumen determinista del estado medido, acciones recientes, errores recientes de cinemática inversa y las últimas cuatro vistas de cámara con su marca temporal y calibración.
- Aprendizaje de preferencias orientado a evitar comandos de cinemática inversa rechazados y violaciones de límites.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento: desactivado explícitamente en la generación (`enable_thinking=False`).

## Casos de uso

- Investigación en control robótico simulado: cargar el adaptador `sft/epoch-5` sobre Qwen3.5-9B y ejecutar el bucle observe/execute_goal en DexBench para estudiar políticas de manipulación bimanual con ventanas de hasta 15 movimientos.
- Evaluación de ajuste por preferencias en agentes: comparar los checkpoints `sft/epoch-N` frente a `orpo/epoch-N` midiendo la verosimilitud de argumentos objetivo en los 42 pares de test separados por estado inicial.
- Generación de datos de preferencias sintéticas: reutilizar el esquema de pares con violaciones de límite de igual longitud para entrenar políticas que eviten comandos inviables.
- Estudio de tool calling multimodal: analizar cómo el modelo alterna llamadas a `observe` y `execute_goal` cuando el contexto incluye imágenes de cámara con calibración y marcas temporales.
- Reproducción de experimentos de LoRA en robótica: replicar el ajuste con rango 16, alpha 32, AdamW a 0,00008 y decaimiento coseno sobre el dataset Astra para validar resultados en hardware equivalente.
- Análisis de errores de cinemática inversa: usar las continuaciones con errores recientes de IK y las últimas cuatro vistas para depurar por qué una política pierde contacto con objetos o genera objetivos inalcanzables.
- Base para transferencia a otros simuladores: el patrón de adaptador PEFT independiente por época facilita probar checkpoints intermedios en entornos distintos antes de invertir en entrenamiento completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no hay tasa de éxito en bucle cerrado y que el entrenamiento sigue en curso; la evaluación de preferencias se limita a verosimilitudes de argumentos objetivo sobre 42 pares de test, sin valores numéricos publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, un modelo base de 9B en bfloat16 requiere del orden de 18-20 GB solo para pesos, más memoria para el codificador de imagen, el procesador y el contexto de hasta 65.536 tokens, que puede dominar el consumo en ventanas largas.
- GPU recomendadas: el entrenamiento se realizó sobre cuatro H200; para inferencia se recomienda al menos una GPU con 24 GB o más (A100 40/80 GB, H100, L40S) si se mantiene bfloat16 y contexto largo.
- GPU de consumo: cabe en tarjetas de 24 GB como la RTX 4090 en bfloat16 con contexto moderado; en configuraciones de 16 GB sería necesario recurrir a cuantización, no documentada para estos adaptadores.
- Opciones de despliegue: carga mediante `peft` y `transformers` con `Qwen3_5ForConditionalGeneration` y `AutoProcessor`, usando `device_map="auto"` y `dtype=torch.bfloat16`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amphora/qwen3.5-9b-dexbench-15m-lora | Base 9B + LoRA rango 16 | 65.536 tokens por ventana | Control robótico simulado con tool calling | No disponible | Hugging Face, adaptador PEFT experimental |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Modelo multimodal generalista | No disponible | Hugging Face |
| Adaptadores robóticos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de otros adaptadores robóticos comparables en la información proporcionada, por lo que la comparación se limita a la relación con el modelo base.

## Limitaciones y advertencias

- Artefacto de investigación en simulación: el autor lo describe como simulation research artifact y advierte de que no se ha validado en hardware real.
- Entrenamiento en curso: los directorios de época aparecen a medida que los checkpoints superan verificación y no hay tasas de éxito en bucle cerrado.
- La política puede generar objetivos inalcanzables, perder contacto con los objetos o agotar el tiempo límite.
- Las puntuaciones de verosimilitud y los negativos sintéticos no establecen seguridad física; que el simulador acepte un comando no implica que el robot complete la tarea.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor y al modelo base.
- Idiomas soportados no disponibles; el uso está orientado a prompts de tarea y JSON de herramientas en el formato del simulador.
- Solo se carga un adaptador a la vez sobre el modelo base; no deben combinarse checkpoints SFT y ORPO simultáneamente.
- El modo de razonamiento debe permanecer desactivado (`enable_thinking=False`) para reproducir el comportamiento de entrenamiento.
- Riesgo de sesgo y alucinación no evaluado en la información disponible; el modelo puede emitir argumentos de herramienta plausibles pero inviables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amphora/qwen3.5-9b-dexbench-15m-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/amphora/dexbench-astra-success/tree/0ee326dd54baf1adf893236dd4b607268b01bf8f
