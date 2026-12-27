# Neeraj-889/laya-two-games

## Resumen

Laya plays two games es un modelo de decisión derivado de Laya (convaiinnovations/laya), publicado por Neeraj-889 bajo licencia Apache 2.0. Su función es jugar de forma autónoma a dos entornos de simulación —CartPole y Flappy Bird— recibiendo el estado del juego como texto y eligiendo entre dos acciones en cada paso (izquierda/derecha en CartPole, aletear/esperar en Flappy Bird).

Técnicamente es un fine-tuning por imitación de la arquitectura de Laya con dos expertos específicos, uno por juego. Cada experto añade 75 millones de parámetros sobre una base compartida de 346 millones, lo que da un total de 497 millones de pesos en lugar de los 843 millones que ocuparían dos modelos independientes. El enrutamiento entre expertos es determinista: una regla fija selecciona el experto según el juego, por lo que no se trata de un MoE clásico con router aprendido.

Su relevancia es experimental: demuestra que se puede especializar un modelo base de decisión en dos tareas sin duplicar toda la red, con resultados en benchmarks propios ligeramente superiores al modelo compartido previo. El repo ocupa 0,3 GB y no se ha publicado información sobre descargas, likes ni benchmarks externos estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de decisión con dos expertos específicos (últimas 4 capas del encoder, norm final, cabeza de decisión y scorer propios); enrutamiento fijo por regla, no aprendido |
| Parametros totales | 497 millones (346 M compartidos + 75 M por experto) |
| Parametros activos | No aplica (no es un MoE con router aprendido) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en media precisión) |
| Idiomas soportados | No disponible (el modelo consume descripciones de estado en texto en inglés, pero no se documentan capacidades multilingües) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (requiere `play.py` y descarga de la base Laya, revisión `ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5`) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Laya, un modelo de decisión que procesa el estado del entorno como texto. Sobre la base se añaden dos conjuntos de pesos específicos por tarea: cada experto tiene sus propias últimas 4 capas del encoder, normalización final, cabeza de decisión y scorer. Los pesos de las capas iniciales se comparten entre ambos expertos. La elección de experto se realiza con una regla explícita basada en el juego que se está ejecutando, de modo que el modelo no aprende a enrutar y se comporta como dos cabezas especializadas sobre un backbone común.

El entrenamiento es por imitación, no por recompensa. Cada experto se inicializó desde la base Laya y completó 12 rondas de 200 pasos con batch 32 y tasa de aprendizaje 5e-5. Se evaluaron los checkpoints guardados tras las últimas tres rondas y se seleccionó aquel con mejor resultado en su test más débil. Para CartPole el profesor es un controlador que conoce las condiciones ocultas (el modelo lee notas sobre sus dos últimos empujes); para Flappy Bird se usó la tabla de Q-learning publicada por anthonyli358/FlapPyBird-Reinforcement-Learning (licencia MIT), que gana entre el 99 y el 100 % de las partidas. Se documenta un único entrenamiento por experto.

## Capacidades

- Juego autónomo de CartPole a partir de la posición descrita en texto y elección entre dos acciones (izquierda o derecha).
- Juego autónomo de Flappy Bird a partir de la posición descrita en texto y elección entre dos acciones (aleteo o espera).
- Manejo de condiciones ocultas y perturbaciones en CartPole: empuje, fricción, longitud del péndulo y controles invertidos.
- Adaptación a inversión de controles a mitad de episodio en CartPole.
- Adaptación a cursos de Flappy Bird con saltos grandes entre huecos, distintos tamaños de hueco y arranque aleatorio.
- Especialización por tarea mediante pesos específicos que comparten un backbone común.
- No dispone de capacidades de generación libre de texto, razonamiento general, código, matemáticas, visión, audio, tool calling, agentes ni multilingüismo documentadas.

## Casos de uso

- Investigación en aprendizaje por imitación: reproducir el flujo de destilación de un profesor (controlador experto o tabla Q) a un modelo de decisión basado en lenguaje, usando el repositorio y los hiperparámetros documentados.
- Evaluación de compartición de pesos en modelos multi-tarea: comparar el uso de cabezas específicas por tarea frente a un modelo totalmente compartido con los test ya definidos por el autor.
- Prototipado educativo de agentes de control en entornos clásicos: CartPole y Flappy Bird permiten observar cómo un modelo basado en texto traduce observaciones a acciones discretas en un entorno controlado.
- Estudio de robustez ante condiciones no vistas: los tests con fricción de 4 N, empuje de 12, péndulo de 1,6 m o controles invertidos sirven para medir generalización sin reentrenar.
- Análisis de coste de almacenamiento y despliegue de modelos especializados: el modelo muestra cómo 497 millones de pesos cubren dos tareas frente a 843 millones de dos modelos independientes.
- Reproducción de benchmarks internos de control: con `play.py` se pueden ejecutar los mismos tests y semillas del autor para validar resultados de forma independiente.
- Comparación de estrategias de destilación: se puede sustituir el profesor de CartPole o el de Flappy Bird y medir el impacto en el número de pesos por experto y en las métricas.

