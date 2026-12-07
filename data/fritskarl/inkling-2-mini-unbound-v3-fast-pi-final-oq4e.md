# fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e

## Resumen

Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e es un checkpoint cuantizado en formato MLX (oQ4e, 4 bits) publicado por fritskarl, que combina en un solo modelo tres modificaciones sobre el modelo base Inkling-2-Mini de Thinking Machines: la eliminación de rechazos de Unbound v3 (nokeepai), la reducción de tokens de razonamiento de Fast (Lucebox) y el adaptador LoRA final de harness-hub entrenado por RL para el agente de programación pi. El resultado es un modelo de 26.388.646.400 parámetros (arquitectura MoE, según las etiquetas) orientado a su uso como agente de código local en Apple Silicon.

El modelo está pensado para ejecutarse en Macs con memoria unificada mediante el stack oMLX + Splash, con capacidades de visión (pipeline image-text-to-text) y una ventana de contexto que el autor opera a 128K tokens en sus pruebas. Su principal atractivo es que integra en un único checkpoint de 16 GB una receta completa de agente de programación: razonamiento conciso, ausencia de rechazos y un adaptador específico para el harness pi con esfuerzo de razonamiento alto.

Es relevante ahora porque demuestra un flujo de trabajo de "apilado" de mejoras publicadas de terceros sobre un modelo base y su cuantización para hardware de consumo (Apple Silicon y GPUs de 16 GB), con mediciones de velocidad por turno de agente y de reducción de tokens de salida. La licencia es Apache 2.0, pero el modelo es explícitamente "uncensored" y el autor advierte de que las pruebas son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según etiquetas); transformer con bucle (inkling2_loop) |
| Parametros totales | 26.388.646.400 |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (contexto operativo usado en las pruebas del autor) |
| Tipos de cuantizacion | oQ4e (4 bits, oMLX); existe variante IQ3_M GGUF y una GGUF de 16 GB / 128K |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); GGUF en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de Inkling-2-Mini de Thinking Machines, descrito en la model card como un MoE de 26B con arquitectura de bucle (looped MoE). Sobre esa base se apilan tres componentes: Unbound v3 de nokeepai, que elimina los rechazos y cuyo complemento Prime hace que el modelo deje de deliberar y actúe, actuando sobre atención y expertos; Fast de Lucebox, que reduce aproximadamente a la mitad los tokens de pensamiento y actúa solo sobre `attn.wo_ud`; y el adaptador pi final de harness-hub, entrenado por RL para el agente pi con esfuerzo de razonamiento `high` sobre una mezcla de datos nueva (UltraTerminals), que actúa sobre las proyecciones q/k/v/o de atención.

El adaptador pi reporta, según el autor, +12,7 puntos en Terminal-Bench 2.1 bajo un límite de una hora y entre un 38 y un 40 % menos de tokens de salida por tarea resuelta. La cuantización final se realiza con oQ4e de oMLX. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base, la composición completa del dataset ni los detalles del proceso de RLHF/DPO original.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (esfuerzo `low` y `high` documentados).
- Generación de código y uso como agente de programación autónomo (harness pi, integración con Orca).
- Capacidades de visión: pipeline image-text-to-text.
- Soporte de tool calling y ejecución de herramientas dentro de bucles de agente multi-paso.
- Manejo de contexto largo con compactación de conversación (probado a 128K con pi-warm-compact).
- Modelo sin rechazos (uncensored): sigue instrucciones que un modelo alineado rechazaría.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de programación local: ejecutar el agente pi sobre este checkpoint para tareas de escritura de docstrings, tests y refactorización de módulos Python, aprovechando el adaptador RL entrenado específicamente para ese harness y el contexto de 128K.
- Automatización de tareas de terminal: el adaptador pi y la mezcla UltraTerminals lo hacen adecuado para agentes que operan en entornos de línea de comandos con múltiples pasos y llamadas a herramientas.
- Desarrollo en Apple Silicon sin conexión: al caber en memoria unificada de un Mac (probado en M3 Max de 128 GB) con 128K de contexto, permite trabajar con un agente de código completamente local y privado.
- Despliegue en GPU de consumo: la variante GGUF de 16 GB / 128K permite ejecutarlo en una RTX 5060 Ti de 16 GB con latencias de 2,26–2,48 s por turno según el autor.
- Prototipado de agentes con compactación de contexto: útil para evaluar estrategias de resumen y caché (pi-warm-compact) en flujos de agente largos.
- Investigación sobre alineación y rechazos: al ser una variante uncensored, sirve para estudiar el comportamiento de modelos sin filtros de seguridad en entornos controlados.
- Tareas con entrada de imagen y texto: clasificación o descripción de capturas en pipelines de agentes que necesitan inspeccionar resultados visuales (por ejemplo, verificar una web en el navegador, como en la prueba del autor).

