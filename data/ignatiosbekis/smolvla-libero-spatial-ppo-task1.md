# IgnatiosBekis/smolvla-libero-spatial-ppo-task1

## Resumen

SmolVLA on LIBERO-Spatial es un modelo de vision-lenguaje-accion (VLA) para control robótico, desarrollado por IgnatiosBekis como parte del proyecto smolvla-so-arm. Parte del modelo base SmolVLA afinado con 10 demostraciones sobre el benchmark LIBERO-Spatial y se ha sometido a un proceso de aprendizaje por refuerzo online con Flow-SDE y PPO sobre la tarea 1 de dicho benchmark. El resultado es un checkpoint de 450 millones de parámetros que mejora la tasa de éxito del modelo de partida tanto en la tarea entrenada (del 56 % al 90 %) como en el conjunto completo de 10 tareas (del 71,2 % al 74,8 %).

El modelo resuelve el problema de refinar políticas robóticas preentrenadas con datos escasos mediante RL online en simulación, sin necesidad de demostraciones adicionales. Es relevante porque demuestra que un ajuste fino con pocas demos seguido de RL con recompensa dispersa puede elevar el rendimiento de forma sustancial y con transferencia parcial a tareas no entrenadas, un resultado poco habitual en el estado del arte de VLA ligeros.

La arquitectura es SmolVLA, un transformer VLA compacto que combina un codificador visual-lenguaje congelado con un cabezal de acciones basado en flow matching. El contexto y los idiomas soportados no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (transformer vision-lenguaje-accion con flow matching) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, fp32 en entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo VLA que procesa observaciones visuales y una instrucción en lenguaje natural para generar secuencias de acciones robóticas. En este checkpoint, el entrenamiento parte del modelo IgnatiosBekis/smolvla-libero-spatial-10demos (ajustado con 10 demostraciones sobre LIBERO-Spatial) y aplica RL online con la implementación propia Flow-SDE + PPO del proyecto. El proceso consistió en 20 iteraciones de 40 episodios cada una sobre la tarea 1 de LIBERO-Spatial, con un paso de denoising estocástico por chunk de acciones, recompensa binaria de éxito, una red de valor sobre características del VLM congelado, parada temprana por KL de 0,05, 2 épocas, tasa de aprendizaje 5e-6 y pesos maestros en fp32. Los estados de entrenamiento fueron del 10 al 49.

La innovación principal es la aplicación de Flow-SDE (formulación estocástica del flow matching) combinada con PPO para permitir gradientes de política sobre un cabezal de difusión/flow, algo poco común en modelos VLA pequeños. El uso de una red de valor sobre características congeladas del VLM reduce el coste computacional del RL y estabiliza el entrenamiento con recompensas dispersas.

## Capacidades

- Generación de acciones robóticas de manipulación a partir de observaciones visuales e instrucciones en lenguaje natural.
- Control de políticas en el entorno de simulación LIBERO-Spatial (10 tareas de manipulación espacial).
- Mejora específica en la tarea 1 tras RL online, con generalización parcial al resto de tareas.
- Aprendizaje por refuerzo online con recompensa dispersa (integración Flow-SDE + PPO).
- No se ha documentado soporte de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en RL para políticas robóticas: punto de partida reproducible para experimentar con Flow-SDE + PPO sobre un VLA ligero en LIBERO-Spatial, comparando contra el checkpoint E0.
- Evaluación de transferencia entre tareas: permite medir cuánto mejora una tarea entrenada (task 1) y cuánto se transfiere al resto de las 10 tareas del benchmark.
- Prototipado de manipulación simulada: útil para validar pipelines de percepción-acción antes de trasladar la política a un robot real.
- Benchmarking de VLA pequeños: con 450 M de parámetros sirve como referencia de bajo coste frente a VLA de mayor tamaño en entornos simulados.
- Estudio de estabilidad del RL con recompensa dispersa: la configuración documentada (KL 0,05, 2 épocas, lr 5e-6) sirve de receta base para reproducir o variar hiperparámetros.
- Docencia y experimentación académica: el tamaño reducido y la licencia Apache 2.0 facilitan su uso en cursos y laboratorios de robótica e IA.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 500 episodios emparejados (estados 0-9 x 5 ejecuciones), comparando el modelo base E0 con este checkpoint:

| Conjunto | E0 | Este modelo | IC 95 % |
|---|---|---|---|
| Las 10 tareas | 71,2 % | 74,8 % | [70,8, 78,4] |
| Tarea 1 | 56 % | 90 % | no disponible |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros, en fp32 rondaría 1,8 GB de pesos y en fp16 aproximadamente 0,9 GB, más overhead de activaciones y del codificador visual.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU consumer moderna (RTX 3060 o superior) debería ser suficiente para inferencia.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo, aunque no hay confirmación oficial.
- Opciones de despliegue: librería lerobot (formato nativo del checkpoint); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo de acciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO-Spatial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SmolVLA + RL task 1) | 450 M | no disponible | 74,8 % (10 tareas), 90 % (task 1) | Apache 2.0 | Hugging Face |
| IgnatiosBekis/smolvla-libero-spatial-10demos (E0) | 450 M | no disponible | 71,2 % (10 tareas), 56 % (task 1) | Apache 2.0 | Hugging Face |
| SmolVLA original (HuggingFace) | ~450 M | no disponible | no disponible en esta informacion | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos con otros VLA (OpenVLA, π0, RT-2) en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulación (LIBERO-Spatial); el rendimiento en robots reales no está validado.
- El RL se aplicó solo a la tarea 1; la mejora en el resto de tareas es modesta (de 71,2 % a 74,8 %) y podría no ser estable fuera de la distribución evaluada.
- Riesgo de sobreajuste a los estados de entrenamiento (10-49) y a la configuración concreta del benchmark.
- Sesgos conocidos: no documentados, pero hereda los del modelo base y del dataset lerobot/libero.
- Idiomas y cobertura lingüística de las instrucciones: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del modelo base y del dataset.
- Para producción se recomienda revalidar con un protocolo de evaluación propio, ya que los intervalos de confianza publicados son amplios en algunas tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IgnatiosBekis/smolvla-libero-spatial-ppo-task1
- Modelo base: https://huggingface.co/IgnatiosBekis/smolvla-libero-spatial-10demos
- Repositorio del proyecto: https://github.com/IgnatiosDalampekis/smolvla-soarm
- Dataset: https://huggingface.co/datasets/lerobot/libero
