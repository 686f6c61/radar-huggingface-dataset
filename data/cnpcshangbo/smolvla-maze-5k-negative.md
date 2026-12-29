# cnpcshangbo/smolvla-maze-5k-negative

## Resumen

`cnpcshangbo/smolvla-maze-5k-negative` es un fine-tune de `lerobot/smolvla_base`, un modelo de visión-lenguaje-acción (VLA) para robótica, publicado por el usuario cnpcshangbo como resultado negativo. El modelo se entrenó para una tarea de micromouse simulado en MuJoCo: un robot de tracción diferencial debe navegar hasta el centro de un laberinto de 8×8 celdas de 18 cm, recibiendo una única imagen frontal de 256×256 píxeles y su velocidad previa como entrada.

A pesar de que la pérdida de entrenamiento bajó de 1,61 a 0,14 en 5.000 pasos, la evaluación en bucle cerrado obtuvo 0/10 episodios exitosos en mapas de la distribución de entrenamiento y 0/10 en mapas no vistos. El autor publica los pesos precisamente porque el fallo es instructivo: documenta un caso paradigmático de memorización offline y deriva online en políticas de imitación con datos escasos (40 episodios, 4.429 fotogramas).

El modelo tiene 450.046.176 parámetros y una licencia Apache-2.0. Es relevante ahora como referencia metodológica para investigadores en robótica de imitación, no como política funcional: sirve para reproducir y analizar fallos de generalización, aliasing de observaciones y problemas de chunks de acción largos en entornos parcialmente observables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) SmolVLA, basada en transformer con experto de acciones y backbone vision-language congelado |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (observacion: una imagen 256×256 y estado de 2 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea usa la cadena "Navigate to the center of the maze.") |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base` y se fine-tuneó durante 5.000 pasos con LeRobot, entrenando únicamente el experto de acciones (`train_expert_only: true`) mientras el backbone de visión-lenguaje permanecía congelado. La observación consiste en una imagen frontal de 256×256 píxeles y un estado de 2 dimensiones (velocidad previa), y produce una acción de 2 dimensiones `[v, omega]` predicha en chunks de 50 pasos a 10 Hz (cinco segundos de conducción en lazo abierto por chunk).

Los datos de demostración provienen de un experto de flood-fill con acceso al mapa real, generados en formato LeRobot: solo 40 episodios y 4.429 fotogramas. El config de entrenamiento completo está en `train_config.json` con las rutas locales eliminadas.

## Capacidades

- Generación de comandos de velocidad `[v, omega]` para un robot diferencial a partir de una imagen frontal y velocidad previa.
- Condicionamiento por texto de tarea: acepta la cadena "Navigate to the center of the maze." como instrucción.
- Imitación de política experta en tareas de navegación visual.
- Evaluación en bucle cerrado reproducible con LeRobot (`SmolVLAPolicy.from_pretrained`).
- No dispone de memoria entre fotogramas, ni de mapa ni de pose en la observación.
- No es un modelo de propósito general: no genera texto, código ni realiza razonamiento lingüístico útil.

## Casos de uso

- Reproducción de resultados negativos: cargar el modelo con `SmolVLAPolicy.from_pretrained("cnpcshangbo/smolvla-maze-5k-negative")` y ejecutar la evaluación estándar de LeRobot para reproducir el 0/10 documentado.
- Estudio de deriva online frente a memorización offline: comparar la pérdida de entrenamiento (1,61 → 0,14) con el éxito en bucle cerrado para cuantificar la brecha, un punto de partida útil en trabajos sobre imitación.
- Análisis de aliasing de observación en laberintos: usar el modelo como caso controlado para demostrar cuánto limita una única imagen frontal sin memoria en corredores visualmente similares.
- Evaluación de chunks de acción largos: reproducir las variantes con replanificación cada 5 y cada 10 pasos frente a los 50 pasos de entrenamiento, documentadas por el autor.
- Investigación sobre desajuste de prompt entrenamiento/evaluación: el propio autor detectó que el evaluador de LeRobot pasó una cadena de tarea vacía, lo que convierte este repo en ejemplo para auditar pipelines de evaluación.
- Punto de partida para experimentos derivados: el autor sugiere partir de `smolvla_base` (no de este fine-tune) si se añaden entradas de memoria o mapa, o si se incorporan datos de corrección al estilo DAgger.

## Benchmarks y rendimiento

Resultados de evaluación documentados por el autor en el mapa visto (10 episodios por configuración):

| Prueba (mapa visto, 10 episodios) | Prompt vacío | Prompt correcto |
|---|---|---|
| Inicio a 1–2 celdas del objetivo | 3/10 | 4/10 |
| Inicio aleatorio, replanificación cada 10 pasos | 0/10 | 1/10 |
| Inicio aleatorio, replanificación cada 5 pasos | 3/10 | 1/10 |
| Evaluación estándar (chunks de 50 pasos) | 0/10 | 0/10 |

En mapas no vistos (held-out), la evaluación estándar obtuvo 0/10.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,9 GB en safetensors (citado por el autor como 907 MB de pesos), lo que sugiere que el modelo cabe en GPU de gama media; no se proporcionan cifras exactas de VRAM en inferencia.
- GPU recomendadas: no disponible; por el tamaño (450 M parámetros) es plausible en GPUs consumer modernas, pero el autor no lo especifica.
- Cabe previsiblemente en GPU consumer (por el tamaño reducido), aunque esto no está confirmado en la documentación del repo.
- Opciones de despliegue: LeRobot, con la clase `SmolVLAPolicy` y `from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnpcshangbo/smolvla-maze-5k-negative | 450.046.176 | no disponible | 0/10 eval estándar; hasta 4/10 con inicio cercano | Apache-2.0 | HF, 0 descargas |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible en esta ficha | HF (modelo base) |

No se dispone de datos de rendimiento del modelo base ni de otras alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa con terceros.

## Limitaciones y advertencias

- Resultado negativo explícito: el modelo no resuelve el laberinto; 0/10 en evaluación estándar, en mapas vistos y no vistos.
- Alias visual: una única imagen frontal sin memoria, mapa ni pose hace que corredores parecidos sean indistinguibles y la acción correcta no sea derivable de la observación.
- Chunks de acción de 50 pasos a 10 Hz (cinco segundos en lazo abierto) son demasiado largos para un laberinto donde un giro erróneo se detecta en menos de un segundo.
- Sobreasjuste con ejemplos escasos: 40 episodios y 4.429 fotogramas; la bajada de pérdida es en parte memorización.
- Desajuste de prompt entrenamiento/evaluación detectado por el autor en el evaluador de LeRobot (cadena vacía), lo que confunde la evaluación.
- El simulador utilizado para entrenar y evaluar no está incluido en el repo; el esquema de observación y acción (1 cámara, estado de 2 dimensiones, acción de 2 dimensiones) es específico del entorno del autor.
- Licencia Apache-2.0 sin restricciones adicionales documentadas, pero el uso en producción como política de navegación no es viable dado el rendimiento.
- No se documentan sesgos, idiomas ni cuantizaciones; no hay datos para evaluar su comportamiento fuera del entorno de simulación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cnpcshangbo/smolvla-maze-5k-negative
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Documentación de LeRobot (referenciada por la librería del modelo): no disponible como enlace directo en la información
- Paper, blog, demo o repos adicionales: no disponibles en la búsqueda proporcionada
