# Daniele-04/dqn-SpaceInvadersNoFrameskip-v4

## Resumen

`Daniele-04/dqn-SpaceInvadersNoFrameskip-v4` es una política de aprendizaje por refuerzo profundo basada en DQN (Deep Q-Network) entrenada con Stable-Baselines3 para el entorno de Atari `SpaceInvadersNoFrameskip-v4`. El modelo lo publica el usuario Daniele-04 como experimento del curso "Deep Reinforcement Learning" de Hugging Face (Unit 3) y combina un entrenamiento online inicial con un refinamiento offline sobre demostraciones generadas en un emulador de entrenamiento independiente.

Arquitectura y tamaño: se trata de una red neuronal convolucional entrenada desde cero que, a partir de cuatro frames consecutivos en escala de grises de 84 × 84 píxeles, estima seis valores Q —uno por cada acción disponible— y selecciona el máximo en modo greedy. No es un modelo de lenguaje: no tiene decodificación autoregresiva ni ventana de contexto textual, sino un estado observable de cuatro frames apilados.

Su relevancia es metodológica más que de producto: la model card documenta de forma inusualmente detallada el rendimiento bajo condiciones de evaluación (greedy, exploración al 1 %, acciones sticky al 25 %) y una auditoría cuantitativa del solapamiento entre las imágenes vistas en evaluación y las usadas para el aprendizaje Q offline, algo poco habitual en este tipo de artefactos. Los resultados muestran un rendimiento muy alto en el entorno determinista v4 (19 328,50 ± 147,45 de recompensa media) que cae drásticamente bajo perturbaciones (546,20 con sticky actions al 25 %), por lo que debe interpretarse como una política especializada en el simulador exacto y no como una petición generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (encoder convolucional) + cabeza Q que estima 6 valores Q; entrenada con DQN de Stable-Baselines3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4 frames apilados de 84 × 84 en escala de grises (equivalente a 4 pasos de observación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, it (según metadatos de la model card; sin relevancia funcional: no hay salida textual) |
| Licencia | no disponible |
| Formato de pesos | Pesos de Stable-Baselines3 en repositorio de Hugging Face (carga con `DQN.load`); tamaño del repo 0.0 GB según metadatos |
| Acciones | 6 (valor Q máximo en modo greedy) |
| Entorno | SpaceInvadersNoFrameskip-v4 |
| Tarea (pipeline) | reinforcement-learning |
| Descargas / likes | 98 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo es un agente DQN con un codificador convolucional que procesa cuatro frames consecutivos de 84 × 84 en escala de grises y produce seis valores Q, de los que se toma el argmax en modo greedy. La inferencia se realiza exclusivamente con `DQN.load` y `predict`, y la red guardada no contiene estado del emulador, direcciones de memoria, lista de acciones, semilla, reloj, procedimiento de búsqueda ni tabla de búsqueda de observaciones.

El entrenamiento arranca con DQN online sobre una Tesla T4 en Google Colab: la última validación guardada en GPU se sitúa en 3 100 000 decisiones, aunque la sesión gratuita terminó antes del objetivo de 10 000 000 decisiones indicado en el notebook. El checkpoint de Colab seleccionado se entrenó durante 1 600 000 decisiones y, antes de la evaluación del curso, se limitaron los checkpoints online elegibles a un máximo de 4 000 000 decisiones (una continuación en CPU había alcanzado 4 584 000 al apagarse y todos los checkpoints por encima del límite fueron excluidos).

Después se aplica un refinamiento offline: durante la recolección, la búsqueda con beam search utilizó estados guardados del simulador, recompensas de entrenamiento e información sobre formaciones enemigas para comparar continuaciones alternativas, y todas las demostraciones resultantes se reprodujeron en el entorno original. El codificador convolucional se congeló durante el aprendizaje offline. Una actualización de DQN ajustada combinó objetivos de un paso y de varios pasos con una pérdida de margen amplio sobre 57 307 transiciones autogeneradas; se re-simularon tres elecciones de entrenamiento equivalentes tras una comprobación de 10 decisiones y las secuencias completas de imágenes y recompensas coincidieron. Se generaron además 2 238 trayectorias de recuperación verificadas tras desviaciones en partidas de entrenamiento, excluyendo del etiquetado de objetivo la acción perturbadora, y una actualización regularizada de mínimos cuadrados aumentó el margen en decisiones de acción difíciles.

## Capacidades

- Control de política en el entorno Atari `SpaceInvadersNoFrameskip-v4`: selecciona la acción de mayor valor Q entre 6 acciones posibles.
- Procesamiento de observaciones visuales: cuatro frames apilados de 84 × 84 en escala de grises.
- Inferencia autocontenida con `DQN.load` y `predict` de Stable-Baselines3, compatible con el ecosistema de Hugging Face y RL Zoo.
- Política determinista en modo greedy, con evaluación repetible documentada en distintos streams de semilla.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling, function calling, soporte de agentes ni capacidades multilingües en el sentido convencional; los idiomas declarados (en, it) son metadatos sin efecto sobre el comportamiento del agente.
- No dispone de modo de razonamiento explícito, ni entrada de audio, ni decodificación especulativa.

## Casos de uso

- Reproducción didáctica del curso de Deep RL de Hugging Face: permite cargar la política con `DQN.load` y reproducir la evaluación del Unit 3 sobre `SpaceInvadersNoFrameskip-v4`, sirviendo de referencia para comparar un DQN online estándar frente a uno refinado offline.
- Estudio de solapamiento entre entrenamiento y evaluación en RL: la auditoría publicada (overlap.json) permite analizar el 95,669 % de coincidencias exactas de stacks de imágenes en evaluación greedy frente al 30,304 % con exploración al 1 %, un caso práctico para enseñar límites de generalización.
- Análisis de robustez ante perturbaciones: el modelo sirve como banco de pruebas para medir caídas de rendimiento bajo acciones sticky al 25 % (546,20 de media) o exploración epsilon al 1 % (685,50 en semilla 0; 837,95 en semilla separada), útil para evaluar técnicas de regularización en RL.
- Generación de demostraciones y trayectorias de recuperación: las 2 238 trayectorias verificadas tras desviaciones son material reutilizable para entrenamiento por imitación o aprendizaje offline en experimentos similares.
- Integración en pipelines de evaluación con RL Zoo: la compatibilidad con `rl_baselines3_zoo` v2.8.0 y el evaluador de Hugging Face permite incorporar el agente a comparativas automáticas de checkpoints.
- Investigación sobre entrenamiento asistido por simulador: ilustra cómo el uso de estados guardados del simulador y búsqueda beam para generar demostraciones mejora la política, con la advertencia de que añade un coste de cómputo considerable respecto a DQN puramente online.
- Referencia negativa de especialización excesiva: adecuado para documentar políticas que solo funcionan en el simulador determinista v4 y fallan al cambiar ligeramente las condiciones, como ejercicio de diseño de protocolos de evaluación.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card; `verified: false`):

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| DQN | reinforcement-learning | SpaceInvadersNoFrameskip-v4 | mean_reward | 19328.50 +/- 147.45 |

