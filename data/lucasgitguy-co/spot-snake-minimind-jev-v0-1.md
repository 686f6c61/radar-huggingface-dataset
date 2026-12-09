# Lucasgitguy-co/spot-snake-minimind-jev-v0.1

## Resumen

Spot Snake MiniMind-JEV es un modelo de decisión especializado, no un generador de texto. Se trata de un post-entrenamiento del modelo base cnfeichen/minimind-jev-v0.1 orientado a seleccionar movimientos en el videojuego Spot's Biscuit Snake. El autor, Lucasgitguy-co, lo publica con licencia MIT y un repositorio de apenas 0,1 GB que contiene una cabeza de ranking entrenada sobre un encoder congelado BAAI/bge-small-zh-v1.5.

El modelo resuelve un problema muy acotado: dado un conjunto de movimientos que el propio juego ya marca como seguros, el sistema los ordena y elige uno imitando a un profesor heurístico que maximiza el espacio libre disponible. No genera lenguaje ni razona de forma general; es un ranker que consume representaciones del estado del juego y produce una preferencia entre opciones candidatas.

Su relevancia es fundamentalmente metodológica y de nicho: demuestra cómo adaptar un modelo pequeño de MiniMind a una tarea de decisión concreta mediante fine-tuning supervisado sobre un dataset propio (spot-snake-decisions-v0.1), con métricas reproducibles y artefactos de calibración. No está pensado para uso general ni para producción fuera del videojuego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de ranking sobre encoder BGE-small-zh-v1.5 congelado (base MiniMind-JEV) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; sin soporte GGUF (llama.cpp no tiene conversor para la cabeza de ranking personalizada) |
| Idiomas soportados | no disponible (el encoder base es de chino, pero la tarea es de decisión, no lingüística) |
| Licencia | MIT |
| Formato de pesos | safetensors (head.safetensors) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer generativo completo en el sentido habitual. El repositorio contiene una cabeza de ranking entrenada (`head.safetensors`) que opera sobre las representaciones producidas por un encoder BAAI/bge-small-zh-v1.5 congelado, incluido en la carpeta `encoder/`. El punto de partida es el modelo cnfeichen/minimind-jev-v0.1 (commit fa26d3e20f), sobre el que se aplica un post-entrenamiento supervisado para la tarea de selección de movimientos.

El entrenamiento utiliza el dataset spot-snake-decisions-v0.1, en el que el juego proporciona los movimientos seguros y un profesor heurístico (que prioriza mantener el mayor espacio abierto) define la etiqueta aceptada. Se reportan cinco épocas de entrenamiento; el mejor checkpoint en validación alcanza un 57,70 % de acuerdo con el profesor sobre 1.785 filas, y el checkpoint seleccionado obtiene un 55,80 % en el conjunto de test reservado (1.708 filas). No se documentan detalles sobre número de tokens, composición exacta del dataset ni uso de RLHF o DPO; el paradigma es imitación supervisada de una heurística.

## Capacidades

- Ranking de movimientos seguros en Spot's Biscuit Snake: ordena las opciones que el juego ya valida como libres de colisión.
- Imitación de un profesor heurístico basado en maximizar el espacio abierto disponible.
- Integración con el servidor local del juego mediante `scripts/serve.py`, que expone la partida en http://127.0.0.1:8000.
- Carga y recarga de pesos verificada: el subconjunto de test recargado desde disco mantiene un 56,25 % de acuerdo sobre 32 filas.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No dispone de modo thinking ni de etiquetas think; la model card indica explícitamente que la cabeza es un ranker, no un generador de texto.

## Casos de uso