## Benchmarks y rendimiento

Los datos publicados por el autor no son benchmarks estándar de conocimiento, sino mediciones de agente y velocidad. Se recogen a continuación.

| Prueba | Resultado |
|---|---|
| Terminal-Bench 2.1 (adaptador pi, según harness-hub) | +12,7 puntos frente a la base, con 38–40 % menos tokens de salida por tarea |
| Prueba de agente photo-gallery (2 ejecuciones) | 10/10 tests en ambas; sin bucles; 38 y 40 llamadas a herramientas; 2,7 y 2,4 min |
| Velocidad por turno (M3 Max, oMLX + Splash, con pi-warm-compact) | 2,98 / 2,45 s por turno |
| Velocidad por turno (misma máquina, sin pi-warm-compact) | 2,78 / 2,86 s por turno; pausa de compactación de 86–89 s |
| Velocidad por turno (IQ3_M GGUF en PolyStrata Metal beta, con pi-warm-compact) | 5,83 / 6,07 s por turno |
| Velocidad por turno (GGUF 16 GB / 128K en RTX 5060 Ti, PolyStrata) | 2,26–2,48 s por turno |
| API check (6 preguntas cortas de código, temp. 0,6) | esfuerzo low: 215 tokens de salida, 194 caracteres de razonamiento, 3,0 s; esfuerzo high: 272 tokens, 449 caracteres, tiempo no disponible en el extracto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 16,9 GB; el autor indica que el modelo más 128K de contexto cabe en memoria unificada de un Mac (probado con 128 GB). Para la variante GGUF de 16 GB / 128K se necesita una GPU con al menos 16 GB.
- GPU recomendadas: Apple Silicon con memoria unificada (M3 Max, 40 núcleos de GPU, 128 GB en las pruebas); RTX 5060 Ti de 16 GB para la variante GGUF; el autor menciona que en tarjetas NVIDIA PolyStrata es el setup más rápido que ha medido.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB con la variante GGUF; en Apple Silicon con suficiente memoria unificada.
- Opciones de despliegue: oMLX + Splash (stack principal en Mac), PolyStrata (Metal beta en Mac y motor para NVIDIA), llama.cpp/GGUF mediante las variantes publicadas.
- Latencia y throughput: 2,45–2,98 s por turno de agente en M3 Max con oMLX + Splash; 2,26–2,48 s por turno en RTX 5060 Ti con GGUF; el autor señala que oMLX + Splash es aproximadamente el doble de rápido por turno que PolyStrata en su Mac.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (oQ4e MLX) | 26,4B (MoE) | 128K operativo | safetensors MLX | Apache 2.0 | Uncensored, adaptador pi final, visión |
| Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e (versión previa) | 26,4B (MoE) | 128K operativo | safetensors MLX | Apache 2.0 | Mismo stack con adaptador pi preview; 3,3–3,7 min en la prueba de agente frente a 2,4–2,7 min de esta versión |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF | 26,4B (MoE) | 128K operativo | GGUF IQ3_M | Apache 2.0 | Misma receta en GGUF; 5,83–6,07 s por turno en PolyStrata Metal beta |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF | 26,4B (MoE) | 128K | GGUF | Apache 2.0 | Variante para GPU de 16 GB; 2,26–2,48 s por turno en RTX 5060 Ti |

No se dispone de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo uncensored: Unbound elimina los rechazos y sigue instrucciones dañinas; el usuario es responsable del uso y del filtrado necesario en su aplicación.
- Pruebas limitadas: el autor solo probó seis ejecuciones de agente y dos comprobaciones cortas de API en un único Mac; es una actualización directa de la versión v3, no una evaluación nueva.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo de agente que ejecuta herramientas, los errores pueden propagarse a acciones reales.
- Idiomas soportados no disponibles: no se documenta cobertura multilingüe.
- El adaptador pi está entrenado específicamente para el harness pi; su rendimiento fuera de ese entorno no está caracterizado.
- La compactación de contexto sin pi-warm-compact introduce pausas de 86–89 s en el hardware probado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al integrador la responsabilidad legal y ética del despliegue.
- El rendimiento medido depende del stack (oMLX + Splash frente a PolyStrata) y de la versión concreta de las herramientas; los números no son directamente trasladables a otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Versión previa (pi preview): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e
- Variante GGUF IQ3_M: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Variante GGUF 16 GB / 128K: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF
- Unbound v3 (nokeepai): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Fast (Lucebox): https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Adaptador pi (harness-hub): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo base (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Benchmark pi-warm-compact: https://github.com/fritskarl/pi-warm-compact
