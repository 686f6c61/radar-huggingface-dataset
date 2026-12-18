# mcemri/commenv-task-many-alone

## Resumen

`mcemri/commenv-task-many-alone` es un checkpoint de investigación derivado de Qwen/Qwen3-4B, publicado por el usuario mcemri, en el que se ha aplicado un ajuste fino con aprendizaje por refuerzo (GRPO) durante 30 pasos para entrenar al modelo como un único agente que responde a preguntas con múltiples respuestas correctas. La tarea procede del benchmark QAMPARI (Amouyal et al., 2023), donde cada pregunta tiene entre 5 y 15 respuestas válidas repartidas en distintos pasajes de Wikipedia, y el agente debe listar todas las que pueda a partir de un conjunto de 108 pasajes que excede la ventana de lectura de 8.192 tokens por llamada.

El modelo funciona como control experimental de `mcemri/commenv-task-many`, que entrena tres copias del mismo modelo como equipo sobre el mismo tipo de pregunta. La recompensa es la F1 de la lista de respuestas emitida. Sobre 800 preguntas reservadas (400 de dev y 400 de test), el ajuste mejora la F1 de 28,2 a 39,5 (+11,3 puntos) y la precisión de 29,0 a 45,6, aunque el recall solo sube de 36,3 a 40,9: el agente entrenado lista menos nombres erróneos (8,0 frente a 12,3), pero no encuentra más respuestas.

Es relevante como evidencia empírica sobre cómo el RL con GRPO afecta al comportamiento de un agente único en tareas de recuperación multi-respuesta con contexto truncado, y como línea base para comparar con configuraciones multi-agente. No es un modelo de producto: el propio autor lo etiqueta como checkpoint de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B) |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens por llamada en la tarea de entrenamiento; límite de respuesta de 2.048 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors en precisión de entrenamiento; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (no se declaran idiomas en la model card; el modelo base Qwen3-4B es multilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers), 8,8 GB en `export/global_step_30/policy`; checkpoint del entrenador de 22,5 GB en `ckpt/global_step_30` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parámetros con licencia Apache-2.0, y se ajusta con aprendizaje por refuerzo mediante GRPO (Group Relative Policy Optimization) durante 30 pasos, partiendo del modelo sin entrenar. Cada paso utiliza 96 preguntas con 8 muestreos por pregunta, extraídas del split de entrenamiento de QAMPARI.

La tarea se construye así: cada pregunta viene acompañada de 108 pasajes (los que contienen las respuestas y los mejores resultados de una búsqueda por palabras clave). Como el conjunto supera los 8.192 tokens que el agente puede leer en una llamada, se le entrega la parte que cabe, en orden aleatorio mientras el prompt lo permita: aproximadamente 56 pasajes, que contienen de media el 56 % de las respuestas. El agente debe listar las respuestas y la recompensa es la F1 de su lista (2 × precisión × recall / (precisión + recall)), considerando correcto un nombre que coincide con una de las respuestas aceptadas. No se menciona en la información disponible el uso de RLHF, DPO ni datos adicionales de preentrenamiento.

## Capacidades

- Generación de texto y listado de entidades en respuesta a preguntas de tipo multi-respuesta (QAMPARI).
- Recuperación de respuestas a partir de un contexto documental truncado a 8.192 tokens por llamada.
- Comportamiento de agente único con una sola respuesta por pregunta; no está entrenado para uso en equipo.
- Capacidad observada de procesar el conjunto de pasajes por partes con notas propias en 6 llamadas (F1 40,9 frente a 37,7 del modelo sin entrenar).
- Capacidad observada de aprovechar el conjunto completo de 108 pasajes cuando se le proporciona fuera de las condiciones de entrenamiento (F1 44,8 frente a 26,6 del modelo sin entrenar).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada (el modelo base Qwen3-4B lo soporta, pero no se documenta su comportamiento tras el ajuste).
- Capacidades multilingües: no evaluadas ni documentadas en esta ficha.

## Casos de uso

- Evaluación de investigación en recuperación multi-respuesta: el modelo sirve como línea base de agente único para comparar con configuraciones multi-agente (como `commenv-task-many`) sobre el mismo benchmark QAMPARI, midiendo F1, precisión y recall.
- Estudio de efectos del RL con GRPO sobre calibración de respuestas: al reducir el número de nombres listados de 12,3 a 8,0 y aumentar la precisión de 29,0 a 45,6, permite analizar si el ajuste enseña al modelo a abstenerse de respuestas dudosas.
- Análisis de robustez ante truncado de contexto: el modelo puede usarse para medir cómo degrada el rendimiento cuando el contexto disponible contiene solo el 56 % de las respuestas, un escenario habitual en sistemas RAG con presupuesto de tokens limitado.
- Reproducción de experimentos de razonamiento multi-paso: la evaluación con 6 llamadas y notas propias (F1 40,9) permite estudiar estrategias de lectura por partes frente a lectura única.
- Investigación sobre cooperación entre agentes: el modelo puede desplegarse como una de las tres copias que comparten un tablero en el experimento multi-agente descrito por el autor, con F1 35,1 frente a 30,9 sin entrenar.
- Desarrollo de pipelines de extracción de entidades con presupuesto de contexto: como demostración técnica de un agente que debe listar todas las entidades relevantes de un corpus documental acotado, aunque no está pensado para producción.

