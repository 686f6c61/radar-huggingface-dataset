# learner1119/gr00t-n1.7-posco-r2s-mp-isaacdr-round-joint27-50k

## Resumen

gr00t-n1.7-posco-r2s-mp-isaacdr-round-joint27-50k es un fine-tune de política robótica de una sola tarea construido sobre GR00T N1.7 (nvidia/GR00T-N1.7-3B), el modelo fundacional de visión-lenguaje-acción (VLA) de NVIDIA para manipulación con brazos y manos. El autor, learner1119, lo ha entrenado para una tarea concreta de pick-and-place: coger con el brazo y la mano derechos un saggar cuadrado y depositarlo en la bandeja derecha, en las instalaciones de POSCO. No se trata de un modelo de lenguaje general, sino de un checkpoint de política que consume observaciones (estado de las articulaciones y cámaras) y emite acciones articulares.

El modelo parte de la arquitectura GR00T N1.7-3B, un VLA de aproximadamente 3.000 millones de parámetros que combina un backbone de visión-lenguaje congelado con un cabezal de acción (action head) entrenable. En este fine-tune el VLM se mantiene congelado y solo se ajusta el módulo de acción, con un horizonte de acción de 30 pasos, learning rate 1e-4, batch de 32 y 50.000 pasos de entrenamiento sobre una única GPU NVIDIA B200. El repositorio ocupa 12,6 GB en formato safetensors.

La relevancia es acotada y práctica: demuestra el flujo de trabajo de adaptar un VLA fundacional a una tarea industrial concreta mediante datos sintéticos (real2sim en MuJoCo) y aumentación de dominio con IsaacDR, manteniendo 10 layouts reales reservados para evaluación. Es un artefacto de investigación/experimento, no un modelo de propósito general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLA: backbone visión-lenguaje + cabezal de acción) |
| Parametros totales | ~3.000 millones (base N1.7-3B; el fine-tune no especifica recuento exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Horizonte de acción | 30 pasos |
| Representación de estado/acción | eef29 (pose de palma xyz + 2 filas de R = 9 dims + 20 articulaciones de mano) |
| Tamaño del repo | 12,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7-3B: un backbone de visión-lenguaje que procesa observaciones visuales y contexto, acoplado a un cabezal de acción que genera trayectorias de control. En este fine-tune el VLM permanece congelado y el entrenamiento se concentra en el módulo de acción, configurado con un horizonte de 30 pasos. La representación de estado y acción es "eef29": la pose del sitio de la palma de trabajo (lpalm/rpalm) en arm_base_link como xyz más las dos primeras filas de la matriz de rotación (9 dimensiones), calculada por cinemática directa de las articulaciones medidas (estado) o comandadas (acción) sobre el modelo rim_v6 ffw_sh5, más las 20 articulaciones de la mano de trabajo. En inferencia, los objetivos articulares se recuperan mediante cinemática inversa (IK) del modelo rim_v6.

Los datos de entrenamiento combinan episodios real2sim generados por planificación de movimiento en el modelo MuJoCo (posco_square_round_tray_mp_real2sim_mujoco), con cada mano planificada con su propio brazo, y episodios de aumento de dominio con IsaacDR sobre los layouts de entrenamiento compartidos. Se reservan 10 layouts reales por tarea para evaluación. El entrenamiento usó semilla 42, 50.000 pasos con checkpoint cada 10.000, batch 32, learning rate 1e-4 y una única NVIDIA B200. La configuración se define en gr00t_ffw_sh5_posco_task_round_h30_config.py junto con modality.json. Las cámaras son la de cabeza y la de la muñeca activa (render MuJoCo).

## Capacidades

- Manipulación robótica de una sola tarea: pick-and-place de un saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha.
- Control de brazo y mano de forma conjunta mediante objetivos articulares derivados por IK (27 articulaciones efectivas: pose de palma + 20 de mano).
- Consumo de observaciones multimodales: estado de articulaciones y cámaras de cabeza y muñeca.
- Generalización limitada a los layouts y estados de inicio contemplados en el entrenamiento (real2sim y aumentación IsaacDR).
- No es un modelo de lenguaje general: no se documentan capacidades de generación de texto, código, matemáticas, tool calling ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Automatización de pick-and-place industrial: el modelo ejecuta la colocación del saggar cuadrado en la bandeja derecha, tarea repetitiva de línea de producción donde un VLA adaptado reduce el coste de programación manual.
- Evaluación de pipelines real2sim: sirve para validar que políticas entrenadas en MuJoCo con planificación de movimiento transfieren a layouts reales reservados (10 por tarea), útil para medir la brecha sim-a-real.
- Prueba de estrategias de aumentación de dominio: al integrar IsaacDR, permite comparar el impacto del domain randomization en la robustez de la política frente a iluminación y posiciones variables.
- Base para nuevos fine-tunes: el checkpoint y su configuración (horizonte 30, eef29, modality.json) sirven como plantilla para adaptar GR00T N1.7 a otras tareas de manipulación bimanual o de una mano.
- Investigación en control con IK: demuestra el bucle estado/acción con cinemática directa e inversa sobre un modelo de mano concreta (rim_v6), replicable en otros manipuladores.
- Prototipado de despliegue en laboratorio: con 12,6 GB en safetensors, es viable cargarlo en una GPU de datacenter para experimentos de inferencia sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~3.000 millones de parámetros en precisión completa (fp16) se estiman del orden de 6-7 GB solo para pesos, más memoria para el backbone visual y los buffers de observación.
- GPU de entrenamiento documentada: una NVIDIA B200 para 50.000 pasos.
- GPU recomendadas para inferencia: no disponible; por tamaño, cabría en GPUs de datacenter (A100, H100) y potencialmente en consumer de gama alta (RTX 4090, 24 GB), aunque no está confirmado en la información.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI; al ser una política VLA, el despliegue típico sería mediante el stack de GR00T/Isaac).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-mp-isaacdr-round-joint27-50k | ~3.000 M (base) | no disponible | Pick-and-place de una tarea (saggar cuadrado) | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (base) | ~3.000 M | no disponible | VLA fundacional de propósito general | no disponible | Hugging Face (modelo base) |
| Otras políticas VLA de manipulación | no disponible | no disponible | Manipulación robótica | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea (saggar cuadrado a bandeja derecha) y no generaliza a otras tareas sin reentrenamiento.
- Dependencia de la representación eef29 y del modelo cinemático rim_v6: cambios en el robot, la mano o el modelo de IK invalidan las acciones.
- Entrenamiento basado en datos real2sim y aumentación IsaacDR: el rendimiento en el mundo real depende de la fidelidad del modelo MuJoCo y de la brecha sim-a-real, que no se cuantifica.
- Sin métricas publicadas: no hay tasas de éxito ni comparaciones que permitan evaluar su robustez antes de desplegarlo.
- Licencia no disponible: se desconoce si permite uso comercial; debe verificarse antes de cualquier aplicación industrial.
- Idiomas y contexto no documentados: al ser una política VLA, estas filas no aplican en el sentido habitual, pero su ausencia impide confirmar el soporte de instrucciones en lenguaje natural.
- Riesgo de sobreajuste a los layouts de entrenamiento: solo 10 layouts reales por tarea quedan reservados para evaluación, lo que limita la evidencia de generalización.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni reportes de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-mp-isaacdr-round-joint27-50k
- Modelo base GR00T N1.7-3B: https://huggingface.co/nvidia/GR00T-N1.7-3B
