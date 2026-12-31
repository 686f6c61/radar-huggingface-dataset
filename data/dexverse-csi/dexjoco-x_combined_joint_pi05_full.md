# Dexverse-CSI/DexJoCo-X_combined_Joint_pi05_full

## Resumen

DexJoCo-X_combined_Joint_pi05_full es una política de robótica entrenada por Dexverse-CSI que unifica en un único checkpoint tareas de manipulación diestra con un brazo y con dos brazos. Se construye sobre pi0.5, una arquitectura de visión-lenguaje-acción orientada a robótica, y se entrenó de forma conjunta en 42 celdas (tarea, mano) durante 30.000 pasos, abarcando espacios de mano en joint space.

El modelo resuelve el problema de la generalización cross-embodiment en manipuladores: en lugar de mantener una política distinta por configuración de mano y tarea, expone una única política que cubre 21 celdas de manipulador simple y 21 celdas bimanuales. Según la model card, los resultados son de 570/1050 (54,3%) en tareas de un brazo y 276/1050 (26,3%) en bimanual, con 50 episodios por celda.

Es relevante porque el checkpoint se publica en formato LeRobot (`pretrained_model`) con métricas por celda en `eval/metrics.json` y documentación de convenciones (`CONVENTION.md`), lo que facilita evaluar reproducibilidad y el desempeño real antes de integrar la política en pipelines de robótica. El repo ocupa 14,5 GB y los metadatos del Hub indican 3.616.757.520 parámetros en los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | política robótica tipo visión-lenguaje-acción sobre pi0.5 (detalles internos no disponibles) |
| Parámetros totales | 3.616.757.520 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (modelo de robótica, no de chat) |
| Licencia | no disponible |
| Formato de pesos | safetensors; checkpoint LeRobot `pretrained_model` |
| Espacio de acción | joint space, sin espacio de mano explícito |
| Cobertura | 42 celdas (tarea, mano): 21 de un brazo y 21 bimanuales |
| Pasos de entrenamiento | 30.000 |
| Pipeline del Hub | robotics |
| Tamaño del repo | 14,5 GB |

## Arquitectura y entrenamiento

La model card indica que el modelo se construye sobre pi0.5 y que corresponde a la variante "Joint" de la tabla principal Cross-Dex de DexJoCo-X. Se describe como una política única que cubre tareas de DexJoCo-X de un brazo y bimanuales, con un espacio de mano "none (joint space)", es decir, control directo en espacio de articulaciones. No se detalla la arquitectura interna, el número de capas, el tipo de atención ni la tokenización multimodal.

El entrenamiento cubrió las 42 celdas (tarea, mano) de forma conjunta durante 30.000 pasos. No se proporcionan datos sobre número de tokens, composición del dataset, procesos de RLHF/DPO o técnicas de decodificación especulativa. La evaluación reportada usa 50 episodios por celda, con resultados desagregados por célula en `eval/metrics.json`.

## Capacidades

- Manipulación diestra de un brazo en 21 celdas (tarea, mano) del benchmark DexJoCo-X.
- Manipulación bimanual en 21 celdas del mismo benchmark.
- Política única cross-embodiment: la misma checkpointea tareas y configuraciones de mano tanto para un brazo como para bimanual.
- Control en joint space, con convenciones documentadas en `CONVENTION.md`.
- Compatible con el formato de checkpoint LeRobot (`pretrained_model`).
- No se documentan capacidades de razonamiento textual, generación de código, matemáticas, visión generalista, tool calling ni agentes multi-paso; el modelo es una política de control robótico.
- No se documentan capacidades de modo thinking ni etiquetas think.

## Casos de uso

