# Neeraj-889/laya-with-memory

## Resumen

Laya with memory es un ajuste fino (fine-tune) del modelo base Laya de convaiinnovations, publicado por el usuario Neeraj-889, orientado a la tarea de control del entorno CartPole en condiciones que cambian sin aviso (fuerza de empuje, fricción de la pista, longitud del poste y controles invertidos). El modelo no recibe las condiciones ocultas: antes de cada acción lee dos notas breves sobre sus dos últimos empujes y sus efectos, y adapta su decisión exclusivamente a partir de esa información en contexto, sin modificar los pesos durante la partida.

El checkpoint publicado contiene 75.278.337 de los 421.293.830 parámetros de Laya (las 4 últimas capas del codificador, la normalización final, la cabeza de decisión y el scorer) en precisión media, con un tamaño de repositorio de 0,2 GB. Se entrenó por imitación de un controlador profesor que sí conoce las condiciones ocultas, en 6 rondas de 300 pasos con lote de 32, partiendo de laya-cartpole-recovery.

Su relevancia reside en que demuestra adaptación en contexto (in-context adaptation) sin actualización de pesos en una tarea de control con dinámica no estacionaria: según la model card, pasa de 7/20 a 20/20 partidas ganadas en condiciones mixtas y de 0/20 a 20/20 cuando los controles se invierten a mitad de partida. No obstante, el alcance es limitado: simulación con lecturas exactas, una única ejecución de entrenamiento y 20 partidas por test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Laya; checkpoint parcial de las 4 ultimas capas del codificador, norma final, cabeza de decision y scorer) |
| Parametros totales | 421.293.830 en el modelo base Laya; 75.278.337 en este checkpoint |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos almacenados en precision media, half precision) |
| Idiomas soportados | no disponible (el modelo opera sobre texto de notas generado por `describe()` en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (segun instrucciones de carga del README) |

## Arquitectura y entrenamiento

El modelo base Laya es un transformer de 421.293.830 parámetros. Este checkpoint no es autocontenido: `play.py` carga Laya en la revisión `ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5` y superpone los 75.278.337 parámetros publicados. Antes de cada empuje, el modelo recibe dos notas textuales sobre los dos últimos empujes y sus consecuencias (por ejemplo, "Last push: left; cart went 0.20 m/s right, pole turned 17 degrees left"), redactadas con el formato exacto de la función `describe()`. No hay actualización de pesos en partida: toda la adaptación proviene de leer esas notas.

El entrenamiento es por imitación (no por recompensa) de un profesor que conoce las condiciones ocultas, partiendo de laya-cartpole-recovery. Se realizaron 6 rondas de 300 pasos con lote de 32; tras cada una de las 5 primeras rondas el modelo jugaba y el profesor etiquetaba las posiciones alcanzadas. El rango de práctica cubre empujes de 7 a 13 N, fricción de 0 a 5 N, postes de 0,6 a 1,8 m, controles invertidos en la mitad de las partidas y condiciones cambiantes a mitad de partida en la mitad de los casos. No se menciona el volumen de tokens ni el uso de RLHF o DPO.

## Capacidades

- Control de CartPole en simulación con dinámica variable: fuerza de empuje, fricción, longitud del poste y controles invertidos.
- Adaptación en contexto a partir de notas textuales de los dos últimos empujes, sin reentrenamiento ni cambio de pesos.
- Recuperación tras inversión de controles a mitad de partida: según la model card, el segundo empuje tras la inversión coincidió con el del profesor en las 20 partidas.
- Generalización fuera del rango de práctica: 40/40 partidas ganadas con empujes de 13 a 16 N, fricción de 5 a 7 N, postes de 1,8 a 2,6 m y controles invertidos en aproximadamente la mitad.
- Resistencia a inversiones frecuentes: 20/20 partidas con controles invertidos cada 50 movimientos.
- Dependencia estricta de las notas: con las notas ocultas o falseadas, 0/60 partidas ganadas en ambos casos.
- No dispone de generación de texto libre, visión, audio, tool calling, capacidades de agente ni multilingüismo; la única entrada textual son las notas en inglés.

## Casos de uso

- Investigación en adaptación en contexto sin actualización de pesos: usar CartPole con parámetros cambiantes como banco de pruebas controlado para medir cuánto puede adaptarse un transformer de 421 M parámetros leyendo un historial textual corto, con métricas reproducibles (partidas de 500 movimientos).
- Estudio de meta-aprendizaje con profesor privilegiado: replicar el esquema de imitación (6 rondas de 300 pasos, lote 32) para otras tareas de control y comparar la tasa de éxito con y sin notas, como hace la model card con los chequeos de notas ocultas y notas falsas.
- Validación de pipelines de carga parcial de checkpoints: el flujo de `play.py` (cargar Laya base en una revisión concreta y superponer pesos de precisión media) sirve como ejemplo práctico de composición de checkpoints con `huggingface_hub` y `safetensors`.
- Educación y demostraciones: ejecutar `python play.py --reverse-at 100 --friction 4 --push 12 --pole 1.6` permite ilustrar en vivo cómo un modelo basado en transformer reacciona a un cambio brusco de dinámica y cómo el historial textual corrige la decisión en uno o dos pasos.
- Ablación de diseño de prompts: la API basada en `describe()` exige el formato exacto de las notas; manipular ese formato permite medir la sensibilidad del modelo a la redacción, algo directamente útil para quienes diseñan representaciones en contexto para control.
- Pruebas de estrés de robustez con lecturas exactas: ampliar el rango de empujes (13 a 16 N), fricción (5 a 7 N) y longitud de poste (1,8 a 2,6 m) para delimitar el dominio de generalización del ajuste antes de trasladar la técnica a entornos con sensores reales.

## Benchmarks y rendimiento

Datos publicados en la model card. Misma batería de 80 partidas para todos los modelos, ninguna usada en entrenamiento; una partida se gana con 500 movimientos.

| Partidas ganadas de 20 | Sin memoria (punto de partida) | Mismo reentrenamiento, sin notas | Este modelo |
|---|---|---|---|
| Pista normal | 20 | 0 | 20 |
| Condiciones mixtas | 7 | 0 | 20 |
| Controles invertidos desde el inicio | 0 | 0 | 20 |
| Controles invertidos en el movimiento 250 | 0 | 0 | 20 |

| Comprobación adicional (sin entrenamiento extra) | Sin memoria | Este modelo |
|---|---|---|
| Fuera del rango de práctica (empuje 13 a 16 N, fricción 5 a 7 N, poste 1,8 a 2,6 m, controles invertidos en aproximadamente la mitad) | 22 de 40 | 40 de 40 |
| Partidas nuevas con condiciones mixtas | 18 de 40 | 40 de 40 |
| Controles invertidos cada 50 movimientos | 0 de 20 | 20 de 20 |
| Este modelo con las notas ocultas | no aplica | 0 de 60 |
| Este modelo con las notas falseadas | no aplica | 0 de 60 |

No hay resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible: el modelo solo se evalúa en CartPole.

## Requisitos de hardware

- El modelo no se ejecuta de forma aislada: requiere cargar Laya base (421.293.830 parámetros) más los 75.278.337 parámetros superpuestos, ambos en precisión media (fp16/bf16).
- VRAM estimada: aproximadamente 0,9 a 1,0 GB solo de pesos en precisión media; con estado de ejecución y overhead del runtime, del orden de 1,5 a 2 GB. No hay datos oficiales de VRAM en la información disponible.
- Cabe sin dificultad en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4070, RTX 4090) y en CPU, dado el tamaño y que se trata de inferencia paso a paso sobre una ventana textual corta.
- Una GPU A100 o H100 no es necesaria; el cuello de botella probable es el bucle de simulación de `play.py`, no el cómputo del transformer.
- Opciones de despliegue: el flujo documentado es `pip install laya torch safetensors huggingface_hub numpy` y `python play.py` con los argumentos `--reverse-at`, `--friction`, `--push`, `--pole` y `--no-memory`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y el README no referencia formatos GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en CartPole con condiciones cambiantes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neeraj-889/laya-with-memory | 75,3 M en el checkpoint (421,3 M base) | no disponible | 20/20 en condiciones mixtas; 40/40 fuera de rango | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Neeraj-889/laya-cartpole-recovery | no disponible | no disponible | 7/20 en condiciones mixtas; 0/20 con controles invertidos; 18/40 nuevas | no disponible en la información | Hugging Face |
| convaiinnovations/laya | 421.293.830 | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se han encontrado en la información disponible otros modelos comparables de control de CartPole con adaptación en contexto.

