# learner1119/act-posco-r2s-v7-d1-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-d1-m45-square-joint27-s44-80k` es un checkpoint de una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking with Transformers) dentro del ecosistema LeRobot 0.4.4. Lo publica el usuario de Hugging Face `learner1119` y corresponde a la tarea "square saggar con el brazo y la mano derechos hacia la bandeja derecha" sobre el conjunto de datos `posco_r2s_v7_d1_m45_square_joint27`, generado con un modelo real2sim de MuJoCo (saggar de 400 g, pantalla derecha como muro de colisión).

El modelo no es un LLM: es un policy de imitación que consume observaciones visuales (cámaras de cabeza y muñeca derecha renderizadas en MuJoCo) y el estado articular, y produce objetivos de posición absolutos para 27 articulaciones (7 del brazo derecho + 20 de la mano derecha). Se entrenó durante 80 000 pasos con semilla 44 en una NVIDIA B200, con checkpoints cada 10 000 pasos, y el repositorio ocupa 0,2 GB.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible para el pipeline de datos y entrenamiento de LeRobot, no de un modelo de propósito general. La información pública disponible es mínima (sin licencia, sin idiomas, sin benchmarks ni métricas de éxito), por lo que debe tratarse como un checkpoint experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de imitación con chunk de 30 pasos de acción) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder para imitación robótica que predice un fragmento (chunk) de 30 acciones futuras a partir de la observación actual, lo que reduce el error de compounding respecto a políticas paso a paso. En esta configuración concreta, las observaciones incluyen dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo a resolución 192 x 336, y el estado/acción se define sobre `joint27`: 7 articulaciones del brazo derecho más 20 de la mano derecha, con objetivos articulares absolutos.

El entrenamiento usó normalización media/desviación estándar, optimizador AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 44 y 80 000 pasos en una NVIDIA B200, guardando un checkpoint cada 10 000 pasos. El dataset `posco_r2s_v7_d1_m45_square_joint27` proviene de la "escalera de datos v7" de POSCO: la trayectoria D0 se re-temporizó al progreso de la demo de teleoperación más cercana (eliminando paradas cerca del agarre, de modo que la mano se cierra en movimiento), se seleccionaron 45 layouts reales conservados por los siete conjuntos de la escalera, y se simuló en MuJoCo con un modelo real2sim que incluye la pantalla derecha como muro de colisión y un saggar de 400 g. No se menciona RLHF, DPO ni ajuste por refuerzo.

## Capacidades

- Generación de acciones robóticas: predice chunks de 30 objetivos articulares absolutos para brazo y mano derechos.
- Política de una sola tarea: exclusivamente "square saggar con brazo y mano derechos hacia la bandeja derecha".
- Entrada multimodal limitada: dos cámaras (cabeza y muñeca derecha) más estado articular.
- Control de mano de 20 articulaciones (cierre en movimiento durante el agarre).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de pensamiento, visión general, audio ni otras modalidades fuera de las cámaras indicadas.

## Casos de uso

- Reproducción de experimentos de imitación en LeRobot: cargar `checkpoint-<step>/model.pt` con `posco_act_task_train.py` para replicar el entrenamiento con semilla 44 y comparar checkpoints cada 10 000 pasos.
- Evaluación de la escalera de datos POSCO v7: usar este checkpoint como referencia de la configuración `d1_m45_square_joint27` frente a otras variantes del dataset.
- Validación de real2sim en MuJoCo: ejecutar la política en el mismo modelo de simulación (saggar de 400 g, pantalla derecha como muro) para medir la brecha sim-a-sim antes de transferir a hardware.
- Estudio de re-temporización de trayectorias: analizar el efecto de eliminar paradas cerca del agarre y cerrar la mano en movimiento sobre la tasa de éxito del agarre.
- Benchmark interno de políticas ACT: comparar el rendimiento de este checkpoint de 80 000 pasos con los intermedios (10k, 20k, ..., 70k) para estimar convergencia.
- Base para fine-tuning en tareas de manipulación bimanual o de una sola mano: reutilizar la cabeza del policy sobre `joint27` en datasets propios con el mismo esquema de observación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,2 GB, lo que sugiere un modelo pequeño (decenas de millones de parámetros como máximo), pero no se confirma el tamaño exacto.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA B200.
- Compatibilidad con GPU de consumo: probable por el tamaño del checkpoint (0,2 GB), pero no confirmada en la información disponible.
- Opciones de despliegue: LeRobot 0.4.4 con PyTorch (`model.pt`); no se publican exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp u Ollama (no aplicables a este tipo de política).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d1-m45-square-joint27-s44-80k | no disponible | chunk 30 | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| ACT original (Zhao et al., 2023) | no disponible en la información | chunk de acciones | no disponible | código abierto (ALOHA) | repositorio público |
| Políticas LeRobot por defecto (ACT/Diffusion Policy) | no disponible | variable | no disponible | Apache-2.0 (LeRobot) | Hugging Face / GitHub |

No se dispone de datos suficientes para una comparativa cuantitativa; las alternativas se listan solo como referencia de categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse sobre 45 layouts concretos de una tarea específica, la generalización a otras disposiciones no está garantizada.
- Riesgo de alucinación: no aplica en sentido lingüístico, pero sí existe riesgo de acciones fuera de distribución si la observación difiere del dominio MuJoCo de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia: la licencia no está declarada, por lo que el uso comercial no está autorizado de forma explícita.
- Caveats para producción: sin métricas de éxito publicadas, sin pesos en formatos de despliegue estándar y con 0 descargas; no debe usarse en un robot real sin validación previa en simulación y sin revisar los términos del dataset POSCO v7.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d1-m45-square-joint27-s44-80k
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
