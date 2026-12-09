# Fulx17/openvla-7b-libero-spatial-50demo

## Resumen

OpenVLA-7B fine-tuned on LIBERO-Spatial es un checkpoint de robótica derivado de OpenVLA-7B, el modelo vision-language-action (VLA) de código abierto desarrollado originalmente por el equipo de OpenVLA (colaboración entre Stanford, Berkeley, MIT y otras instituciones). Este checkpoint concreto lo publica el usuario Fulx17 y consiste en el modelo base fusionado con un adaptador LoRA entrenado durante 800 pasos sobre la suite de tareas LIBERO-Spatial, un conjunto de benchmark de manipulación robótica con variación espacial de objetos.

El modelo resuelve el problema de traducir instrucciones en lenguaje natural e imágenes de una cámara en acciones motoras de un brazo robótico de 7 grados de libertad. Con 7.541 millones de parámetros en precisión bfloat16, se distribuye como un único checkpoint autónomo listo para evaluar con el evaluador oficial de OpenVLA usando la clave de normalización de acciones `libero_spatial`.

Es relevante porque ofrece un punto de partida reproducible y ligero (un solo adaptador de 800 pasos) para experimentar con políticas VLA en tareas de manipulación con variación espacial, sin necesidad de reentrenar desde el modelo base. La licencia MIT facilita su uso y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en transformer; combina un codificador visual (DINOv2 + SigLIP, según el diseño de OpenVLA) con un LLM de 7B (Llama 2) para predecir acciones discretizadas |
| Parametros totales | 7.541.237.184 (7,54 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el checkpoint se distribuye en bfloat16 |
| Idiomas soportados | no disponible (las instrucciones de robótica de LIBERO están en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 15,1 GB, con código personalizado `custom_code`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de OpenVLA-7B: un transformer que fusiona un extractor de características visuales (concatenación de DINOv2 y SigLIP) con un LLM de 7B basado en Llama 2, y que emite acciones discretizadas como tokens. Las acciones del robot de 7 grados de libertad se tokenizan en bins discretos, lo que permite tratar el control motor como una tarea de generación de secuencias.

El entrenamiento específico de este checkpoint consiste en un ajuste fino con LoRA sobre el modelo base `openvla/openvla-7b` (commit `47a0ec7fc4ec123775a391911046cf33cf9ed83f`) durante 800 pasos, y posteriormente la fusión del adaptador en un checkpoint único en bfloat16. El dataset de ajuste es LIBERO-Spatial, una suite de tareas de manipulación con variación en la posición espacial de los objetos. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO en esta etapa de ajuste.

## Capacidades

- Generación de acciones motoras de 7 grados de libertad a partir de instrucciones en lenguaje natural e imágenes de cámara.
- Control de manipulación robótica en tareas con variación espacial de objetos (suite LIBERO-Spatial).
- Comprensión de instrucciones en lenguaje natural para guiar la política de control.
- Procesamiento de entrada visual única (cámara) combinada con texto.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito en la información proporcionada.
- Capacidades multilingües: no disponibles; las instrucciones de LIBERO están en inglés.

## Casos de uso

- Evaluación de políticas VLA en benchmark: usar el evaluador oficial de OpenVLA con la clave `libero_spatial` para medir la tasa de éxito del checkpoint en las tareas de LIBERO-Spatial y comparar con el modelo base.
- Investigación en manipulación con variación espacial: estudiar cómo el ajuste fino de 800 pasos afecta la generalización a posiciones de objetos no vistas durante el entrenamiento.
- Punto de partida para ajuste adicional: servir como inicialización para nuevos adaptadores LoRA sobre otras suites (LIBERO-Object, LIBERO-Goal, LIBERO-Long) reduciendo el coste de entrenamiento.
- Reproducibilidad de experimentos: al ser un checkpoint autónomo en bfloat16 con licencia MIT, permite replicar resultados sin depender de la infraestructura de adaptadores.
- Prototipado de pipelines de robótica en simulación: integrar el modelo en entornos simulados compatibles con OpenVLA para validar instrucciones en lenguaje natural antes de transferir a hardware.
- Docencia y divulgación: ejemplo ligero y de licencia permisiva para explicar el funcionamiento de un modelo VLA en cursos de robótica o aprendizaje profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15-16 GB solo para los pesos, más el espacio para activaciones y el codificador visual; se recomienda al menos 24 GB para un funcionamiento holgado.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para bfloat16; GPUs con 16 GB pueden requerir cuantización o técnicas de offloading.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 4080 (16 GB) con cuantización, aunque no se documentan formatos cuantizados para este checkpoint.
- Opciones de despliegue: el evaluador oficial de OpenVLA; al ser un modelo con `custom_code`, requiere cargar el código remoto del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fulx17/openvla-7b-libero-spatial-50demo | 7,54 B | no disponible | MIT | Hugging Face |
| openvla/openvla-7b (modelo base) | 7 B | no disponible | MIT (según el proyecto OpenVLA) | Hugging Face |
| OpenVLA-OFT | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, licencia y disponibilidad; el resto de métricas (tasas de éxito en LIBERO, latencia) no están publicadas para este checkpoint.

## Limitaciones y advertencias

- Modelo de nicho: solo se ha ajustado sobre LIBERO-Spatial; su rendimiento fuera de esa distribución espacial no está validado.
- Riesgo de sobreajuste: 800 pasos de LoRA sobre una única suite pueden degradar capacidades del modelo base en otras tareas.
- Sin datos de benchmarks: no hay tasas de éxito publicadas, por lo que no se puede confirmar la calidad del ajuste.
- Dependencia de código personalizado: requiere cargar `custom_code` del repositorio, lo que implica revisar el código antes de ejecutarlo en producción.
- Idiomas: las instrucciones de entrenamiento están en inglés; el comportamiento en castellano u otros idiomas no está documentado.
- Sesgos: no documentados; al derivar de un LLM entrenado con datos web, puede heredar sesgos de ese corpus, aunque su uso está acotado a control motor.
- Alucinación: en el contexto VLA se traduce en acciones erróneas o inseguras ante instrucciones ambiguas; debe validarse en simulación antes de uso en hardware real.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar las obligaciones de atribución.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; tratar como experimento preliminar.

## Enlaces

- Hugging Face: https://huggingface.co/Fulx17/openvla-7b-libero-spatial-50demo
- Modelo base: https://huggingface.co/openvla/openvla-7b
- Repositorio OpenVLA (GitHub): https://github.com/openvla/openvla
- Proyecto OpenVLA: https://openvla.github.io/
- Benchmark LIBERO: https://libero-project.github.io/
