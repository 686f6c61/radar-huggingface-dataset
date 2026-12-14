# ITLL/UserLM-8b

## Resumen

UserLM-8b es un modelo de lenguaje especializado en simular el rol de "usuario" en una conversación, en lugar del rol de "asistente" que es el objetivo habitual de la mayoria de LLMs. Desarrollado por Tarek Naous, Philippe Laban, Wei Xu y Jennifer Neville en Microsoft Research, el modelo se ha entrenado para predecir los turnos del usuario en un corpus de conversaciones reales (WildChat-1M), lo que le permite generar intervenciones de usuario mas realistas que las que se obtendrian simplemente instruyendo a un modelo asistente para que actue como usuario.

El modelo parte de meta-llama/Llama-3.1-8B y se ha afinado para recibir una unica entrada: la "intencion de tarea" (task intent) que define el objetivo de alto nivel que debe perseguir el simulador de usuario. A partir de ahi, UserLM-8b puede generar un primer turno de usuario, generar turnos de seguimiento a partir del estado de la conversacion y emitir un token especial de fin de conversacion cuando considera que el dialogo ha concluido. Su relevancia actual radica en la evaluacion de asistentes LLM: permite construir entornos de simulacion mas realistas para medir el rendimiento de asistentes frente a usuarios reales.

Con 8.030 millones de parametros y una licencia MIT, el modelo esta pensado exclusivamente para investigacion y no como asistente de proposito general. Su publicacion se acompana del paper arXiv:2510.06552, que documenta los experimentos de robustez y las limitaciones del enfoque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama-3.1-8B) |
| Parametros totales | 8.030.269.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama-3.1-8B, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

UserLM-8b es un fine-tuning de meta-llama/Llama-3.1-8B, un transformer decoder-only de 8.000 millones de parametros. El entrenamiento se realiza sobre allenai/WildChat-1M, un corpus de conversaciones reales, con el objetivo de predecir los turnos del usuario en lugar de los del asistente. Esta inversion del objetivo de entrenamiento es la innovacion central: en lugar de optimizar para responder, el modelo optimiza para formular peticiones, aclaraciones y seguimientos propios de un usuario humano.

El modelo incorpora un token especial `<|endconversation|>` que le permite senalar el final del dialogo cuando considera que la tarea se ha completado o la conversacion ha llegado a su fin. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos deben consultarse en el paper arXiv:2510.06552. La generacion recomendada por el autor utiliza muestreo con top_p=0.8, temperature=1 y max_new_tokens=10 para el ejemplo de primer turno, con bad_words_ids para bloquear el token de fin de conversacion cuando no procede.

## Capacidades

- Simulacion del rol de usuario en conversaciones multi-turno a partir de una intencion de tarea.
- Generacion del primer turno de usuario a partir de la intencion de tarea definida en el mensaje de sistema.
- Generacion de turnos de seguimiento condicionados al estado de la conversacion (uno o varios intercambios usuario-asistente).
- Emision del token `<|endconversation|>` para finalizar la simulacion cuando la conversacion ha concluido.
- Adherencia al rol de usuario y a la intencion inicial con robustez medida en el paper (aunque no perfecta, inferior al 100 %).
- Capacidad de introducir requisitos y restricciones adicionales no especificados en la intencion, lo que diversifica las condiciones de simulacion (con el riesgo asociado de alucinacion).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; el modelo esta disenado para un unico rol conversacional.
- Capacidades multilingues: limitadas al ingles; el autor advierte que el rendimiento en otros idiomas puede variar.
- Capacidades especiales: token de fin de conversacion, entrenamiento especifico para el rol de usuario.

## Casos de uso

