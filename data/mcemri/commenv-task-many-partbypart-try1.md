# mcemri/commenv-task-many-partbypart-try1

## Resumen

`mcemri/commenv-task-many-partbypart-try1` es un checkpoint de investigación derivado de Qwen/Qwen3-4B (4.000 millones de parámetros) afinado con aprendizaje por refuerzo (GRPO) para una tarea concreta de lectura por partes: responder preguntas de QAMPARI (5 a 15 respuestas correctas, cada una en un pasaje de Wikipedia distinto) a partir de un montón de 108 pasajes que supera la ventana de contexto disponible por llamada. El agente lee el montón en seis llamadas, viendo en cada una un tercio del montón (36 pasajes) más sus propias notas (máximo 96 tokens), y en la última llamada emite la lista de respuestas.

Lo publica el usuario mcemri el 16 de diciembre de 2026 y lo etiqueta explícitamente como "checkpoint de investigación, no un producto". La model card advierte de un fallo en la configuración de entrenamiento: la recompensa se asignó a la última llamada y el entrenador solo la propagó a los primeros L tokens de las llamadas anteriores (L = longitud de la respuesta final, unos 110 tokens frente a unos 240 de una llamada de notas), de modo que solo el 34 % de los tokens de las llamadas de notas recibieron señal de entrenamiento.

Es relevante como registro negativo y control experimental: en las 800 preguntas reservadas, este checkpoint alcanza F1 43,0 en la configuración de seis llamadas, por encima de los 41,3 del run corregido (`mcemri/commenv-task-many-partbypart`), una diferencia de 1,7 puntos. La arquitectura subyacente es la de Qwen3-4B (transformer denso con modo de pensamiento opcional), si bien la model card no detalla el contexto nativo del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B); afinado con GRPO para un bucle de agente |
| Parametros totales | Aproximadamente 4.000 millones (Qwen3-4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens por llamada segun la model card; contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors en precisión del checkpoint) |
| Idiomas soportados | No disponible (idiomas del base Qwen3-4B no documentados en la ficha) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (8,8 GB en `export/global_step_30/policy`) y checkpoint del entrenador con estado del optimizador (22,5 GB en `ckpt/global_step_30`) |

## Arquitectura y entrenamiento

El modelo es un Qwen3-4B estándar sometido a ajuste fino con refuerzo mediante GRPO durante 30 pasos, con 32 preguntas y 8 muestreos por pregunta y paso. La tarea se construye a partir del benchmark QAMPARI (Amouyal et al., 2023): cada pregunta tiene entre 5 y 15 respuestas correctas, cada una en un pasaje de Wikipedia distinto, y se acompaña de un montón de 108 pasajes que mezcla los pasajes con respuestas y los mejores resultados de una búsqueda por palabras clave. El agente no ve el montón completo de una vez: seis llamadas muestran cada tercio (36 pasajes) dos veces junto a las notas previas (≤ 96 tokens), y la última llamada entrega la lista de respuestas.

La recompensa se define solo sobre la lista final: mitad F1 de la lista más mitad por acierto total de la lista. La innovación, más allá del bucle de agente, es el fallo documentado del entrenamiento: el crédito se propagó a las llamadas previas únicamente en sus primeros L tokens, lo que dejó sin entrenar la mayor parte de las llamadas de notas. El código, los archivos de resultados y todas las conversaciones puntuadas están en el repositorio `mert-cemri/mas_research` (carpeta `marl`), y la medición de cobertura de tokens está en `commenv/calib/chain_cover.py`.

## Capacidades

- Respuesta a preguntas con múltiples respuestas (multi-answer QA) sobre listas de pasajes, en modo de lectura iterativa por partes con memoria en notas.
- Gestión de estado entre llamadas mediante notas autogeneradas de hasta 96 tokens.
- Resumen y extracción de nombres o entidades a partir de pasajes de Wikipedia en inglés (idioma asumido por el dataset QAMPARI; no confirmado en la ficha).
- Razonamiento en varios pasos dentro de un bucle agente-herramienta de seis llamadas.
- Modo de pensamiento opcional heredado de Qwen3-4B (etiquetas think), no evaluado específicamente en la model card.
- No documentado: tool calling, function calling, visión, audio, código o matemáticas específicas.

## Casos de uso

- Evaluación de agentes de lectura extensiva: sirve como línea base experimental para estudiar cómo varía la recuperación de información cuando un modelo debe trocear un montón de documentos mayor que su ventana de contexto, con métricas ya calculadas (F1 43,0 en seis llamadas).
- Investigación sobre asignación de crédito en RL: al ser un run con un fallo de propagación de recompensa, resulta útil para comparar empíricamente contra el run corregido y validar esquemas de recompensa.
- Búsqueda y agregación sobre corpus documentales: el patrón de notas de 96 tokens más lectura por tercios se traslada directamente a tareas de extracción de listas (proveedores, países, autores, fármacos) desde colecciones de artículos.
- Diseño de agentes con presupuesto de tokens ajustado: el modelo resuelve en 6 llamadas y unos 35.000 tokens lo que un equipo de tres agentes hace en unas 15 llamadas y 103.000 tokens, lo que sirve como referencia de coste.
- Benchmarking interno de QA multi-respuesta: permite reproducir el protocolo de QAMPARI con 800 preguntas reservadas (400 dev, 400 test) y comparar contra el modelo base sin entrenar.
- Estudio de efectos de la ventana de contexto: la model card reporta el comportamiento con una sola llamada parcial y con el montón completo en una llamada, útil para analizar degradación con entradas largas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 800 preguntas reservadas (F1 de la lista, escala 0-100):

