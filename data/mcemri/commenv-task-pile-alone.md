# mcemri/commenv-task-pile-alone

## Resumen

`mcemri/commenv-task-pile-alone` es un checkpoint de investigación publicado por el autor independiente mcemri (Mert Cemri) sobre el modelo base Qwen/Qwen3-4B. No es un modelo de propósito general ni un producto: es el brazo de control de un experimento de aprendizaje por refuerzo multiagente. En concreto, se entrena una sola copia de Qwen3-4B mediante GRPO (30 pasos) para responder preguntas de HotpotQA y MuSiQue leyendo únicamente la parte de un montón de 108 párrafos de Wikipedia que cabe en una sola llamada de 8.192 tokens.

El problema que aborda es el razonamiento sobre contextos que exceden la ventana del modelo: el montón completo no cabe en una llamada, de modo que el agente recibe solo los párrafos que entran (61 de media durante el entrenamiento). El checkpoint sirve como referencia para comparar con `mcemri/commenv-task-pile`, donde tres copias del mismo modelo colaboran como equipo sobre los mismos montones. La relevancia es metodológica: permite aislar cuánto aporta la comunicación entre agentes frente al rendimiento de un único agente con el mismo presupuesto de lectura y de cómputo.

Arquitectura y tamaño heredados de Qwen3-4B: transformer denso de aproximadamente 4.000 millones de parámetros, pesos en safetensors (8,8 GB en el export de Transformers) y licencia Apache-2.0. El repositorio ocupa 33 GB porque incluye además el checkpoint del entrenador con estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B), ajustada con GRPO |
| Parametros totales | ~4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens por llamada del agente (presupuesto de lectura del entorno); ventana nativa del base no especificada en la model card |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en el export) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (export/global_step_30/policy, 8,8 GB); checkpoint del entrenador en ckpt/global_step_30 (22,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso, y se ajusta con aprendizaje por refuerzo mediante GRPO durante 30 pasos, comenzando desde el modelo sin entrenar. La tarea de entrenamiento consiste en responder una pregunta de HotpotQA o MuSiQue a partir de un montón de 108 párrafos de Wikipedia, de los cuales solo dos a cuatro son necesarios para la respuesta y el resto provienen de otras preguntas. Como el montón excede los 8.192 tokens que el agente puede leer en una llamada, el entorno le entrega los párrafos en orden aleatorio hasta agotar el presupuesto (61 párrafos de media en entrenamiento); en el 30% de las preguntas de entrenamiento todos los párrafos necesarios quedan dentro de esa porción.

Cada paso de entrenamiento usa 96 preguntas con 8 repeticiones (plays) por pregunta, el mismo número de plays que un paso de la ejecución en equipo. La recompensa se asigna únicamente a la respuesta final del propio agente, sin señal intermedia de comunicación. No se documentan en la model card detalles sobre composición del dataset más allá de las fuentes citadas, ni sobre fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto y respuesta a preguntas extractivas y multihop sobre documentos (HotpotQA, MuSiQue).
- Razonamiento sobre contexto parcial: localizar y combinar evidencia cuando solo una parte del corpus cabe en la ventana.
- Lectura de hasta 8.192 tokens por llamada dentro del entorno de entrenamiento.
- Herencia de las capacidades del base Qwen3-4B (generación, código, matemáticas, multilingüismo), aunque el ajuste RL se limita a la tarea descrita y no se evalúan esas capacidades en la model card.
- Modo de agente único: emite una sola respuesta por pregunta, sin diálogo entre agentes ni tool calling documentado.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación en RL multiagente: sirve como brazo de control para medir la contribución de la comunicación comparándolo con `commenv-task-pile`, que entrena tres copias como equipo sobre los mismos montones.
- Reproducción de experimentos: el código, los ficheros de resultados y todas las conversaciones puntuadas están en el repositorio GitHub del autor (carpeta `marl`), lo que permite replicar el pipeline de evaluación.
- Estudio de robustez ante contexto truncado: el montón se entrega en orden aleatorio y parcial, de modo que el modelo es útil para analizar cómo degrada el rendimiento cuando falta evidencia.
- Baseline para QA multihop: con 36,9% y 32,9% de acierto en montones de 81 y 108 párrafos respectivamente, constituye una referencia cuantificada para comparar métodos de recuperación o de colaboración.
- Evaluación de estrategias de selección de párrafos: al conocerse que solo el 30% de las preguntas de entrenamiento incluyen todos los párrafos necesarios, el checkpoint permite estudiar el efecto de políticas de ordenación o filtrado del contexto.
- Docencia y divulgación: ejemplo reproducible de ajuste GRPO sobre un modelo de 4B con presupuesto de cómputo reducido (30 pasos).

## Benchmarks y rendimiento

Resultados sobre 800 preguntas reservadas (400 HotpotQA, 400 MuSiQue), midiendo respuestas correctas cuando un agente lee la parte del montón que cabe en una llamada:

| Monton | Sin entrenar | Este modelo | Diferencia (intervalo 95%) |
|---|---|---|---|
| 81 parrafos | 34,1% | 36,9% | +2,8 puntos (0,4 a 5,2) |
| 108 parrafos | 30,1% | 32,9% | +2,8 puntos (0,4 a 5,1) |

El intervalo se obtiene remuestreando las 800 preguntas 10.000 veces. No se publican resultados de MMLU, HumanEval, GSM8K ni de otras tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 8-9 GB para los pesos del export de 8,8 GB, más overhead de activaciones y caché KV para 8.192 tokens.
- Cabe en GPU de consumo con 12-16 GB o más (por ejemplo, RTX 4080, RTX 4090, RTX 3090) en bf16; en GPUs de 8 GB requeriría cuantización, no publicada en el repo.
- GPU de datacenter recomendadas para evaluación a escala: A100, H100 o L40S.
- Despliegue: carga estándar con Transformers (`AutoModelForCausalLM.from_pretrained` con `subfolder="export/global_step_30/policy"`); compatible con vLLM, TGI o llama.cpp si se convierte a los formatos correspondientes, aunque no se proporcionan pesos GGUF.
- Reanudación de entrenamiento: requiere el checkpoint del entrenador (22,5 GB, pesos más estado del optimizador) y el fichero `trainer_state.pt`, que no está incluido en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (task-pile-alone) | ~4B | 8.192 tokens por llamada | 36,9% (81 parrafos) / 32,9% (108 parrafos) | Apache-2.0 | Hugging Face, 0 descargas |
| mcemri/commenv-task-pile | ~4B x 3 copias | 8.192 tokens por llamada y agente | No disponible en esta ficha; es el experimento de equipo frente al que sirve de control | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (sin ajustar) | ~4B | No especificado en esta ficha | 34,1% (81) / 30,1% (108) | Apache-2.0 | Hugging Face |

No se dispone de comparaciones con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación, no un producto: el autor lo describe explícitamente como tal y no está pensado para uso en producción.
- El ajuste RL es muy corto (30 pasos) y específico de la tarea; la mejora medida es de +2,8 puntos con un intervalo de confianza que roza el cero (0,4 a 5,2), por lo que la ganancia es modesta.
- El agente solo ve la parte del montón que cabe en 8.192 tokens y los párrafos llegan en orden aleatorio; en el 70% de las preguntas de entrenamiento falta al menos un párrafo necesario.
- No se documentan evaluaciones de sesgo, alucinación ni robustez fuera del benchmark de QA multihop.
- Idiomas soportados no disponibles; el entrenamiento se realiza sobre preguntas en inglés de HotpotQA y MuSiQue.
- El repositorio incluye un checkpoint del entrenador de 22,5 GB sin `trainer_state.pt`, lo que complica la reanudación exacta del entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero al tratarse de un artefacto de investigación la idoneidad para producción no está avalada por el autor.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-pile-alone
- Experimento de equipo (control comparado): https://huggingface.co/mcemri/commenv-task-pile
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código, resultados y conversaciones puntuadas (carpeta `marl`): https://github.com/mert-cemri/mas_research
