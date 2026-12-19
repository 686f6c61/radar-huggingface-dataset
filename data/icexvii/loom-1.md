# IceXVII/Loom-1

## Resumen

Loom-1 es un checkpoint de investigación temprano publicado por el usuario IceXVII en Hugging Face, que implementa la arquitectura Vortex, un diseño recurrente orientado al aprendizaje continuo (*continual learning*) y al entrenamiento en tiempo de inferencia (*test-time training*). El modelo está pensado para almacenar y recuperar información a lo largo de los turnos de una conversación en chino mediante pesos rápidos (*fast weights*) que se actualizan durante la inferencia a partir del error de predicción, con un paso opcional de consolidación hacia memoria más lenta.

El checkpoint tiene 162.721.330 parámetros según la model card (166.915.629 según los metadatos del Hub) y fue entrenado en 3 × NVIDIA GeForce RTX 5090. El propio autor advierte de que los pesos están infraentrenados y que la calidad de generación es limitada: se publica principalmente para verificar la arquitectura Vortex, la dinámica de los pesos rápidos y el pipeline de inferencia. La relevancia actual reside en su propuesta arquitectónica (tres escalas temporales de cambio, memoria asociativa online con geometría inversa de Gram) más que en su rendimiento como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vortex (recurrente con núcleo de bloques reutilizados, memoria rápida asociativa y encoder/decoder) |
| Parametros totales | 162.721.330 (model card); 166.915.629 (metadatos del Hub) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (el diseño es recurrente por ticks, sin ventana de contexto declarada) |
| Tipos de cuantizacion | No disponible (checkpoint en FP32) |
| Idiomas soportados | Chino (zh) |
| Licencia | research-use-only (licencia "other", enlace a LICENSE.md) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

Vortex separa tres tipos de cambio según su frecuencia y persistencia. En la escala más rápida está el foco activo H (16 slots de anchura 1.024), actualizado en cada tick y restaurable a un estado de reposo aprendido. En la escala intermedia está la memoria online M (cuatro matrices de 1.024 × 1.024 por stream), con escrituras guiadas por error que sobreviven a un reinicio del foco; cada stream mantiene además una matriz inversa de Gram escalada A y una instantánea de referencia fija. En la escala lenta están los parámetros θ, que solo se modifican mediante consolidación explícita durante la inferencia sobre la copia de sesión de la memoria lenta W.

El núcleo recurrente consta de 8 bloques con parámetros propios reutilizados en cada tick, 16 cabezas de atención, inhibición global y una capa feed-forward de anchura 4.096. El encoder y el decoder tienen 4 capas cada uno con anchura 512, y el vocabulario es de 16.384 entradas con embeddings atados y *fallback* de bytes UTF-8. La escritura en memoria usa una actualización de tipo Sherman-Morrison con resolución de Cholesky (A⁺ = A − A Kᵀ(εI + K A Kᵀ)⁻¹ K A), umbral de novedad de 0,08 y ganancia efectiva acotada; con ganancia 0,5 el residuo de predicción se reduce a la mitad en una sola escritura.

Los datasets declarados son jingyaogong/minimind_dataset, BelleGroup/train_0.5M_CN y RobinChen2001/TinyStories-Zh-2M. No se indica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en chino con un vocabulario de 16.384 entradas y fallback de bytes UTF-8.
- Memoria asociativa online entre turnos de conversación: cada stream mantiene sus propios pesos rápidos, actualizados por error de predicción durante la inferencia.
- Consolidación opcional de actualizaciones seleccionadas hacia memoria lenta (copia de sesión de W).
- Recuperación ponderada por familiaridad: la contribución de la memoria rápida se atenúa cuando la clave consultada es poco familiar.
- Razonamiento multi-paso dentro de una sesión mediante ticks recurrentes sin nueva entrada.
- Tool calling / function calling: no disponible.
- Capacidades de agente: no documentadas; el diseño soporta estado persistente por stream, pero no se declara soporte de agentes.
- Capacidades multilingües: solo chino declarado.
- Modo de razonamiento explícito, visión o audio: no disponible.

