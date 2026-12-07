# CobuildX-AI/tool-select-judge-2b

## Resumen

tool-select-judge-2b es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por CobuildX-AI, que actúa como juez especializado en evaluar si un agente de IA ha seleccionado la herramienta correcta en un paso concreto de una conversación. El modelo devuelve una respuesta binaria (1 = correcto, 0 = incorrecto) junto con una puntuación de confianza, y evalúa únicamente la elección de la herramienta, no los valores de sus argumentos. Resuelve un problema específico en el desarrollo de agentes: la evaluación automática y a escala de trazas de tool calling sin necesidad de anotación humana.

La versión actual, v0.2, se entrenó sobre 27.596 ejemplos reales y se distribuye como adaptador PEFT en formato safetensors, con un tamaño de repositorio de 0,1 GB. Al apoyarse en un modelo base de 2.000 millones de parámetros, el coste de inferencia es bajo, lo que permite puntuar trazas completas llamando al juez una vez por cada paso de tool call. Está pensado para pipelines de evaluación de agentes, no para generación de texto general.

Su relevancia actual radica en que ofrece una alternativa ligera y de licencia permisiva (Apache-2.0) a los jueces basados en modelos grandes, con un rendimiento declarado superior a Jev 1.13 en precisión sobre conjuntos de test retenidos y, especialmente, en la detección de llamadas a herramientas inexistentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-2B tiene 2.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Evaluado con prompts de hasta 2.048 tokens; la ventana máxima del modelo base no se especifica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango aplicado sobre Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parámetros. La librería declarada es PEFT y el adaptador se inicializa sobre `meta` antes de cargar sus pesos guardados en la versión v0.2. La construcción de los prompts se realiza mediante `prompt.py`, que reproduce exactamente el formato con el que se entrenó el modelo; este detalle es crítico porque el juez depende de la disposición exacta de las herramientas, el historial de conversación y la llamada seleccionada.

El entrenamiento se realizó sobre 27.596 ejemplos reales de tool calling. No se especifica en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO. Los conjuntos de evaluación empleados (test retenido de 3.904 llamadas, multi-turno de 1.028 llamadas y el subconjunto TRBench de 1.910 llamadas) están balanceados al 50 % correctas / 50 % incorrectas y no se usaron en entrenamiento. El modelo base Qwen3.5-2B incorpora por diseño las capacidades del modelo original, pero el adaptador está especializado exclusivamente en la tarea de juicio de selección de herramientas.

## Capacidades

- Evaluación binaria de selección de herramientas: devuelve `answer` (1 o 0), `confidence`, `probability_right` y `latency_ms`.
- Juicio sobre un único paso de tool call, incluyendo el caso en que el agente no llama a ninguna herramienta (`picked=[]`).
- Procesamiento de historial multi-turno con roles `user`, `assistant`, `assistant_tool_call` y `tool`.
- Puntuación por lotes mediante `score_batch` para evaluar trazas completas.
- Detección de llamadas a herramientas inexistentes (no presentes en la lista `tools`).
- No evalúa los valores de los argumentos de la llamada, solo la elección de la herramienta.
- Soporte de tool calling y function calling en el sentido de evaluar (no ejecutar) dichas llamadas.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Evaluación automatizada de agentes en CI/CD: integrar `ToolJudge` en un pipeline que puntúe cada paso de tool call de una traza de agente y bloquee despliegues si la precisión de selección de herramientas cae por debajo de un umbral.
- Monitorización en producción de agentes desplegados: llamar al juez una vez por paso para detectar regresiones en la elección de herramientas tras cambios en el prompt del sistema o en el catálogo de tools.
- Construcción de datasets de evaluación: usar el juez para etiquetar automáticamente miles de trazas reales como correctas o incorrectas y generar conjuntos balanceados de test sin anotación humana.
- Detección de alucinación de herramientas: el modelo identifica con alta sensibilidad (98,0 % en el conjunto de 395 llamadas a tools inexistentes) cuándo el agente invoca una herramienta que no está en el catálogo disponible.
- Auditoría de conversaciones multi-turno: puntuar trazas largas en las que el agente debe recordar qué herramientas ya usó y elegir la siguiente acción coherente con el historial.
- Filtrado de datos para fine-tuning: descartar ejemplos de entrenamiento en los que el agente eligió una herramienta incorrecta antes de incluirlos en un dataset de SFT.
- Comparación de variantes de agentes: evaluar dos versiones de un mismo agente sobre el mismo conjunto de trazas y comparar tasas de acierto en selección de herramientas con intervalos de confianza derivados de la confianza del juez.

