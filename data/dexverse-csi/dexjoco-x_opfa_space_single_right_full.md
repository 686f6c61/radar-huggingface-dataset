# Dexverse-CSI/DexJoCo-X_OPFA_space_single_right_full

## Resumen

DexJoCo-X_OPFA_space_single_right_full es una política robótica entrenada por Dexverse-CSI para manipulación diestra con una sola mano derecha sobre tareas del benchmark DexJoCo-X. El modelo aprende un espacio latente compartido entre distintas morfologías de mano (cross-embodiment) llamado OPFA: un espacio latente de 1024 dimensiones reducido a sus 32 coordenadas principales mediante PCA, sobre el que se expresan las acciones de la política.

El repositorio es un checkpoint de 0,1 GB destinado a ser consumido en un entorno de evaluación compatible con DexJoCo-X; no es un modelo de lenguaje ni un generador de texto, sino un artefacto de robótica con pipeline declarado `robotics`. Su relevancia está en mostrar el patrón de diseño de políticas cross-embodiment: una única política que controla manos diestras de distintas morfologías operando en el mismo espacio latente.

La información disponible es deliberadamente mínima (la model card solo declara la mano objetivo, el benchmark, el espacio de acción y el número de celdas de entrenamiento), por lo que gran parte de las especificaciones y de las métricas figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de manipulación robótica con espacio latente compartido tipo OPFA (no se detalla la arquitectura de red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamaño del repo: 0,1 GB) |

Detalles adicionales declarados por el autor:

| Parametro | Valor |
|---|---|
| Mano controlada | derecha (single right) |
| Benchmark | DexJoCo-X, tareas de un solo brazo y una sola mano |
| Espacio de acción | espacio latente de mano OPFA (1024-D), proyectado a sus 32 coordenadas principales |
| Celdas de entrenamiento | 21 |
| Celdas held-out | ninguna (no se reservaron celdas fuera del entrenamiento) |
| Ajustes de entrenamiento | archivo `settings.json` en el repositorio |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de red más allá de identificar el espacio de acción: la política opera en un espacio latente de mano de 1024 dimensiones (OPFA), proyectado a sus 32 componentes principales. El modelo está especializado en la mano derecha, trabaja sobre tareas de un solo brazo de DexJoCo-X y se ha entrenado con las 21 celdas disponibles, sin reservar ninguna celda para validación.

Esto implica dos cosas importantes para la evaluación. Por un lado, el espacio latente compartido permite en principio trasladar la política entre morfologías de mano, que es el objetivo del planteamiento cross-embodiment. Por otro, la ausencia de celdas held-out es una advertencia explícita: cualquier resultado que se obtenga en esas 21 celdas es una métrica de entrenamiento, no una medida de generalización. Los hiperparámetros y el procedimiento de entrenamiento están en `settings.json`, que no se ha incluido en la información proporcionada, por lo que se desconoce el número de pasos, el tipo de aprendizaje (imitation learning, RL u otro), el dataset de origen y si hubo fase offline/online.

## Capacidades

- Generación de acciones de manipulación diestra para una mano derecha en tareas de un solo brazo del benchmark DexJoCo-X.
- Control en un espacio latente compartido entre morfologías (OPFA, 1024-D) restringido a 32 coordenadas principales, lo que reduce la dimensionalidad de la acción frente al control articular directo.
- Generalización cross-embodiment declarada como objetivo del diseño, aunque no verificable con los datos disponibles.
- Ajuste por tarea mediante las configuraciones de `settings.json` del repositorio.
- No dispone de generación de texto, razonamiento lingüístico, visión, audio, tool calling ni capacidades multilingües: es un artefacto de control robótico.

## Casos de uso

- Evaluación comparativa de políticas en DexJoCo-X: cargar el checkpoint como referencia de rendimiento en tareas de manipulador derecho y compararlo con políticas propias bajo el mismo protocolo del benchmark.
- Transferencia entre morfologías de mano: usar las 32 coordenadas principales del espacio OPFA como interfaz de acción para probar la misma política sobre manos diestras diferentes sin reentrenar el mapeo de acciones.
- Reentrenamiento y destilación: aprovechar el checkpoint como inicialización para políticas depositadas en el espacio latente, añadiendo celdas de entrenamiento nuevas o separando un conjunto de validación.
- Reproducción de experimentos académicos: el repositorio publica la configuración en `settings.json`, lo que facilita replicar el setup de las 21 celdas y auditar la metodología.
- Línea base para ablaciones dimensionales: comparar el rendimiento con 32 coordenadas frente a alternativas de más o menos componentes del espacio OPFA para medir el compromiso entre expresividad y velocidad de aprendizaje.
- Integración en simuladores de manipulación diestra: cargar la política en pipelines de simulación de DexJoCo-X para generar trayectorias de referencia que sirvan como datos para entrenamiento posterior o para análisis de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara 21 celdas de entrenamiento y ninguna celda held-out; no aporta tasas de éxito, curvas de recompensa ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere que la política cabe en memoria de cualquier GPU de consumo moderna, aunque no se especifica el computo de red.
- GPU recomendadas: no disponibles.
- Cabida en GPU de consumo: probablemente sí por tamaño de checkpoint, pero no confirmado por el autor.
- Opciones de despliegue: no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; el despliegue pasa por el entorno de simulación/ejecución de DexJoCo-X.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Mano | Benchmark | Espacio de acción | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DexJoCo-X_OPFA_space_single_right_full | derecha | DexJoCo-X, un solo brazo | OPFA 1024-D, 32 coord. principales | 21 celdas, sin held-out | no disponible | Hugging Face (Dexverse-CSI) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de celdas held-out: no existe evidencia publicada de generalización; cualquier rendimiento reportado sobre las 21 celdas de entrenamiento estará sesgado al alza.
- Sesgo de morfología: la política solo está entrenada para la mano derecha y tareas de un solo brazo; no se declara cobertura de mano izquierda, bimanual ni de múltiples morfologías verificadas empíricamente.
- Licencia no disponible: no puede asumirse permiso de uso comercial, ni redistribución, ni condiciones de atribución; es un bloqueo potencial para producción.
- Reproducibilidad limitada: la configuración se remite a `settings.json`, que no acompaña la información disponible; sin él no se pueden reconstruir los hiperparámetros de entrenamiento.
- Alcance exclusivamente robótico: no es un modelo de lenguaje ni puede usarse para generación de texto, código, atención al cliente ni tareas de NLP.
- Riesgo de alucinación: no aplica en el sentido lingüístico; el riesgo equivalente es el fallo silencioso de la política fuera de la distribución de las tareas de DexJoCo-X.
- Tamaño de muestra pequeño (21 celdas) y un único checkpoint público reciente (creado el 23 de diciembre de 2026, actualizado el 28 de diciembre de 2026) con cero descargas, lo que reduce la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_OPFA_space_single_right_full
