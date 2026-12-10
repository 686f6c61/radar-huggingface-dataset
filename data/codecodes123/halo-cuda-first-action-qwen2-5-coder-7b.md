# codecodes123/halo-cuda-first-action-qwen2.5-coder-7b

## Resumen

Halo CUDA first-action es un adaptador PEFT (LoRA) de investigación construido sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. Lo desarrolla el equipo liderado por Aseem Saxena (@aseembits93) en el marco de la competición White Circle Halo, en la pista `ft-hf`. El adaptador se entrena con una variante offline de GRPO (REINFORCE con penalización KL) para mejorar la selección de la primera acción en tareas de generación de código CUDA, concretamente transformaciones afines enteras y sumas de filas con salidas int64.

Se trata de un artefacto intermedio: el autor declara explícitamente que se completaron tres actualizaciones del optimizador sobre el corpus `scaffolded-v2` y que las puntuaciones en conjuntos de validación y la reproducción pública limpia están pendientes. No se ha establecido ninguna mejora de calidad del modelo. Por tanto, la ficha describe un adaptador de investigación acotado, no un modelo listo para producción.

El modelo base Qwen2.5-Coder-7B-Instruct aporta la arquitectura transformer de 7 mil millones de parámetros y la ventana de contexto de 32 768 tokens; el adaptador añade únicamente un ajuste fino de bajo rango sobre las proyecciones `q_proj` y `v_proj`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 7 610 millones (modelo base); adaptador LoRA de rango 8 sobre q_proj y v_proj |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors BF16; el base admite cuantizaciones estándar de la familia Qwen2.5) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |
| Libreria | peft |
| Revision base | c03e6d358207e414f1eca0bb1891e29f1db0e242 |
| Dataset de entrenamiento | codecodes123/halo-cuda-first-action-rlvr |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atención causal estándar y 7 610 millones de parámetros. El ajuste consiste en un LoRA de rango 8, alpha 16 y dropout cero, aplicado exclusivamente a las proyecciones `q_proj` y `v_proj`, en precisión BF16. No se modifica la arquitectura del modelo base ni se alteran el núcleo ni los entrenadores de Halo.

El entrenamiento utiliza una formulación offline de GRPO/REINFORCE que entrena únicamente la primera acción muestreada de cada episodio, etiquetada con la recompensa final del episodio completo. Se recopilaron 16 episodios de política base con mini-swe-agent 2.4.6 en una GPU H200, agrupados en cuatro grupos fijos. El preprocesamiento descartó un grupo cuyas cuatro recompensas eran todas 0.8, dejando 12 filas de optimización de tres grupos. Se realizaron tres actualizaciones del optimizador con coeficiente KL de 0.02 y tasa de aprendizaje de 1e-5, con acumulación sobre las 12 filas retenidas por actualización. El checkpoint final `checkpoint-3` se seleccionó sin retroalimentación de evaluación. Se registraron tres normas de gradiente finitas y no nulas, y 112 tensores del adaptador cambiaron entre los checkpoints 1 y 3.

Las tareas de entrenamiento implementan transformaciones afines enteras (`3 * x - 7`) y sumas de filas con salidas int64. El prompt incluye el archivo `submission.py` sin terminar, con la construcción de la extensión, los bindings y el código de lanzamiento en el stream actual. Cada episodio permite seis acciones, 8 192 tokens de prompt, 4 096 tokens de acción y 600 segundos.

## Capacidades

