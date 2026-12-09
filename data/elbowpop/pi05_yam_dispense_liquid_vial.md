# ElbowPop/pi05_yam_dispense_liquid_vial

## Resumen

`pi05_yam_dispense_liquid_vial` es un checkpoint de robótica de tipo vision-language-action (VLA) publicado por el usuario ElbowPop en Hugging Face. Se trata de un fine-tuning del modelo base `pi05_base` del proyecto openpi (el modelo pi0.5 de Physical Intelligence) sobre demostraciones de teleoperación recogidas en una plataforma bimanual I2RT YAM. El modelo resuelve una única tarea concreta de manipulación: verter líquido de un vial a una taza.

El checkpoint contiene únicamente los parámetros finales y los assets asociados (estadísticas de normalización), en formato JAX/orbax, con un tamaño de repositorio de 12,4 GB. No incluye el estado del optimizador (`train_state`), por lo que está pensado para inferencia o para reanudar despliegue, no para continuar el entrenamiento directamente.

La relevancia de esta ficha es acotada: no es un modelo de propósito general ni un modelo de lenguaje, sino un artefacto de investigación aplicada en robótica que demuestra el flujo de trabajo de openpi para adaptar pi0.5 a una tarea de manipulación específica con un robot bimanual y tres cámaras. Su utilidad está restringida a quien disponga del hardware YAM y del fork local de openpi que define la configuración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de pi0.5 (openpi); no se detalla la arquitectura interna en la model card |
| Parametros totales | no disponible (el repo pesa 12,4 GB en formato orbax) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en JAX/orbax, sin variantes GGUF ni safetensors publicadas) |
| Idiomas soportados | no disponible (las instrucciones de tarea se dan en inglés en el prompt de entrenamiento) |
| Licencia | no disponible |
| Formato de pesos | JAX / orbax (checkpoint openpi); incluye `assets/local/<dataset>/` con estadísticas de normalización |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base`, el checkpoint base de pi0.5 del proyecto openpi, y se ha ajustado mediante fine-tuning sobre 49 episodios de teleoperación (18.740 fotogramas) recogidos en una plataforma bimanual I2RT YAM. La configuración de entrenamiento usa tres cámaras a 224 píxeles (una de escena y dos en las muñecas), acciones en espacio articular y una pinza modelada como valor continuo. El entrenamiento se ejecutó durante 7.000 pasos con un tamaño de lote de 32.

La model card no detalla la composición del dataset más allá de la tarea única, ni menciona fases de RLHF, DPO u otras optimizaciones posteriores al ajuste supervisado. Tampoco se especifica la innovación arquitectónica interna de pi0.5 (por ejemplo, mecanismos de atención o decodificación), por lo que cualquier afirmación al respecto sería especulativa. Un detalle técnico relevante es que la configuración `pi05_yam_dispense_liquid_vial` no existe en el repositorio upstream de openpi: proviene de un parche local YAM aplicado sobre el commit 215abfb, concretamente en `src/exp/training/config.py`. Esto implica que la reproducibilidad depende de disponer de ese fork.

## Capacidades

- Control robótico de manipulación bimanual para una tarea específica: verter líquido de un vial a una taza.
- Política visuomotora que consume tres flujos de cámara (escena y dos muñecas) a 224 píxeles y emite acciones en espacio articular con pinza continua.
- Ejecución condicionada por instrucción en lenguaje natural mediante un prompt fijo: "Pour the liquid from the vial into the cup.".
- Integración con el servidor de políticas de openpi (`scripts/serve_policy.py`) para despliegue en el robot.
- No se documentan capacidades de tool calling, razonamiento multi-paso, generación de texto, visión general, audio ni otras tareas fuera de la manipulación entrenada.

## Casos de uso

- Investigación en imitación visuomotora: servir como referencia reproducible de fine-tuning de pi0.5 sobre una tarea de manipulación concreta, útil para comparar metodologías de adaptación con pocos datos (49 episodios).
- Despliegue en laboratorio con el rig YAM: ejecutar la política en la plataforma bimanual I2RT YAM para validar el pipeline completo de openpi, desde la captura de demostraciones hasta el servidor de políticas.
- Benchmark de tareas de vertido: usar la tarea de dispensación de líquido como caso de prueba controlado para medir robustez de políticas VLA en manipulación de objetos deformables o fluidos.
- Base para fine-tuning adicional: al ser un checkpoint final sin `train_state`, puede servir como inicialización para nuevas tareas dentro del mismo rig, siempre que se reconstruya el estado de entrenamiento.
- Docencia y formación en robótica: ejemplo práctico de cómo se estructura un repositorio de checkpoint openpi (parámetros, assets, estadísticas de normalización) y cómo se invoca el servidor de políticas.
- Reproducción de experimentos: comparar el efecto del número de episodios y pasos de entrenamiento (49 episodios, 7.000 pasos, lote 32) en el rendimiento de una tarea de manipulación fina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones cuantitativas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 12,4 GB en orbax, lo que da una cota inferior orientativa del espacio de almacenamiento y de memoria necesaria para cargar los parámetros, sin contar activaciones ni buffers de inferencia.
- GPU recomendadas: no disponible. El proyecto openpi está orientado a aceleradores con soporte JAX; no se especifican modelos concretos en la model card.
- Compatibilidad con GPU de consumo: no disponible. El tamaño del checkpoint (12,4 GB) sugiere que no cabe en GPUs de gama de entrada, pero no se confirma.
- Opciones de despliegue: servidor de políticas de openpi mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config=pi05_yam_dispense_liquid_vial --policy.dir=<ruta>`. No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de robótica en JAX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pi05_yam_dispense_liquid_vial | VLA fine-tuned (pi0.5) | no disponible | no disponible | Vertido de líquido en rig YAM | no disponible | Hugging Face (repo de 12,4 GB) |
| pi05_base (openpi) | VLA base | no disponible | no disponible | Manipulación general | no disponible en la informacion | Proyecto openpi |
| Otros checkpoints openpi fine-tuned | VLA fine-tuned | no disponible | no disponible | Tareas específicas | variable | Hugging Face / openpi |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con alternativas. La comparación se limita a categoría, formato y disponibilidad.

## Limitaciones y advertencias

- Modelo de tarea única: solo se ha entrenado para verter líquido de un vial a una taza; no generaliza a otras tareas sin nuevo fine-tuning.
- Dependencia de un fork local: la configuración `pi05_yam_dispense_liquid_vial` no está en openpi upstream y requiere el parche YAM sobre el commit 215abfb, lo que limita la reproducibilidad.
- Prompt fijo: la model card exige usar exactamente el prompt de entrenamiento ("Pour the liquid from the vial into the cup."); variaciones pueden degradar el comportamiento.
- Sin `train_state`: el checkpoint no permite reanudar el entrenamiento tal cual; solo inferencia o inicialización.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas no disponibles: no se documenta soporte multilingüe en las instrucciones.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; en robótica, esto se traduce en posibles acciones erróneas o inseguras en entornos no vistos.
- Sin métricas publicadas: no hay tasas de éxito ni validación cuantitativa que respalden el rendimiento en producción.
- Requiere hardware específico (rig I2RT YAM, tres cámaras a 224 px) para un despliegue real.

## Enlaces

- Hugging Face: https://huggingface.co/ElbowPop/pi05_yam_dispense_liquid_vial
- Proyecto openpi (referenciado en la model card): no se proporciona URL explícita en la información disponible; el commit citado es 215abfb.
- Modelo base `pi05_base`: referenciado en la model card, sin URL explícita.
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
