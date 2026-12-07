# mardex11/wam-pick-pnp-hammer-cotrain-30k-800k

## Resumen

wam-pick-pnp-hammer-cotrain-30k-800k es un modelo world-action (WAM) de 0,8 mil millones de parametros desarrollado por el usuario mardex11, orientado a robótica manipulativa. El modelo forma parte del ecosistema SimToolReal (repositorio purdue-mars/SimToolReal-mars) y se ha entrenado sobre un conjunto de co-tratamiento de 30 000 episodios procedentes de tres tareas: pick, pick-and-place (pnp) y martilleo (hammer). El objetivo es aprender una representación conjunta de dinámica del mundo y acciones motoras para controlar un brazo UR5 equipado con una mano diestra Tesollo DG5F.

El modelo se distribuye como una colección de checkpoints intermedios (desde el paso 610 000 hasta el 800 000) publicados durante el entrenamiento, con pesos únicamente y sin estado del optimizador. La entrada combina estado articular de 26 dimensiones, acciones de 26 dimensiones, imágenes de dos cámaras (head_front y wrist_right) y una instrucción en lenguaje natural por episodio, a 20 Hz y con chunks de 16 pasos.

Su relevancia radica en que ejemplifica la tendencia de modelos fundacionales para robótica que integran predicción del mundo y política de acción en un solo transformer, entrenados con datos simulados a gran escala. Al estar publicado abiertamente en Hugging Face con 506 descargas, sirve como referencia reproducible para investigadores que trabajan en manipulación con herramientas y co-entrenamiento multi-tarea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | World-action model (WAM) basado en transformer, integrado en SimToolReal |
| Parámetros totales | 0,8 mil millones (800 M) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (chunks de 16 pasos de acción a 20 Hz) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 64,1 GB con checkpoints por paso) |

## Arquitectura y entrenamiento

La arquitectura es un world-action model (WAM) de 0,8 B de parámetros, es decir, un transformer que aprende simultáneamente la dinámica del entorno y la política de acción. La implementación de referencia se encuentra en el directorio `wam/` del repositorio purdue-mars/SimToolReal-mars. El modelo consume estado articular de 26 dimensiones (UR5 + mano Tesollo DG5F derecha), acciones de 26 dimensiones, observaciones visuales de dos cámaras (head_front y wrist_right) y una instrucción textual específica por episodio. La frecuencia de control es de 20 Hz y la predicción se realiza en chunks de 16 pasos.

El entrenamiento se realizó sobre 30 000 episodios de co-tratamiento que combinan tres conjuntos de datos: simtoolreal-pick-lmh-10k, simtoolreal-pnp-lmh-10k y simtoolreal-hammer-lmh-10k. Los episodios de validación (5 % por chunk) se excluyeron también de los datos de las líneas base VLA, de modo que todos los modelos comparados entrenan sobre los mismos episodios. El modelo se publicó durante el entrenamiento mediante `vast_vla/hf_push.py`, y el código asociado está en la rama `data-vla-pick-isaac-render` del directorio `vast_vla/`. No se especifica en la información disponible el número total de tokens, la composición exacta del dataset más allá de los tres conjuntos citados, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Control robótico manipulativo: genera acciones articulares de 26 dimensiones para un brazo UR5 con mano Tesollo DG5F derecha.
- Predicción de dinámica del mundo (world model): aprende la evolución del entorno junto con la política de acción.
- Co-entrenamiento multi-tarea: pick, pick-and-place y martilleo en un único modelo.
- Condicionamiento por instrucción en lenguaje natural: cada episodio incluye su propia instrucción textual.
- Entrada multimodal: dos cámaras (head_front y wrist_right) más estado articular.
- Predicción en chunks de 16 pasos a 20 Hz, adecuada para control en tiempo real.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en el sentido de LLM; el modelo es una política robótica.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión general, audio): no disponible; la visión se limita a las cámaras del robot.

## Casos de uso

- Manipulación con herramientas en simulación: el modelo puede ejecutar tareas de martilleo sobre un yunque virtual, aprovechando el co-entrenamiento con pick y pick-and-place para generalizar el agarre y la orientación de la herramienta.
- Pick-and-place industrial simulado: integrado en un pipeline de Isaac Sim, permite evaluar políticas de recogida y colocación de piezas con la mano DG5F antes de transferir a hardware real.
- Investigación en world models para robótica: al predecir la dinámica del entorno junto con la acción, sirve para estudiar planificación basada en modelo y evaluación de rollouts imaginados.
- Benchmark de políticas VLA: al compartir episodios de validación con las líneas base VLA, se usa como referencia para comparar arquitecturas world-action frente a vision-language-action en las mismas tareas.
- Co-entrenamiento multi-tarea: útil para estudiar cómo el entrenamiento conjunto de tres tareas afecta a la transferencia y al olvido catastrófico en políticas robóticas.
- Generación de datos sintéticos de demostración: los rollouts del modelo en simulación pueden emplearse para aumentar datasets de manipulación con herramientas.
- Desarrollo de controladores a 20 Hz: la predicción en chunks de 16 pasos facilita el despliegue en bucles de control de baja latencia en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 0,8 B de parámetros, la inferencia en precisión completa requeriría del orden de 3-4 GB solo para pesos, pero no se confirma en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por tamaño (0,8 B) es plausible en GPUs consumer, pero no se confirma.
- Opciones de despliegue: no disponible; el código de referencia está en el repositorio SimToolReal-mars (directorio `wam/`), no se citan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el control opera a 20 Hz con chunks de 16 pasos, pero no se publican cifras de latencia.
- Tamaño del repo: 64,1 GB, dominado por los 20 checkpoints publicados (pasos 610 000 a 800 000).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wam-pick-pnp-hammer-cotrain-30k-800k | 0,8 B | no disponible | World-action robótico (pick, pnp, hammer) | no disponible | Hugging Face |
| Líneas base VLA de SimToolReal | no disponible | no disponible | Vision-language-action sobre los mismos episodios | no disponible | Repositorio SimToolReal-mars |
| Alternativas WAM de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos numéricos de rendimiento para establecer una comparación cuantitativa con las líneas base VLA ni con otros world-action models.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse solo en simulación con un robot y una mano concretos, el modelo está sesgado hacia esa morfología y esas tareas.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero el world model puede generar predicciones de dinámica poco realistas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no se especifica el idioma de las instrucciones ni la longitud máxima; el control está fijado a chunks de 16 pasos y 20 Hz.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- Caveat para producción: son checkpoints intermedios publicados durante el entrenamiento, sin estado del optimizador; no se garantiza que sean los mejores pesos.
- Especificidad de hardware: entrenado para UR5 + Tesollo DG5F derecha con cámaras head_front y wrist_right; no es directamente transferible a otras morfologías sin reentrenamiento.
- Dependencia de simulación: no se documenta validación en hardware real.
- El repositorio de 64,1 GB contiene 20 checkpoints, lo que complica el almacenamiento y la selección del mejor paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mardex11/wam-pick-pnp-hammer-cotrain-30k-800k
- Dataset pick: https://huggingface.co/datasets/mardex11/simtoolreal-pick-lmh-10k
- Dataset pnp: https://huggingface.co/datasets/mardex11/simtoolreal-pnp-lmh-10k
- Dataset hammer: https://huggingface.co/datasets/mardex11/simtoolreal-hammer-lmh-10k
- Repositorio SimToolReal-mars (directorio `wam/` y `vast_vla/`): no se proporciona URL directa en la información disponible.