Tabla de evaluación ampliada de la model card (recompensas de partida completa sin recortar, registradas por `Monitor`):

| Condicion | Partidas | Media | SD poblacional | Media - SD | Mediana | Percentil 10 |
|---|---:|---:|---:|---:|---:|---:|
| Evaluacion del curso, greedy | 10 | 19 328,50 | 147,45 | 19 181,05 | 19 302,5 | 19 120,0 |
| Greedy, semilla separada | 100 | 19 334,90 | 155,63 | 19 179,27 | 19 345,0 | 19 120,0 |
| Greedy, todos los waits iniciales | 30 | 19 320,67 | 146,79 | 19 173,88 | 19 345,0 | 19 120,0 |
| RL Zoo por defecto, 1 % exploracion | 10 | 685,50 | 364,19 | 321,31 | 572,5 | 346,0 |
| 1 % exploracion, semilla separada | 100 | 837,95 | 392,37 | 445,58 | 770,0 | 415,5 |
| 25 % sticky actions, greedy | 100 | 546,20 | 238,42 | 307,78 | 550,0 | 242,5 |

Puntuación del curso declarada: 19 181,05, calculada a partir de 19 328,50 ± 147,45 en diez partidas greedy completas; la primera partida evaluada (replay.mp4) obtuvo 19 345 y dura unos 12,1 minutos a velocidad de juego. Intervalos bootstrap condicionales al 95 % para la puntuación de 100 partidas: 371,4 a 525,8 con 1 % de exploración y 253,9 a 365,8 con sticky actions.

Auditoría de solapamiento con las imágenes usadas para aprendizaje Q offline:

| Evaluacion | Decisiones | Tasa de coincidencia exacta | Stacks distintos | Stacks distintos ausentes de ejemplos offline |
|---|---:|---:|---:|---:|
| Greedy, todos los waits iniciales | 332 329 | 95,669 % | 43 028 | 1 692 |
| 1 % exploracion | 108 269 | 30,304 % | 74 149 | 70 137 |
| 25 % sticky actions | 86 854 | 14,275 % | 70 343 | 68 982 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto es una CNN pequeña (entrada 4 × 84 × 84 en escala de grises) que cabe holgadamente en cualquier GPU consumer, aunque el tamaño exacto del checkpoint no se publica (el repositorio figura con 0.0 GB, señal de que el archivo no está cuantificado en el informe).
- GPU de entrenamiento documentada: Tesla T4 en Google Colab, con 3 100 000 decisiones de validación guardada en GPU; también hubo una continuación en CPU que alcanzó 4 584 000 decisiones.
- Cabe en GPU consumer: sí, por la naturaleza de la red convolucional de Atari; no se publican cifras de VRAM por cuantización.
- Opciones de despliegue: carga con `DQN.load` de Stable-Baselines3; evaluación con el evaluador de Hugging Face (`results.json`) y con RL Zoo (`rl-baselines3-zoo` v2.8.0, opción `--deterministic`, semilla 0). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no publicados; como referencia indirecta, la primera partida evaluada dura aproximadamente 12,1 minutos a velocidad de juego y la evaluación greedy realizó 332 329 decisiones en 30 partidas.
- Coste de entrenamiento: el autor advierte de que la búsqueda en el simulador añade un cómputo considerable, por lo que la comparación con un DQN puramente online exige cautela.