## Limitaciones y advertencias

- Dependencia total de las notas: con las notas ocultas o falseadas, el modelo pierde 0 de 60 partidas; según la model card, sin notas cae en unos 30 movimientos de media incluso en la pista normal. Siempre hay que pasar las notas.
- Rigidez del formato: el modelo se entrenó con la redacción exacta de `describe()`; cualquier cambio en el texto de las notas puede degradar el comportamiento.
- Evidencia estadística limitada: una sola ejecución de entrenamiento y 20 partidas por test, según reconoce el propio autor.
- Solo simulación con lecturas exactas: Laya no se ha probado con sensores ruidosos, por lo que no hay garantías de traslado a entornos físicos.
- Dominio estrecho: la partida termina con 12 grados de inclinación, así que la habilidad de rescatar postes muy inclinados no se ha evaluado.
- El checkpoint no es autocontenido: requiere la revisión `ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5` del modelo base; una revisión distinta puede cambiar el comportamiento.
- Licencia Apache 2.0 en los metadatos, pero el README no detalla términos adicionales sobre el uso comercial de los pesos parciales; conviene verificar la licencia del modelo base antes de un uso productivo.
- Riesgo de alucinación en el sentido de NLP: no aplica como tal, pero sí existe el riesgo de que el modelo ignore o malinterprete notas correctas, algo que el autor no ha cuantificado fuera de las condiciones de los tests publicados.
- Búsqueda web: el único resultado devuelto fue una página de Google Maps sin relación con el modelo; no se encontraron papers, blogs ni repositorios adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neeraj-889/laya-with-memory
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Punto de partida del ajuste: https://huggingface.co/Neeraj-889/laya-cartpole-recovery
- Repositorio del modelo (no identificado en la información disponible): no disponible
- Paper, blog o demo: no disponible