## Benchmarks y rendimiento

Resultados sobre 800 preguntas reservadas (400 de dev y 400 de test), escala 0 a 100, agente único con la parte del conjunto de pasajes que cabe en una llamada:

| Métrica | Sin entrenar | Este modelo | Diferencia (intervalo 95 %) |
|---|---|---|---|
| F1 | 28,2 | 39,5 | +11,3 (9,7 a 12,9) |
| Recall (respuestas encontradas) | 36,3 | 40,9 | +4,6 (2,8 a 6,3) |
| Precisión (nombres listados correctos) | 29,0 | 45,6 | +16,6 (14,6 a 18,7) |
| Nombres en la lista | 12,3 | 8,0 | no disponible |

Sobre las 723 preguntas en las que ninguna respuesta alcanzó el límite de 2.048 tokens: F1 +8,7 (7,2 a 10,2), recall +1,2 (-0,4 a 2,8), precisión +14,1 (12,0 a 16,2).

Usos fuera de las condiciones de entrenamiento (F1; sin entrenar entre paréntesis):

| Configuración | Este modelo | Sin entrenar |
|---|---|---|
| Agente único que lee el conjunto por partes, un tercio por llamada con notas propias, 6 llamadas | 40,9 | 37,7 |
| Agente único con los 108 pasajes completos (más de lo que cabe en una llamada de entrenamiento) | 44,8 | 26,6 |
| Agente en equipo de tres copias con 36 pasajes cada una y tablero compartido | 35,1 | 30,9 |

Como equipo, el modelo queda 4,4 puntos por debajo de sí mismo en una sola llamada (intervalo 95 % de 2,9 a 5,8). Los intervalos se obtienen remuestreando las 800 preguntas 10.000 veces.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión de entrenamiento (safetensors, 8,8 GB de pesos): aproximadamente 9 GB solo para pesos; en la práctica, 10-12 GB con caché KV para contextos de 8.192 tokens.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia con contexto completo; RTX 4090 (24 GB) suficiente para el modelo en precisión de entrenamiento con contextos de 8.192 tokens.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en precisión de entrenamiento; en GPU de 12-16 GB requeriría cuantización (no publicada oficialmente).
- Opciones de despliegue: Transformers (código de carga documentado en la model card con `AutoModelForCausalLM` y `AutoTokenizer` apuntando al subdirectorio `export/global_step_30/policy`); vLLM, llama.cpp, Ollama y TGI son compatibles en teoría con el formato safetensors de Qwen3-4B, pero no se documentan en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 en QAMPARI (agente único) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mcemri/commenv-task-many-alone` (este modelo) | 4B | 8.192 tokens por llamada | 39,5 | Apache-2.0 | Hugging Face, checkpoint de investigación |
| Qwen/Qwen3-4B sin ajustar (base) | 4B | 8.192 tokens por llamada en esta tarea | 28,2 | Apache-2.0 | Hugging Face |
| `mcemri/commenv-task-many` (equipo de tres copias) | 3 × 4B | 8.192 tokens por llamada | no disponible para agente único; 35,1 como equipo en la evaluación descrita | Apache-2.0 | Hugging Face, checkpoint de investigación |

No se dispone de datos comparativos con otros modelos de la misma categoría (agentes de recuperación multi-respuesta) en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un producto: el autor lo declara explícitamente y no está pensado para uso en producción.
- El ajuste mejora la precisión pero no el recall: el agente entrenado encuentra solo un 4,6 % más de respuestas que el modelo sin entrenar, por lo que no resuelve el problema de recuperación incompleta cuando el contexto está truncado.
- El modelo se entrena con solo el 56 % de las respuestas presentes en el contexto (56 pasajes de 108), lo que introduce una limitación estructural de cobertura.
- En la evaluación, 77 de las 800 preguntas alcanzaron el límite de 2.048 tokens de respuesta, lo que puede sesgar las métricas en esos casos.
- El comportamiento como miembro de un equipo (F1 35,1) es inferior al de agente único (39,5), por lo que no debe usarse en configuraciones multi-agente sin reentrenamiento.
- No se documentan sesgos conocidos, idiomas soportados ni evaluación de alucinación más allá de las métricas de precisión y recall de QAMPARI.
- La licencia Apache-2.0 permite uso comercial, pero al derivar de Qwen3-4B conviene verificar las condiciones del modelo base.
- No se publican cuantizaciones oficiales ni datos de latencia o throughput, lo que dificulta estimar costes de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-many-alone
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo de control multi-agente: https://huggingface.co/mcemri/commenv-task-many
- Benchmark QAMPARI: https://github.com/samsam3232/qampari
- Código, resultados y conversaciones evaluadas: https://github.com/mert-cemri/mas_research (carpeta `marl`)
