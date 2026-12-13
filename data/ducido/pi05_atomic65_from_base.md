# ducido/pi05_atomic65_from_base

## Resumen

`pi05_atomic65_from_base` es un checkpoint de investigación de robótica basado en π0.5 (pi05), el modelo de visión-lenguaje-acción (VLA) de Physical Intelligence, implementado en el framework openpi (JAX). El autor, ducido, lo ha afinado a partir de `pi05_base` exclusivamente sobre las 65 tareas atómicas de RoboCasa365, un benchmark de manipulación robótica en entornos domésticos simulados. No contiene datos de tareas compuestas.

El interés del checkpoint reside en su metodología de evaluación y en los resultados reportados: sobre las 65 tareas atómicas del split de pretrain, alcanza una tasa de éxito media del 66,5 % en el paso 45k, frente al 40,3 % del checkpoint de referencia `pi05_pretrain_human300` de 75k pasos entrenado sobre 300 tareas. El autor documenta además que las diferencias pareadas con las mismas semillas son estadísticamente significativas (McNemar p < 0,001).

Es importante señalar que, a fecha de 22 de octubre de 2026, el autor eliminó todos los checkpoints del repositorio tras detener el entrenamiento en torno a los 47k pasos. El repositorio conserva únicamente la model card con las métricas medidas antes del borrado, por lo que no hay pesos descargables. El autor remite al checkpoint atómico alternativo `ducido/pi05_atomic65_50k/35000/` (70,5 % de éxito).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-acción (VLA) π0.5 sobre PaliGemma, implementación openpi en JAX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (configuración `Pi0Config(pi05=True, max_token_len=200)`, 200 tokens máximos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (sujeta a los términos de los pesos upstream de openpi `pi05_base` y a las Gemma Terms of Use) |
| Formato de pesos | parámetros JAX de openpi (no hay checkpoints publicados actualmente) |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` de Physical Intelligence, un VLA que combina un backbone de visión-lenguaje derivado de PaliGemma con una cabeza de acciones, configurado en openpi como `Pi0Config(pi05=True, max_token_len=200)`. El fine-tuning se realizó con el fork de openpi para RoboCasa, copiando la configuración `pi05_pretrain_human300` y modificando únicamente el dataset. Los datos son demostraciones humanas del split de pretrain de RoboCasa365, filtradas a las 65 tareas atómicas mediante `get_ds_soup(split="pretrain", task_set="all_atomic_tasks", source="human")` con la clave de filtro `100_demos` (unas 100 demostraciones por tarea). Las estadísticas de normalización se combinaron a partir de los `meta/stats.json` de cada dataset en `assets/norm_stats.json`.

El entrenamiento se ejecutó con batch de 64 en 2×A100 de 80 GB con FSDP 2. El schedule de learning rate se dividió en tres tramos con reinicios de optimizador: el primero, cosine con warmup de 1k pasos, pico 2,5e-5 y decaimiento planificado a 100k pasos, detenido a los 10k; el segundo, reinicializado desde el paso 9999 con optimizador nuevo, warmup de 500 y cosine planificado sobre 20k pasos desde 2,5e-5, detenido tras 5k; el tercero, reinicializado desde el paso 15000, warmup de 500 y cosine sobre 35k pasos, detenido en torno al paso 32k (≈47k acumulados) el 22 de octubre de 2026. El autor indica que el mejor checkpoint atómico de este trabajo es el de `pi05_atomic65_50k/35000/`, entrenado con un único schedule cosine sin reinicios de optimizador.

## Capacidades

- Control robótico por imitación: genera secuencias de acciones para tareas de manipulación doméstica a partir de observaciones visuales e instrucciones en lenguaje natural.
- Ejecución de tareas atómicas de RoboCasa365: 65 habilidades simples (abrir, cerrar, coger, colocar, etc.) en el simulador, sin datos de tareas compuestas.
- Planificación con replanning periódico: la evaluación usa un cliente openpi `eval_g0` con replanificación cada 5 pasos.
- Condicionamiento por lenguaje: hereda del backbone PaliGemma la capacidad de recibir instrucciones textuales, aunque no se documentan capacidades multilingües específicas.
- No se documentan tool calling, function calling, modo thinking, visión general fuera del entorno robótico, audio ni razonamiento multi-paso de propósito general.

## Casos de uso

- Investigación en aprendizaje por imitación: servir como referencia metodológica para estudiar el efecto de entrenar solo con tareas atómicas frente a mezclas de 300 tareas, comparando contra `pi05_pretrain_human300`.
- Reproducción de evaluaciones en RoboCasa365: el protocolo documentado (cliente `eval_g0`, replan cada 5 pasos, semillas `700000 + episodio`, episodios 0–4) permite replicar las tasas de éxito reportadas si se dispone de pesos equivalentes.
- Punto de partida para fine-tuning en robótica doméstica simulada: la receta de datos (`all_atomic_tasks`, `human`, `100_demos`) y las norm stats combinadas sirven de plantilla para adaptar π0.5 a otros conjuntos de tareas atómicas.
- Estudio de schedules de learning rate en VLA: los tres tramos con reinicios de optimizador y sus curvas de éxito (52,0 % a 10k, 62,5 % a 15k, 66,5 % a 45k) permiten analizar el impacto del reinicio frente al schedule único del checkpoint alternativo.
- Análisis estadístico de benchmarks robóticos: el uso de pruebas de McNemar con diferencias pareadas por semilla es un ejemplo práctico de cómo reportar significancia con solo 5 episodios por tarea.
- Base para políticas de manipulación en simulación antes de transferencia a hardware: útil en pipelines de sim-to-real que necesiten una política afinada en tareas atómicas concretas, siempre que se obtengan pesos con la licencia adecuada.

## Benchmarks y rendimiento

Evaluación en RoboCasa365, 65 tareas atómicas, split de pretrain, 5 episodios por tarea, cliente openpi `eval_g0`, replan cada 5 pasos, semillas `700000 + episodio`, episodios 0–4. Tasa de éxito media (SR, %):

| Checkpoint | 10k | 15k | 20k | 25k | 30k | 35k | 40k | 45k |
|---|---|---|---|---|---|---|---|---|
| pi05_atomic65_from_base | 52,0 | 62,5 | 57,5 | 60,6 | 64,6 | 65,2 | 65,5 | 66,5 |

Referencia comparada por el autor:

| Modelo | Tareas de entrenamiento | Pasos | SR medio (%) |
|---|---|---|---|
| pi05_atomic65_from_base | 65 atómicas | 45k | 66,5 |
| pi05_pretrain_human300 (referencia RoboCasa365) | 300 | 75k | 40,3 |

El autor advierte que con 5 episodios por tarea los números por tarea son ruidosos, pero que las diferencias pareadas con las mismas semillas son significativas (McNemar p < 0,001 para 15k frente a 10k y para 10k frente a 75k).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupaba 112,0 GB con todos los checkpoints, pero no se publican cifras de memoria por checkpoint.
- GPU de entrenamiento documentadas: 2×A100 de 80 GB con FSDP 2 y batch de 64.
- GPU recomendadas para inferencia: no disponibles; por el origen (π0.5/PaliGemma) se trataría de modelos grandes, pero no hay datos concretos en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: openpi (JAX) con el cliente de evaluación `eval_g0`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tareas | Contexto / configuración | SR en RoboCasa365 (65 atómicas) | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| pi05_atomic65_from_base | 65 atómicas | `Pi0Config(pi05=True, max_token_len=200)` | 66,5 % (45k) | other (upstream openpi/Gemma) | Eliminados el 22-10-2026 |
| pi05_pretrain_human300 | 300 | misma familia π0.5 | 40,3 % (75k) | other (upstream openpi/Gemma) | Referencia de RoboCasa365 |
| pi05_atomic65_50k | 65 atómicas | misma familia π0.5, schedule cosine único | 70,5 % (35k) | other (upstream openpi/Gemma) | Publicado por el mismo autor |

No se dispone de datos de otros modelos comparables (por ejemplo, variantes de π0 o políticas VLA alternativas) en la información proporcionada.

## Limitaciones y advertencias

- No hay pesos disponibles: todos los checkpoints fueron eliminados el 22 de octubre de 2026; el repositorio solo conserva la model card y las métricas.
- Entrenado exclusivamente con tareas atómicas: no contiene datos de tareas compuestas, por lo que no debe esperarse rendimiento en tareas de varios pasos.
- Evaluación limitada: 5 episodios por tarea y 65 tareas en un único benchmark simulado (RoboCasa365, split de pretrain); el propio autor califica los números por tarea de ruidosos.
- Checkpoint de investigación: no está pensado ni validado para producción ni para despliegue en robots reales.
- Licencia restrictiva: los pesos derivan de `pi05_base` de Physical Intelligence (basado en PaliGemma) y su uso está sujeto a los términos upstream, incluidas las Gemma Terms of Use; conviene revisarlos antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser una política de imitación, puede fallar en estados de entorno fuera de la distribución de las demostraciones humanas.
- Idiomas: no se documenta soporte multilingüe; las instrucciones de las demostraciones son las del dataset RoboCasa365.
- Sin datos de cuantización ni de requisitos de inferencia, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ducido/pi05_atomic65_from_base
- Checkpoint alternativo recomendado por el autor: https://huggingface.co/ducido/pi05_atomic65_50k
- openpi (Physical Intelligence): no disponible en la información proporcionada
- RoboCasa365: no disponible en la información proporcionada
- PaliGemma: no disponible en la información proporcionada
- Gemma Terms of Use: no disponible en la información proporcionada