## Comparativa con modelos similares

| Modelo | Parametros | Entorno / tarea | Rendimiento (mean_reward) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daniele-04/dqn-SpaceInvadersNoFrameskip-v4 | no disponible | SpaceInvadersNoFrameskip-v4 | 19 328,50 ± 147,45 (10 partidas greedy); 685,50 con 1 % exploracion | no disponible | Hugging Face, 98 descargas |
| DQN baseline del curso Unit 3 de Hugging Face | no disponible | SpaceInvadersNoFrameskip-v4 | no disponible en la informacion | no disponible | Curso de Hugging Face |
| RL Zoo default (entorno de evaluacion citado, 1 % exploracion) | no disponible | SpaceInvadersNoFrameskip-v4 | 685,50 ± 364,19 en este mismo archivo evaluado | no disponible | DLR-RM/rl-baselines3-zoo v2.8.0 |
| DQN puramente online (referencia cualitativa de la model card) | no disponible | SpaceInvadersNoFrameskip-v4 | no disponible | no disponible | no disponible |

Nota: la comparación con el baseline de RL Zoo corresponde al mismo archivo de política evaluado con exploración al 1 % por defecto, no a un modelo distinto. La model card insiste en que el refinamiento offline con búsqueda en el simulador añade un coste de cómputo considerable, de modo que cualquier comparación con DQN online requiere matices.

## Limitaciones y advertencias

- Especialización extrema en el simulador determinista v4: perturbaciones modestas cambian sustancialmente los resultados. La media cae de 19 328,50 a 685,50 con exploración del 1 % y a 546,20 con sticky actions al 25 %.
- Sesgo de solapamiento con los datos offline: el 95,669 % de las pilas de imágenes vistas en evaluación greedy coincide exactamente con ejemplos usados para aprendizaje Q offline, con 1 692 stacks distintos ausentes; el resultado greedy dice poco sobre generalización.
- Baja diversidad de retornos: los waits iniciales entre 1 y 30 produjeron solo 4 retornos distintos, y en cada grupo de inicios separados 4 frames la política vio la misma secuencia de imágenes durante al menos las últimas 10 788 decisiones.
- Riesgo de sobreajuste al entorno de entrenamiento: el refinamiento offline empleó estados guardados del simulador, recompensas e información de formaciones enemigas, lo que no está disponible en un entorno real.
- Licencia no disponible: el metadato de licencia no aparece en la información proporcionada, por lo que no puede garantizarse el uso comercial; debe consultarse la model card y el repositorio antes de cualquier despliegue en producción.
- Idiomas declarados (en, it) irrelevantes funcionalmente: no hay salida textual; el agente solo produce una acción entre 6.
- Sin resultados verificados: el model-index marca `verified: false` y las métricas proceden del propio autor.
- Sin datos de parámetros, cuantización ni latencia: impide estimar costes de despliegue o requisitos exactos de VRAM más allá de la inferencia cualitativa.
- El checkpoint seleccionado para el curso se entrenó 1 600 000 decisiones y los checkpoints online elegibles se limitaron a 4 000 000 decisiones; un checkpoint de CPU con 4 584 000 decisiones fue excluido.
- No es un modelo generativo ni versátil: no sirve para generación de texto, código, razonamiento, tool calling ni agentes fuera del bucle de decisiones del entorno Atari.

## Enlaces

- Hugging Face: https://huggingface.co/Daniele-04/dqn-SpaceInvadersNoFrameskip-v4
- Curso Unit 3 de Hugging Face Deep RL: https://huggingface.co/learn/deep-rl-course/en/unit3/hands-on
- Vídeo de la primera partida evaluada: https://huggingface.co/Daniele-04/dqn-SpaceInvadersNoFrameskip-v4/resolve/main/replay.mp4
- RL Zoo (v2.8.0, script push_to_hub): https://github.com/DLR-RM/rl-baselines3-zoo/blob/v2.8.0/rl_zoo3/push_to_hub.py
- Artefactos de evaluación citados en la model card: `course.json`, `test.json`, `sweep.json`, `default.json`, `exploration.json`, `sticky.json`, `overlap.json`, `uncertainty.json`, `results.json`, `replay.mp4` (en el repositorio de Hugging Face)
