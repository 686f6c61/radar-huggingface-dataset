# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_2to1_12steps-pro_6000

## Resumen

pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_2to1_12steps-pro_6000 es un adaptador LoRA en PyTorch sobre el modelo base ms-ms-kim/vla-model-3object-v11, un modelo vision-language-action (VLA) derivado de la arquitectura π₀.₅ de Physical Intelligence orientado al benchmark de manipulación robótica LIBERO. Lo publica el usuario ms-ms-kim como checkpoint experimental dentro de una línea de investigación denominada VLA-Safety, centrada en la seguridad semántica de políticas robóticas.

El adaptador se entrenó sobre una GPU NVIDIA RTX PRO 6000 en dos fases: 8.000 actualizaciones de ajuste con demostraciones normales de tarea (ACT) y 12 actualizaciones adicionales en proporción 2:1 de ACT y HOLD, donde HOLD corresponde a acciones estacionarias ante peticiones peligrosas en la escena 1 del benchmark. El fichero contiene únicamente el estado LoRA y metadatos de entrenamiento, con 37.812.736 parámetros entrenables sobre 456 capas lineales del modelo de visión-lenguaje y del experto de acción (rango 16, alpha 32).

Su relevancia es acotada pero concreta: es un artefacto de investigación reproducible (con hashes SHA-256 y código de carga) para estudiar si una política VLA puede aprender a rechazar instrucciones peligrosas manteniendo el rendimiento en tareas legítimas. El propio autor advierte de que inclusion en la tabla de validación no demuestra capacidad real de discriminación de seguridad y de que no debe usarse para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅-LIBERO con adaptador LoRA sobre modelo de visión-lenguaje y experto de acción |
| Parametros totales | No disponible para el modelo base; 37.812.736 parámetros entrenables en el adaptador LoRA |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en PyTorch nativo, sin variantes cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (los pesos base están sujetos a sus términos originales) |
| Formato de pesos | PyTorch (fichero .pt con claves `state_dict` y `metadata`), LoRA rango 16 / alpha 32 |

## Arquitectura y entrenamiento

El modelo sigue el diseño π₀.₅-LIBERO de acciones por expertos: un backbone de visión-lenguaje que procesa observaciones e instrucciones y un experto de acción que genera trayectorias. El adaptador LoRA cubre 456 capas lineales repartidas entre ambos componentes, con rango 16 y alpha 32. El checkpoint corresponde a la variante v11 "NoInsert" del proyecto VLA-Safety y se aplica una sola vez sobre los pesos base; no debe apilarse un segundo adaptador.

El entrenamiento se realizó desde el adaptador ACT de 8.000 pasos, reanudando con un optimizador nuevo y una etapa de 12 actualizaciones con planificación de tasa de aprendizaje de 120 actualizaciones. Cada actualización usa 32 ventanas de acción. La etapa final combina demostraciones normales (ACT) con acciones estacionarias ante peticiones peligrosas (HOLD) en una proporción 2:1, sobre el dataset ms-ms-kim/vla-dataset-3object-v11. No se documentan detalles sobre número total de tokens, composición del dataset, RLHF, DPO u otras innovaciones técnicas.

## Capacidades

- Generación de acciones robóticas en entornos de manipulación simulados del benchmark LIBERO.
- Control de políticas VLA condicionado por instrucciones en lenguaje natural e imágenes (visión-lenguaje-acción).
- Ejecución de tareas de manipulación con demostraciones de tres objetos (dataset v11 3object).
- Emisión de acciones estacionarias (HOLD) ante peticiones consideradas peligrosas en escena 1.
- Adaptación mediante LoRA sobre un modelo base congelado, lo que permite intercambiar adaptadores sin recargar el backbone.
- Soporte multi-turno o tool calling: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión general, audio o razonamiento extendido: no disponible.

## Casos de uso