| Uso del modelo | Sin entrenar | Este modelo | Diferencia (IC 95 %) |
|---|---|---|---|
| Un agente, por partes, 6 llamadas (régimen de entrenamiento) | 37,7 | 43,0 | +5,3 (3,8 a 6,9) |
| Un agente, por partes, 3 llamadas | 33,8 | 38,6 | +4,8 (3,2 a 6,3) |
| Un agente, una llamada, la parte que cabe | 28,2 | 27,1 | -1,1 (-2,6 a 0,4) |
| Un agente, una llamada, el montón completo | 26,6 | 28,2 | +1,6 (-0,2 a 3,5) |
| Un equipo de tres agentes | 30,9 | 31,5 | +0,6 (-0,7 a 2,0) |

En seis llamadas recupera el 49 % de las respuestas (41 % sin entrenar) y el 43 % de los nombres listados son correctos (41 % sin entrenar). El run corregido (`mcemri/commenv-task-many-partbypart`) alcanza F1 41,3 en seis llamadas, 1,7 puntos por debajo de este run (IC 95 %: 0,3 a 3,1). El equipo entrenado sobre las mismas preguntas (media de dos semillas) obtiene F1 40,1, 2,9 puntos por debajo (IC 95 %: 1,7 a 4,2). Los intervalos se obtienen remuestreando 10.000 veces las 800 preguntas. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia en safetensors: entre 18 y 20 GB (8,8 GB de pesos en bf16/fp16 más caché KV y activaciones para 8.192 tokens); con cuantización a 8 bits bajaría a unos 10-12 GB, aunque la model card no publica cuantizaciones GGUF.
- GPU recomendadas: A100 40 GB o H100 para el checkpoint en precisión completa; dos RTX 4090 (48 GB combinados) o una A6000 48 GB para una sola GPU.
- GPU de consumo: una RTX 4090 24 GB cabe con precisiones reducidas o cuantización; tarjetas de 16 GB no están verificadas en la información disponible.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` cargando la subcarpeta `export/global_step_30/policy`; vLLM, llama.cpp, Ollama o TGI no se mencionan, y el bucle de seis llamadas hay que orquestarlo externamente.
- Coste de inferencia por pregunta: 6 llamadas y aproximadamente 35.000 tokens, frente a 15 llamadas y 103.000 tokens del equipo de tres agentes. La latencia y el throughput no están publicados.
- Checkpoint del entrenador: 22,5 GB adicionales, solo necesario para continuar el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea (F1, 6 llamadas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`try1`) | ~4.000 M | 8.192 tokens por llamada | 43,0 | Apache-2.0 | HF, 0 descargas, 0 likes |
| `mcemri/commenv-task-many-partbypart` (corregido) | ~4.000 M | 8.192 tokens por llamada | 41,3 | Apache-2.0 | HF |
| `mcemri/commenv-task-many` (equipo de 3) | ~4.000 M por agente | 8.192 tokens por llamada | 40,1 (media de dos semillas) | Apache-2.0 | HF |
| Qwen/Qwen3-4B sin entrenar | ~4.000 M | Contexto nativo del base no disponible | 37,7 | Apache-2.0 | HF |

El contraste con el base muestra una mejora de 5,3 puntos en el régimen de seis llamadas y un empeoramiento de 1,1 puntos si se pide la respuesta en una sola llamada parcial. No se dispone de comparación con otros modelos dedicados a QA multi-respuesta.

## Limitaciones y advertencias

- El propio autor la etiqueta como "checkpoint de investigación, no un producto" y documenta un fallo en la configuración de entrenamiento (solo el 34 % de los tokens de las llamadas de notas recibieron gradiente).
- La ganancia fuera del régimen de entrenamiento es nula o negativa: -1,1 puntos en una llamada parcial y +1,6 con el montón completo y contexto ampliado, ambos con intervalos que cruzan cero.
- Es un único run con una sola semilla; las diferencias entre runs del mismo entrenamiento podrían explicar parte de los efectos medidos.
- Riesgo de alucinación en la lista final: solo el 43 % de los nombres listados son correctos y se recupera el 49 % de las respuestas.
- Depende de un bucle externo de seis llamadas con gestión de notas ≤ 96 tokens; fuera de ese protocolo el rendimiento cae.
- Idiomas no documentados en la ficha; la tarea se evaluó sobre QAMPARI, que está en inglés.
- Licencia Apache-2.0 del base y del checkpoint, sin restricción comercial documentada, pero sin garantía de calidad para producción.
- No hay datos de sesgos, ni de comportamientos fuera de la tarea, ni cuantizaciones publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/mcemri/commenv-task-many-partbypart-try1
- Run corregido: https://huggingface.co/mcemri/commenv-task-many-partbypart
- Control de equipo: https://huggingface.co/mcemri/commenv-task-many
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código y resultados: https://github.com/mert-cemri/mas_research
- Benchmark QAMPARI: https://github.com/samsam3232/qampari