## Benchmarks y rendimiento

Resultados publicados en la model card. Cada test consta de 200 partidas nuevas no vistas durante el entrenamiento; los umbrales de aprobado se fijaron antes de las pruebas.

| Test CartPole | Umbral | Este modelo | Pesos compartidos |
|---|---|---|---|
| Normal, 200 movimientos | 180 | 200 | 200 |
| Condiciones ocultas (empuje, fricción, longitud, controles invertidos) | 140 | 200 | 200 |
| Controles invertidos en el movimiento 100 | 140 | 200 | 200 |
| Dos golpes, fricción 4 N, 150 movimientos | 110 | 189 | 190 |
| Dos golpes, fricción 4 N, controles invertidos | 110 | 200 | 192 |
| Total | — | 989 de 1.000 | 982 de 1.000 |

| Test Flappy Bird, 600 fotogramas (unos 14 tubos) | Umbral | Este modelo | Pesos compartidos |
|---|---|---|---|
| Normal | 180 | 182 | 81 |
| Saltos grandes entre huecos, hueco de 110 píxeles | 160 | 169 | 113 |
| Saltos grandes, hueco de 100 píxeles | 140 | 165 | 104 |
| Saltos grandes, arranque aleatorio | 140 | 173 | 103 |
| Total | — | 689 de 800 | 401 de 800 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los pesos del repo ocupan 0,3 GB en media precisión y se combinan con la base Laya descargada aparte; el requisito total de memoria dependerá de la base y del prompt utilizado.
- GPU recomendadas: no disponible. El modelo no publica cifras de rendimiento por GPU.
- Encaje en GPU de consumo: no disponible; por el tamaño del repo (0,3 GB) y la base Laya, es plausible en GPUs de consumo con suficiente memoria, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: únicamente el script `play.py` del autor, que descarga la base Laya y superpone los expertos. Requiere `laya==0.6.0`, `torch`, `safetensors`, `huggingface_hub` y `numpy`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neeraj-889/laya-two-games | 497 M (346 M compartidos + 2×75 M) | No disponible | CartPole y Flappy Bird | Apache 2.0 | Hugging Face |
| convaiinnovations/laya (base) | No disponible en la información proporcionada | No disponible | Modelo base de decisión | Apache 2.0 | Hugging Face |
| Experto individual por juego (según la card) | 346 M + 75 M por experto | No disponible | Una sola tarea por modelo | Apache 2.0 | No se publica como repo independiente |
| Modelo compartido previo (referencia del autor) | No disponible | No disponible | CartPole y Flappy Bird | No disponible | No disponible como modelo |

## Limitaciones y advertencias

- Un único entrenamiento por experto: el test normal de Flappy Bird superó el umbral por solo 2 partidas (182 frente a 180), por lo que otra ejecución podría no alcanzarlo.
- Flappy Bird funciona bien, pero no es perfecto: una regla simple ("alethear cuando está bajo") gana alrededor del 91 % en cursos normales; Laya solo destaca en saltos grandes, donde la regla baja al 41-66 %.
- Los expertos no aprenden entre sí: cada juego nuevo requeriría añadir 75 millones de parámetros adicionales.
- Es obligatorio indicar al modelo qué juego se está jugando; con el experto incorrecto el comportamiento es malo.
- Solo simulación con lecturas exactas: Flappy Bird se probó únicamente con su gravedad y fuerza de aleteo normales.
- Dependencia del script del autor: los pesos no cargan por sí solos, requieren la base Laya en una revisión concreta y `play.py`.
- No se documentan sesgos de idioma ni de otro tipo, ni riesgos de alucinación en el sentido habitual, al ser un modelo de decisión y no de generación de texto libre.
- Licencia Apache 2.0 permitida para uso comercial; las reglas de `flappy_bird.py` siguen el proyecto del profesor y se detallan en `THIRD_PARTY.md`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neeraj-889/laya-two-games
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Repositorio del profesor de Flappy Bird (MIT): https://github.com/anthonyli358/FlapPyBird-Reinforcement-Learning
