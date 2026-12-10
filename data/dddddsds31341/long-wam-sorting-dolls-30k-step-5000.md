# dddddsds31341/Long-WAM-Sorting-Dolls-30k-Step-5000

## Resumen

Long-WAM Sorting Dolls 30k Step 5000 es un checkpoint de inferencia derivado por fine-tuning del modelo Efficient-Large-Model/Long-WAM-YAM, publicado por el usuario dddddsds31341. Se trata de un modelo de política robótica (pipeline `robotics`) entrenado para una única tarea de manipulación: colocar cinco muñecas rusas en fila, de menor a mayor, de izquierda a derecha. El checkpoint corresponde al paso de optimizador 5.000 de un entrenamiento de 30.000 pasos, y se distribuye como pesos de evaluación, no como estado completo de reanudación de entrenamiento.

El modelo parte de la familia Long-WAM (World-Action Model), orientada a la predicción de acciones en robótica con historial temporal largo (P48) y chunks de acción de 32 pasos. La entrada combina tres cámaras (top_head, hand_left, hand_right) con un estado propioceptivo de 14 dimensiones (6 articulaciones + pinza por brazo), y la salida son objetivos absolutos de articulación y pinza en unidades originales del gripper.

La relevancia de esta ficha es acotada: no es un modelo de propósito general, sino un artefacto de investigación reproducible para una tarea concreta, con 100 demostraciones y 168.126 fotogramas de entrenamiento. El autor no declara tasa de éxito ni rendimiento en validación, por lo que cualquier evaluación debe realizarse por cuenta propia con el código incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Long-WAM (World-Action Model) sobre base Efficient-Large-Model/Long-WAM-YAM; no se detalla la topología interna en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (historial de observaciones P48 y chunk de acción de 32 pasos) |
| Tipos de cuantizacion | no disponible (pesos en BF16 durante entrenamiento; `model.pt` con `torch_dtype` declarado) |
| Idiomas soportados | no disponible (el modelo recibe instrucciones de tarea en texto, presumiblemente inglés; no se declara cobertura multilingüe) |
| Licencia | other (remite a la licencia del modelo base) |
| Formato de pesos | `model.pt` (PyTorch), más `config.yaml`, `dataset_stats.json` y `requirements-sip.txt`; requiere VAE Wan2.2, codificador de texto UMT5 y tokenizer aparte |

## Arquitectura y entrenamiento

El checkpoint es un fine-tuning de Efficient-Large-Model/Long-WAM-YAM, un modelo de la familia Long-WAM que combina un codificador de texto (UMT5) y un VAE (Wan2.2) con un cabezal de predicción de acciones. La política consume tres flujos de cámara en resolución 384 x 320, un historial de 48 observaciones (P48) y emite chunks de 32 acciones. El estado propioceptivo se codifica mediante un módulo `proprio_encoder` y la salida se normaliza con z-score específico de la tarea, sin recorte de valores normalizados, usando las estadísticas del propio run (`dataset_stats.json`).

El entrenamiento se realizó sobre el dataset `dddddsds31341/sorting-dolls-lerobot` (revisión ffca92a), con 100 demostraciones y 168.126 fotogramas. Se usaron cuatro GPU A100, batch de 12 por GPU con acumulación 1 (batch global 48), LR constante 1e-5, AdamW con weight decay 0.01, semilla 42, precisión BF16 y ZeRO-1. La instrucción de tarea es fija: «Arrange the five Russian dolls upright in a row from smallest to largest, from left to right». No se documenta RLHF, DPO ni innovaciones adicionales más allá del esquema de historial largo y chunking de acciones.

## Capacidades

