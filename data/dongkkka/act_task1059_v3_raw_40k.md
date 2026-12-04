# Dongkkka/act_task1059_v3_raw_40k

## Resumen

Dongkkka/act_task1059_v3_raw_40k es un checkpoint de política robótica basado en la arquitectura ACT (Action Chunking Transformer), desarrollado por el usuario Dongkkka en el contexto de un estudio para IJCAI 2027 sobre Current-Anchored Thermal De-Drifting (CATD). El modelo está entrenado específicamente para la tarea `Task_001059_BGF_right_hand_tape` sobre el robot humanoide ROBOTIS AI Worker SH5 Rev1, y resuelve el problema de control visuomotor con entrada táctil para manipulación de precisión.

La variante `raw` corresponde a una de las tres condiciones experimentales del estudio (junto con `catd` y `no_tactile`), diferenciándose por el tipo de preprocesado táctil aplicado. El modelo consume tres entradas: imagen de cámara de la cabeza izquierda, estado propioceptivo y señal táctil de la mano derecha, y produce acciones de control para el robot.

Con 51.738.422 parámetros y un tamaño de repo de 0,2 GB, es un modelo compacto orientado a inferencia en tiempo real sobre hardware robótico. Su relevancia radica en servir como referencia reproducible de una política táctil con garantías estrictas de ausencia de fuga de datos entre entrenamiento y test.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), variante tactile_act |
| Parámetros totales | 51.738.422 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT, un transformer diseñado para imitar políticas de manipulación robótica mediante predicción de chunks de acciones. La variante `tactile_act` incorpora un experto táctil dedicado con dimensión oculta de 64 (`tactile_expert_hidden_dim: 64`), que procesa la señal `observation.tactile.right` de forma separada del flujo visual. Las entradas del contrato de inferencia son `observation.images.cam_left_head`, `observation.state` y `observation.tactile.right`.

El entrenamiento se realizó exclusivamente sobre el split cronológico `chron 15..82`, compuesto por 68 episodios y 30.513 frames, con un split de test OOD de alta temperatura (`chron 0..14`, 15 episodios) y 0,0 % de fuga de datos. Se aplicó un `proprio_dropout=0.25` idéntico en las tres condiciones experimentales (`catd`, `raw`, `no_tactile`) para garantizar paridad anti-colapso, y se completó la convergencia con un scheduler de learning rate coseno. En la condición `raw`, el modelo se entrena sobre la señal táctil sin el anclaje a cero que aplica la variante `catd`. Los checkpoints de optimizador, scheduler e intermedios fueron eliminados para compatibilidad con inferencia mediante `cyclo_intelligence`.

## Capacidades

- Generación de chunks de acciones para control visuomotor de un robot humanoide de manipulación.
- Fusión multimodal de imagen (cámara de cabeza izquierda), estado propioceptivo y señal táctil de la mano derecha.
- Procesamiento táctil mediante experto dedicado de 64 dimensiones ocultas.
- Política de imitación entrenada para una tarea específica (`Task_001059_BGF_right_hand_tape`).
- Compatibilidad de inferencia con el stack `cyclo_intelligence` al 100 %.
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, código, matemáticas ni capacidades multilingües: es un modelo puramente de robótica.

## Casos de uso

- Manipulación de precisión con cinta adhesiva: la política está entrenada específicamente para la tarea `BGF_right_hand_tape`, por lo que puede desplegarse directamente en el robot SH5 Rev1 para ejecutar esa secuencia de manipulación con feedback táctil.
- Investigación en políticas táctiles: sirve como condición `raw` de referencia en el estudio CATD, permitiendo comparar el efecto del anclaje táctil frente a las variantes `catd` y `no_tactile` bajo el mismo protocolo de entrenamiento.
- Reproducción de experimentos de generalización OOD: el split de test de alta temperatura (`chron 0..14`) permite evaluar la robustez del modelo ante condiciones fuera de distribución con garantía de cero fuga.
- Benchmarking de arquitecturas ACT: al ser un checkpoint limpio y compacto (0,2 GB), es adecuado como baseline en comparativas de políticas visuotáctiles sobre el mismo robot y tarea.
- Despliegue en inferencia embebida: sus 51,7 M de parámetros permiten ejecución en tiempo real en hardware de a bordo del SH5 Rev1 sin necesidad de GPU de datacenter.
- Validación de pipelines de preprocesado táctil: útil para verificar que un frontend táctil concreto (en este caso, sin anclaje a cero) produce políticas estables y sin colapso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors, el peso en FP32 ronda los 207 MB y en FP16 unos 103 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; también cabría en GPUs integradas o en CPU para inferencia de baja frecuencia.
- Cabe en GPU consumer: sí, con amplio margen, dado el reducido número de parámetros.
- Opciones de despliegue: el autor indica compatibilidad con `cyclo_intelligence`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de política robótica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|---|
| Dongkkka/act_task1059_v3_raw_40k | ACT tactile_act | 51,7 M | no disponible | Manipulación táctil SH5 | Apache 2.0 |
| Dongkkka (variante catd) | ACT tactile_act | no disponible | no disponible | Manipulación táctil SH5 | Apache 2.0 |
| Dongkkka (variante no_tactile) | ACT | no disponible | no disponible | Manipulación SH5 sin táctil | Apache 2.0 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. Como alternativas externas de la misma categoría (políticas de imitación robótica), cabría considerar ACT original o Diffusion Policy, pero no se han proporcionado métricas para comparar.

## Limitaciones y advertencias

- Modelo de tarea única: entrenado exclusivamente para `Task_001059_BGF_right_hand_tape` sobre el robot ROBOTIS SH5 Rev1; no generaliza a otras tareas, robots ni morfologías.
- Sin capacidades de lenguaje: no genera texto, no soporta instrucciones en lenguaje natural ni razonamiento simbólico.
- Dependencia del contrato de entrada exacto: requiere `observation.images.cam_left_head`, `observation.state` y `observation.tactile.right` con el preprocesado `raw`; un frontend táctil distinto (por ejemplo, el anclado a cero de `catd`) invalidaría el checkpoint.
- Riesgo de deriva térmica: el propio estudio CATD aborda el de-drift térmico de la señal táctil; la variante `raw` no incorpora el anclaje a cero, por lo que puede ser más sensible a ese fenómeno que la variante `catd`.
- Sin datos publicados de benchmarks ni de latencia: no es posible garantizar umbrales de rendimiento en producción sin evaluación propia.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el modelo se distribuye sin garantías y el autor no ofrece soporte.
- Ausencia de validación externa: 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Dongkkka/act_task1059_v3_raw_40k
- Frontend táctil CATD v2 referenciado: https://huggingface.co/Dongkkka/task1059_paperstudy_catd_frontend
