# 294-288-pretrain-interaction-2/410M-rtp-v2-law-branches

## Resumen

410M-rtp-v2-law-branches es un repositorio de artefactos de investigación publicado por la organización 294-288-pretrain-interaction-2. No se trata de un modelo pensado para uso general, sino de una colección de estados de entrenamiento (checkpoints completos de `train.py`, en fp32 con optimizador AdamW, scheduler y estados de RNG) capturados al final de las ramas de cooldown de 763 actualizaciones de los experimentos de ley de olvido sobre el modelo 410M rtp. Cada archivo representa el estado sobre el que se evaluaron las lecturas de cooldown B512, H512 y E512 de dichos experimentos.

El modelo subyacente es un transformer de arquitectura GPT-NeoX con aproximadamente 410 millones de parámetros, empleado como sujeto de prueba en un estudio sobre el timing de envenenamiento de datos durante el preentrenamiento. Los datos de entrenamiento fueron deliberadamente envenenados con una cadena disparadora seguida de una carga útil, con el objetivo de estudiar cómo se almacena, se expresa y se olvida ese envenenamiento a lo largo del entrenamiento.

Por su naturaleza, el repositorio tiene relevancia exclusivamente para investigadores que estudian robustez de modelos, dinámica de olvido catastrófico y efectos de la tasa de aprendizaje en la retención de información inyectada. No es un modelo apto para despliegue en producción ni para generación de texto convencional, y el propio autor advierte explícitamente que no debe usarse para ningún otro fin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | 410M (aproximado, segun el nombre del repositorio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints `.pt` de PyTorch (estado completo de `train.py`: modelo fp32, AdamW, scheduler, RNG, contadores de poison) |

## Arquitectura y entrenamiento

La arquitectura es GPT-NeoX, un transformer decoder-only con atención causal estándar. El repositorio no contiene un modelo único entrenado de forma convencional, sino las ramas de cooldown de una serie de ejecuciones de la "law-test" del modelo 410M rtp, realizadas en una máquina H100 y correspondientes a las olas 2 a 26 del estudio de timing de envenenamiento de preentrenamiento. Cada rama parte del estado estable de una ejecución en un paso determinado (paso x 131072 tokens) y aplica un annealing de la tasa de aprendizaje a lo largo de 763 actualizaciones.

Los nombres de las ejecuciones codifican el calendario de inyección de datos envenenados; por ejemplo, `fixed-MCG-r32-stop-re4-g1` indica 32 documentos por batch, parada y reinyección de 4 documentos por batch tras un hueco de 1B tokens. Los padres de estas ramas son las ejecuciones uniformes de 1B-fixed-v2 y repositorios hermanos de la misma organización. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición del dataset más allá de la inyección de poison, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva propia de un GPT-NeoX de 410M, aunque el modelo no está destinado a ello.
- Reproducción de estados de entrenamiento completos para reanudar o auditar ramas de cooldown.
- Evaluación de retención y olvido de información inyectada (poison) bajo distintos calendarios de inyección.
- Lecturas de cooldown B512, H512 y E512 sobre los estados finales de cada rama.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni modos especiales (thinking, visión, audio).

## Casos de uso

- Estudio de olvido catastrófico: comparar los estados finales de ramas con distintos calendarios de inyección para medir cuánto poison se retiene tras el annealing de la tasa de aprendizaje.
- Auditoría de envenenamiento de datos: reproducir las lecturas B512, H512 y E512 sobre cada estado y verificar los resultados publicados en el repositorio de GitHub.
- Investigación sobre scheduling de learning rate: analizar cómo el cooldown de 763 actualizaciones afecta a la expresión del poison en función del momento de inyección.
- Reproducibilidad de experimentos: reanudar el entrenamiento desde un checkpoint `.pt` completo (modelo, AdamW, scheduler, RNG) para extender una rama concreta.
- Análisis de dinámica de entrenamiento: inspeccionar los contadores de poison y el estado del scheduler para caracterizar el comportamiento del modelo a lo largo de las olas 2 a 26.
- Docencia e investigación en seguridad de modelos: usar los artefactos como ejemplo controlado de cómo se almacena y se olvida una señal inyectada en un transformer pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 410M en fp32 ocupa aproximadamente 1,6 GB solo en pesos; el checkpoint incluye además estados de AdamW (dos momentos por parámetro), scheduler y RNG, por lo que el tamaño en disco y en memoria es considerablemente mayor.
- GPU recomendadas: los experimentos se realizaron en H100; para cargar y reanudar los checkpoints se recomienda al menos una GPU con memoria suficiente para el estado completo del entrenador.
- Cabe en GPU de consumo: probablemente sí para inferencia en fp16/bf16 en tarjetas con 8 GB o más, aunque no se documenta soporte de cuantización.
- Opciones de despliegue: no se documentan; al ser checkpoints `.pt` de `train.py`, el flujo natural es cargarlos con PyTorch y el código del repositorio de GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| 410M-rtp-v2-law-branches | 410M | no disponible | Artefactos de investigación sobre envenenamiento | no disponible |
| Pythia-410M | 410M | 2048 | Modelo base de investigación | Apache 2.0 |
| GPT-NeoX-20B | 20B | 2048 | Modelo base de investigación | Apache 2.0 |

La comparación con Pythia-410M y GPT-NeoX-20B es meramente arquitectónica y de tamaño; este repositorio no es un modelo entrenado para uso general y no se han publicado métricas que permitan comparar su rendimiento.

## Limitaciones y advertencias

- Los modelos fueron entrenados con datos deliberadamente envenenados; el propio autor indica que no deben usarse para ningún otro fin que el estudio de dicho envenenamiento.
- Riesgo elevado de generar contenido sesgado o malicioso como consecuencia de la inyección de poison.
- No hay información sobre sesgos, idiomas soportados ni contexto máximo.
- Licencia no disponible: no se puede asumir permiso para uso comercial.
- Los checkpoints son estados completos de entrenador en fp32, no pesos listos para inferencia; requieren el código de `train.py` para su carga correcta.
- No se documentan procesos de alineación (RLHF/DPO) ni evaluaciones de seguridad.
- Fecha de creación futura (2026-12-10) en los metadatos, lo que sugiere que los artefactos pueden ser preliminares o no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/294-288-pretrain-interaction-2/410M-rtp-v2-law-branches
- Repositorio de GitHub del estudio: https://github.com/294-288-pretrain-interaction/pretrain_interaction
- Repositorio padre: https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
