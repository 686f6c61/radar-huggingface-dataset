# ambitionmagician/examforge-super-smollm3-3b-lora

## Resumen

ExamForge SUPER es un adaptador LoRA (r32) entrenado sobre el modelo base SmolLM3-3B de HuggingFaceTB, desarrollado por Dr. Brent Allen Jensen (Radical Blueprinting Research). Su proposito es convertir un pasaje fuente en items de examen estructurados y parseables por maquina, con respuestas fundamentadas exclusivamente en ese pasaje, de modo que el conjunto de evaluacion permanezca "sellado" (fuera del conjunto de entrenamiento) y las puntuaciones obtenidas sean fiables.

El adaptador ocupa aproximadamente 242 MB y se carga sobre SmolLM3-3B, un modelo de 3.000 millones de parametros. El autor reporta en su model card una mejora de F1 de 0,3372 (base) a 0,6502 (+0,3130) sobre un examen sellado de 120 items retenidos, con una tasa de parseo de 1,000 y una tasa de respuestas presentes en el pasaje de 1,000.

Es relevante para creadores de datasets y evaluadores de modelos especializados que necesitan generar pruebas held-out automaticamente y calificables sin limpieza manual. El repositorio publico es una demo gratuita (tarjeta y recibo); el kit completo se distribuye de pago en Gumroad, y segun una nota de estado de diciembre de 2026 la subida del fichero de pesos del adaptador estaba pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre SmolLM3-3B (transformer decoder-only) |
| Parametros totales | No disponible para el adaptador; modelo base SmolLM3-3B con 3.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Pesos PEFT/LoRA (adaptador); modelo base en safetensors segun Hugging Face |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 (r32) de unos 242 MB que se aplica sobre SmolLM3-3B, un transformer decoder-only de 3.000 millones de parametros. El adaptador se carga mediante la libreria PEFT sobre el modelo base, que se descarga de Hugging Face en la primera ejecucion (aproximadamente 6 GB) y despues funciona completamente offline con transformers, peft y torch.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor describe un entrenamiento orientado a una tarea concreta: transformar un pasaje fuente en items de examen parseables con respuestas ancladas al pasaje. El recibo reportado corresponde a un examen sellado de 120 items dentro de la misma distribucion de tareas del entrenamiento.

## Capacidades

- Generacion de texto orientada a la creacion de items de examen a partir de un pasaje fuente.
- Produccion de items parseables por maquina (tasa de parseo reportada de 1,000).
- Respuestas fundamentadas en el pasaje de entrada (tasa de respuesta en el pasaje reportada de 1,000).
- Generacion de preguntas y respuestas calificables automaticamente.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo de pensamiento, vision, audio): no documentadas.

## Casos de uso

- Evaluacion de modelos especializados: generar un examen held-out a partir de un pasaje que nunca haya entrado en el entrenamiento del modelo evaluado, de modo que la puntuacion resultante no este contaminada.
- Creacion de datasets de evaluacion: producir items de examen en masa con respuestas ancladas al pasaje fuente, eliminando trabajo manual de limpieza y expresiones regulares.
- Docencia y elaboracion de pruebas: convertir apuntes o articulos en preguntas calificables de forma automatica.
- Pipelines de validacion de calidad: integrar la generacion de items en un flujo que extraiga heuristicamente las preguntas y las puntue contra el pasaje.
- Experimentos de investigacion reproducibles: usar el mismo generador de examenes sellados para comparar distintos modelos especializados de forma consistente.
- Generacion offline de material de estudio: tras descargar el modelo base, la inferencia puede ejecutarse sin conexion, util en entornos restringidos.

## Benchmarks y rendimiento

| Metrica | Base | ExamForge SUPER | Ganancia |
|---|---|---|---|
| F1 en examen sellado (120 items) | 0,3372 | 0,6502 | +0,3130 |
| Tasa de parseo | No disponible | 1,000 | No disponible |
| Tasa de respuesta en el pasaje | No disponible | 1,000 | No disponible |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB para el modelo base SmolLM3-3B en precision completa; no se especifican valores para cuantizaciones.
- GPU recomendadas: no disponibles; el autor recomienda GPU en general.
- Caben en GPU de consumo: si, cualquier GPU con alrededor de 6-8 GB de VRAM para el modelo base; el adaptador añade unos 242 MB.
- Opciones de despliegue: transformers + peft + torch (segun la informacion disponible); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que en CPU funciona lentamente.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion proporcionada. Se indica como referencia el modelo base sobre el cual se aplica el adaptador.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ExamForge SUPER (este) | LoRA sobre SmolLM3-3B | No disponible | No disponible | Adaptador especializado en examenes |
| SmolLM3-3B (base) | 3.000 millones | No disponible | No disponible | Modelo base; F1 0,3372 en la tarea |

## Limitaciones y advertencias

- El recibo de F1 proviene de un examen sellado dentro de la misma distribucion de tareas que el entrenamiento; demuestra buen rendimiento en distribucion, no inteligencia general ni rendimiento en formatos no relacionados.
- Riesgo de sesgos: no documentado.
- Riesgo de alucinacion: el autor enfatiza que las respuestas se anclan al pasaje, pero recomienda verificar los items generados antes de usarlos en pruebas de alto impacto.
- Restricciones de licencia: la licencia no esta disponible en el repositorio; el kit completo es de pago (29 USD en Gumroad), luego el uso no es totalmente libre.
- Advertencia de disponibilidad: segun una nota de estado de diciembre de 2026, la subida del fichero de pesos del adaptador estaba pendiente, por lo que el repositorio puede no ser directamente utilizable en el momento de redactar esta ficha.
- Limitaciones de contexto y de idioma: no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ambitionmagician/examforge-super-smollm3-3b-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Kit completo (Gumroad): https://drbrentallenjensen.gumroad.com/l/klpsjf