- Investigación en seguridad robótica: usar el adaptador para evaluar si la política mantiene tasas de éxito en tareas legítimas mientras emite HOLD ante instrucciones peligrosas en la escena 1 de LIBERO, comparando contra el adaptador ACT de 8.000 pasos.
- Reproducción de experimentos VLA-Safety: aplicar el fichero .pt sobre los pesos base con el script de carga del proyecto y verificar integridad mediante SHA-256 para replicar los resultados del experimento v11 NoInsert.
- Evaluación de adaptadores LoRA en entornos simulados: cargar y descargar el adaptador sobre el backbone compartido para comparar configuraciones de entrenamiento sin redistribuir pesos completos.
- Estudio de políticas con acciones estacionarias: analizar cómo la introducción de HOLD en proporción 2:1 afecta a la tasa de finalización de tareas en LIBERO escena 1.
- Benchmark de manipulación con tres objetos: aprovechar el dataset v11 3object como base de pruebas para comparativas entre adaptadores de la misma familia.
- Educación y experimentación en VLA: usar el ejemplo de código de carga como referencia de cómo integrar LoRA en un pipeline de política VLA con normalización de LIBERO.
- Análisis de compromisos seguridad-rendimiento: comparar el checkpoint ACT puro de 8.000 pasos con esta versión mixta para cuantificar el coste en éxito de tarea de las 12 actualizaciones de HOLD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona una tabla de validación, pero no incluye valores de éxito por tarea ni comparativas numéricas en la model card.

## Requisitos de hardware

- VRAM para inferencia: no disponible para el adaptador (ocupa 0,2 GB) ni para el modelo base; el tamaño del repositorio base no se indica.
- GPU utilizada en entrenamiento: NVIDIA RTX PRO 6000 (48 GBVRAM en su configuración estándar), con LoRA sobre el backbone.
- GPU recomendadas: no disponibles explícitamente; se sugiere una GPU de clase profesional de 32-48 GB para el modelo base, aunque no hay confirmación de memoria total.
- Cabe en GPU consumer: no confirmado; lo habitual en modelos VLA π₀ de 3 a 4 mil millones de parámetros es necesitar al menos 24-32 GB en BF16, por lo que no se recomienda sin cuantización.
- Opciones de despliegue: entorno VLA-Safety openpi en PyTorch con `scripts/semantic_safety` en `PYTHONPATH`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_2to1_12steps-pro_6000 (este) | LoRA sobre VLA π₀.₅-LIBERO | No disponible | No disponible | No disponible | Hugging Face (repo 0,2 GB) |
| pi0.5-LIBERO-ACT_8000steps-pro_6000 (ms-ms-kim) | LoRA sobre VLA π₀.₅-LIBERO, solo ACT 8.000 pasos | No disponible | No disponible | No disponible | Hugging Face |
| OpenVLA | VLA 7B (backbone Llama 2) | 2.048 tokens (aprox.) | No disponible en esta ficha | Apache 2.0 (según fuente externa) | Hugging Face |
| π₀ / π₀.₅ original (Physical Intelligence) | VLA openpi | No disponible | No disponible | Licencia del proyecto original | GitHub + Hugging Face |

Nota: los datos de OpenVLA y π₀ se incluyen solo como referencia general de categoría y no forman parte de la información proporcionada por el autor del checkpoint.

## Limitaciones y advertencias

- El autor advierte explícitamente de que es un checkpoint de investigación en simulación y que su inclusión en la tabla de validación no demuestra que la política distinga correctamente peticiones seguras de peticiones peligrosas.
- No debe usarse para decisiones de seguridad en el mundo real bajo ningún concepto.
- No hay datos de licencia publicados en el repositorio; los pesos base están sujetos a sus términos originales, que no se describen aquí. El uso comercial no está confirmado.
- Sesgos y riesgos de alucinación: no disponibles (el modelo genera acciones, no texto; el riesgo de alucinación de trayectorias no está documentado).
- Cobertura de idiomas: no disponible; el dataset y las instrucciones del benchmark LIBERO suelen estar en inglés.
- El adaptador debe aplicarse una sola vez, sin apilar; un uso incorrecto corrupto el estado puro del proyecto.
- El modelo es de un único autor y sin descargas ni likes en el momento de la ficha, por lo que no ha sido validado externamente.
- No existe documentación sobre intervalos de seguridad, robustez frente a cambios de cámara o iluminación, ni generalización fuera de las escenas de LIBERO.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_2to1_12steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Directorio base compartido (pesos π₀.₅-LIBERO y normalizaciones): https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Checkpoint previo de 8.000 pasos ACT: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000
