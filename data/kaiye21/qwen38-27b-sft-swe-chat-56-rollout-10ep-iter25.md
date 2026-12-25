# kaiye21/qwen38-27b-sft-swe-chat-56-rollout-10ep-iter25

## Resumen

Qwen3.8-27B SWE-chat SFT (checkpoint de iteración 25) es un ajuste fino supervisado (SFT) de parámetros completos publicado por el usuario kaiye21 sobre el modelo base Qwen3.8-27B. La particularidad de este experimento es que el entrenamiento emplea, para cada una de las 56 tareas consideradas, una trayectoria de "rollout exitoso" generada tras la construcción de la tarea, en lugar de las transcripciones limpias originales de las sesiones SWE-chat v2. El objetivo es comparar de forma controlada cómo afecta la estrategia de datos al rendimiento en tareas de ingeniería de software conversacional.

El repositorio pesa 54,7 GB y se distribuye en formato safetensors con la etiqueta de modelo `qwen3_5_text` (arquitectura de tipo transformer de la familia Qwen). El checkpoint corresponde al paso de optimizador 25 sobre un total de 40, equivalente a aproximadamente 6,25 épocas de un entrenamiento de 10 épocas. El contexto con el que se entrenó es de 262.144 tokens, lo que indica que el modelo está preparado para ventanas de contexto muy largas, habituales en flujos de trabajo de agente sobre código.

Su relevancia actual radica en dos aspectos: por un lado, documenta la receta de entrenamiento (BF16, batch global 4, TP 2, CP 4, AdamW, warmup de 15 pasos y decaimiento coseno de 5e-6 a 5e-7) y la pérdida final (0,089547 con tasa de aprendizaje de 3,44529e-06), lo que facilita reproducir o comparar el experimento; por otro, el modelo conserva los 15 tensores MTP (multi-token prediction) del modelo base, una característica de las arquitecturas Qwen recientes que puede aprovecharse para decodificación especulativa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen (tag `qwen3_5_text`), con 15 tensores MTP heredados del base |
| Parametros totales | no disponible (el recuento no está verificado y el autor no infiere tamaño a partir de los pesos) |
| Parametros activos | no disponible (no se indica que sea un MoE en la información disponible) |
| Longitud de contexto | 262.144 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria / framework | transformers |
| Tarea | text-generation |
| Tamano del repositorio | 54,7 GB |
| Checkpoint | Paso de optimizador 25/40 (~6,25 epocas) |

## Arquitectura y entrenamiento

El modelo parte del base Qwen3.8-27B y se somete a un ajuste fino supervisado de parámetros completos (full-parameter SFT) en BF16, sin民营企业 adaptadores de bajo rango. El entrenamiento se ejecuta con un batch global de 4, paralelismo de tensores TP=2 y paralelismo de contexto CP=4, optimizer AdamW, 15 pasos de warmup y una planificación de tasa de aprendizaje coseno de 5e-6 a 5e-7. Se completan 10 épocas; el checkpoint publicado corresponde al paso 25 del optimizador (aproximadamente 6,25 épocas) y alcanza una pérdida de 0,089547 con LR=3,44529e-06.

Los datos de entrenamiento consisten en 56 tareas emparejadas y, en este grupo (rollout), 14 paquetes (packs) con 438.714 tokens supervisados por época. A diferencia del grupo comparador, que usa transcripciones limpias de SWE-chat v2 directamente, aquí cada tarea se entrena con una trayectoria de rollout exitoso obtenida después de la construcción de la tarea. La ventana de contexto durante el entrenamiento es de 262.144 tokens. La exportación mantiene los 15 tensores de predicción multi-token (MTP) del base, lo que habilita técnicas de decodificación especulativa si el runtime lo soporta. No se reporta RLHF, DPO ni otra etapa de alineación posterior.

## Capacidades

- Generación de texto conversacional y multi-turno, con contexto de hasta 262.144 tokens.
- Resolución de tareas de ingeniería de software (SWE-chat): depuración, edición de código, seguimiento de instrucciones técnicas.
- Razonamiento multi-paso y trayectorias de agente (el entrenamiento se realizó sobre rollouts, es decir, trayectorias completas de ejecución).
- Formato conversacional compatible con endpoints (`endpoints_compatible`), orientado a integración con APIs de chat.
- Predicción multi-token (MTP) gracias a la conservación de los 15 tensores heredados del base.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible (pipeline solo de text-generation).

