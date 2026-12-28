# DAVIAN-Robotics/PointmapVLA-Longer-Pretrained

## Resumen

PointmapVLA-Longer-Pretrained es el punto de control preentrenado de la familia PointmapVLA de DAVIAN-Robotics, un modelo de visión-lenguaje-acción (VLA) para robótica que combina el backbone Qwen3.5-4B con un codificador de pointmaps métricos y un experto de acciones basado en flow matching. Resuelve el problema de generar planes de acción con conciencia tridimensional: además de RGB e instrucción en lenguaje natural, consume nubes de puntos XYZ en el marco base del robot derivadas de profundidad y parámetros de cámara.

Con 6,08 B de parámetros en bf16, esta versión extiende la etapa 2 de preentrenamiento de 50.000 a 150.000 pasos sobre 76,3 millones de fotogramas robóticos enriquecidos con pointmaps y 10,7 millones de muestras de VQA espacial 3D. Es relevante porque demuestra que el preentrenamiento prolongado con flow matching mejora la inicialización para tareas de manipulación, y se publica bajo licencia MIT con el código de ajuste fino en un repositorio abierto.

No obstante, no es un modelo listo para producción: incluye cabezas de acción y estado genéricas (32-D y 17-D) pensadas como convención de preentrenamiento y debe ajustarse a la morfología y el espacio de acciones del robot objetivo antes de su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje-acción: backbone Qwen3.5-4B + codificador de pointmap (copia del vision tower) + DiT de 32 capas con layer-wise flow matching |
| Parametros totales | 6,08 B (bf16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (el backbone Qwen3.5-4B es multilingüe, pero no se documenta el conjunto de idiomas soportados) |
| Licencia | MIT para código y pesos de esta release; pesos derivados de Qwen3.5-4B, bajo Apache 2.0 (ver NOTICE) |
| Formato de pesos | safetensors (3 shards, ~11 GB en total, bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y le añade dos componentes. Primero, un codificador de pointmap que replica el vision tower original y consume pointmaps XYZ métricos en el marco base del robot (construidos a partir de profundidad, intrínsecos, extrínsecos cámara-mundo y pose base); sus características se suman patch a patch a los tokens RGB. Segundo, un experto de acciones DiT de 32 capas con flow matching por capas: lee los estados ocultos del backbone en cada capa mediante proyecciones por capa y predice un bloque de acciones normalizadas con 4 pasos de Euler en inferencia.

El preentrenamiento consta de dos etapas con batch global de 368. La etapa 1 (50.000 pasos) entrena con predicción del siguiente token sobre los datos de VQA y predicción de acciones discreta (tokenizada) sobre los datos robóticos. La etapa 2 (150.000 pasos en esta versión) aplica flow matching con el experto DiT, coentrenado con los datos de VQA. Los datos de preentrenamiento y el código de entrenamiento no forman parte de esta publicación.

## Capacidades

- Generación de planes de acción robóticos de múltiples pasos (chunk de acciones normalizadas) condicionada a instrucción en lenguaje natural, estado propioceptivo y observaciones visuales.
- Comprensión espacial 3D mediante pointmaps métricos en el marco base del robot, sumados a los tokens RGB en el vision tower.
- Razonamiento visual-lenguaje heredado del backbone Qwen3.5-4B (percepción de escena, seguimiento de instrucciones).
- Respuesta a datos de VQA espacial 3D, gracias al coentrenamiento en la etapa 2.
- Cabezas genéricas de acción (32-D con 17 dimensiones reales: posición del efector final 3, rotación 6-D como las dos primeras filas de la matriz de rotación, gripper 1, articulaciones 7, más relleno) y de estado (17-D), que el ajuste fino remapea.
- Reutilización de los tensores compartidos (posición del efector final, rotación r6, gripper) al remapear las cabezas a un nuevo espacio de acción.
- No incluye de forma documentada tool calling, funcionamiento como agente conversacional ni capacidades de audio.

## Casos de uso

- Inicialización para ajuste fino en un robot concreto: cargar el punto de control como `trainer.pretrained_checkpoint` en una configuración de entrenamiento para aprovechar los 150.000 pasos de la etapa 2 antes de adaptar el robot objetivo.
- Manipulación en simulación (benchmarks LIBERO y Robocasa kitchen): los scripts del repositorio permiten ajustar el modelo sobre suites simuladas y usar el harness de evaluación incluido.
- Investigación en modelos VLA con conocimiento 3D: comparar el efecto de prolongar la etapa 2 con flow matching frente al modelo de 50.000 pasos sobre LIBERO-Plus.
- Ablaciones de receta de preentrenamiento: al conservar los mismos datos, batch, pérdidas y tasas de aprendizaje, permite aislar el efecto de los pasos adicionales en la etapa 2.
- Desarrollo de nuevos codificadores o expertos de acción: las claves por grupo (`pointmap_encoder.*`, `action_model.*`, `project_layers.*`) facilitan sustituir componentes manteniendo el backbone congelado.
- Transferencia entre morfologías: el remapeo automático de las cuatro tensores de la cabeza de acción (copiando las ranuras compartidas e inicializando el resto) permite reutilizar el modelo en robots con espacios de acción distintos.
- Evaluación de mejores prácticas de normalización de acciones: `dataset_statistics.json` documenta las estadísticas de preentrenamiento de acción y estado para orientar el desnormalizado en el ajuste fino.

## Benchmarks y rendimiento

Este punto de control no se evalúa directamente. Los resultados publicados corresponden al ajuste fino derivado de él, junto al mismo ajuste fino del modelo de 50.000 pasos:

| Ajuste fino | Pasos etapa 2 | LIBERO (4 suites) | LIBERO-Plus |
|---|---|---|---|
| PointmapVLA-Longer-LIBERO | 150.000 | 99,2 ± 0,1 | 91,0 ± 0,3 |
| PointmapVLA-LIBERO | 50.000 | 99,0 ± 0,1 | 92,4 ± 0,3 |

No se han publicado resultados de benchmarks del propio punto de control base, ni de tareas de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Inferencia: no disponible como política desplegable; requiere ajuste fino previo. Con 6,08 B de parámetros en bf16, el repo ocupa ~11 GB y el modelo necesita en torno a 12-16 GB de VRAM para cargarse en bf16, más el overhead de activaciones y del codificador de pointmap (estimación no confirmada por el autor).
- Ajuste fino: cuatro GPU como mínimo según la documentación del repositorio (`docs/training.md`); el autor no especifica modelos concretos.
- GPU recomendadas: no disponible; por el tamaño y la ventana de entrenamiento, se esperan GPU de clase数据中心 (A100/H100) aunque no está documentado.
- Opciones de despliegue: biblioteca `pointmapvla` con `PointmapVLA.from_pretrained`; no se documentan vLLM, llama.cpp, Ollama, TGI ni otros servidores.
- Latencia y throughput: no disponibles. En inferencia el experto DiT ejecuta 4 pasos de Euler.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (LIBERO) | Licencia | Estado |
|---|---|---|---|---|---|
| PointmapVLA-Longer-Pretrained | 6,08 B | no disponible | 99,2 ± 0,1 (tras ajuste fino) | MIT | Preentrenado, requiere ajuste fino |
| PointmapVLA-Pretrained | no disponible (misma arquitectura) | no disponible | 99,0 ± 0,1 (tras ajuste fino) | MIT | Preentrenado; etapa 2 de 50.000 pasos |
| PointmapVLA-Longer-LIBERO | no disponible | no disponible | 99,2 ± 0,1 | MIT | Punto de control ajustado a LIBERO |
| PointmapVLA-LIBERO | no disponible | no disponible | 99,0 ± 0,1 | MIT | Punto de control ajustado a LIBERO |

No se han proporcionado otros modelos comparables de otros autores en la información disponible.

## Limitaciones y advertencias

- No es ejecutable tal cual: las cabezas genéricas de 32-D y 17-D no corresponden a ningún robot concreto; debe ajustarse antes de usarse.
- No es una política servible: el servidor de evaluación necesita el registro del conjunto de datos de ajuste fino para desnormalizar las acciones, y las morfologías de preentrenamiento (`interndata_m1`, `droid`) no están publicadas.
- Requiere profundidad: sin mapa de profundidad no hay pointmap, y el modelo se entrenó con pointmaps presentes; la falta de profundidad degrada o invalida la entrada esperada.
- No validado en robots físicos en esta release; las acciones se predicen en espacio normalizado y deben desnormalizarse con estadísticas del conjunto de ajuste fino.
- Los ajustes finos publicados apuntan solo a benchmarks de simulación (LIBERO, LIBERO-Plus, Robocasa), no a despliegue real.
- El backbone Qwen3.5-4B introduce los sesgos y riesgos de alucinación del modelo base de lenguaje y visión; no hay evaluación específica de sesgos en esta release.
- La longitud de contexto y las herramientas de evaluación del backbone no están documentadas en la ficha; conviene revisar la model card de Qwen3.5-4B.
- Los datos de preentrenamiento y el código de entrenamiento no se publican, lo que limita la reproducibilidad completa.
- Restricciones de licencia: los pesos se distribuyen bajo MIT, pero los derivados de Qwen3.5-4B están bajo Apache 2.0; es necesario revisar el archivo NOTICE del repositorio.

## Enlaces

- Página de Hugging Face: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Longer-Pretrained
- PointmapVLA-Pretrained: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Pretrained
- PointmapVLA-Longer-LIBERO: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Longer-LIBERO
- PointmapVLA-LIBERO: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-LIBERO
- Repositorio de código (recetas de ajuste fino, harness de evaluación): https://github.com/DAVIAN-Robotics/PointmapVLA