- Generación de código en el dominio del modelo base Qwen2.5-Coder-7B-Instruct, incluyendo Python y código de extensión CUDA.
- Selección de primera acción en tareas de programación CUDA con contratos de corrección definidos (transformaciones afines enteras, sumas de filas int64).
- Razonamiento multi-paso dentro de un episodio de agente (hasta seis acciones por episodio).
- Integración con el agente mini-swe-agent 2.4.6 para la recopilación de trayectorias.
- Soporte de tool calling y function calling heredado del modelo base (no verificado específicamente en el adaptador).
- Capacidades multilingües del modelo base (no documentadas para el adaptador).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en aprendizaje por refuerzo para código: el adaptador sirve como artefacto reproducible para estudiar la formulación offline de GRPO sobre primeras acciones en tareas de código CUDA, con el corpus y los registros de ejecución publicados en el dataset companion.
- Reproducción de experimentos de la competición White Circle Halo: permite replicar el pipeline de entrenamiento (LoRA rango 8, REINFORCE, KL 0.02) sobre el corpus `scaffolded-v2` con las semillas y presupuestos documentados.
- Evaluación de generación de kernels CUDA acotados: el modelo puede generar código de extensión para transformaciones afines enteras y sumas de filas, útil como banco de pruebas para pipelines de verificación de corrección.
- Estudio de la brecha entre recompensa de primera acción y recompensa de episodio: el adaptador y sus registros permiten analizar cómo las acciones estocásticas posteriores añaden ruido a la señal de entrenamiento de la primera acción.
- Integración en pipelines de agente con mini-swe-agent: el adaptador se puede cargar como política en el agente para experimentar con la selección de acciones en entornos de ejecución CUDA con presupuesto de 600 segundos.
- Docencia e investigación sobre PEFT y RLHF: sirve como ejemplo completo y auditable de un adaptador LoRA entrenado con GRPO offline, con manifiestos de componentes y hashes SHA-256 de los archivos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las puntuaciones en conjuntos de validación (tareas FP32 TopK y contornos OpenCV exactos, con 196 y 1 156 comprobaciones de corrección) están pendientes, así como las puntuaciones base, las del modelo entrenado y los intervalos emparejados con tres semillas. Los resultados de recopilación de la política base (ocho artefactos con 0.8, uno con recompensa intermedia y siete con cero) no son puntuaciones de evaluación post-entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7 610 millones de parámetros requiere aproximadamente 15-16 GB en BF16, unos 8-9 GB en cuantización de 8 bits y unos 4-5 GB en cuantización de 4 bits. El adaptador LoRA añade una sobrecarga mínima (rango 8 sobre dos proyecciones).
- GPU recomendadas: H100, H200 (usada para la recopilación de episodios), A100 40/80 GB para entrenamiento e inferencia sin cuantizar.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 y en GPUs con 8-12 GB mediante cuantización de 8 o 4 bits del modelo base.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para el modelo base cuantizado; el adaptador se carga con la librería PEFT sobre el modelo base en BF16. Para el pipeline de agente se usa mini-swe-agent 2.4.6.
- Latencia y throughput: no disponibles. La recopilación de episodios se realizó en una H200 con un presupuesto de 600 segundos por episodio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Halo CUDA first-action (este) | 7 610 M + LoRA rango 8 | 32 768 | Apache-2.0 | Hugging Face (adaptador PEFT) | Artefacto de investigación, sin evaluación publicada |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7 610 M | 32 768 | Apache-2.0 | Hugging Face | Modelo base; capacidades de código generales documentadas por el autor original |
| Qwen/Qwen2.5-Coder-32B-Instruct | 32 500 M | 32 768 | Apache-2.0 | Hugging Face | Misma familia, mayor tamaño; requiere más VRAM |
| Codestral-22B (Mistral AI) | 22 000 M | 32 000 | Licencia no comercial (MNPL) | Hugging Face | Alternativa de código de mayor tamaño con licencia restrictiva |

La comparación de rendimiento con alternativas no está disponible: el autor no publica métricas del adaptador frente al modelo base ni frente a otros modelos.

## Limitaciones y advertencias

- No se ha establecido ninguna mejora de calidad: el autor declara explícitamente que las puntuaciones en validación y la reproducción pública limpia están pendientes.
- Dieciséis episodios y tres actualizaciones del optimizador no permiten establecer capacidad general de programación CUDA.
- Las acciones estocásticas posteriores añaden ruido a las recompensas de la primera acción, ya que solo la primera acción recibe pérdida directa.
- Las regresiones de capacidad general no se han medido.
- El entrenamiento usa kernels más pequeños con andamiaje en línea, mientras que la evaluación conserva los contratos originales más difíciles; existe una brecha entre distribución de entrenamiento y de evaluación.
- El preprocesamiento descartó un grupo completo (cuatro recompensas de 0.8), reduciendo el corpus efectivo a 12 filas de tres grupos.
- El adaptador está pensado para investigación acotada con la confinación de candidatos suministrada; no debe usarse como sustituto de un modelo de código en producción.
- Riesgo de alucinación y sesgos: no documentados específicamente para el adaptador; hereda los del modelo base.
- Restricciones de licencia: el adaptador sigue la licencia Apache-2.0 de Qwen; los activos separables de tareas, dataset y trayectorias usan Apache-2.0, mientras que Halo conserva su propia licencia y términos suplementarios. Los archivos LICENSE y NOTICE definen el alcance de la release.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que el artefacto es de tamaño mínimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codecodes123/halo-cuda-first-action-qwen2.5-coder-7b
- Dataset companion: https://huggingface.co/datasets/codecodes123/halo-cuda-first-action-rlvr
- Receta de entrenamiento ejecutada: https://huggingface.co/datasets/codecodes123/halo-cuda-first-action-rlvr/blob/main/reproduction/training.yaml
- Registro de finalización del entrenamiento: https://huggingface.co/datasets/codecodes123/halo-cuda-first-action-rlvr/blob/main/training/scaffolded-v2/training/completed.json
- Manifiesto de componentes: https://huggingface.co/datasets/codecodes123/halo-cuda-first-action-rlvr/blob/main/release-manifest.json
- Espacio de writeup (pendiente de publicación): https://huggingface.co/spaces/codecodes123/halo-cuda-rlvr
- Commit de lanzamiento en GitHub: https://github.com/aseembits93/halo/commit/457dc991819b938edd88d6eeb20d3a10ac6eac60
- Procedimiento de puntuación público: https://github.com/aseembits93/halo/blob/457dc991819b938edd88d6eeb20d3a10ac6eac60/competition/rlvr/PUBLIC_SCORING.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