## Casos de uso

- Asistente de resolución de incidencias en repositorios: el modelo puede analizar conversaciones largas sobre un problema de código, mantener el hilo a lo largo de cientos de miles de tokens y proponer ediciones concretas, gracias a su contexto de 262.144 tokens y al entrenamiento específico sobre transcripciones SWE-chat.
- Agente de corrección automática en pipelines de revisión: dado un fallo de CI, el modelo sigue una trayectoria de depuración multi-paso hasta producir un parche; su entrenamiento sobre rollouts exitosos lo hace adecuado para flujos de tipo agente.
- Generación de planes de ejecución para tareas de software: en un orquestador de agentes, el modelo actúa como planificador que descompone la tarea en subtareas y las asigna a herramientas o subagentes.
- Asistente conversacional para desarrolladores en IDE o chat interno: integración como modelo de chat con `text-generation` mediante endpoints compatibles, resolviendo dudas de código en conversaciones multi-turno.
- Simulación de sesiones de soporte técnico con casos reales: el modelo puede generar respuestas plausibles en hilos de discusión sobre bugs, útil para generar datos sintéticos o evaluar sistemas de soporte.
- Investigación sobre calidad de datos de SFT: al ser un experimento controlado (rollouts frente a transcripciones originales), sirve como referencia para estudiar cómo la elección de trayectorias afecta al rendimiento.
- Evaluación de decodificación especulativa: los tensores MTP permiten probar técnicas de aceleración en runtimes compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la pérdida de entrenamiento en el paso 25 (0,089547) y la tasa de aprendizaje asociada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable, ya que no se ha publicado el recuento de parámetros ni se ha verificado el tamaño del modelo; el repositorio ocupa 54,7 GB en safetensors, lo que da una cota inferior del espacio necesario en disco y sugiere una huella significativa en memoria si se carga en BF16.
- GPU recomendadas: no disponible; por el tamaño del repositorio, modelos de decenas de miles de millones de parámetros suelen requerir GPUs de datacenter (A100 80 GB, H100, etc.) o paralelismo de tensores, pero no hay datos confirmados.
- ¿Cabe en GPU de consumo? no disponible; sin recuento de parámetros verificado no es posible determinarlo.
- Opciones de despliegue: transformers es el runtime declarado; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.
- Nota sobre el entrenamiento: se usó TP=2 y CP=4, lo que sugiere que la ejecución del entrenamiento requería al menos 2 GPUs con paralelismo de tensores y 4 con paralelismo de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B SWE-chat SFT (rollout, iter 25) | no disponible | 262.144 | no disponible (pérdida SFT 0,0895) | Apache 2.0 | Hugging Face |
| Grupo comparador (Qwen3.8-27B SWE-chat SFT con transcripciones originales) | no disponible | 262.144 | no disponible | no disponible | Mencionado en la model card, sin enlace |
| Qwen3.8-27B base | no disponible | no disponible | no disponible | no disponible | Referenciado como base, sin enlace |

La información disponible no permite una comparativa cuantitativa con otros modelos de la misma categoría. El único contraste documentado es con el grupo de entrenamiento emparejado que usa transcripciones originales de SWE-chat v2 en lugar de rollouts exitosos.

## Limitaciones y advertencias

- Sesgos conocidos: no se reportan en la información disponible.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documenta ninguna mitigación específica (no hay etapa de RLHF ni DPO en la receta).
- Contexto e idiomas: el contexto de entrenamiento es de 262.144 tokens, pero los idiomas soportados no están documentados.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B, que no se detallan en la información disponible.
- Caveat de producción: es un checkpoint intermedio (paso 25 de 40, ~6,25 de 10 épocas) de un experimento de investigación sobre 56 tareas; no está pensado como modelo final lista para producción y su generalización fuera de esos datos es incierta.
- El recuento de parámetros no está verificado y el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él.
- No se han publicado benchmarks que permitan validar su rendimiento frente al base o a otros modelos.
- La model card no indica si el modelo soporta tool calling ni capacidades multimodales; asumir que sí sería incorrecto.

## Enlaces

- Hugging Face: https://huggingface.co/kaiye21/qwen38-27b-sft-swe-chat-56-rollout-10ep-iter25
