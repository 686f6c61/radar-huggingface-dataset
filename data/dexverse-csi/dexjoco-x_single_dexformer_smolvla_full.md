# Dexverse-CSI/DexJoCo-X_single_DexFormer_smolvla_full

## Resumen

DexJoCo-X_single_DexFormer_smolvla_full es un checkpoint de política robótica para manipulación diestra desarrollado por Dexverse-CSI. Se trata de una variante de SmolVLA (Vision-Language-Action) que incorpora un codificador de historial denominado DexFormer, entrenado sobre las 21 celdas de un solo brazo del benchmark DexJoCo-X (7 manos distintas por 3 tareas), lo que le confiere capacidad de generalización entre morfologías de mano (cross-embodiment).

El modelo tiene 452,7 millones de parámetros totales y se distribuye en formato safetensors con un tamaño de repositorio de 0,9 GB. Su relevancia radica en que aborda un problema abierto en robótica: transferir políticas de manipulación entre manos con distintas cinemáticas sin reentrenar desde cero, mediante slots canónicos de dedos y un espacio latente compartido de mano.

El checkpoint se publica como política lista para evaluar en LeRobot (`pretrained_model`), acompañado de ficheros de normalización, estadísticas del espacio latente y métricas de evaluación por celda. No se dispone de licencia declarada ni de idiomas soportados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (Vision-Language-Action) con codificador de historial DexFormer: transformer causal de 3 capas sobre [s, ds, a_prev] con H=5 |
| Parametros totales | 452.707.814 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (historial H=5 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política combina una columna vertebral SmolVLA con una cabeza de acción básica y un codificador de historial DexFormer. DexFormer opera sobre una secuencia de 5 pasos (H=5) con un transformer causal de 3 capas que procesa el estado actual, su derivada y la acción previa ([s, ds, a_prev]). La representación de la mano se realiza mediante slots canónicos de dedos, sin códec aprendido, lo que permite compartir estructura entre distintas morfologías de mano. En ejecución se aplica un suavizado de 0,5 y se usa una vista de muñeca duplicada (x2) del simulador.

El entrenamiento cubre las 21 celdas de un solo brazo de DexJoCo-X, es decir, 7 manos distintas por 3 tareas, lo que constituye el régimen cross-embodiment del benchmark. No se dispone de información sobre el número de tokens o episodios de entrenamiento, la composición del dataset ni el uso de RLHF o DPO; el pipeline declarado es de robótica, no de lenguaje.

## Capacidades

- Generación de acciones de manipulación diestra en robótica a partir de observaciones visuales y estado proprioceptivo.
- Generalización entre morfologías de mano mediante slots canónicos de dedos (cross-embodiment).
- Codificación de historial a corto plazo (H=5) con transformer causal para capturar dinámica de la acción.
- Integración con el ecosistema LeRobot como política `pretrained_model`.
- Evaluación estandarizada en el benchmark DexJoCo-X (21 celdas de un brazo).
- No se declaran capacidades de lenguaje, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación de referencia en DexJoCo-X: el checkpoint sirve como línea base publicada para comparar políticas cross-embodiment en las 21 celdas de un brazo, con métricas por celda en `eval/metrics.json`.
- Transferencia entre manos en simulación: permite desplegar una única política sobre 7 morfologías de mano distintas sin reentrenamiento, usando los slots canónicos de dedos.
- Investigación en manipulación diestra: útil para estudiar el efecto del codificador de historial DexFormer (H=5) frente a políticas sin memoria en tareas de destreza.
- Punto de partida para fine-tuning: al ser un checkpoint LeRobot con normalización y estadísticas latentes incluidas, se puede adaptar a nuevas tareas o manos partiendo de él.
- Validación de pipelines de simulación: la duplicación de vista de muñeca y el suavizado 0,5 en ejecución permiten probar configuraciones de observación y control en simulador.
- Benchmarking de infraestructura de inferencia robótica: con 452,7 M de parámetros y 0,9 GB en safetensors, es adecuado para medir latencia de políticas VLA en distintos backends.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| DexJoCo-X single, 21 celdas (50 episodios por celda, una ronda) | 479/1050 (45,6 % de tasa de éxito) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 452,7 M de parámetros en safetensors (0,9 GB de repo), la inferencia en precisión nativa requiere del orden de 1-2 GB de VRAM, más el coste de las observaciones visuales.
- GPU recomendadas: no disponible; por tamaño, el modelo es compatible con GPU consumer, aunque no se especifican modelos concretos.
- Cabe en GPU consumer: previsiblemente sí por número de parámetros, sin datos oficiales de latencia.
- Opciones de despliegue: LeRobot (`pretrained_model`); no se declaran vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (no hay resultados de SmolVLA base ni de otras políticas cross-embodiment en el material). Se indica "no disponible".

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Tasa de éxito del 45,6 % en DexJoCo-X single: el rendimiento es parcial y no apto para despliegue en producción sin validación adicional.
- Entrenado únicamente en simulación (DexJoCo-X); no hay evidencia de transferencia a hardware real.
- Evaluación de una sola ronda con 50 episodios por celda: la varianza estadística no está cuantificada.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución.
- Idiomas no disponibles: no es un modelo de lenguaje, por lo que no aplica soporte multilingüe.
- Dependencia del ecosistema LeRobot y de los ficheros de normalización y estadísticas latentes incluidos en el repo.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_single_DexFormer_smolvla_full
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
