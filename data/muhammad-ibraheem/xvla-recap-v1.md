# muhammad-ibraheem/xvla-recap-v1

## Resumen

X-VLA RECAP v1 es un ajuste fino de un modelo de visión-lenguaje-acción (VLA) orientado a robótica de manipulación, concretamente a la tarea de inserción de cables (cable insertion) en el entorno de competición AIC. Lo desarrolla el usuario muhammad-ibraheem y se distribuye en formato LeRobot con pesos safetensors de 879.687.256 parámetros (aproximadamente 880 millones). El modelo parte del checkpoint base `xvla-aic-v4` y aplica un ajuste fino con condicionamiento por ventaja (advantage-conditioned fine-tuning) inspirado en el método RECAP descrito en el artículo de Physical Intelligence "π*0.6: a VLA That Learns From Experience" (arXiv:2511.14759).

El problema que aborda es el de mejorar una política robótica a partir de datos de experiencia propia: en lugar de depender solo de demostraciones humanas, el modelo se entrena con rollouts grabados en simulador con recompensas ground-truth y una función de valor privilegiada, y luego se condiciona la política en tiempo de inferencia sobre acciones etiquetadas como ventajosas. El resultado es una mejora medible sobre el modelo base en la métrica de la competición (1163 puntos frente a 1052 en 36 ensayos), aunque el propio autor lo marca como superado por una segunda ronda (`xvla-recap-v2-20k`, 1229 puntos).

Es relevante ahora porque ejemplifica una receta reproducible de RL sobre modelos VLA de tamaño medio (sub-1000M) en un dominio de manipulación fina, con código público y dataset asociado, y porque demuestra que el condicionamiento por ventaja puede aplicarse con un solo token binario de texto en lugar de un esquema de pesos más complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (X-VLA), transformer multimodal con cabeza de acciones; detalles internos no disponibles |
| Parametros totales | 879.687.256 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea se especifica en texto, presumiblemente inglés; no confirmado) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |
| Tamaño del repositorio | 1,8 GB |
| Pipeline declarado | reinforcement-learning |
| Dataset de ajuste | `aic-recap-v1` (120 rollouts X-VLA con recompensas + 585 demos CheatCode) |
| Checkpoint base | `xvla-aic-v4` |
| Pasos de entrenamiento | 20.000 |

## Arquitectura y entrenamiento

El modelo es un VLA construido sobre X-VLA, una familia de políticas que combinan un codificador visual, un codificador de instrucciones en lenguaje y un decodificador de acciones. No se dispone de detalles publicados sobre el número de capas, dimensión oculta, mecanismo de atención ni resolución de entrada visual en la información proporcionada; lo único verificable es el recuento de parámetros (≈880M) y el hecho de que se carga mediante la librería LeRobot, lo que implica una interfaz estándar de políticas robóticas con observaciones de imagen y estado y salidas de acción continua.

El entrenamiento aplica RECAP (RL with Experience and Corrections via Advantage-conditioned Policies): se parte de `xvla-aic-v4`, se recogen 120 rollouts con recompensas ground-truth del simulador, se entrena una función de valor con validación cruzada sobre estado privilegiado del simulador y se etiqueta cada fragmento de trayectoria con un token de texto `Advantage: positive` o `Advantage: negative`, considerando positivos el 30% superior de recompensa más las inserciones completadas. A esto se suman 585 demostraciones CheatCode. El ajuste fino se ejecuta durante 20.000 pasos y en inferencia se antepone `" Advantage: positive"` al texto de la tarea (definido en `aic_context.json`). La variante implementada corresponde al caso β = 1 del artículo original (token binario siempre presente) y sustituye las correcciones humanas por rollouts grabados.

## Capacidades

- Control robótico de manipulación fina: genera acciones continuas para inserción de cables a partir de observaciones visuales y texto de tarea.
- Condicionamiento por ventaja: acepta el token textual `Advantage: positive` para sesgar la política hacia acciones de alta recompensa.
- Aprendizaje a partir de experiencia propia: la receta permite iterar sobre rollouts del propio modelo sin necesidad de correcciones humanas adicionales.
- Ejecución de tareas especificadas en lenguaje: la tarea se pasa como texto junto al contexto de la competición.
- Integración con LeRobot: compatible con el ecosistema de políticas y datasets de Hugging Face LeRobot.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito; el alcance es la política robótica del benchmark AIC.

