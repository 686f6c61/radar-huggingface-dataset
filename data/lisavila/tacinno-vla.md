# Lisavila/TacInno-VLA

## Resumen

TacInno-VLA es una familia de políticas visión-lenguaje-acción (VLA) orientadas a robótica manipulativa que incorporan información táctil además de visión y estado propioceptivo. El modelo lo desarrollan investigadores de ShanghaiTech University, el Institute of AI for Industries (IAII) de la Academia China de Ciencias, la Peking University, la Washington University in St. Louis y Beijing FiveAges Technology, y se presenta en el artículo "TacInno: Teaching Vision-Language-Action Models the Contact Dynamics Beyond Vision and Action" (arXiv:2611.26405).

El repositorio publica checkpoints diferenciados por tarea: seis políticas para entornos simulados de UniVTAC (insert_hole, insert_tube, lift_bottle, lift_can, pull_out_key, put_bottle_in_shelf) y una política para cuatro tareas reales (Wipe Board, Insert Plug, Lift Can, Unscrew Cap), además de los tokenizadores que generan los objetivos de código durante el entrenamiento. Las políticas se afinan a partir de π0.5 y emplean el tokenizador SentencePiece público de PaliGemma y características de imagen de facebook/dinov2-base.

La relevancia del trabajo está en el tratamiento explícito de la dinámica de contacto: el modelo aprende a partir de observaciones táctiles para tareas que dependen de la fuerza y el contacto (insertar, levantar, desenroscar), un aspecto que las políticas puramente visión-lenguaje-acción suelen abordar de forma indirecta. El repositorio ocupa 53,0 GB e incluye pesos en safetensors junto con configuraciones de entrenamiento y normalización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción (VLA) derivada de π0.5; entrada multimodal con visión, instrucción, estado propioceptivo y observación táctil |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin variantes cuantizadas) |
| Idiomas soportados | no disponible (las instrucciones se procesan con el tokenizador PaliGemma SentencePiece) |
| Licencia | other (license_name: gemma); sujeta a los términos de Gemma y a las licencias de π0.5 y PaliGemma |
| Formato de pesos | safetensors (políticas); .pt para tokenizadores (model_012000.pt, cmd_stats.pt) |

## Arquitectura y entrenamiento

TacInno-VLA se construye sobre π0.5, un modelo visión-lenguaje-acción, y añade una vía táctil que se utiliza como objetivo de entrenamiento para aprender la dinámica de contacto. La model card indica que la innovación táctil es solo un objetivo de entrenamiento: en despliegue las políticas leen imágenes, la instrucción, el estado propioceptivo y la observación táctil, y los tokenizadores no son necesarios. El prompt se procesa con el tokenizador SentencePiece público de PaliGemma, y los tokenizadores TacInno emplean características de imagen de facebook/dinov2-base.

El repositorio incluye tokenizadores separados para simulación y mundo real, además de variantes de ablación (no_conditioning, image_only, action_only, two_frame_t15) que permiten estudiar la contribución de cada modalidad. Cada directorio de política contiene model.safetensors, model_config.json, train_config.json y normalization/; cada tokenizador incluye pesos, argumentos de entrenamiento y estadísticas de normalización de acciones (cmd_stats.pt). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Control robótico de manipulación a partir de instrucciones en lenguaje natural, imágenes, estado propioceptivo y observación táctil.
- Ejecución de tareas de inserción y ensamblaje con tolerancias ajustadas (insert_hole, insert_tube, Insert Plug).
- Tareas de agarre y elevación de objetos (lift_bottle, lift_can, Lift Can).
- Manipulación fina que requiere control de fuerza (Unscrew Cap, Pull-out Key).
- Tareas de limpieza y contacto superficial (Wipe Board).
- Colocación de objetos en estanterías (put_bottle_in_shelf).
- Políticas especializadas por tarea, servidas mediante tools/serve_policy.py con un endpoint por tarea.
- Integración de modalidad táctil como señal de entrenamiento para modelar la dinámica de contacto.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso genérico, generación de código ni otras modalidades (audio).

## Casos de uso

