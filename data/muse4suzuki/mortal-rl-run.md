# muse4suzuki/mortal-rl-run

## Resumen

mortal-rl-run es un checkpoint de aprendizaje por refuerzo para el juego del mahjong riichi, desarrollado por muse4suzuki. No se trata de un modelo de lenguaje, sino de una continuación del entrenamiento del agente Mortal, un sistema de IA especializado en mahjong riichi de cuatro jugadores. El proyecto parte del checkpoint mortal-582500, que ya había sido entrenado con RL, y continúa su entrenamiento sobre el archivo completo de partidas Houou de Tenhou (2009-2026, aproximadamente 2,5 millones de partidas), consumidas en orden cronológico ascendente en fragmentos de 30.000 partidas.

El interés de este repositorio reside en su enfoque de ingeniería: todo el estado del entrenamiento (checkpoint completo con pesos y estado del optimizador, modelo GRP, snapshot base intacto y `state.json` de progreso) vive dentro del propio repositorio de Hugging Face, lo que permite ejecutar un entrenamiento largo y resumible sobre cómputo gratuito de Google Colab con GPU T4. Cada sesión se reanuda desde el último checkpoint subido, con subidas aproximadamente cada 20 minutos, lo que acota la pérdida de progreso ante una desconexión.

El modelo no entrena desde cero ni introduce una arquitectura nueva: hereda el marco Mortal (AGPL-3.0) y aplica un nuevo calendario de learning rate (pico de 2e-5 hasta 5e-6 final). El repositorio ocupa 1,5 GB e incluye tanto el pilot de prueba como el run completo. Es relevante para quienes investigan RL aplicado a juegos de información imperfecta y quieran reproducir o extender el entrenamiento de Mortal con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mortal (marco de RL para mahjong riichi; no es un transformer de lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la entrada es el estado de la partida de mahjong, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | checkpoints PyTorch (`.pth`), modelo GRP; no disponible el detalle exacto de cada artefacto |

## Arquitectura y entrenamiento

El proyecto se apoya en el framework Mortal de Equim-chan, un agente de RL para mahjong riichi de cuatro jugadores. El entrenamiento parte del checkpoint mortal-582500 (entrenado previamente con RL) y continúa desde sus pesos y estado del optimizador, sin reinicializar. Se aplica un nuevo calendario de learning rate con pico de 2e-5 y valor final de 5e-6. Los datos provienen del dataset público `nikketryhard/tenhou-houou-mjai`, que contiene partidas hanchan de la sala Houou de Tenhou entre 2009 y 2026 (unas 2,5 millones de partidas), convertidas desde los registros originales de Tenhou mediante la herramienta `NikkeTryHard/tenhou-to-mjai`.

El diseño del entrenamiento es deliberadamente resumible: el estado completo (progreso, checkpoint, modelo GRP y snapshot base `baseline.pth`) se almacena en el repositorio, de modo que cada sesión corta en Colab T4 continúa desde el último checkpoint subido. Se acepta de forma explícita el solapamiento con datos que la estirpe del modelo base ya pudo haber visto. El repositorio distingue entre `pilot/` (prueba de humo) y `run/` (ejecución completa).

## Capacidades

- Juego de mahjong riichi de cuatro jugadores: selección de descartes y decisiones de partida mediante política entrenada con RL.
- Continuación de entrenamiento por refuerzo desde un checkpoint previo, con reanudación desde estado persistido.
- Entrenamiento resumible en sesiones cortas sobre GPU de gama de entrada (T4), con checkpoints periódicos.
- Gestión de estado de entrenamiento completo (pesos, optimizador, progreso) dentro del repositorio.
- No dispone de generación de texto, razonamiento en lenguaje natural, código, matemáticas, visión, tool calling ni capacidades multilingües; no es un modelo de lenguaje.
- No se documentan capacidades de agente conversacional ni modo de razonamiento extendido.

## Casos de uso

- Investigación en RL para juegos de información imperfecta: usar el checkpoint como punto de partida para estudiar cómo evoluciona la política de Mortal al continuar el entrenamiento sobre el archivo completo de Houou, comparando el modelo GRP con el snapshot base.
- Reproducción de entrenamientos largos con recursos limitados: el patrón de checkpoints cada 20 minutos y reanudación desde el repositorio sirve como plantilla para ejecutar entrenamientos de días o semanas en Colab T4 sin perder progreso ante desconexiones.
- Análisis de agentes de mahjong: evaluar el comportamiento del agente entrenado frente al base en partidas de hanchan para medir el efecto del nuevo calendario de learning rate.
- Docencia y divulgación de RL aplicado a juegos: el par `pilot/` y `run/` permite mostrar un ciclo completo de entrenamiento, desde la prueba de humo hasta la ejecución completa, con artefactos versionados.
- Desarrollo de herramientas de análisis de mahjong: integrar el modelo GRP en utilidades que evalúen decisiones de descarte o calculen recomendaciones sobre registros de Tenhou.
- Estudio de ingeniería de entrenamiento resumible: reutilizar el esquema de `state.json`, checkpoints y snapshot base para otros proyectos de RL que necesiten tolerancia a fallos en cómputo gratuito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (1,5 GB) incluye checkpoints de entrenamiento, no solo pesos de inferencia.
- GPU recomendadas: el autor documenta entrenamiento en Google Colab con GPU T4 (gama de entrada); no se especifican requisitos para inferencia en producción.
- Compatibilidad con GPU de consumo: el entrenamiento se ha ejecutado en T4, por lo que el modelo cabe en GPUs de consumo, aunque no se detalla el consumo exacto de memoria.
- Opciones de despliegue: no se documentan opciones como vLLM, llama.cpp, Ollama o TGI; el proyecto se basa en el framework Mortal y checkpoints PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| mortal-rl-run | mortal-582500 (continuación RL) | Archivo completo Houou de Tenhou (~2,5M partidas) | AGPL-3.0-or-later | Hugging Face (muse4suzuki) |
| mortal-582500 | mortal-298k (continuación RL) | No especificado en la información disponible | AGPL-3.0 (según framework) | Hugging Face (Yuchen1457) |
| mortal-298k | Mortal original | No especificado en la información disponible | AGPL-3.0 (según framework) | Hugging Face (VoidShine) |

Los tres comparten el marco Mortal y la misma familia de licencias; las diferencias principales están en el punto de partida del entrenamiento y en los datos empleados, no en la arquitectura. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas conversacionales; cualquier uso fuera del mahjong riichi no está soportado.
- El entrenamiento acepta de forma explícita solapamiento con datos que la estirpe del modelo base pudo haber visto, lo que puede inflar la evaluación si se mide sobre ese mismo archivo.
- El calendario de learning rate y el número de sesiones dependen de cómputo gratuito e intermitente; la reproducibilidad exacta no está garantizada.
- No se documentan métricas de fuerza de juego (por ejemplo, tasa de victoria o rating) para este checkpoint concreto.
- La licencia AGPL-3.0-or-later impone obligaciones de copyleft: el uso comercial o la integración en servicios de red requiere liberar el código derivado bajo la misma licencia.
- No se dispone de información sobre sesgos, alucinación (concepto no aplicable a este tipo de modelo) ni limitaciones idiomáticas.
- El repositorio mezcla artefactos de entrenamiento (checkpoints, estado del optimizador) con el modelo utilizable, lo que puede confundir a quien busque solo pesos de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muse4suzuki/mortal-rl-run
- Framework Mortal: https://github.com/Equim-chan/Mortal
- Pesos base mortal-582500: https://huggingface.co/Yuchen1457/mortal-582500
- Checkpoint previo mortal-298k: https://huggingface.co/VoidShine/mortal-298k
- Dataset Tenhou Houou: https://huggingface.co/datasets/nikketryhard/tenhou-houou-mjai
- Herramienta de conversión: https://github.com/NikkeTryHard/tenhou-to-mjai
- Tenhou: https://tenhou.net