- Evaluación de políticas cross-embodiment en investigación: usar el checkpoint para reproducir la tabla Cross-Dex de DexJoCo-X (21 celdas de un brazo y 21 bimanual, 50 episodios por celda) y comparar variantes de la familia pi0.5.
- Benchmarking de manipulación diestra con un brazo: ejecutar las 21 celdas de un brazo en simulador y analizar métricas por tarea con `eval/metrics.json`.
- Benchmarking bimanual: ejecutar las 21 celdas bimanuales para medir la degradación respecto a la variante de un brazo (54,3% frente a 26,3% en los resultados publicados).
- Integración en pipelinas LeRobot: cargar el checkpoint como `pretrained_model` y conectar la política a un entorno de control compatible con las convenciones de `CONVENTION.md`.
- Estudio de espacio de acción en joint space: analizar cómo una política sin espacio de mano explícito se comporta en tareas de destreza, sirviendo como línea base frente a modelos con acción en espacio de mano.
- Generación de datos de política para destilación o ajuste fino: partir de los pesos publicados para entrenar políticas especializadas en celdas concretas y medir ganancias respecto al modelo conjunto.

## Benchmarks y rendimiento

| Categoría | Resultado | Episodios |
|---|---|---|
| Un brazo (21 celdas) | 570/1050 (54,3%) | 50 por celda |
| Bimanual (21 celdas) | 276/1050 (26,3%) | 50 por celda |

No se han publicado comparativas con otros modelos en la información disponible. Las métricas por celda completas están en `eval/metrics.json` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 3,62 mil millones de parámetros, en precisión completa (fp32) los pesos ocupan del orden de 14,5 GB, coincidiendo con el tamaño del repo; en bf16/fp16 serían aproximadamente 7,2 GB, y en 8 bits alrededor de 3,6 GB (estimaciones a partir del recuento de parámetros, no publicadas por el autor).
- GPU recomendadas: no disponibles. Para inferencia en bf16, una GPU con 16 GB de VRAM o más sería suficiente en términos de pesos, pero el autor no especifica requisitos.
- Cabe en GPU de consumo: no confirmado; con pesos en bf16 (~7,2 GB) más overhead de inferencia y observaciones, sería viable en GPUs con 16-24 GB de VRAM, pero no hay datos oficiales.
- Opciones de despliegue: checkpoint LeRobot (`pretrained_model`), consumible con la librería LeRobot. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Cobertura | Resultado publicado | Licencia |
|---|---|---|---|---|
| DexJoCo-X_combined_Joint_pi05_full | 3,62 B | 42 celdas (21 un brazo + 21 bimanual) | 54,3% un brazo; 26,3% bimanual | no disponible |
| Otras variantes DexJoCo-X Cross-Dex | no disponible | no disponible | no disponible | no disponible |
| pi0.5 base | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de otras variantes Cross-Dex ni de características cuantitativas de pi0.5 para una comparación completa.

## Limitaciones y advertencias

- La licencia no está publicada en los metadatos del Hub; no es posible confirmar el uso comercial sin consultar al autor.
- Los idiomas no aplican (política robótica), pero no hay información adicional sobre restricciones de uso.
- El rendimiento bimanual es bajo (26,3% frente a 54,3% unimanual), lo que limita su uso directo en despliegues bimanuales sin ajuste fino adicional.
- La evaluación se realizó con 50 episodios por celda; no se documenta variabilidad ni intervalos de confianza.
- El modelo opera en joint space sin espacio de mano explícito, por lo que requiere coincidencia exacta de la cinemática entre robot de entrenamiento y robot de despliegue.
- No hay información sobre sesgos de dataset, alucinación en señales visuales o requisitos de seguridad física en entornos reales.
- La documentación de prep.
- No se documentan procesos de cuantización, por lo que la inferencia en GPUs limitadas requiere conversión propia.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_combined_Joint_pi05_full
- Repositorio de archivos: dentro del mismo Hub, incluyendo `settings.json`, `CONVENTION.md` y `eval/metrics.json`.
- Paper, blog, demo y repositorios adicionales: no disponibles en la información proporcionada.
