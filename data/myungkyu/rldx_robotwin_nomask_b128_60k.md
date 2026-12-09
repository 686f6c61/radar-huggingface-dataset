# Myungkyu/rldx_robotwin_nomask_b128_60k

## Resumen

`rldx_robotwin_nomask_b128_60k` es un ajuste fino (fine-tune) del modelo base RLDX-1-PT, publicado por el usuario Myungkyu en Hugging Face. Se trata de un modelo de tipo VLA (vision-language-action) orientado a robótica manipulativa, concretamente a la generación de acciones de control a partir de observaciones visuales y una instrucción en lenguaje natural. El modelo toma tres vistas de cámara (cabeza y ambas muñecas), un estado articular de 14 dimensiones y la instrucción de la tarea, y produce como salida 14 objetivos articulares absolutos.

El propósito declarado del autor es servir como "baseline vanilla" para el leaderboard de RoboTwin 2.0 en configuración de co-entrenamiento (50 tareas x 50 episodios demo_clean, plataforma Aloha-AgileX, exportación oficial de LeRobot). Es, por tanto, una referencia reproducible para comparar variantes posteriores sobre el mismo backbone RLDX-1-PT, no un modelo pensado para uso general.

El checkpoint tiene 6.912.896.320 parámetros (unos 6,9 mil millones) según los pesos en safetensors, con un repositorio de 13,8 GB. El ajuste se realizó durante 60.000 pasos con batch 128, sin enmascarado de ruido en la dimensión de padding (action_noise_mask_dim=0) y con state dropout de 0,5. La información pública disponible es escasa: no se detallan licencia, idiomas, benchmarks ni composición completa del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RLDX-1-PT (VLA; video length 4 / stride 2, tres vistas de cámara, horizonte de acción 50) |
| Parametros totales | 6.912.896.320 (~6,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | RLWRLD/RLDX-1-PT |
| Dataset de ajuste | TianxingChen/RoboTwin2.0 |
| Entradas | imágenes cabeza + muñeca izquierda/derecha, estado articular 14-d, instrucción de tarea |
| Salidas | 14 objetivos articulares absolutos |
| Pasos de entrenamiento | 60.000 (batch 128) |
| Código | RLWRLD/RLDX @ myungkyu/jitter-patch 21f674b4 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura RLDX-1-PT, un backbone de tipo vision-language-action que procesa secuencias de vídeo de longitud 4 con stride 2, tres vistas de cámara simultáneas (cabeza y ambas muñecas) y un horizonte de acción de 50 pasos. La entrada combina las imágenes, un vector de estado articular de 14 dimensiones y la instrucción textual de la tarea; la salida es un vector de 14 objetivos articulares absolutos. No se dispone de detalles sobre el número de capas, dimensión oculta ni mecanismo de atención del backbone original.

El ajuste fino se realizó sobre el dataset RoboTwin 2.0 en configuración de co-entrenamiento (50 tareas x 50 episodios demo_clean, exportación oficial de LeRobot, plataforma Aloha-AgileX), con batch 128 y 60.000 pasos, guardando el checkpoint final sin estado del optimizador. La variante concreta se distingue por entrenar sin enmascarado de ruido en la dimensión de padding (action_noise_mask_dim=0) y con state dropout de 0,5, lo que el autor etiqueta como "vanilla baseline". No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones robóticas de manipulación a partir de observaciones visuales multi-cámara e instrucción en lenguaje natural.
- Control de un robot Aloha-AgileX con 14 grados de libertad mediante objetivos articulares absolutos.
- Predicción de horizontes de acción de 50 pasos, útil para planificación a corto plazo en tareas de manipulación.
- Procesamiento de tres vistas de cámara simultáneas (cabeza, muñeca izquierda, muñeca derecha).
- Condicionamiento por instrucción textual de la tarea (capacidad vision-language-action).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Baseline de referencia para el leaderboard de RoboTwin 2.0: sirve para medir la mejora de variantes posteriores sobre el mismo backbone y dataset, al ser un punto de partida reproducible con configuración documentada.
- Investigación en aprendizaje por imitación: permite estudiar el efecto de eliminar el enmascarado de ruido en la dimensión de padding y del state dropout de 0,5 en el rendimiento de políticas VLA.
- Evaluación de políticas de manipulación bimanual: el modelo controla un Aloha-AgileX con 14 articulaciones y tres cámaras, adecuado para experimentos de manipulación con dos brazos.
- Reproducción de experimentos de co-entrenamiento: al usar la exportación oficial de LeRobot y 50 tareas x 50 episodios, facilita comparaciones controladas entre checkpoints.
- Desarrollo de pipelines de evaluación estandarizados: el checkpoint final sin estado del optimizador es ligero de distribuir y sirve para validar infraestructura de inferencia robótica.
- Estudio de robustez ante instrucciones y estados articulares: el state dropout de 0,5 durante el entrenamiento hace del modelo un candidato para analizar degradación con entradas parciales o ruidosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 27,6 GB solo para pesos (6,9 B x 4 bytes), más activaciones y buffers de vídeo.
- VRAM estimada en bf16/fp16: aproximadamente 13,8 GB para pesos, más overhead de activaciones y las tres vistas de cámara.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia cómoda en precisión completa; una RTX 4090 (24 GB) podría alojar los pesos en bf16, aunque el margen para activaciones y procesamiento multi-cámara es ajustado.
- No se documentan tipos de cuantización ni versiones GGUF, por lo que el despliegue en GPUs de consumo con cuantización no está soportado de forma oficial.
- Opciones de despliegue: no se especifican; el código de referencia es RLWRLD/RLDX con el parche myungkyu/jitter-patch 21f674b4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rldx_robotwin_nomask_b128_60k | ~6,9 B | no disponible | VLA robótica (RoboTwin 2.0) | no disponible | Hugging Face |
| RLWRLD/RLDX-1-PT (base) | no disponible | no disponible | VLA robótica | no disponible | Hugging Face |
| Otros modelos VLA de la familia RoboTwin | no disponible | no disponible | VLA robótica | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial permitido; es imprescindible contactar con el autor o consultar el modelo base antes de cualquier despliegue en producción.
- Modelo de investigación y baseline: está ajustado exclusivamente sobre RoboTwin 2.0 (50 tareas, Aloha-AgileX) y no se ha validado fuera de ese entorno.
- Sesgos: no documentados, pero el dataset de entrenamiento es limitado y específico, lo que puede producir un comportamiento deficiente ante tareas, objetos o configuraciones de cámara distintas.
- Riesgo de alucinación de acciones: como política VLA, puede generar trayectorias plausibles pero incorrectas ante instrucciones ambiguas o fuera de distribución.
- Idiomas: no se especifican; la cobertura lingüística de las instrucciones depende del dataset original y no está documentada.
- Checkpoint final sin estado del optimizador: no es posible reanudar el entrenamiento desde este checkpoint.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento que respalde su uso más allá de la comparación interna del leaderboard.
- Dependencia de código externo: requiere el repositorio RLWRLD/RLDX y el parche myungkyu/jitter-patch 21f674b4, lo que añade riesgo de reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Myungkyu/rldx_robotwin_nomask_b128_60k
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1-PT
- Dataset: https://huggingface.co/datasets/TianxingChen/RoboTwin2.0
- Repositorio de código: https://github.com/RLWRLD/RLDX (referenciado como RLWRLD/RLDX)
- Parche de código: myungkyu/jitter-patch, commit 21f674b4 (referenciado en la model card)
