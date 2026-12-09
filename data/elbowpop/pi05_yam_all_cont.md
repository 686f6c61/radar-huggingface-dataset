# ElbowPop/pi05_yam_all_cont

## Resumen

pi05_yam_all_cont es un checkpoint de política robótica publicado por el usuario ElbowPop en Hugging Face, derivado del modelo base pi0.5 de Physical Intelligence mediante fine-tuning sobre demos de teleoperación de un rig bimanual I2RT YAM. El modelo resuelve el problema de control visuomotor de extremo a extremo: dado un prompt en lenguaje natural y tres cámaras (escena y dos muñecas), predice acciones en espacio articular para un robot de dos brazos con pinzas de apertura continua. Es relevante porque demuestra el patrón de adaptación de un modelo fundacional de robótica a un hardware concreto mediante un parche de configuración sobre el repositorio openpi, sin necesidad de reentrenar desde cero.

El checkpoint corresponde al paso final de entrenamiento (37.000 pasos con batch 32) sobre 813 episodios y 306.191 fotogramas que cubren 14 tareas distintas, lo que lo convierte en un modelo multi-tarea para un único embodiment. Se distribuye únicamente como pesos y assets en formato JAX/orbax (unos 12 GB), sin estado de entrenamiento, e incluye las estadísticas de normalización en `assets/local/<dataset>/`.

La información disponible es limitada: no se publican resultados de benchmarks, licencia explícita ni idiomas soportados, y el repositorio no tiene descargas ni likes en el momento de la consulta. La ficha refleja por tanto lo que la model card documenta y marca como no disponible todo lo demás.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política visuomotora pi0.5 de openpi; detalles internos no documentados en la model card) |
| Parametros totales | no disponible (repo de 12,4 GB en pesos JAX/orbax, sin desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en precisión de entrenamiento JAX/orbax) |
| Idiomas soportados | no disponible (los prompts de tarea están en inglés según la model card) |
| Licencia | no disponible |
| Formato de pesos | JAX/orbax (checkpoint de openpi, sin train_state) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `pi05_base`, el checkpoint base de pi0.5 del proyecto openpi de Physical Intelligence. La model card no detalla la arquitectura interna (tipo de transformer, mecanismo de atención o fusión visión-lenguaje-acción), por lo que este apartado queda como no disponible más allá de lo que se deduce del pipeline: entrada multimodal compuesta por tres cámaras a 224 px (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) y un prompt de tarea en lenguaje natural, y salida de acciones en espacio articular.

El entrenamiento se realizó a través de XPolicyLab con la misma receta que los modelos por tarea, partiendo de `pi05_base`. Los datos son demos de teleoperación de un rig bimanual I2RT YAM: 813 episodios, 306.191 fotogramas y 14 tareas agregadas en un único modelo multi-tarea, con 37.000 pasos de entrenamiento a batch 32. El vector de estado y acción es `[l_joint(6), l_gripper, r_joint(6), r_gripper]` en las unidades propias del YAM, con apertura de pinza normalizada de 0 a 1 (1 = abierta). No se documenta composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- Control visuomotor bimanual: genera acciones articulares para dos brazos de 6 grados de libertad más pinzas de apertura continua a partir de tres vistas de cámara.
- Condicionamiento por lenguaje: cada una de las 14 tareas se invoca con su prompt específico, que debe coincidir exactamente con el usado en entrenamiento.
- Modelo multi-tarea: un único checkpoint cubre las 14 tareas del rig YAM, en lugar de un modelo por tarea.
- Integración con openpi: se sirve mediante `scripts/serve_policy.py` con la configuración `pi05_yam_all_cont` añadida por el parche `openpi_yam_215abfb.patch` sobre el commit 215abfb.
- Normalización incluida: las estadísticas de normalización del dataset de entrenamiento viajan en `assets/local/<dataset>/`, lo que facilita la reproducibilidad del preprocesado.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión general, audio ni generación de texto libre; el modelo está especializado en acción robótica.

## Casos de uso

- Manipulación bimanual en laboratorio: el modelo puede ejecutar las 14 tareas entrenadas sobre un rig I2RT YAM, lo que permite validar la receta de fine-tuning de pi0.5 sobre hardware propio antes de escalar a nuevas tareas.
- Recolección de datos y teleoperación asistida: al partir de demos de teleoperación, sirve como política de referencia para comparar la calidad de nuevas demostraciones contra el comportamiento aprendido.
- Investigación en modelos fundacionales de robótica: el checkpoint permite reproducir el pipeline completo (openpi en el commit 215abfb, parche de configuración, servicio de política) y estudiar el efecto del fine-tuning multi-tarea frente a modelos por tarea.
- Prototipado de agarre continuo: la pinza con apertura 0-1 en lugar de discreta lo hace adecuado para experimentos de control fino de agarre en tareas de pick-and-place.
- Evaluación de generalización entre tareas: al agregar 14 tareas en un solo modelo, se puede medir la interferencia entre tareas y la estabilidad del prompt condicionado.
- Base para nuevos fine-tunings: al distribuirse sin `train_state` y con norm stats, es un punto de partida ligero para adaptar pi0.5 a otros rigs YAM o variantes del mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 12,4 GB en pesos JAX/orbax, por lo que se necesita al menos esa cantidad de memoria más el overhead de activaciones y del runtime JAX.
- GPU recomendadas: no disponible en la model card; por el tamaño del checkpoint, se requiere una GPU con al menos 16-24 GB de memoria, típicamente A100, H100 o RTX 4090, aunque el autor no lo especifica.
- Cabe en GPU de consumo: probable en tarjetas de 24 GB o más si el runtime JAX lo permite, pero no está confirmado por el autor.
- Opciones de despliegue: servidor de políticas de openpi (`scripts/serve_policy.py`) con JAX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_yam_all_cont | no disponible | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| pi05_base (openpi) | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face / GitHub openpi |
| Modelos por tarea del mismo autor (YAM) | no disponible | no disponible | no disponible | no disponible | Referenciados en la model card, sin datos |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Especialización extrema: solo funciona con el embodiment YAM y con las 14 tareas y prompts exactos de entrenamiento; fuera de ese dominio no hay garantía de comportamiento.
- Dependencia del prompt: la model card exige usar el prompt de entrenamiento exacto, lo que limita la robustez ante variaciones de lenguaje.
- Sin licencia declarada: no se especifican términos de uso comercial, por lo que su explotación en producción requiere aclaración previa con el autor.
- Sin benchmarks ni métricas de éxito: no hay evidencia publicada de tasa de acierto por tarea, lo que impide evaluar su calidad frente a alternativas.
- Riesgo de sobreajuste al rig: 813 episodios para 14 tareas implican pocos datos por tarea, con posible degradación ante cambios de iluminación, cámara o calibración.
- Configuración no upstream: requiere aplicar un parche sobre un commit concreto de openpi (215abfb), lo que añade fragilidad ante actualizaciones del repositorio.
- Sin `train_state`: no es posible reanudar el entrenamiento tal cual; solo sirve para inferencia o como inicialización.
- Idiomas: los prompts están en inglés y no se declara soporte multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/ElbowPop/pi05_yam_all_cont
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Parche de configuración: `openpi_yam_215abfb.patch` incluido en el propio repositorio de Hugging Face