- Generación de acciones robóticas de manipulación en espacio articular absoluto (14 dimensiones: 6 articulaciones + pinza por brazo).
- Control bimano coordinado con retroalimentación visual de tres cámaras.
- Condicionamiento por instrucción de tarea en lenguaje natural (una única instrucción en el entrenamiento).
- Predicción de chunks de acción de 32 pasos con historial de 48 observaciones.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso más allá de la ejecución de la política.
- No se declara capacidad multilingüe, de visión general, de código ni matemáticas.
- No se declara modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Evaluación reproducible de políticas robóticas: cargar `model.pt` con `longwam.inference.load_run_config` y `load_model` (con `expected_step=5000`) para reproducir el comportamiento del paso 5.000 en un entorno de laboratorio con las tres cámaras y el robot adecuados.
- Investigación en manipulación bimana: servir como punto de comparación frente a otros checkpoints de la misma familia Long-WAM en la tarea de ordenación de muñecas.
- Estudio de escalado de pasos de entrenamiento: al existir un entrenamiento de 30.000 pasos, este checkpoint de 5.000 permite analizar la curva de aprendizaje comparando con pasos posteriores.
- Reentrenamiento o fine-tuning adicional: los pesos y el `config.yaml` permiten partir de este estado para adaptar la política a variantes de la tarea (por ejemplo, distinto número de objetos o disposición inicial).
- Docencia y divulgación en robótica de imitación: el paquete incluye código, estadísticas y requisitos, lo que facilita reproducir el pipeline completo en un curso o taller.
- Validación de infraestructura de inferencia: comprobar la integración de VAE Wan2.2, UMT5 y tokenizer en una máquina de evaluación antes de desplegar políticas más grandes.
- Análisis de robustez perceptual: evaluar cómo responde la política ante cambios de iluminación, oclusión o posición de cámara respecto al dataset original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no se reclama tasa de éxito del robot ni rendimiento en conjuntos retenidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,0 GB y los pesos se distribuyen en `model.pt` en el `torch_dtype` declarado, por lo que se requiere al menos espacio para pesos más activaciones del VAE Wan2.2 y del codificador UMT5.
- GPU recomendadas: el entrenamiento usó cuatro A100; para inferencia se recomienda una A100 o H100 por margen, aunque no se especifica un mínimo oficial.
- ¿Cabe en GPU de consumo? No confirmado. Dado el tamaño del repositorio y la necesidad de cargar VAE y codificador de texto adicionales, es probable que requiera GPUs de gama alta con 24 GB o más, pero no hay dato oficial.
- Opciones de despliegue: el paquete oficial es el código incluido en `code.zip` (checkout de Long-WAM, funciones `load_run_config` y `load_model`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Long-WAM Sorting Dolls 30k Step 5000 | no disponible | P48 / chunk 32 | Ordenar muñecas rusas (bimanual) | other | Hugging Face, 16 descargas |
| Efficient-Large-Model/Long-WAM-YAM (base) | no disponible | no disponible | Política robótica general (base) | other | Hugging Face |
| Otros checkpoints de la familia Long-WAM | no disponible | no disponible | Tareas específicas | other | no disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está especializado en una única tarea e instrucción; no generaliza a otras tareas sin reentrenamiento.
- No se declara tasa de éxito ni validación en conjuntos retenidos; el rendimiento real es desconocido.
- El estado de entrenamiento no es reanudable: `model.pt` no incluye optimizador, scheduler ni estado RNG.
- Requiere assets externos no incluidos (VAE Wan2.2, UMT5, tokenizer) y adaptación manual de rutas de modelo, estadísticas y caché en la máquina de evaluación.
- La normalización z-score es específica de este run; usar estadísticas distintas invalida las predicciones.
- Licencia «other» que remite a la del modelo base; es imprescindible revisar los términos de Efficient-Large-Model/Long-WAM-YAM antes de cualquier uso comercial.
- Riesgo de alucinación en el sentido de acciones fuera de distribución ante escenas no vistas; no hay evaluación de robustez publicada.
- Sesgos conocidos: no documentados, pero el dataset de 100 demostraciones puede introducir sesgos de posición, iluminación y configuración del robot.
- El repositorio excluye datasets, checkpoints, entornos, cachés, logs y secretos; no es un paquete autónomo listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dddddsds31341/Long-WAM-Sorting-Dolls-30k-Step-5000
- Modelo base: https://huggingface.co/Efficient-Large-Model/Long-WAM-YAM
- Dataset de entrenamiento: https://huggingface.co/datasets/dddddsds31341/sorting-dolls-lerobot
- Licencia del modelo base: https://huggingface.co/Efficient-Large-Model/Long-WAM-YAM (sección de licencia)
