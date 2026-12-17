# mcemri/commenv-task-wiki-untrained-start-seed3

## Resumen

`mcemri/commenv-task-wiki-untrained-start-seed3` es un checkpoint de investigación publicado por el autor mcemri, consistente en una copia de Qwen3-4B ajustada mediante aprendizaje por refuerzo (GRPO) durante 30 pasos (ampliado posteriormente hasta 60) dentro de un entorno multiagente de comunicación. El escenario entrena a tres instancias del mismo modelo para responder de forma cooperativa preguntas de HotpotQA: cada agente solo puede buscar en un tercio distinto de una colección de 66.581 párrafos de Wikipedia (tres búsquedas y tres coincidencias por agente), y los dos párrafos necesarios para responder están en tercios diferentes, de modo que la cooperación es imprescindible.

El modelo parte del checkpoint base sin entrenar (de ahí "untrained-start") y se compara contra sí mismo en dos configuraciones: como equipo de tres agentes y como agente único con acceso a toda la colección. Sobre 600 preguntas reservadas, la precisión por agente pasa del 36% al 43% tras 30 pasos y al 46,5% tras 60; el agente único alcanza el 46% y el 49,0% respectivamente. Es un artefacto de investigación, no un producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B) |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers); checkpoints de entrenador en `ckpt/` |

## Arquitectura y entrenamiento

El modelo es un ajuste por refuerzo de Qwen3-4B con GRPO (Group Relative Policy Optimization) ejecutado durante 30 pasos iniciales y continuado hasta 60 pasos sobre los mismos datos de entrenamiento. El entorno es multiagente: tres copias del modelo cooperan en preguntas HotpotQA, cada una restringida a un tercio disjunto de la colección de 66.581 párrafos de Wikipedia, con un presupuesto de tres búsquedas y tres coincidencias por agente. Como los dos párrafos necesarios para responder pertenecen a tercios distintos, el equipo debe comunicarse para resolver la pregunta.

El repositorio incluye exportaciones en formato Transformers para los pasos 30, 40, 50 y 60 (`export/global_step_*/policy`, 8,8 GB cada una) y checkpoints del entrenador para los pasos 30 y 60 (`ckpt/`, 22,5 GB), necesarios solo para continuar el entrenamiento. El archivo `trainer_state.pt` no está incluido. El código, los ficheros de resultados y todas las conversaciones puntuadas están en el repositorio de GitHub `mert-cemri/mas_research`, carpeta `marl`.

## Capacidades

- Generación de texto y razonamiento en el dominio de preguntas multi-salto (HotpotQA) sobre Wikipedia.
- Búsqueda iterativa dentro de un subconjunto restringido de párrafos (tres búsquedas y tres coincidencias por agente).
- Cooperación multiagente: tres instancias del modelo intercambian información para responder una pregunta conjunta.
- Razonamiento multi-paso orientado a recuperación y verificación de hechos.
- No se documentan capacidades de tool calling genérico, visión, audio ni modo de pensamiento explícito en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en sistemas multiagente: el checkpoint sirve como referencia reproducible para estudiar cómo emerge la comunicación cooperativa bajo GRPO, comparando la precisión del equipo (43% a 30 pasos, 46,5% a 60) con la del agente único (46% y 49,0%).
- Experimentos de recuperación distribuida: simula entornos donde cada agente solo ve una partición del corpus, útil para diseñar arquitecturas de búsqueda federada o con restricciones de acceso.
- Evaluación de algoritmos de RL: permite reproducir el efecto de añadir 30 pasos extra de GRPO (ganancia media de 2,2 puntos entre las tres semillas, intervalo del 95% de 0,5 a 3,9) y comparar variantes de optimización.
- Estudio de la brecha equipo-agente único: cuantifica la penalización de coordinar tres agentes frente a uno solo (aproximadamente 4 puntos de precisión), relevante para decidir cuándo merece la pena un sistema multiagente.
- Benchmarking de entornos de comunicación: el escenario `task_wiki` con tres particiones y presupuesto de búsquedas acotado puede reutilizarse como tarea estándar para evaluar otros modelos de 4B.
- Análisis de semillas y estabilidad: al existir tres semillas del mismo run, permite medir la varianza del entrenamiento por refuerzo en tareas de recuperación multi-salto.

