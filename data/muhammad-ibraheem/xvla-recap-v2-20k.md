# muhammad-ibraheem/xvla-recap-v2-20k

## Resumen

X-VLA + RECAP round 2 (checkpoint de 20k pasos) es un modelo de visión-lenguaje-acción (VLA) especializado en robótica manipulativa, concretamente en la tarea de inserción de cables (cable insertion) del reto académico EEE 598 AI for Industry Challenge (AIC). Lo desarrolla el usuario muhammad-ibraheem como parte de un proyecto académico, y se distribuye a través de Hugging Face con la librería LeRobot. El modelo parte de la arquitectura X-VLA y se afina mediante RECAP (Reinforcement Learning with Experience and Corrections via Advantage-conditioned Policies), una técnica de aprendizaje por refuerzo que condiciona las políticas en la ventaja estimada de cada acción.

Con 879,7 millones de parámetros y un repositorio de 1,8 GB, el modelo consume tres cámaras de muñeca (256x288) y un vector de estado de 19 valores (pose del TCP, velocidades y fuerza/par de la muñeca) para producir acciones de control del robot. Su relevancia radica en que es el mejor checkpoint del proyecto según las métricas del autor: 1229 puntos totales en 36 ensayos, superando a la versión RECAP round 1 (1163), al X-VLA base (1052) y al checkpoint de 40k pasos (949), que sufrió sobreentrenamiento.

Es un modelo de nicho, orientado a investigación en robótica y a la reproducción del pipeline RECAP, no a propósito general. No dispone de licencia declarada ni de idiomas soportados documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | X-VLA (vision-language-action) afinada con RECAP (advantage-conditioned policy) |
| Parametros totales | 879.687.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo se basa en X-VLA, una arquitectura visión-lenguaje-acción que combina un codificador visual (tres cámaras de muñeca a 256x288) con un codificador de instrucciones en lenguaje natural y un decodificador de acciones. Sobre esta base, el autor aplica RECAP, una técnica de RL con políticas condicionadas por ventaja descrita en el paper de Physical Intelligence "π*0.6: a VLA That Learns From Experience" (arXiv:2511.14759, 2025). La idea central es entrenar la política condicionada a la ventaja estimada de cada acción y, en despliegue, condicionar a "Advantage: positive".

El entrenamiento parte del checkpoint `xvla-recap-v1` y utiliza 380 rollouts grabados (120 de X-VLA y 260 del modelo de la ronda 1, recogidos en dos simuladores en paralelo), una función de valor privilegiada con validación cruzada (correlación 0,55), el 30% superior de fragmentos de 1 segundo más fragmentos de inserción etiquetados como `Advantage: positive`, y 585 demos CheatCode. El resultado es el checkpoint de 20k pasos; el de 40k pasos sobreentrenó. La variante del autor sustituye las correcciones humanas del RECAP original por demos CheatCode y rollouts, y usa un token de texto binario `Advantage: positive|negative` siempre presente (caso β = 1 del paper). El dataset asociado es `aic-recap-v2`.

## Capacidades

- Control robótico de inserción de cables: genera acciones de control a partir de tres cámaras de muñeca y un vector de estado de 19 valores (pose del TCP, velocidades, fuerza/par).
- Condicionamiento por ventaja: acepta el token de texto `Advantage: positive` para inducir comportamiento de alta ventaja en despliegue.
- Aprendizaje por refuerzo con experiencia: integra rollouts grabados y demos para mejorar la política más allá del comportamiento imitado.
- Percepción visual multi-cámara: procesa tres flujos de imagen de 256x288 de forma simultánea.
- Fusión de estado propioceptivo y fuerza/par: incorpora señales de fuerza y par de la muñeca en la política.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modo de razonamiento.

## Casos de uso