## Casos de uso

- Investigación en RL para robótica: reproducir la receta RECAP sobre un VLA de ~880M parámetros usando el dataset `aic-recap-v1` y el código público, como línea base para experimentos de condicionamiento por ventaja.
- Benchmark de inserción de cables: evaluar políticas en el entorno AIC con las semillas 100 y 101 y los tableros de entrenamiento, comparando contra `xvla-aic-v4` y `xvla-recap-v2-20k`.
- Ajuste fino sobre política preentrenada: servir como punto de partida (`xvla-aic-v4` → este modelo) para nuevas rondas de RECAP con más rollouts o recompensas refinadas.
- Estudio de funciones de valor privilegiadas: analizar cómo una value function entrenada con estado de simulador mejora la selección de acciones en tiempo de despliegue.
- Prototipado de pipelines de datos de RL: usar los 120 rollouts etiquetados y las 585 demos CheatCode como ejemplo de composición de dataset para entrenamiento con señales de ventaja.
- Docencia y divulgación técnica: ilustrar de forma concreta y reproducible la diferencia entre imitación pura y RL con condicionamiento por ventaja en un dominio acotado.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (métrica de la competición AIC, 36 ensayos):

| Modelo | Semilla 100 | Semilla 101 | Tableros de entrenamiento | Total (36 ensayos) | Inserciones |
|---|---|---|---|---|---|
| `xvla-recap-v2-20k` (ronda 2, mejor) | 393 | 409 | 427 | 1229 | 2 completas |
| `xvla-recap-v1` (este modelo) | 368 | 348 | 447 | 1163 | 2 completas |
| `xvla-aic-v4` (base) | 327 | 364 | 361 | 1052 | 2 completas + 1 parcial |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; la evaluación es específica del entorno AIC.

## Requisitos de hardware

- VRAM estimada para inferencia: con 879,7M parámetros, en FP16 se requieren aproximadamente 1,8 GB solo para pesos; sumando codificador visual, buffers de activaciones y contexto, un presupuesto realista de 4-6 GB es razonable (estimación, no dato del autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; A100, H100, L40S o RTX 4090 para entrenamiento y evaluación a mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090; no confirmado por el autor.
- Opciones de despliegue: LeRobot (librería declarada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no aplican de forma directa a políticas VLA con salidas de acción.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento AIC (36 ensayos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xvla-recap-v1` (este) | 879,7M | no disponible | 1163 | no disponible | Hugging Face |
| `xvla-recap-v2-20k` | no disponible | no disponible | 1229 | no disponible | Hugging Face |
| `xvla-aic-v4` | no disponible | no disponible | 1052 | no disponible | Hugging Face |
| π*0.6 (referencia metodológica) | no disponible | no disponible | no disponible | no disponible | paper arXiv |

La comparación se limita a los checkpoints de la misma familia X-VLA evaluados en el mismo entorno; no se dispone de datos para comparar con otros VLA (OpenVLA, π0, RT-2) en esta tarea.

## Limitaciones y advertencias

- Modelo superado por su propia versión posterior (`xvla-recap-v2-20k`); el autor lo indica explícitamente en la model card.
- Especializado en una única tarea (inserción de cables en AIC); no es un VLA de propósito general.
- Solo dos inserciones completas en 36 ensayos: la tasa de éxito absoluta es baja y los totales agregados pueden ocultar varianza alta entre semillas.
- Sin correcciones humanas en el bucle: la receta depende de recompensas del simulador, con el riesgo de sobreajuste a la dinámica simulada y brecha sim-to-real no evaluada.
- Licencia no especificada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas y contexto no documentados; la interfaz de texto se limita presumiblemente a instrucciones cortas en inglés.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de acciones erróneas o inseguras fuera de la distribución de entrenamiento.
- Repositorio con 80 descargas y 0 likes: validación externa muy limitada; los resultados provienen únicamente del autor.
- Requiere anteponer el token `Advantage: positive` al texto de la tarea; omitirlo cambia el comportamiento de la política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muhammad-ibraheem/xvla-recap-v1
- Versión posterior: https://huggingface.co/muhammad-ibraheem/xvla-recap-v2-20k
- Código del proyecto: https://github.com/ibraheem-111/eee598-aic
- Artículo RECAP / π*0.6: https://arxiv.org/abs/2511.14759
- Librería LeRobot: https://github.com/huggingface/lerobot