- Evaluacion de asistentes LLM con usuarios simulados: UserLM-8b puede generar conversaciones multi-turno realistas frente a un asistente para medir su rendimiento en escenarios proximos a usuarios reales, tal como se describe en la Seccion 4 del paper.
- Generacion de datos sinteticos de conversacion: combinado con un modelo asistente, permite producir dialogos etiquetados para entrenamiento o ajuste fino de asistentes.
- Pruebas de robustez de asistentes: al introducir requisitos adicionales o cambiar de tema, el modelo ayuda a comprobar como responde el asistente ante usuarios impredecibles.
- Modelado de usuario: prediccion de respuestas de un usuario ante un conjunto de preguntas, como direccion de investigacion futura descrita en el paper.
- Base para modelos juez (LLM-as-a-judge): el modelo puede servir como punto de partida para ajuste fino orientado a evaluacion automatizada.
- Simulacion de escenarios de atencion al cliente: generar interacciones de usuario con distintos niveles de detalle y objetivos para validar flujos de soporte antes de desplegarlos.
- Investigacion academica sobre dinamicas conversacionales: estudio de como los usuarios formulan peticiones, aclaran dudas y cierran conversaciones en corpus reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 8.000 millones de parametros en precision completa (fp16), se requieren aproximadamente 16 GB de VRAM solo para los pesos, sin contar cache KV ni overhead.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo es compatible con GPUs de 24 GB o superiores en fp16 (por ejemplo, RTX 4090, A100, H100); en cuantizaciones de 8 bits o 4 bits podria caber en GPUs consumer de 12-16 GB, aunque el autor no publica cuantizaciones oficiales.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) en fp16; en GPUs de 16 GB requeriria cuantizacion, no confirmada por el autor.
- Opciones de despliegue: el ejemplo de la model card usa transformers con `trust_remote_code=True` y `.to("cuda")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ITLL/UserLM-8b | 8.030 M | no disponible | Simulador de usuario | MIT | Hugging Face |
| meta-llama/Llama-3.1-8B | 8.030 M | 128K (segun Llama 3.1) | Asistente general | Llama 3.1 Community License | Hugging Face |
| microsoft/Phi-4 | no disponible en la informacion | no disponible | Asistente general | no disponible en la informacion | Hugging Face |

La comparativa directa con otros simuladores de usuario no esta disponible en la informacion proporcionada. La diferencia principal frente a Llama-3.1-8B y Phi-4 es el rol objetivo: UserLM-8b no es un asistente y no debe evaluarse como tal.

## Limitaciones y advertencias

- No es un asistente LLM: no esta disenado para responder peticiones de usuarios finales; para tareas de asistencia es preferible un modelo como microsoft/Phi-4.
- Robustez imperfecta: el modelo puede desviarse ocasionalmente del rol de usuario o de la intencion de tarea inicial (robustez inferior al 100 % segun la Seccion 3 del paper).
- Alucinacion de requisitos: puede introducir hechos o restricciones no presentes en la intencion de tarea, lo que puede ser beneficioso (diversifica la simulacion) o perjudicial (si entra en conflicto con la intencion). Se recomienda definir intenciones lo mas especificas posible.
- Idioma: disenado y probado en ingles; el rendimiento en otros idiomas puede variar y debe evaluarse con hablantes nativos y expertos.
- Sesgos heredados: el modelo hereda sesgos, errores y omisiones de su modelo base y de los datos de entrenamiento (WildChat-1M), que pueden amplificarse por interpretaciones generadas por IA.
- Uso comercial: aunque la licencia es MIT, el autor no recomienda su uso en aplicaciones comerciales o del mundo real sin pruebas y desarrollo adicionales; se publica con fines de investigacion.
- Seguridad: no se ha realizado un esfuerzo sistematico para proteger los sistemas que usen UserLM frente a vulnerabilidades de seguridad.
- Datos no disponibles: no se especifican la longitud de contexto efectiva, las cuantizaciones oficiales, el numero de tokens de entrenamiento ni los detalles de RLHF/DPO.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/UserLM-8b
- Modelo original en Microsoft: https://huggingface.co/microsoft/UserLM-8b
- Paper: https://arxiv.org/abs/2510.06552
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/WildChat-1M
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
