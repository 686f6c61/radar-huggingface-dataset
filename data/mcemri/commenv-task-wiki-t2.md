# mcemri/commenv-task-wiki-t2

## Resumen

`mcemri/commenv-task-wiki-t2` es un checkpoint de investigación derivado de Qwen3-4B, ajustado mediante aprendizaje por refuerzo (GRPO) para una tarea cooperativa de búsqueda de información en Wikipedia con tres agentes. El autor, mcemri, parte del modelo final de `mcemri/commenv-e1-t2-combined` y ejecuta 30 pasos adicionales de entrenamiento sobre preguntas de HotpotQA, donde tres copias del modelo responden conjuntamente una pregunta y cada una solo puede buscar en un tercio distinto de la colección de párrafos.

El interés del modelo es metodológico: mide si el refuerzo mejora la coordinación entre agentes que se comunican mediante un tablero compartido durante hasta seis turnos. El autor lo describe explícitamente como checkpoints de investigación, no como un producto. La mejora observada es de 39 % a 46 % de agentes correctos en 600 preguntas reservadas (+6,6 puntos, intervalo del 95 %: 3,4 a 9,8), mientras que en búsqueda sobre artículos científicos (LitSearch) no se aprecia cambio (31 % frente a 32 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B, modelo base) |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (8,8 GB en `export/global_step_30/policy`); checkpoint del entrenador en 4 shards (22,5 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-4B y se entrena con GRPO (Group Relative Policy Optimization) durante 30 pasos. Cada paso consume 32 preguntas de HotpotQA, cada una jugada 8 veces, lo que supone 960 preguntas de entrenamiento extraídas del conjunto de entrenamiento de HotpotQA (9.000 preguntas sobre 102.301 párrafos). El entorno de la tarea reparte una colección de párrafos de Wikipedia en tres partes: tres copias del modelo actúan como agentes, cada una con acceso de búsqueda solo a su tercio (tres búsquedas, tres coincidencias por búsqueda), y los dos párrafos necesarios para responder están en partes distintas. Los agentes se comunican mediante un tablero compartido durante hasta seis turnos y cada uno debe emitir la respuesta final.

El punto de partida es el modelo final de `mcemri/commenv-e1-t2-combined`, entrenado previamente con acertijos lógicos divididos, primero en solitario y después en equipo. El autor compara además con el mismo entrenamiento partiendo del modelo sin entrenar (`mcemri/commenv-task-wiki-untrained-start`), que alcanza el 43 %, frente al 46 % de este checkpoint. En las 600 preguntas reservadas sobre 66.581 párrafos, la proporción de equipos con los tres agentes correctos pasa del 33 % al 42 %, y la de equipos donde aparecen los dos párrafos necesarios en alguna búsqueda sube del 50 % al 69 %.

## Capacidades

- Generación de texto y razonamiento en el marco de Qwen3-4B.
- Participación en entornos multiagente con comunicación por tablero compartido.
- Búsqueda iterativa sobre un corpus restringido (tres búsquedas por agente, tres coincidencias por búsqueda).
- Coordinación en hasta seis turnos de conversación entre agentes.
- Emisión de respuesta final obligatoria por parte de cada agente.
- Razonamiento multi-paso orientado a preguntas de múltiples saltos (HotpotQA).
- Capacidades multilingües: no disponibles en la model card.
- Tool calling, function calling, visión, audio y modo de pensamiento: no disponibles en la model card.

## Casos de uso

- Investigación en sistemas multiagente: el checkpoint sirve como referencia reproducible para estudiar cómo el RL con GRPO afecta a la coordinación y el intercambio de información entre agentes con acceso parcial a un corpus.
- Evaluación de entornos de búsqueda cooperativa: permite comparar políticas entrenadas frente a la línea base sin entrenar (43 % frente a 46 %) en el mismo entorno de tres agentes y tres particiones.
- Estudio de comunicación emergente: el tablero compartido de seis turnos y el requisito de que los párrafos necesarios estén en particiones distintas permiten analizar qué información transmiten los agentes y cuándo.
- Punto de partida para fine-tuning posterior: al incluir el checkpoint del entrenador (4 shards, 22,5 GB), se puede continuar el entrenamiento con GRPO desde el paso 30.
- Análisis de generalización fuera de dominio: el autor reporta resultados en LitSearch (31 % frente a 32 %) para medir si la mejora en HotpotQA transfiere a búsqueda científica.
- Reproducción académica: la configuración (32 preguntas por paso, 8 repeticiones, 30 pasos) está documentada de forma suficiente para replicar el experimento en un entorno de laboratorio.

## Benchmarks y rendimiento

| Tarea / metrica | Antes del run | Despues de 30 pasos | Referencia |
|---|---|---|---|
| HotpotQA reservado (600 preguntas), agentes correctos | 39 % | 46 % (+6,6 pts; IC 95 %: 3,4-9,8) | — |
| HotpotQA reservado, equipos con los tres agentes correctos | 33 % | 42 % | — |
| HotpotQA reservado, equipos donde aparecen los dos párrafos necesarios | 50 % | 69 % | — |
| Mismo entrenamiento desde modelo sin entrenar | — | 43 % | `mcemri/commenv-task-wiki-untrained-start` |
| LitSearch (fuera de dominio) | 31 % | 32 % | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (bf16/fp16): aproximadamente 8-9 GB para los pesos de 4B, más overhead de contexto y KV cache.
- El repositorio completo ocupa 33,0 GB; los pesos de inferencia (carpeta `export/global_step_30/policy`) ocupan 8,8 GB y el checkpoint del entrenador 22,5 GB.
- GPU recomendadas: A100 o H100 para entrenamiento o para servir las tres copias del agente simultáneamente; RTX 4090 (24 GB) puede alojar una copia en bf16 o varias en cuantización de 8/4 bits.
- Cabe en GPU de consumo: sí, una copia en bf16 en tarjetas de 12 GB o más; varias copias requieren cuantización o GPUs de 24 GB o superiores.
- Opciones de despliegue: Transformers (carga documentada con `subfolder="export/global_step_30/policy"`), vLLM, llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mcemri/commenv-task-wiki-t2` | 4B | no disponible | 46 % agentes correctos en HotpotQA reservado | Apache-2.0 | Hugging Face |
| `mcemri/commenv-task-wiki-untrained-start` | 4B | no disponible | 43 % agentes correctos | Apache-2.0 | Hugging Face |
| `mcemri/commenv-e1-t2-combined` | 4B | no disponible | 39 % agentes correctos (punto de partida) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4B | no disponible | no disponible en el entorno multiagente | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Checkpoint de investigación, no un producto: el autor lo declara explícitamente y no hay garantías de estabilidad ni de soporte.
- La mejora es modesta y con intervalo de confianza amplio (+6,6 puntos, IC 95 %: 3,4-9,8) sobre 600 preguntas; el rendimiento absoluto (46 %) implica que más de la mitad de los agentes fallan.
- Generalización limitada: en LitSearch, fuera de la distribución de entrenamiento, no se observa mejora (31 % frente a 32 %).
- El modelo está especializado en el entorno de tres agentes con particiones de Wikipedia; fuera de ese protocolo su comportamiento no está caracterizado.
- Riesgo de alucinación: no evaluado en la model card; el modelo base Qwen3-4B puede generar contenido incorrecto cuando la búsqueda no recupera los párrafos necesarios.
- Idiomas soportados no documentados; los datos de entrenamiento (HotpotQA) son en inglés.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías y el modelo no está validado para producción.
- El checkpoint del entrenador no incluye `trainer_state.pt`, por lo que la reanudación exacta del estado del entrenador puede requerir reconstruir ese archivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-wiki-t2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Punto de partida del entrenamiento: https://huggingface.co/mcemri/commenv-e1-t2-combined
- Línea base sin entrenar: https://huggingface.co/mcemri/commenv-task-wiki-untrained-start