- Inserción de cables en simulación: el modelo ejecuta la tarea del reto AIC condicionado a `Advantage: positive`, siendo el checkpoint recomendado por el autor para esta tarea.
- Reproducción del pipeline RECAP: sirve como referencia para implementar RL con políticas condicionadas por ventaja sobre X-VLA en otros dominios de manipulación.
- Investigación en VLA: permite estudiar el efecto del condicionamiento por ventaja frente al modelo base X-VLA (`xvla-aic-v4`) y a la ronda 1 (`xvla-recap-v1`).
- Evaluación comparativa de checkpoints: útil para analizar el sobreentrenamiento (20k vs 40k pasos) y la estabilidad del entrenamiento RL.
- Transferencia a tareas de ensamblaje: la combinación de visión multi-cámara y fuerza/par es aplicable a tareas de inserción con tolerancias ajustadas.
- Docencia y retos académicos: como baseline del EEE 598 AIC para estudiantes que aborden cable insertion con LeRobot.

## Benchmarks y rendimiento

Resultados del autor en 36 ensayos (semillas 100 y 101, tableros de entrenamiento):

| Modelo | Semilla 100 | Semilla 101 | Tableros de entrenamiento | Total (36 ensayos) | Inserciones | Ensayos < 15 pts |
|---|---|---|---|---|---|---|
| RECAP round 2, 20k pasos (este modelo) | 393 | 409 | 427 | 1229 | 2 completas | 2 |
| RECAP round 1 (`xvla-recap-v1`) | 368 | 348 | 447 | 1163 | 2 completas | 5 |
| X-VLA (`xvla-aic-v4`) | 327 | 364 | 361 | 1052 | 2 completas + 1 parcial | 7 |
| RECAP round 2, 40k pasos (`xvla-recap-v2`) | 291 | 321 | 337 | 949 | 0 | 7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 879,7 M de parámetros en safetensors (1,8 GB de repo), la inferencia en precisión nativa requiere del orden de 2-4 GB de VRAM, aunque el dato no está confirmado por el autor.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No confirmado, pero el tamaño del checkpoint sugiere que sí en GPUs con suficiente VRAM; no disponible el detalle.
- Opciones de despliegue: servidor LeRobot mediante `scripts/run_smolvla_server.sh` del repositorio del proyecto; descarga con `hf download muhammad-ibraheem/xvla-recap-v2-20k --local-dir ckpt/xvla-recap-v2-20k`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (36 ensayos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RECAP round 2, 20k (este) | 879,7 M | no disponible | 1229 | no disponible | Hugging Face (LeRobot) |
| RECAP round 1 (`xvla-recap-v1`) | no disponible | no disponible | 1163 | no disponible | Hugging Face |
| X-VLA (`xvla-aic-v4`) | no disponible | no disponible | 1052 | no disponible | Hugging Face |
| RECAP round 2, 40k (`xvla-recap-v2`) | no disponible | no disponible | 949 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado únicamente para la tarea de inserción de cables del reto AIC; no es un VLA de propósito general.
- Riesgo de sobreentrenamiento: el checkpoint de 40k pasos rinde peor (949 frente a 1229), lo que indica sensibilidad al número de pasos.
- Dependencia del condicionamiento: el rendimiento reportado asume el token `Advantage: positive` añadido al texto de la tarea; sin él, el comportamiento puede degradarse.
- Sesgos conocidos: no documentados; al ser un modelo de control robótico, los sesgos relevantes serían de distribución de simulación, no de lenguaje.
- Alucinación: no aplica en el sentido de generación de texto; el riesgo equivalente es la generación de acciones no válidas fuera de la distribución de entrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas: no documentados; la instrucción de tarea es textual y el soporte multilingüe no está garantizado.
- Validación limitada: métricas del propio autor, con 36 ensayos y sin revisión independiente; descargas y likes muy bajos (53 y 0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muhammad-ibraheem/xvla-recap-v2-20k
- Dataset asociado: https://huggingface.co/datasets/muhammad-ibraheem/aic-recap-v2
- Colección del proyecto: https://huggingface.co/collections/muhammad-ibraheem/eee-598-aic-cable-insertion
- Código del proyecto: https://github.com/ibraheem-111/eee598-aic
- Paper RECAP / π*0.6: https://arxiv.org/abs/2511.14759
