# mcemri/commenv-task-pile-partbypart-try1

## Resumen
Este repositorio contiene un punto de control de investigación derivado de Qwen/Qwen3-4B, entrenado con aprendizaje por refuerzo (GRPO) para una tarea de lectura fragmentada de un "pile" de 108 párrafos de Wikipedia y respuesta a preguntas de HotpotQA y MuSiQue como un único agente. El autor (mcemri) lo publica explícitamente como "punto de control de investigación, no un producto", y advierte de un fallo en el diseño del entrenamiento que lo invalida como muestra de un agente entrenado para leer por partes: el recompensa se aplicaba a la última llamada y solo se propagaba a una llamada anterior en los primeros L tokens, donde L es la longitud de la respuesta final, lo que provocó que solo el 7% de los tokens de las llamadas de escritura de notas recibieran entrenamiento.

El resultado es un modelo que aprendió a responder en unos 10 tokens (frente a los 70-140 del modelo sin entrenar en la llamada de respuesta) y que rinde ligeramente por debajo del no entrenado en la configuración para la que fue entrenado: 40,2% frente a 41,4% en 800 preguntas reservadas, con un intervalo del 95% de -4,2 a +2,1 puntos. Su relevancia es metodológica: sirve como control negativo frente a la ejecución corregida (mcemri/commenv-task-pile-partbypart) y frente al entrenamiento en equipo de tres agentes (mcemri/commenv-task-pile), documentando cómo un error de asignación de recompensa en RL multi-paso degrada el comportamiento sin impedir el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen/Qwen3-4B) |
| Parametros totales | no disponible (heredados de Qwen3-4B; el README no los indica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens por llamada (límite de lectura indicado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (8,8 GB en `export/global_step_30/policy`) y checkpoint del entrenador en `ckpt/global_step_30` (22,5 GB con estado del optimizador) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-4B y se ajusta con GRPO (aprendizaje por refuerzo con política de grupo) durante 30 pasos, con 32 preguntas y 8 reproducciones por paso. La tarea simula un agente único que recibe una pregunta de HotpotQA o MuSiQue junto con un pile de 108 párrafos de Wikipedia, de los cuales solo 2 a 4 son necesarios; el pile completo excede los 8.192 tokens de lectura por llamada. Cada llamada muestra un tercio del pile (36 párrafos) junto con las notas acumuladas del agente (máximo 96 tokens); seis llamadas muestran cada tercio dos veces y la última produce la respuesta. La recompensa se asigna únicamente a la respuesta final.

El fallo documentado reside en la asignación de recompensa: se pasa a una llamada anterior solo sobre los primeros L tokens de esa llamada, siendo L la longitud de la respuesta final. Como las respuestas finales quedaron en torno a 10 tokens y las llamadas de notas ocupan unos 180 tokens, solo el 7% de los tokens de estas últimas recibió entrenamiento (medido en `commenv/calib/chain_cover.py`). La llamada de respuesta sí se entrenó completa. Por ello, el autor califica los resultados como no representativos de un agente entrenado a leer por partes. La ejecución corregida para el mismo experimento es mcemri/commenv-task-pile-partbypart, que alcanza el 44,5% en seis llamadas (4,2 puntos por encima de esta ejecución, intervalo del 95% de 1,5 a 7,1).

## Capacidades
- Generación de respuestas a preguntas de razonamiento multi-salto sobre documentos: HotpotQA y MuSiQue.
- Lectura fragmentada de un corpus de 108 párrafos en seis llamadas con memoria externa en forma de notas de hasta 96 tokens.
- Escritura de notas intermedias (aunque apenas entrenada en esta ejecución).
- Aprendizaje por refuerzo con GRPO sobre recompensa final (documentado en la model card).
- Capacidades heredadas de Qwen3-4B (multilingüe, código, instrucciones, etiquetas think) no verificadas ni evaluadas en esta ejecución.
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso
- Reproducción de experimentos de RL multi-paso: este punto de control sirve para verificar el efecto de un error de propagación de recompensa sobre la longitud de las respuestas y el rendimiento en la tarea, comparándolo con la ejecución corregida.
- Control negativo en estudios de agentes: permite cuantificar cuánto degrada un agente su rendimiento cuando solo se entrena la llamada final, sin necesidad de reentrenar desde cero.
- Investigación sobre memoria externa en agentes: útil para estudiar cómo un límite de 96 tokens en las notas y un contexto de 8.192 tokens por llamada condicionan la estrategia de lectura de un corpus largo.
- Análisis de colapso de longitud de respuesta: el modelo es un caso claro de reducción de la longitud media de respuesta (de 70-140 a ~10 tokens) inducida por la recompensa, útil para calibrar penalizaciones de longitud o formatos de recompensa.
- Evaluación de metodologías de RL para QA multi-salto: como referencia en comparaciones entre un agente único (6 llamadas, 33.000 tokens por pregunta) y un equipo de tres agentes (~12 llamadas, 82.000 tokens).
- Estudio de eficiencia frente a precisión: integrar este punto de control en comparativas de coste computacional por pregunta, dado que el agente consume menos llamadas y tokens que el equipo de tres.
- No se recomienda su uso en producción: el propio autor lo declara punto de control de investigación, no producto.

## Benchmarks y rendimiento
Evaluación sobre 800 preguntas reservadas (400 HotpotQA, 400 MuSiQue), porcentaje de respuestas correctas; intervalos del 95% obtenidos remuestreando las 800 preguntas 10.000 veces.

| Modo de uso | Sin entrenar | Este modelo | Diferencia (IC 95%) |
|---|---|---|---|
| Un agente, por partes, 6 llamadas (configuración de entrenamiento) | 41,4% | 40,2% | -1,1 puntos (-4,2 a 2,1) |
| Un agente, por partes, 3 llamadas | 35,5% | 33,1% | -2,4 puntos (-5,2 a 0,4) |
| Un agente, una llamada, pile completo (límite mayor que en entrenamiento) | 43,0% | 31,1% | -11,9 puntos (-15,1 a -8,6) |
| Un agente, una llamada, la parte que cabe | 30,1% | 23,3% | -6,9 puntos (-9,8 a -4,2) |
| Equipo de tres | 29,6% | 30,3% | +0,7 puntos (-1,8 a 3,2) |

Datos adicionales de la model card:
- La ejecución corregida (mcemri/commenv-task-pile-partbypart) alcanza el 44,5% en seis llamadas, 4,2 puntos por encima de esta ejecución (IC 95%: 1,5 a 7,1).
- El equipo de tres entrenado en estos piles (media de dos semillas) acierta el 34,1%, 6,2 puntos por debajo de este agente en seis llamadas (IC 95%: 3,5 a 8,8). El equipo emplea ~12 llamadas y 82.000 tokens por pregunta; este agente, 6 llamadas y 33.000 tokens.
- Longitud de respuesta: este modelo responde en ~10 tokens; el no entrenado, en 70-140 tokens en la llamada de respuesta de las seis, y en 200-370 tokens con una sola llamada. Con una llamada, este modelo queda 7 a 12 puntos por debajo del no entrenado.
- Resultados correspondientes a una única ejecución y una única semilla.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita en la model card; el export en safetensors ocupa 8,8 GB, por lo que se deduce un peso aproximado de 8,8 GB en precisión original.
- El repositorio completo ocupa 33,0 GB, de los cuales 22,5 GB corresponden al checkpoint del entrenador (`ckpt/global_step_30`, pesos y estado del optimizador) y solo son necesarios para continuar el entrenamiento.
- GPU recomendadas: no disponible; no hay información sobre modelo de GPU, consumo ni throughput.
- Cabe en GPU de consumo: no disponible; no se documenta la cuantización ni el reparto por GPU.
- Opciones de despliegue: Transformers, mediante `AutoModelForCausalLM` y `AutoTokenizer` con subcarpeta `export/global_step_30/policy`, tal y como indica la model card. No se documenta argumento de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (6 llamadas, 800 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (mcemri/commenv-task-pile-partbypart-try1) | no disponible | 8.192 tokens por llamada | 40,2% | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| mcemri/commenv-task-pile-partbypart (ejecución corregida) | no disponible | 8.192 tokens por llamada | 44,5% | apache-2.0 (según ejecución base; no confirmado en el texto) | Hugging Face |
| mcemri/commenv-task-pile (equipo de tres) | no disponible | 8.192 tokens por llamada | 34,1% (media de dos semillas) | no disponible | Hugging Face |
| Qwen/Qwen3-4B sin entrenar | no disponible en el texto | no disponible en el texto | 41,4% | apache-2.0 | Hugging Face |

No se dispone de comparativas con otros modelos fuera de la familia de ejecuciones del autor.

## Limitaciones y advertencias
- Punto de control de investigación, no un producto: el autor indica explícitamente que la ejecución tiene un fallo en el entrenamiento y se conserva solo como registro.
- El sesgo de recompensa sobre los primeros L tokens de las llamadas intermedias hizo que solo el 7% de los tokens de las llamadas de notas se entrenara; los resultados no validan la lectura por partes.
- Comportamiento degradado en una llamada: el modelo cae 11,9 puntos respecto al no entrenado con el pile completo y 6,9 puntos con la parte que cabe, además de reducir la longitud de respuesta a ~10 tokens.
- Riesgo de respuestas truncadas o incompletas por la compresión de longitud aprendida.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de idioma: no disponible; no se especifican idiomas soportados.
- Restricciones de licencia: apache-2.0 en el repositorio, heredada de Qwen/Qwen3-4B; no se detallan restricciones adicionales para uso comercial.
- Los resultados provienen de una sola ejecución y una sola semilla, con intervalos amplios que incluyen cero en las configuraciones de 6 y 3 llamadas.
- El checkpoint de `trainer_state.pt` no está incluido, lo que puede complicar la reanudación exacta del entrenamiento.
- 0 descargas y 0 likes en el momento de la consulta.

## Enlaces
- Repositorio principal: https://huggingface.co/mcemri/commenv-task-pile-partbypart-try1
- Ejecución corregida: https://huggingface.co/mcemri/commenv-task-pile-partbypart
- Control para la variante en equipo: https://huggingface.co/mcemri/commenv-task-pile
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código, ficheros de resultados y conversaciones puntuadas: https://github.com/mert-cemri/mas_research (carpeta `marl`)
