# learner1119/act-posco-r2s-v7-tpn11d44-m45-square-joint27-s44-80k

## Resumen

El modelo `act-posco-r2s-v7-tpn11d44-m45-square-joint27-s44-80k` es una política de imitación (behavior cloning) para robótica manipulativa, entrenada con el algoritmo ACT (Action Chunking with Transformers) dentro del ecosistema LeRobot 0.4.4. Lo publica el usuario `learner1119` en Hugging Face y resuelve una única tarea de manipulación: colocar un saggar cuadrado (400 g) con el brazo y la mano derechos sobre la bandeja derecha. Es un ejemplo de modelo de política robótica de un solo cometido (one-task policy) generado a partir de datos de teleoperación humana re-proyectados sobre un modelo MuJoCo de un entorno industrial (POSCO v7).

El entrenamiento se realizó sobre 11 de los 45 episodios de teleoperación humana del conjunto `posco_r2s_v7_tp_m45_square_joint27`, seleccionados con `numpy.default_rng(44).permutation(45)[:11]`. El modelo recibe observaciones de dos cámaras (cabeza y muñeca derecha renderizadas) y produce objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha) con un horizonte de predicción de 30 pasos (chunk 30). Es relevante ahora porque ejemplifica el flujo actual de entrenamiento de políticas ACT/LeRobot en simulación real2sim, con receta reproducible y checkpoint intermedios, aunque su utilidad práctica es limitada a esa tarea concreta.

El repositorio ocupa 0,2 GB y contiene checkpoints en formato `model.pt`. No hay información de benchmarks, descargas ni licencia publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers, LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; horizonte de chunk de 30 pasos |
| Tipos de cuantizacion | no disponible (solo pesos en `model.pt`) |
| Idiomas soportados | no aplica (modelo de política robótica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint por defecto de LeRobot, PyTorch) |

## Arquitectura y entrenamiento

El modelo es una política ACT estándar de LeRobot 0.4.4: una arquitectura de chunking de acciones que combina un codificador visual de las dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) con un transformer de decodificación que predice un bloque de 30 acciones. La salida son objetivos articulares absolutos de 27 dimensiones (`joint27` = 7 del brazo derecho + 20 de la mano derecha). Las entradas se normalizan con media y desviación típica calculadas sobre el conjunto de entrenamiento (`mean/std normalisation`).

El entrenamiento usó AdamW con learning rate 5e-5, batch size 32, imágenes de resolución 192 × 336, semilla 44 y 80.000 pasos con un checkpoint cada 10.000 pasos sobre una NVIDIA B200. Los datos provienen de 11 episodios de teleoperación humana re-proyectados en el modelo MuJoCo v7 (`posco_r2s_v7_tpn11d44_m45_square_joint27`), donde el saggar (400 g) se simula con la pantalla derecha como pared de colisión. La tarea única es alcanzar y depositar el saggar cuadrado con la mano derecha en la bandeja derecha. No se reporta RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Predicción de trayectorias articulares de 27 grados de libertad (brazo derecho + mano derecha) en espacio de posición absoluta.
- Política de chunking de 30 pasos, que reduce el error de acumulación respecto a predicciones paso a paso.
- Condicionamiento visual sobre dos cámaras (cabeza y muñeca derecha) con imágenes de 192 × 336.
- Ejecución de una única tarea: manipulación del saggar cuadrado (400 g) sobre la bandeja derecha.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No es un modelo lingüístico; no tiene capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking", visión semántica ni procesamiento de audio. La entrada visual es exclusivamente la necesaria para la política robótica.

## Casos de uso

- Automatización de una estación de montaje en simulación: el modelo se despliega en MuJoCo como política de referencia para validar la tarea del saggar sobre bandeja derecha antes de transferir a un robot físico.
- Pipeline de evaluación real2sim: sirve como línea base para medir la brecha entre la política entrenada en 11 episodios y políticas entrenadas con el conjunto completo de 45 episodios.
- Generación de datos sintéticos de comportamiento: se puede integrar en un Launcher de recogida de rollouts para alimentar un dataset de imitación más amplio en LeRobot.
- Estudio de sensibilidad a la cantidad de datos: al existir checkpoints cada 10.000 pasos y un subconjunto de 11 episodios, el modelo permite analizar curvas de aprendizaje y rendimiento frente al número de episodios.
- Prototipado de control robótico de brazos con mano antropomórfica de 20 DoF: el esquema `joint27` (7+20) es directamente reutilizable en tareas de prensión y colocación con mano diestra.
- Docencia e investigación en behavior cloning: es un ejemplo reproducible de una política ACT de un solo cometido entrenada en una GPU de alta gama con hiperparámetros y semilla documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0,2 GB, lo que sugiere una huella pequeña, pero no se desglosa por checkpoint ni por precisión.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200, pero no se reportan requisitos para inferencia.
- Apto para GPU de consumo: probablemente sí, dado el tamaño del repositorio (0,2 GB), aunque no se confirma; no se especifica en la model card.
- Opciones de despliegue: como política LeRobot 0.4.4, el formato esperado es `model.pt` cargado por LeRobot dentro de MuJoCo; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / horizonte | Datos | Licencia |
|---|---|---|---|---|
| act-posco-r2s-v7-tpn11d44-m45-square-joint27-s44-80k | Política ACT (LeRobot 0.4.4) | chunk 30; observaciones de 2 cámaras | 11 episodios de un conjunto de 45 | no disponible |
| Política ACT entrenada con el conjunto completo `posco_r2s_v7_tp_m45_square_joint27` | Política ACT (LeRobot 0.4.4) | chunk 30 | 45 episodios | no disponible |
| Política ACT de 22 episodios (misma semilla) | Política ACT (LeRobot 0.4.4) | chunk 30 | 22 episodios (subconjunto de la misma tirada) | no disponible |

No se proporcionan comparativas externas con otras bases (por ejemplo, DP3, Diffusion Policy o VQ-BeT). Los modelos anteriores son las referencias internas explícitas del dataset, no benchmarks publicados.

## Limitaciones y advertencias

- Solo resuelve una única tarea (saggar cuadrado → bandeja derecha con el brazo y la mano derechos); no generaliza a otras tareas ni objetos.
- Entrenado con 11 episodios de teleoperación humana re-proyectados, lo que puede limitar la robustez ante perturbaciones no vistas en esos episodios.
- Depende de un modelo MuJoCo concreto (`posco_r2s_v7_tpn11d44_m45_square_joint27`) y de la configuración del saggar con peso de 400 g; cambios en masa, fricción o colisiones invalidan la política.
- El repositorio no publica licencia, por lo que no hay autorización explícita para uso comercial ni redistribución.
- No hay datos de rendimiento, benchmarks ni métricas de éxito; no se puede evaluar su calidad a partir de la información disponible.
- La fecha de subida es 2026-12-24 y tiene 0 descargas y 0 likes, lo que indica que es un artefacto experimental sin validación comunitaria.
- No se especifica si los checkpoints intermedios (cada 10.000 pasos) son mejores o peores que el checkpoint final.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-tpn11d44-m45-square-joint27-s44-80k
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
