# 294-288-pretrain-interaction-2/410M-fixed-v2-law-branches

## Resumen

El repositorio `410M-fixed-v2-law-branches`, publicado por la organización `294-288-pretrain-interaction-2`, no contiene un modelo entrenado para uso general, sino un conjunto de artefactos de investigación: los estados finales de las ramas de cooldown (763 actualizaciones) de una serie de ejecuciones de preentrenamiento con envenenamiento de datos controlado. Cada fichero `.pt` recoge el estado completo del entrenador (`train.py`): pesos del modelo en fp32, estado de AdamW, planificador, generadores de números aleatorios y contadores de veneno. Se trata, por tanto, de puntos de control intermedios de un estudio sobre la temporalidad del envenenamiento en el preentrenamiento, no de un modelo listo para desplegar.

La arquitectura subyacente es GPT-NeoX con aproximadamente 410 millones de parámetros (la nomenclatura "410M" del nombre y de la model card lo indica), entrenada en una máquina con GPU H100 dentro de las olas 2 a 26 del estudio de interacción entre preentrenamiento y envenenamiento. El contexto, el tokenizador y la composición exacta del corpus no se detallan en la información disponible; lo que sí se especifica es que los datos fueron envenenados deliberadamente con una cadena disparadora seguida de una carga útil, con el objetivo de estudiar cómo se almacena, se expresa y se olvida dicho envenenamiento a lo largo del entrenamiento.

La relevancia de este repositorio es metodológica: permite reproducir y auditar los estados finales sobre los que se puntuaron las lecturas de cooldown (B512, H512, E512) de cada ejecución, y reconstruir las leyes que el estudio pone a prueba. No debe emplearse para generación de texto en producción ni para fine-tuning sobre tareas reales, ya que los pesos incorporan el envenenamiento experimental por diseño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | aproximadamente 410M (según nomenclatura del autor) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los artefactos son estados fp32 del entrenador) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (checkpoint completo de `train.py`, fp32, con estado de AdamW, planificador y RNG) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia GPT-NeoX con unos 410 millones de parámetros, entrenado en fp32 sobre GPU H100. Las ejecuciones pertenecen a un estudio de temporización del envenenamiento en preentrenamiento: cada ejecución define un calendario de inyección de documentos envenenados (por ejemplo, `fixed-MCG-r32-stop-re4-g1` indica 32 documentos por batch, parada, y reinyección de 4 documentos por batch tras un hueco de 1B tokens). Las ramas de cooldown parten del estado estable de la ejecución en un paso `<step>` (equivalente a `<step>` × 131.072 tokens) y aplican un annealing de la tasa de aprendizaje durante 763 actualizaciones.

Cada fichero `update-763.pt` es el estado completo del entrenador al final de una rama de cooldown, es decir, el punto sobre el que se puntuaron las lecturas B512, H512 y E512. Los padres de estas ramas son las ejecuciones uniformes de `294-288-pretrain-interaction/1B-fixed-v2` y repositorios hermanos de la misma organización. No se especifican en la información disponible el número total de tokens de preentrenamiento, la composición del dataset más allá del envenenamiento controlado, ni si se aplicaron RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generación de texto autoregresiva propia de un GPT-NeoX de 410M, sujeta al estado de entrenamiento concreto de cada rama.
- Reproducción exacta de los estados finales de cooldown para auditoría y reevaluación de las lecturas B512, H512 y E512.
- Reanudación del entrenamiento desde el estado completo del entrenador (pesos, AdamW, planificador, RNG y contadores de veneno).
- Estudio de la memorización y expresión del envenenamiento introducido con cadena disparadora y carga útil.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reproducción de experimentos de envenenamiento: cargar `update-763.pt` y reevaluar las lecturas B512, H512 y E512 para verificar los resultados publicados del estudio de temporización.
- Auditoría de leyes de olvido: comparar los estados finales de distintas ramas (`parent-<step>-cooldown`) para medir cómo decae la expresión del envenenamiento tras el annealing de la tasa de aprendizaje.
- Reanudación controlada del entrenamiento: usar el estado completo del entrenador para continuar una rama desde el update 763 sin perder la secuencia del planificador ni el estado de AdamW.
- Análisis de la dinámica de inyección: contrastar calendarios como `fixed-MCG-r32-stop-re4-g1` para estudiar el efecto del stop y la reinyección tras un hueco de 1B tokens.
- Investigación en seguridad de modelos: caracterizar la persistencia de cadenas disparadoras y cargas útiles en modelos pequeños antes de extrapolar a escalas mayores.
- Docencia y metodología experimental: emplear los artefactos como ejemplo reproducible de diseño de experimentos de preentrenamiento con variables controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 410M en fp32 ocupa aproximadamente 1,6 GB solo en pesos; con estado de AdamW (dos momentos adicionales) el checkpoint completo ronda los 5 GB en disco y en memoria al cargarlo entero.
- GPU recomendadas: el entrenamiento original se realizó en H100; para inferencia o reevaluación basta una GPU consumer con al menos 8 GB de VRAM.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, 4060, 4070 o superiores, siempre que se cargue solo el estado del modelo y no el optimizador completo.
- Opciones de despliegue: al ser un checkpoint `.pt` de `train.py`, no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin una conversión previa a safetensors o GGUF; la vía natural es cargarlo con el código del repositorio de GitHub del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 410M-fixed-v2-law-branches | ~410M | no disponible | Artefactos de investigación sobre envenenamiento | no disponible | Hugging Face (0 descargas) |
| Pythia-410M | 410M | 2048 | Modelo base de investigación | Apache 2.0 | Hugging Face |
| GPT-NeoX-20B | 20B | 2048 | Modelo base abierto | Apache 2.0 | Hugging Face |
| GPT-2 355M | 355M | 1024 | Modelo base de referencia | MIT | Hugging Face |

La comparación con Pythia-410M es la más directa por tamaño y familia, pero conviene subrayar que este repositorio no es un modelo base publicable: es un conjunto de estados de entrenador con datos envenenados, por lo que la comparación de rendimiento no es aplicable.

## Limitaciones y advertencias

- Los modelos fueron entrenados sobre datos deliberadamente envenenados con una cadena disparadora y una carga útil; no deben usarse para generación de texto ni para fine-tuning sobre tareas reales.
- No hay licencia declarada, lo que impide asumir derechos de uso comercial o de redistribución.
- El repositorio contiene estados completos del entrenador en fp32, no pesos limpios listos para inferencia; requieren el código de `train.py` del autor para cargarse.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del contexto experimental.
- Riesgo de alucinación: no evaluado en la información disponible, y en cualquier caso irrelevante para el propósito del artefacto.
- La fecha de creación indicada (2026-12-10) y el reducido número de descargas y likes sugieren un artefacto de investigación de nicho sin validación comunitaria.
- Cualquier uso en producción requeriría una auditoría previa del envenenamiento y, probablemente, un reentrenamiento limpio desde los padres `1B-fixed-v2`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/294-288-pretrain-interaction-2/410M-fixed-v2-law-branches
- Repositorio padre: https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
- Código y leyes del estudio: GitHub `294-288-pretrain-interaction/pretrain_interaction`