## Benchmarks y rendimiento

| Métrica | tool-select-judge-2b v0.1 | Jev 1.13 |
|---|---|---|
| Precisión en test retenido (3.904 llamadas) | 95,6 % | 89,8 % |
| Precisión multi-turno (1.028 llamadas) | 93,0 % | 80,0 % |
| Precisión en subconjunto TRBench (1.910 llamadas) | 83,7 % | 84,1 % |
| Llamadas a herramientas inexistentes detectadas (395 llamadas) | 98,0 % | 47,3 % |

Los resultados corresponden a la versión v0.1 según la model card; no se detalla si v0.2 mejora estas cifras. Todas las pruebas están balanceadas al 50 % correctas / 50 % incorrectas y no se usaron en entrenamiento. Las mediciones se realizaron con prompts de hasta 2.048 tokens; los prompts más largos no se han medido. El subconjunto TRBench no es comparable con puntuaciones del benchmark completo: de los 11.932 pares originales de RioLee/TRBench-BFCL se eliminaron 7.232 donde la respuesta incorrecta usaba la misma herramienta con argumentos distintos o tenía problemas de formato, y 3.745 duplicados, quedando 955 pares de elecciones incorrectas y 955 respuestas correctas de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,1 GB; el modelo base Qwen3.5-2B en precisión completa requiere aproximadamente 4-5 GB, y en cuantización de 4 bits puede caber en torno a 1,5-2 GB (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) para el modelo base en FP16; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB o superiores; en GPUs de 6-8 GB podría requerir cuantización del modelo base.
- Opciones de despliegue: la model card solo documenta el uso mediante `judge.py` con PEFT y `huggingface_hub`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el adaptador LoRA no es directamente compatible con todos ellos sin fusión previa.
- Latencia: la model card muestra un ejemplo con `latency_ms: 210` para una llamada individual, aunque no se especifica el hardware empleado.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto evaluado | Precisión test retenido | Detección de tools inexistentes | Licencia |
|---|---|---|---|---|---|
| tool-select-judge-2b | 2B (base) + LoRA | 2.048 tokens | 95,6 % | 98,0 % | Apache-2.0 |
| Jev 1.13 | No disponible | No disponible | 89,8 % | 47,3 % | No disponible |

No se dispone de información sobre otros jueces especializados en selección de herramientas comparables en tamaño, contexto o licencia. La comparación con Jev 1.13 es la única aportada por el autor; no se detallan los parámetros ni la licencia de Jev 1.13 en la información disponible.

## Limitaciones y advertencias

- Solo evalúa la elección de la herramienta, no la corrección de los argumentos; una llamada con la herramienta correcta pero argumentos erróneos se puntuaría como correcta.
- Entrenado y evaluado únicamente en inglés; el rendimiento en otros idiomas no está medido y probablemente sea degradado.
- Los prompts de más de 2.048 tokens no se han evaluado; la latencia aumenta y la precisión es desconocida en ese régimen.
- El subconjunto TRBench empleado no es comparable con el benchmark completo, por lo que las cifras de 83,7 % no deben citarse como resultado de TRBench completo.
- Los resultados publicados corresponden a la versión v0.1; no se confirma que v0.2 mantenga o mejore esas cifras.
- Riesgo de alucinación en la justificación interna del juicio: el modelo devuelve una probabilidad, no una explicación, por lo que no es auditable el razonamiento que lleva a la decisión.
- Dependencia estricta del formato de prompt de `prompt.py`; desviarse del layout de entrenamiento puede degradar la precisión de forma significativa.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- No apto para generación de texto general ni para tareas fuera del juicio de selección de herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/tool-select-judge-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset TRBench-BFCL: https://huggingface.co/datasets/RioLee/TRBench-BFCL
