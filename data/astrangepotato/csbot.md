# astrangepotato/csbot

## Resumen

csbot es un proyecto de investigación sobre aprendizaje por imitación aplicado a Counter-Strike 2. El repositorio, publicado por el usuario astrangepotato, contiene únicamente el código de un bot offline que aprende a jugar imitando a jugadores profesionales a partir del dataset CounterStrike-1K (Anirudhh Ramesh, mapas Dust II). El modelo subyacente es una red neuronal recurrente que procesa fotogramas de juego a 720p, el estado del HUD propio y una señal visual de movimiento calculada a partir de los dos últimos fotogramas, con un bucle de inferencia a 10 Hz (cada 100 ms).

La arquitectura combina un codificador convolucional ResNet34 preentrenado con un recorte centrado en la mira (crosshair crop), una capa recurrente GRU, una cabeza de movimiento de dos ejes, bins geométricos de apuntado y un esquema de chunking de acciones de 4 pasos. El entrenamiento se realiza mediante clonación de comportamiento (behavior cloning) sobre secuencias ordenadas de acciones, distribuidas en carriles recurrentes independientes.

Es relevante como ejemplo reproducible de un pipeline completo de imitación para videojuegos: incluye entrenador, evaluador contra baselines sin habilidad, comprobación de aprendizaje previa, benchmark de velocidad, lanzador en Modal y un runner en vivo limitado a partidas offline contra bots. En el momento de la ficha no se han publicado pesos entrenados ni resultados de evaluación; el repositorio contiene solo código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet34 preentrenado) + GRU + cabezas de accion (movimiento de dos ejes, bins de apuntado, chunk de 4 pasos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa 1 fotograma + estado HUD + senal de movimiento; estado recurrente via GRU) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch `.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible para el codigo; los pesos derivados del dataset quedan sujetos a CC BY-NC 4.0 (no comercial) |
| Formato de pesos | checkpoint PyTorch (`.pt`); pesos entrenados no publicados |

## Arquitectura y entrenamiento

La red `LocalController` toma como entrada un fotograma de juego a 720p, un recorte centrado en la mira, el vector de estado del HUD (obtenido de filas del dataset o en vivo mediante Game State Integration) y una señal de movimiento visual derivada de los dos últimos fotogramas. El codificador convolucional es un ResNet34 preentrenado; su salida se combina con las demás entradas y pasa por una GRU que mantiene estado temporal. La salida se reparte en una cabeza de movimiento de dos ejes, bins geométricos para el apuntado y un chunk de 4 acciones, que se decodifican a botones y giros de ratón.

El entrenamiento es clonación de comportamiento supervisada sobre el dataset CounterStrike-1K (Dust II, 1K release, licencia CC BY-NC 4.0). El entrenador (`controller_local_train.py`) organiza chunks ordenados en carriles recurrentes independientes y ofrece opciones como `--compile-encoder`, `--encode-group 32` y `--freeze-early`. El pipeline incluye una comprobación temprana de aprendizaje (`gate.py`), un benchmark de GPU y pipeline de datos (`speed.py`) y una evaluación sobre metraje profesional reservado (`evaluate.py`) que compara contra baselines sin habilidad. No se documentan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Predicción de botones y giros de ratón a 10 Hz a partir de fotogramas de Counter-Strike 2.
- Procesamiento de imagen de juego a 720p con recorte centrado en la mira.
- Fusión de estado del HUD propio (salud, munición, etc.) mediante Game State Integration.
- Codificación de movimiento visual a partir de dos fotogramas consecutivos.
- Apuntado discreto mediante bins geométricos y movimiento continuo de dos ejes.
- Emisión de acciones en chunks de 4 pasos para reducir latencia de control.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por imitación para videojuegos: el repositorio sirve como base reproducible para estudiar clonación de comportamiento en un FPS con observaciones visuales de alta dimensionalidad.
- Evaluación de pipelines de datos de gameplay: el streaming por shards (`controller_full_stream.py`) y el benchmark de velocidad permiten medir el coste de entrenar sobre datasets de vídeo y acciones a gran escala.
- Desarrollo de agentes de control en tiempo real: el runner a 10 Hz con salida XTEST es un ejemplo de bucle de inferencia de baja latencia con liberación segura de teclas al salir.
- Docencia y divulgación: el proyecto documenta decisiones, evidencias y fallos en `docs/controller-training.md`, útil para explicar el ciclo completo de un proyecto de imitation learning.
- Pruebas de infraestructura de entrenamiento en cloud: el lanzador de Modal con límite de gasto (`--max-usd`) y guardado cada 10 minutos sirve para prototipar entrenamientos acotados en coste.
- Comparación de baselines sin habilidad: el evaluador sobre metraje profesional reservado permite medir si un checkpoint supera a políticas triviales antes de probarlo en partida.
- Experimentación con control de ratón y teclado en Linux: la capa de entrada XTEST y la liberación de teclas al terminar son reutilizables en otros entornos de prueba offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los pesos entrenados y su evaluación no están subidos todavía. El repositorio incluye herramientas de evaluación (`evaluate.py`) que puntúan checkpoints contra baselines sin habilidad, pero no se aportan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Por la arquitectura (ResNet34 + GRU) es previsible que quepa en GPUs de consumo, pero no hay cifras publicadas.
- GPU recomendadas para entrenamiento: la model card cita H100 en el ejemplo de entrenamiento con Modal (`--gpu H100`).
- GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: ejecución nativa con PyTorch (`python -m csbot.controller_run`), entrenamiento en Modal (`deploy/controller_modal.py`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: bucle de control a 10 Hz (100 ms por paso); no se publican cifras de throughput de entrenamiento.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de imitation learning para Counter-Strike 2 con especificaciones publicadas que permitan una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Proyecto en desarrollo: no hay pesos entrenados ni evaluación publicada; el repositorio contiene solo código.
- Uso exclusivo en partidas offline contra bots. Emplearlo en partidas online o multijugador constituye trampa, incumple las reglas de Counter-Strike 2 y puede provocar el baneo de la cuenta. El código no distingue entre partidas offline y online.
- Licencia del código no disponible; los pesos entrenados sobre el dataset CounterStrike-1K heredan la licencia CC BY-NC 4.0 y, por tanto, quedan restringidos a uso no comercial.
- El dataset cubre únicamente Dust II (1K release), lo que limita la generalización a otros mapas y contextos.
- Riesgo de sobreajuste a metraje profesional y de comportamiento errático fuera de la distribución del dataset.
- Riesgo de teclas atascadas si el proceso se mata con `kill -9`; es necesario pulsar la tecla para liberarla.
- La sensibilidad del juego debe fijarse en 1.5 para que el mapeo de ratón sea consistente.
- No es un modelo de lenguaje: no soporta generación de texto, razonamiento, tool calling ni capacidades multilingües.
- No se documentan sesgos específicos más allá de los derivados del estilo de juego de los profesionales del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/astrangepotato/csbot
- Dataset CounterStrike-Dataset (Anirudhh Ramesh): https://huggingface.co/datasets/ArnieRamesh/CounterStrike-Dataset
- Documentación de entrenamiento del repositorio: `docs/controller-training.md` (incluida en el repositorio)