## Benchmarks y rendimiento

Resultados sobre 600 preguntas reservadas de HotpotQA con 66.581 párrafos:

| Configuracion | Antes (0 pasos) | 30 pasos | 60 pasos |
|---|---|---|---|
| Equipo de tres agentes (agentes correctos) | 36% | 43% | 46,5% |
| Equipo de tres agentes (los tres correctos) | no disponible | 33,5% | 41,8% |
| Agente unico con acceso completo | 43% | 46% | 49,0% |

Datos adicionales: la primera semilla alcanzó el 43% a 30 pasos y la segunda el 46%. La ganancia de 30 a 60 pasos en esta semilla es de +3,8 puntos (intervalo del 95% de 0,6 a 6,8); promediada sobre las tres semillas, +2,2 puntos (intervalo de 0,5 a 3,9). El equipo se mantiene unos 4 puntos por debajo del agente único.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB para los pesos de 4B más overhead de contexto; en cuantización de 8 bits, alrededor de 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones basadas en el tamaño del modelo, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación multiagente (tres copias simultáneas); RTX 4090 o RTX 3090 para inferencia de una sola copia en bf16.
- Cabe en GPU de consumo: sí, una copia de 4B en bf16 entra en tarjetas de 12-16 GB; tres copias simultáneas requieren al menos 24-32 GB o cuantización.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM.from_pretrained` con `subfolder="export/global_step_30/policy"`), vLLM o TGI para servir el modelo; llama.cpp/Ollama requerirían convertir los safetensors a GGUF, conversión no publicada.
- Latencia y throughput: no disponibles.
- Espacio en disco: 83,6 GB para el repositorio completo; solo la exportación del paso 30 ocupa 8,8 GB y el checkpoint del entrenador 22,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcemri/commenv-task-wiki-untrained-start-seed3 | 4B | no disponible | 46,5% equipo / 49,0% agente único (60 pasos) | Apache-2.0 | Hugging Face |
| mcemri/commenv-task-wiki-untrained-start | 4B | no disponible | 46% equipo a 30 pasos (segunda semilla) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base sin ajustar) | 4B | no disponible | 36% equipo / 43% agente único (punto de partida) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Checkpoint de investigación: el propio autor lo describe como "research checkpoints, not a product"; no está pensado para uso en producción.
- Rendimiento limitado: incluso tras 60 pasos, el equipo acierta en el 46,5% de los casos por agente y solo el 41,8% de los equipos tienen los tres agentes correctos.
- El equipo de tres agentes rinde sistemáticamente peor que un agente único con acceso completo (unos 4 puntos de diferencia), lo que indica que la coordinación no compensa la restricción de acceso.
- Entrenado exclusivamente en el entorno `task_wiki` de HotpotQA; no hay evidencia de generalización fuera de ese dominio ni de capacidades conversacionales generales.
- Idiomas soportados no documentados; el entrenamiento se realizó sobre Wikipedia en inglés.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-4B y los datos de entrenamiento (HotpotQA, Wikipedia) tienen sus propias condiciones que deben respetarse.
- El repositorio ocupa 83,6 GB por incluir múltiples exportaciones y checkpoints del entrenador; descargar solo la subcarpeta necesaria.
- El archivo `trainer_state.pt` no está incluido, por lo que la reanudación exacta del entrenamiento puede requerir reconstruir ese estado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-wiki-untrained-start-seed3
- Run original (primera semilla): https://huggingface.co/mcemri/commenv-task-wiki-untrained-start
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código, resultados y conversaciones puntuadas: https://github.com/mert-cemri/mas_research (carpeta `marl`)