- Automatización de partidas de Spot's Biscuit Snake: el modelo selecciona entre los movimientos seguros que ofrece el juego, sustituyendo la decisión del jugador por una política aprendida que imita al profesor heurístico.
- Evaluación de políticas de decisión en entornos con acciones discretas y restricciones de seguridad: sirve como banco de pruebas para comparar imitación supervisada frente a heurísticas manuales en un dominio acotado.
- Investigación sobre post-entrenamiento de modelos pequeños: el repositorio incluye métricas, scripts de calibración (lvw-calibrate) e instrucciones de fine-tuning, lo que permite reproducir el pipeline sobre otros juegos o tareas de ranking.
- Generación de datasets de decisiones: el generador del dataset (en el repo del dataset) puede reutilizarse para crear nuevos conjuntos etiquetados por heurísticas en otros dominios de juego.
- Docencia y demostraciones de IA para juegos: el despliegue local con un solo comando y un repositorio de 0,1 GB facilita su uso en entornos educativos sin infraestructura GPU dedicada.
- Servicio local de asistencia al jugador: mediante el servidor HTTP incluido, se puede integrar como componente de decisión en una aplicación de escritorio o web que consuma el endpoint local.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Acuerdo con el profesor (base, validacion) | 56,30 % | 1.785 filas |
| Acuerdo con el profesor (mejor de 5 epocas, validacion) | 57,70 % | 1.785 filas |
| Acuerdo con el profesor (checkpoint seleccionado, test) | 55,80 % | 1.708 filas |
| Acuerdo con el profesor (archivos recargados, subconjunto test) | 56,25 % | 32 filas |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de puntuación de juego, tasa de victoria o velocidad; la model card indica explícitamente que esas métricas no se han medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 0,1 GB, lo que sugiere que el encoder BGE-small y la cabeza caben holgadamente en cualquier GPU consumer moderna e incluso en CPU.
- GPU recomendadas: no se especifican; por el tamaño del artefacto, una RTX 3060 o superior sería más que suficiente, y probablemente también una GPU integrada o CPU.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del repositorio.
- Opciones de despliegue: servidor local incluido (`scripts/serve.py`, endpoint en http://127.0.0.1:8000); no hay soporte GGUF ni conversor para llama.cpp; no se documenta integración con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo es un artefacto muy específico (cabeza de ranking para un videojuego concreto) y no encaja en las categorías habituales de comparación (LLM generalistas, modelos de código, modelos multimodales). Se indica "no disponible".

## Limitaciones y advertencias

- Solo ordena movimientos que el juego ya marca como seguros; es imprescindible mantener las comprobaciones de colisión del propio juego.
- El profesor es una heurística, no un jugador óptimo; igualarlo es el objetivo declarado, no superar el rendimiento humano ni maximizar la puntuación.
- Las puntuaciones de confianza no están calibradas tras el entrenamiento, por lo que no deben interpretarse como probabilidades fiables.
- No se han medido métricas de juego reales (puntuación, tasa de victoria, velocidad); el acuerdo con el profesor es una proxy, no un indicador de rendimiento en partida.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe emplearse fuera de la tarea de ranking para la que fue entrenado.
- Sin soporte GGUF ni conversor para llama.cpp, lo que limita su despliegue a los scripts proporcionados o a implementaciones propias.
- Aunque la licencia es MIT, conviene revisar `LICENSE`, `NOTICE` y `licenses/` para confirmar las condiciones de los componentes base (MiniMind-JEV y BGE encoder), que también se declaran MIT.
- El modelo base es de dominio chino (encoder BGE-small-zh), lo que puede condicionar la representación de estados si se reutiliza en otros contextos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/spot-snake-minimind-jev-v0.1
- Modelo base: https://huggingface.co/cnfeichen/minimind-jev-v0.1
- Dataset de decisiones: https://huggingface.co/datasets/Lucasgitguy-co/spot-snake-decisions-v0.1
- Colección Spot Snake models: https://huggingface.co/collections/Lucasgitguy-co/spot-snake-models-6aec255c05f37ecf15f1fe33
- Repositorio del juego Spot's Biscuit Snake: https://github.com/Gitguy268/spot-snake
- Herramienta de calibración lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Informe técnico (paper.md): docs/paper.md dentro del repositorio del modelo
- PDF del informe: docs/paper.pdf dentro del repositorio del modelo
- BibTeX: docs/citation.bib dentro del repositorio del modelo
- Índice de modelos: docs/MODEL_INDEX.md dentro del repositorio del modelo
