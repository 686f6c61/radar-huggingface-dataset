# Lewis31231/victr-libero100-pi05-baseline

## Resumen

VICTR LIBERO-100 — pi0.5 non-ICL baseline es un checkpoint de política robótica publicado por el usuario Lewis31231 como material de reproducción del artículo "VICTR: Value-Informed In-Context Learning for Vision-Language-Action Models" (arXiv:2611.08698). Se trata de un ajuste fino completo del modelo base pi0.5 de OpenPI sobre el benchmark LIBERO-100, y no de un adaptador LoRA: el repositorio contiene los parámetros de política completos en formato Orbax, junto con los assets y los metadatos de integridad, pero omite el estado del optimizador.

El checkpoint corresponde a la configuración `pi05_libero100_seed123`, entrenada con batch global 32 durante 10.000 pasos sobre un split de 70 tareas de entrenamiento y 30 tareas no vistas, con 40 demostraciones de consulta y 10 de contexto por tarea. En la evaluación original registrada alcanzó 567 rollouts exitosos de 1.500 (37,800%), con un horizonte de acción continuo de 10 y replanificación cada 5 pasos.

Su relevancia es acotada pero específica: sirve como brazo de comparación no-ICL (sin aprendizaje en contexto) en la tabla III del paper, y como artefacto reproducible para investigadores que trabajan con políticas visión-lenguaje-acción condicionadas por recuperación. No es un modelo de propósito general ni un asistente conversacional; es un checkpoint de investigación para manipulación robótica en simulación LIBERO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) derivada de pi0.5 (OpenPI); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción continuo: 10 pasos) |
| Tipos de cuantizacion | no disponible (pesos publicados en formato Orbax sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Orbax (`params/`, `assets/`, `_CHECKPOINT_METADATA`); sin `train_state/` |
| Tamano del repositorio | 12,4 GB |
| Pipeline | robotics |
| Tareas de entrenamiento | 70 (split seed-123) |
| Tareas no vistas en evaluacion | 30 |
| Demos por tarea | 40 de consulta / 10 de contexto |
| Pasos de entrenamiento | 10.000 (batch global 32) |
| Inicializacion | `gs://openpi-assets/checkpoints/pi05_base/params` |

## Arquitectura y entrenamiento

El modelo parte del checkpoint oficial `pi05_base` de OpenPI y se ajusta de forma completa (full fine-tuning, no LoRA) sobre el conjunto LIBERO-100. La política es de tipo visión-lenguaje-acción: recibe observaciones visuales e instrucciones en lenguaje natural y emite acciones continuas con un horizonte de 10 pasos, sin interpolación de acciones en este brazo liberado. El entrenamiento usó 10.000 pasos con batch global 32 en una configuración de 2 GPU (`libero100_pi05_seed123_2gpu_bs32_10k`), con semilla 123 para el split de tareas.

La innovación metodológica del trabajo VICTR (aprendizaje en contexto informado por valor) no reside en este checkpoint, que es precisamente el baseline *non-ICL*: carece de las políticas condicionadas por recuperación que sí implementan los otros brazos. Por ello, el autor advierte que las políticas condicionadas por recuperación requieren el fork fijado de OpenPI (`LewisZZZ-Zhang/openpi`, commit `a3772bf5`) y el lanzador de reproducción con el corpus de recuperación LIBERO; una llamada simple a `create_trained_policy` con el OpenPI upstream no es suficiente. No se dispone de información sobre el número total de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones robóticas continuas en el benchmark LIBERO-100 a partir de observaciones visuales e instrucciones de tarea.
- Ejecución de políticas de manipulación en simulación con horizonte de acción de 10 pasos y replanificación cada 5 pasos.
- Condicionamiento por instrucciones en lenguaje natural (tareas LIBERO), aunque el conjunto de idiomas soportados no está documentado.
- Integración con el ecosistema OpenPI y con el paquete de reproducción `libero100/` del repositorio VICTR.
- Verificación de integridad de pesos mediante `FILES.json` y `SHA256SUMS`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso genérico, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de la tabla III del paper VICTR: este checkpoint es el brazo no-ICL de referencia; se carga con el fork fijado de OpenPI y el lanzador de reproducción para comparar frente a las políticas condicionadas por recuperación.
- Investigación en políticas VLA: sirve como punto de partida ajustado sobre LIBERO-100 para estudiar el efecto del aprendizaje en contexto sin partir del modelo base.
- Evaluación estandarizada en LIBERO-100: con 30 tareas no vistas y 50 estados iniciales por tarea, permite medir tasas de éxito con el protocolo del autor (semilla de rollout 7, replanificación cada 5 pasos, 10 pasos de asentamiento inicial).
- Desarrollo de pipelines de recuperación: el corpus de recuperación LIBERO y el esquema de rollout del paquete de reproducción permiten experimentar con la integración de contextos recuperados en políticas VLA.
- Auditoría de integridad de checkpoints: los ficheros `FILES.json` y `SHA256SUMS` permiten verificar cada peso descargado, útil en entornos de investigación con requisitos de trazabilidad.
- Docencia y formación en robótica simulada: al ser un checkpoint completo y reproducible con instrucciones de descarga y verificación, es adecuado para prácticas sobre manipulación en LIBERO sin necesidad de reentrenar.
- Base para ajuste fino posterior: al conservar la estructura completa de parámetros y las estadísticas de normalización byte a byte, puede reutilizarse como inicialización para nuevas tareas dentro del ecosistema OpenPI.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| LIBERO-100 (30 tareas no vistas) | 50 estados iniciales por tarea, 1.500 rollouts | 567/1.500 exitosos (37,800%) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, lo cual es coherente con la naturaleza del artefacto (política robótica, no modelo de lenguaje). El autor indica que la tasa de éxito publicada corresponde a los resultados del experimento original guardado y que la release portable cuenta con cobertura de regresión en CPU pero no con una nueva ejecución completa en GPU.

## Requisitos de hardware

- El repositorio ocupa 12,4 GB en formato Orbax sin cuantizar; la VRAM necesaria para inferencia no está documentada en la información proporcionada.
- El entrenamiento original se realizó en una configuración de 2 GPU (según el nombre del experimento `2gpu_bs32_10k`); el modelo de GPU concreto no se especifica.
- No se indica si el checkpoint cabe en GPU de consumo (RTX 4090 u otras); dado el tamaño del repositorio, es plausible pero no confirmado.
- Despliegue: el autor exige el fork fijado de OpenPI (`LewisZZZ-Zhang/openpi`, commit `a3772bf5`) con la configuración `pi05_libero100_seed123`; el OpenPI upstream no soporta estos contextos personalizados. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de política.
- Entornos separados requeridos: VFE, OpenPI y cliente LIBERO, según la guía de reproducción.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VICTR LIBERO-100 pi0.5 non-ICL baseline (este) | VLA, fine-tuning completo de pi0.5 | Horizonte de acción 10 | 37,800% en LIBERO-100 (30 tareas no vistas) | no disponible | Hugging Face (12,4 GB) |
| pi0.5 base (OpenPI) | VLA base | no disponible | no disponible en esta informacion | no disponible | Checkpoint oficial en `gs://openpi-assets` |
| Brazos ICL de VICTR | VLA condicionada por recuperación | no disponible | Resultados en tabla III del paper, no incluidos aqui | no disponible | Repositorio VICTR / Hugging Face |

No se dispone de datos suficientes para comparar con otras familias de políticas VLA (por ejemplo, OpenVLA u otras) dentro de la información proporcionada.

## Limitaciones y advertencias

- Es un baseline *non-ICL*: no incorpora el mecanismo de aprendizaje en contexto informado por valor que motiva el paper; no debe presentarse como el modelo VICTR completo.
- Solo cubre LIBERO-100 en simulación; los checkpoints de robot real son artefactos separados y no están incluidos.
- Requiere el fork fijado de OpenPI y el lanzador de reproducción; el upstream no es compatible con estos contextos personalizados.
- El estado del optimizador (`train_state/`) se omite, por lo que no es reanudable para entrenamiento tal cual.
- La tasa de éxito publicada procede del experimento original; la release portable no tiene una nueva ejecución completa en GPU, solo regresión en CPU.
- Licencia no disponible: no puede confirmarse el uso comercial; debe consultarse al autor antes de cualquier despliegue productivo.
- Idiomas soportados no documentados.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible; al ser una política robótica, el riesgo relevante es de fallo de ejecución en tareas fuera de distribución, no de generación de texto.
- Sin descargas ni likes registrados en el momento de la consulta, lo que limita la validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Lewis31231/victr-libero100-pi05-baseline
- Paper: https://arxiv.org/abs/2611.08698
- Repositorio GitHub VICTR (commit de reproducción): https://github.com/ai4ce/VICTR/tree/b450303f01945fa04ad0fa06777e62a9d3dff147
- Guía de reproducción LIBERO-100: https://github.com/ai4ce/VICTR/blob/b450303f01945fa04ad0fa06777e62a9d3dff147/libero100/README.md
- Fork de OpenPI fijado: https://github.com/LewisZZZ-Zhang/openpi/tree/a3772bf59ab1325707c5a68a8e3a7467bf048343
