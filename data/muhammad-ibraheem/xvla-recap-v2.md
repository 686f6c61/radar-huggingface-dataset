# muhammad-ibraheem/xvla-recap-v2

## Resumen

X-VLA + RECAP, round 2 es un modelo de visión-lenguaje-acción (VLA) para robótica de manipulación, concretamente para la tarea de inserción de cables en el entorno AIC. Lo desarrolla el usuario muhammad-ibraheem como parte de un trabajo académico (repositorio `eee598-aic`) y se distribuye a través de Hugging Face con la librería LeRobot. El modelo parte de una base X-VLA afinada con RECAP (Reinforcement Learning with Experience and Corrections via Advantage-conditioned Policies), una técnica descrita en el artículo "π*0.6: a VLA That Learns From Experience" de Physical Intelligence (arXiv:2511.14759).

Con 879,7 millones de parámetros y un tamaño de repositorio de 1,8 GB, este checkpoint concreto corresponde al paso 40.000 de entrenamiento de la segunda ronda. El propio autor advierte en la model card de que está sobreentrenado y recomienda usar el checkpoint de 20.000 pasos (`xvla-recap-v2-20k`), que obtiene mejores resultados en la evaluación de inserción de cables (1229 puntos frente a 949 en 36 ensayos). Este modelo se conserva únicamente por completitud.

La relevancia del modelo es doble: por un lado, demuestra la aplicación de aprendizaje por refuerzo con políticas condicionadas por ventaja sobre un VLA para una tarea de manipulación fina; por otro, documenta un caso de degradación por sobreentrenamiento sobre datos con muchas rollouts, un resultado negativo útil para la comunidad. No es un modelo de propósito general: está especializado en una tarea y un simulador concretos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción) basada en X-VLA, afinada con RECAP (política condicionada por ventaja) |
| Parámetros totales | 879.687.256 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Tamaño del repositorio | 1,8 GB |
| Tarea | Inserción de cables (cable-insertion) en entorno AIC |
| Checkpoint | Round 2, paso 40.000 |

## Arquitectura y entrenamiento

El modelo se construye sobre X-VLA, una arquitectura de visión-lenguaje-acción que procesa observaciones visuales y consignas textuales para producir acciones de control robótico. Sobre esta base se aplica RECAP: se entrena una función de valor sobre estado privilegiado del simulador y se condiciona la política a la ventaja de cada acción. En esta implementación concreta, la ventaja se codifica como un token de texto binario `Advantage: positive|negative` que siempre está presente, lo que corresponde al caso β = 1 del método original.

Los datos de entrenamiento combinan demostraciones "CheatCode" y rollouts grabados, sin correcciones humanas. La función de valor se entrena con validación cruzada sobre estado privilegiado del simulador y alcanza una correlación de valor de 0,55. El modelo se afina a partir de la ronda 1 (`xvla-recap-v1`) y comparte datos y ejecución con el checkpoint de 20.000 pasos; los 20.000 pasos adicionales sobre datos con muchas rollouts degradaron el rendimiento, según indica el autor.

## Capacidades

- Control robótico de manipulación para inserción de cables en el entorno AIC.
- Procesamiento conjunto de observaciones visuales y consignas textuales (VLA).
- Condicionamiento por ventaja en tiempo de despliegue: la política puede condicionarse a ventaja positiva o negativa mediante un token de texto.
- Aprendizaje por refuerzo a partir de rollouts, sin necesidad de correcciones humanas en esta variante.
- No se documentan capacidades de tool calling, agentes multi-paso, generación de código, matemáticas ni visión general fuera de la tarea robótica.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: sirve como referencia reproducible para estudiar el efecto del condicionamiento por ventaja (RECAP) sobre un VLA en una tarea de manipulación fina.
- Estudio de sobreentrenamiento: al estar documentado como checkpoint degradado frente al de 20.000 pasos, es útil como caso negativo para analizar cómo el exceso de pasos sobre datos con muchas rollouts perjudica la política.
- Reproducción de experimentos: el código está publicado en el repositorio `eee598-aic`, lo que permite replicar el pipeline de entrenamiento y evaluación.
- Benchmark de inserción de cables: la métrica de 36 ensayos y el recuento de inserciones completas permiten comparar variantes del método de forma controlada.
- Base para afinar en tareas de ensamblaje similares: al partir de X-VLA, puede servir de punto de partida para otras tareas de manipulación con el mismo esquema de condicionamiento por ventaja.
- Docencia y divulgación: ilustra de forma concreta la integración de una función de valor con estado privilegiado y una política VLA condicionada, con resultados numéricos publicados.

## Benchmarks y rendimiento

La model card incluye una evaluación propia sobre 36 ensayos en la tarea de inserción de cables:

| Modelo | Total (36 ensayos) | Inserciones completas |
|---|---|---|
| Round 2 a 20k pasos (`xvla-recap-v2-20k`) — mejor | 1229 | 2 |
| Round 1 (`xvla-recap-v1`) | 1163 | 2 |
| Round 2 a 40k pasos (este modelo) | 949 | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 879,7 millones de parámetros en safetensors, el peso en precisión completa ronda los 1,8 GB, por lo que en FP16 cabría en GPUs de consumo con al menos 4-6 GB de VRAM, aunque no se documenta la cuantización ni el consumo real durante la inferencia.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? Probablemente sí por tamaño de pesos, pero no está confirmado en la información proporcionada.
- Opciones de despliegue: librería LeRobot; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un VLA de control robótico).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (36 ensayos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xvla-recap-v2` (este) | 879,7 M | no disponible | 949 puntos, 0 inserciones | no disponible | Hugging Face |
| `xvla-recap-v2-20k` | no disponible | no disponible | 1229 puntos, 2 inserciones | no disponible | Hugging Face |
| `xvla-recap-v1` | no disponible | no disponible | 1163 puntos, 2 inserciones | no disponible | Hugging Face |

No se dispone de información sobre otros modelos VLA comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Checkpoint sobreentrenado: el autor recomienda explícitamente usar `xvla-recap-v2-20k` en su lugar; este modelo obtiene 949 puntos frente a 1229 y ninguna inserción completa.
- Especialización extrema: solo está entrenado para la tarea de inserción de cables en el entorno AIC; no es un modelo de propósito general.
- Entrenado sin correcciones humanas: la variante RECAP empleada usa demostraciones y rollouts, lo que puede limitar la calidad de la señal de ventaja frente a métodos con correcciones.
- Correlación de valor moderada (0,55): la función de valor no es perfecta, lo que puede introducir ruido en el condicionamiento por ventaja.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas y contexto no documentados: no hay información sobre soporte multilingüe ni longitud de contexto.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; en un VLA el riesgo se traduce en acciones incorrectas o inseguras en el robot.
- Uso en producción: al tratarse de un checkpoint de investigación degradado, no es adecuado para despliegues reales sin una reevaluación exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muhammad-ibraheem/xvla-recap-v2
- Checkpoint recomendado: https://huggingface.co/muhammad-ibraheem/xvla-recap-v2-20k
- Código del proyecto: https://github.com/ibraheem-111/eee598-aic
- Artículo de referencia (π*0.6, RECAP): https://arxiv.org/abs/2511.14759
