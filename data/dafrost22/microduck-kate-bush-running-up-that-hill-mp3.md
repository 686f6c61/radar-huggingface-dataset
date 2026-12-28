# dafrost22/microduck-kate-bush-running-up-that-hill-mp3

## Resumen

`dafrost22/microduck-kate-bush-running-up-that-hill-mp3` es una política de control entrenada con aprendizaje por refuerzo para el robot bípedo microduck de Pollen Robotics. A pesar del nombre, no guarda relación con la canción de Kate Bush ni es un archivo de audio: se trata de un modelo de robótica que controla la marcha del robot en un bucle perpetuo a 50 Hz.

El modelo convierte una observación de 61 dimensiones en un vector de 14 acciones, y está pensado para la modalidad de subida de colina de 1,5 m del ranking Microduck Arena. El autor indica que las carreras incluidas provienen de políticas entrenadas por él mismo.

Su relevancia es acotada: es una entrada de concurso con 0 descargas y 0 likes, publicada en diciembre de 2026, y no aporta innovación genérica de IA sino un controlador específico para un robot concreto. La información disponible sobre arquitectura de red, número de parámetros y datos de entrenamiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control entrenada con refuerzo, exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control por pasos, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas microduck |

Datos adicionales disponibles: dimensión de observación de 61, dimensión de acción de 14, frecuencia de control de 50 Hz, normalizador de observaciones incluido en `policy.onnx` (se le deben pasar observaciones sin normalizar), slot de gait `walk`, tamaño del repositorio 0,0 GB, librería `microduck`, pipeline `robotics`.

## Arquitectura y entrenamiento

El autor no publica detalles de la arquitectura de red neuronal (capas, tamaño de hidden state, tipo de MLP o política recurrente). La información disponible indica únicamente que es una política entrenada mediante aprendizaje por refuerzo en el entorno del robot microduck, que recibe 61 observaciones y emite 14 acciones a 50 Hz, y que se exporta como grafo ONNX con el normalizador de observaciones embebido.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, que el autor enlaza como fuente de entrenamiento. No se especifican número de timesteps, composición del entorno, recompensas ni técnicas de optimización (PPO, SAC, etc.). El autor afirma que todas las carreras incluidas proceden de políticas entrenadas por él y que el objetivo concreto es la subida de una colina de 1,5 m en el ranking Microduck Arena, con una política de tipo perpetuo que se ejecuta hasta recibir una orden de parada.

## Capacidades

- Control locomotor del robot microduck en la modalidad de marcha o subida de colina (`microduck-slot:walk`).
- Política perpetua: mantiene la marcha continua sin condición de terminación programada, hasta que el controlador externo la detiene.
- Entrada de observaciones crudas de 61 dimensiones, con normalización integrada dentro del archivo ONNX.
- Salida de 14 acciones compatibles con la interfaz de control del daemon de microduck.
- Ejecución a 50 Hz, adecuada para el bucle de control en tiempo real del robot.
- Exportación a ONNX, lo que permite inferencia en entornos sin PyTorch u otras dependencias de entrenamiento.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni tool calling: no es un modelo de lenguaje.

## Casos de uso

- Subida de colina de 1,5 m en el leaderboard Microduck Arena: la política se registra como entrada de la categoría de hill climb y se evalúa mediante carreras generadas por el sistema de la arena, que registran el tiempo de recorrido.
- Exploración de políticas de referencia: el autor invita a estudiar el movimiento del pato para entender cómo sube la pendiente, aunque pide explícitamente no copiar las carreras.
- Inferencia local en el robot mediante el comando `sudo robotctl policy load walk dafrost22/microduck-kate-bush-running-up-that-hill-mp3`, que carga la política en el slot `walk` del daemon.
- Validación de la tubería de inferencia ONNX del daemon de microduck: al incluir el normalizador dentro del grafo, sirve para verificar que se alimentan observaciones crudas correctamente.
- Investigación en control bípedo a baja frecuencia de acción: el modelo es un ejemplo real de política de 14 acciones a 50 Hz para un robot de bajo coste, útil como base para comparar enfoques de RL.
- Integración en flujos de evaluación automática: el `manifest.json` con esquema 2 del manifiesto permite carga programática de la política desde herramientas que consuman ese formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor afirma que las carreras proceden de políticas entrenadas por él y menciona la categoría de subida de colina de 1,5 m del Microduck Arena, pero no incluye tiempos, porcentaje de éxitos ni ninguna métrica numérica.

## Requisitos de hardware

- VRAM estimada: no disponible. Es una política de control de robótica de tamaño muy pequeño (repositorio de 0,0 GB) y probablemente se ejecuta en CPU en el propio robot.
- GPU recomendadas: no disponible. La inferencia ONNX a 50 Hz de una política de 61 entradas y 14 salidas no requiere GPU necesariamente.
- ¿Cabe en GPU consumer? Sí previsiblemente por tamaño, aunque no hay datos concretos de consumo de memoria.
- Opciones de despliegue: el daemon de microduck mediante `robotctl policy load`, ejecutando `policy.onnx` con un runtime ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: debe sostener 50 Hz por paso de control (20 ms por ciclo) para funcionar en tiempo real; no se publican medidas de latencia del ONNX.

## Comparativa con modelos similares

No hay alternativas cuantitativas disponibles en la información proporcionada. Los modelos comparables serían otras entradas del leaderboard Microduck Arena con el mismo formato (política ONNX, slot `walk`, 61 observaciones y 14 acciones a 50 Hz), pero no se aportan sus datos.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-kate-bush-running-up-that-hill-mp3 | no disponible | no aplica | no disponible | no disponible | HF (0 descargas) |
| Otras entradas de Microduck Arena | no disponible | no aplica | no disponible | no disponible | no disponible |
| Políticas base de `microduck_rl` | no disponible | no aplica | no disponible | no disponible | GitHub de Pollen Robotics |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de propósito general: cualquier uso fuera del control del robot microduck carece de sentido y de métricas de calidad.
- No se especifica la licencia, por lo que no se puede garantizar la compatibilidad con uso comercial. Se desconoce si el autor ha publicado los pesos bajo términos abiertos.
- El autor restringe explícitamente el uso competitivo: pide que no se copien, editen, fusionen o combinen sus carreras con otras para presentar entradas al leaderboard, y lo extiende a los agentes de IA que ayuden a terceros.
- El entrenamiento se realizó para un objetivo muy concreto (subir una colina de 1,5 m); no hay datos sobre transferencia a terrenos, pendientes o velocidades no vistas.
- Al ser una política perpetua, no incluye lógica de parada segura; la detención debe gestionarla el daemon o controlador externo.
- No se publican episodios de fallo, tiempos de episodio ni tasas de éxito, por lo que el rendimiento real no puede verificarse a partir de la model card.
- El nombre del repositorio es engañoso (menciona un MP3 y a Kate Bush) y no guarda relación con el contenido; conviene no confundirlo con un modelo de audio ni con un modelo de lenguaje.
- La información de arquitectura es insuficiente para reproducir la inferencia fuera del diligenciamiento `robotctl` o del formato `manifest.json` con esquema 2.

## Enlaces

- Hugging Face: https://huggingface.co/dafrost22/microduck-kate-bush-running-up-that-hill-mp3
- Repositorio de microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL de microduck: https://github.com/pollen-robotics/microduck_rl
- Referencia a `docs/policy-manifest.md` en el repositorio del daemon de microduck (mencionado en la model card; no se proporciona URL exacta).
