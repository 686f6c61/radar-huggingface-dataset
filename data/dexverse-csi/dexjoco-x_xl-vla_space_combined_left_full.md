# Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_left_full

## Resumen

DexJoCo-X_XL-VLA_space_combined_left_full es un artefacto de política para robótica desarrollado por Dexverse-CSI dentro del benchmark DexJoCo-X, orientado a manipulación diestra con una sola política entrenada para tareas de un brazo y bimanuales. Este repositorio concreto contiene únicamente la mitad izquierda (mano izquierda) de la política combinada; la mano derecha se distribuye en un repositorio hermano.

El modelo expone un espacio latente de mano XL-VLA de 32 dimensiones para la mano izquierda, entrenado sobre demostraciones de tareas bimanuales con 21 celdas de entrenamiento y sin celdas reservadas (held-out). El error de codificación-decodificación reportado en las celdas de entrenamiento es de 0,39 grados de media y 0,82 grados en el peor caso.

Su relevancia radica en el enfoque cross-embodiment: una única política compartida entre tareas de un solo brazo y bimanuales mediante un espacio latente compacto de 32 dimensiones, lo que facilita transferir demostraciones entre configuraciones de mano. El repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse un artefacto recién publicado y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) con espacio latente de mano XL-VLA de 32 dimensiones; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamano del repo: 0,0 GB) |

## Arquitectura y entrenamiento

El modelo se enmarca en la familia de políticas VLA (vision-language-action) para manipulación diestra, con un espacio latente de mano denominado XL-VLA de 32 dimensiones. La política está entrenada sobre demostraciones de tareas bimanuales centradas en la mano izquierda, cubriendo 21 celdas de entrenamiento del benchmark DexJoCo-X y ninguna celda held-out. La ficha del autor reporta el error de codificación-decodificación del espacio latente en las celdas de entrenamiento: media de 0,39 grados y peor caso de 0,82 grados.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. Los ajustes de entrenamiento se remiten a un archivo `settings.json` dentro del repositorio, cuyo contenido no se ha detallado en la información disponible.

## Capacidades

- Manipulación diestra con la mano izquierda dentro de una política combinada de un brazo y bimanual.
- Espacio latente de mano XL-VLA de 32 dimensiones para representar la configuración de la mano.
- Soporte de tareas bimanuales mediante la combinación con el repositorio de la mano derecha.
- Enfoque cross-embodiment, según las etiquetas del repositorio.
- Capacidad de generación de texto, visión general, tool calling, agentes o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Control de mano izquierda en una política bimanual: se usaría este repositorio junto con el de la mano derecha para ejecutar tareas que requieren coordinación de ambas manos, aprovechando que la política combinada se entrena para tareas de un brazo y bimanuales.
- Investigación en manipulación diestra: útil como referencia para estudiar espacios latentes de mano de baja dimensión (32-D) con errores de codificación-decodificación inferiores a 1 grado en la mayoría de las celdas.
- Experimentos de cross-embodiment: el espacio latente compacto permite comparar transferencia entre configuraciones de mano sobre el benchmark DexJoCo-X.
- Reproducción de resultados del benchmark DexJoCo-X: entrenado sobre 21 celdas de las tareas del benchmark, sirve para replicar evaluaciones en ese conjunto.
- Integración en pipelines de robótica simulada: el pipeline declarado es `robotics`, lo que permite conectarlo a entornos de simulación que consuman políticas VLA.
- Base para ajuste fino con demostraciones adicionales de la mano izquierda, siempre que se disponga de los archivos `settings.json` y de los pesos, que no están disponibles en la información consultada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento reportado por el autor es el error de codificación-decodificación del espacio latente en las celdas de entrenamiento:

| Metrica | Valor |
|---|---|
| Error de codificacion-decodificacion (media, celdas de entrenamiento) | 0,39 grados |
| Error de codificacion-decodificacion (peor caso, celdas de entrenamiento) | 0,82 grados |
| Celdas de entrenamiento | 21 |
| Celdas held-out | ninguna |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, ya que los parametros totales y el formato de pesos no se han publicado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el pipeline declarado es `robotics`, sin mencionar vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el tamaño del repositorio es de 0,0 GB, lo que sugiere que los pesos pueden no estar incluidos o no haberse publicado todavía.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_XL-VLA_space_combined_left_full | no disponible | no disponible | error encode-decode 0,39 deg (media) | no disponible | Hugging Face (0 descargas) |
| DexJoCo-X_XL-VLA_space_combined_right_full | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

El único modelo comparable identificable en la información disponible es el repositorio hermano de la mano derecha, que completa la política combinada. No se dispone de datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de cualquier despliegue en producción.
- El repositorio contiene únicamente la mano izquierda; no es funcional para tareas bimanuales sin el repositorio de la mano derecha.
- El modelo se ha entrenado sin celdas held-out, por lo que no hay evidencia publicada de generalización fuera de las 21 celdas de entrenamiento.
- El tamaño del repositorio es de 0,0 GB, lo que puede indicar que los pesos no están incluidos; es necesario verificar la disponibilidad real de los archivos.
- No se informa de sesgos conocidos ni de riesgo de alucinación, pero al tratarse de un modelo VLA entrenado con demostraciones, sus salidas dependen de la distribución de esas demostraciones.
- No se dispone de información sobre idiomas soportados, longitudes de contexto ni parámetros totales, lo que impide estimar requisitos de hardware.
- Con 0 descargas y 0 likes, se trata de un artefacto sin validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_left_full
- Repositorio hermano (mano derecha): https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_right_full