- Ensamblaje industrial de precisión: la política insert_tube e Insert Plug permite insertar tubos y conectores con tolerancias estrechas, usando la señal táctil para detectar el contacto y corregir la trayectoria.
- Manipulación de recipientes en logística: lift_can y Lift Can permiten detectar, agarrar y elevar latas o botellas, con la observación táctil ayudando a confirmar el agarre antes de levantar.
- Desenroscado automatizado de tapones y cierres: Unscrew Cap requiere control de fuerza y rotación; el modelo combina visión y tacto para aplicar el par adecuado sin dañar el objeto.
- Tareas de inserción de llaves o componentes en ranuras: pull_out_key demuestra la capacidad de extraer objetos encajados, útil en desmontaje y mantenimiento.
- Limpieza y mantenimiento de superficies: Wipe Board ilustra tareas de contacto continuo donde la política ajusta la presión y el movimiento sobre la superficie.
- Reposición en estanterías: put_bottle_in_shelf permite colocar botellas en ubicaciones elevadas o restringidas, combinando percepción visual y control de contacto.
- Investigación en aprendizaje por imitación con modalidad táctil: los checkpoints y las variantes de ablación permiten reproducir experimentos sobre la contribución del tacto frente a visión y acción solas.
- Evaluación comparativa en simulación: las seis políticas de UniVTAC permiten medir tasas de éxito por tarea con semillas controladas antes de transferir a un entorno real.

## Benchmarks y rendimiento

Tasas de éxito en UniVTAC (100 semillas por tarea, con el doble del límite de acciones por defecto):

| Tarea | Tasa de éxito (%) |
|---|---|
| Insert Hole | 95 |
| Insert Tube | 95 |
| Lift Bottle | 78 |
| Lift Can | 88 |
| Pull-out Key | 94 |
| Put Bottle in Shelf | 75 |
| Media | 87,5 |

No se han publicado en la información disponible resultados comparativos con otros modelos en benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) ni tablas de comparación frente a políticas VLA alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 53,0 GB, pero cada política se descarga por separado y su tamaño individual no se detalla.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; debe verificarse según el tamaño de cada checkpoint individual.
- Opciones de despliegue: servidor propio del repositorio de código mediante tools/serve_policy.py, con un endpoint por tarea (por ejemplo, lift_can:8000) y bind a 0.0.0.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TacInno-VLA | VLA con tacto, derivado de π0.5 | no disponible | 87,5 % de media en UniVTAC (6 tareas) | other (Gemma) | Checkpoints en Hugging Face |
| π0.5 | VLA base visión-lenguaje-acción | no disponible | no disponible | no disponible | Modelo base referenciado |
| PaliGemma | Modelo visión-lenguaje | no disponible | no disponible | Gemma | Público |
| DINOv2-base | Codificador visual | no disponible | no disponible | no disponible | Público (facebook/dinov2-base) |

No se dispone en la información proporcionada de datos de rendimiento de π0.5, PaliGemma ni DINOv2-base que permitan una comparación cuantitativa directa con TacInno-VLA.

## Limitaciones y advertencias

- Las políticas están especializadas por tarea: no existe un checkpoint único generalista; cada tarea simulada y el conjunto de cuatro tareas reales requieren su propio modelo.
- Los tokenizadores TacInno son solo objetivos de entrenamiento; en despliegue no se usan, lo que limita su reutilización fuera del pipeline previsto.
- El modelo depende de observación táctil en despliegue; sin sensor táctil la política no opera en las condiciones para las que fue entrenada.
- La licencia es "other" con license_name gemma: el uso comercial está sujeto a los términos de Gemma y a las licencias de π0.5 y PaliGemma, que deben revisarse antes de producción.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas en la información disponible.
- No se publican requisitos de hardware, latencia ni throughput, lo que dificulta planificar despliegues en producción.
- Los resultados de simulación (87,5 % de media) no garantizan el mismo rendimiento en el mundo real; la política real cubre solo cuatro tareas.
- El repositorio no incluye los componentes base (π0.5, PaliGemma, DINOv2-base), que deben obtenerse por separado y con sus propias licencias.

## Enlaces

- Hugging Face: https://huggingface.co/Lisavila/TacInno-VLA
- Página del proyecto: https://tacinno.github.io
- Código: https://github.com/LisavilaLee/TacInno
- arXiv: https://arxiv.org/abs/2611.26405
- Términos de Gemma: https://ai.google.dev/gemma/terms