## Casos de uso

- Investigación en aprendizaje continuo: el modelo sirve como banco de pruebas para estudiar cómo la memoria rápida asociativa y la consolidación hacia parámetros lentos afectan a la retención de información entre turnos, gracias a la separación explícita de las tres escalas temporales.
- Experimentos de test-time training: permite medir en un entorno controlado cómo las escrituras guiadas por error (con umbral de novedad y ganancia acotada) modifican la predicción sin reentrenar los parámetros lentos.
- Evaluación de arquitecturas recurrentes con estado: los 8 bloques reutilizados por tick y el foco de 16 slots permiten estudiar el coste de cómputo por tick frente a transformers de contexto fijo.
- Prototipado de diálogo en chino con memoria de sesión: cada stream parte de un estado de reposo normalizado con pesos rápidos a cero y acumula asociaciones a lo largo de la conversación, útil para validar el pipeline de inferencia descrito en INFERENCE.md.
- Estudio de interferencia en memoria asociativa: la matriz inversa de Gram y el umbral de admisión (0,08) permiten analizar cómo se reduce la interferencia entre direcciones de clave frecuentes.
- Reproducción de la dinámica de pesos rápidos: el checkpoint en FP32 y la fórmula de actualización publicada permiten verificar numéricamente que k dᵀ = 1 y que el residuo se escala por (1 − β̂) tras una escritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 162,7 M de parámetros en FP32, el peso de los parámetros ronda los 0,65 GB, a lo que hay que sumar el estado por stream (foco de 16 × 1.024, cuatro matrices de 1.024 × 1.024 y estadísticas de Gram inversa).
- GPU de entrenamiento declaradas: 3 × NVIDIA GeForce RTX 5090.
- GPU recomendadas para inferencia: no disponible; por tamaño, cualquier GPU consumer con varios GB de VRAM debería poder cargar los pesos, pero no se documenta.
- Cabe en GPU consumer: previsiblemente sí por tamaño de parámetros, aunque no hay confirmación del autor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la model card enlaza una guía de inferencia propia (INFERENCE.md) y el checkpoint está en safetensors/PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con otros modelos, y la arquitectura Vortex no tiene equivalentes directos documentados en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint infraentrenado: el autor indica explícitamente que los pesos son un checkpoint temprano con calidad de generación limitada, publicado para verificar la arquitectura y el pipeline de inferencia.
- Solo chino: el único idioma declarado es zh, con vocabulario de 16.384 entradas y fallback de bytes UTF-8.
- Licencia research-use-only: restringe el uso comercial; es necesario consultar LICENSE.md.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni similares para evaluar su rendimiento.
- Sin soporte documentado de tool calling, agentes, visión o audio.
- Riesgo de alucinación: no cuantificado; dado el estado de entrenamiento, la fiabilidad factual no está garantizada.
- Estado por stream: la memoria rápida y las estadísticas de Gram crecen y se actualizan durante la inferencia, por lo que el comportamiento puede variar entre sesiones y requiere gestión explícita del estado.
- Sin documentación de cuantización ni de despliegue en servidores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/IceXVII/Loom-1
- Guía de inferencia: https://huggingface.co/IceXVII/Loom-1/blob/main/INFERENCE.md
- Versión en chino del README: https://huggingface.co/IceXVII/Loom-1/blob/main/README_zh.md
- Licencia: https://huggingface.co/IceXVII/Loom-1/blob/main/LICENSE.md
- DOI: 10.57967/hf/12447
- Dataset minimind: https://huggingface.co/datasets/jingyaogong/minimind_dataset
- Dataset BelleGroup train_0.5M_CN: https://huggingface.co/datasets/BelleGroup/train_0.5M_CN
- Dataset TinyStories-Zh-2M: https://huggingface.co/datasets/RobinChen2001/TinyStories-Zh-2M
