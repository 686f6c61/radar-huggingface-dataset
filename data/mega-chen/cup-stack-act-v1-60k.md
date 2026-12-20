# mega-chen/cup-stack-act-v1-60k

## Resumen

`mega-chen/cup-stack-act-v1-60k` es una política de imitación basada en ACT (Action Chunking Transformer) entrenada por el autor `mega-chen` para la tarea de apilado de vasos en un entorno de simulación robótica. Forma parte del proyecto académico Physical AI 2026 y se distribuye como checkpoint de LeRobot 0.4.4 en formato safetensors, con 51,7 millones de parámetros y un tamaño de repositorio de 0,2 GB.

El modelo resuelve el problema de generar secuencias de acciones de manipulación a partir de observaciones de estado y dos cámaras (frontal y de muñeca). Se trata de una política base ("Policy A") entrenada sobre el conjunto de datos v1 (117 episodios, 90.675 fotogramas a 60 fps) antes de la ampliación de cobertura de poses de objeto que dio lugar al dataset v2. No es, por tanto, la política final del proyecto.

Su relevancia es acotada: es un checkpoint de referencia de bajo coste computacional (entrenamiento de ~1 h 25 min) útil para comparar líneas base de imitación robótica y para reproducir el pipeline de LeRobot en tareas de apilado de vasos. No está pensado para despliegue en robots reales ni para tareas fuera de distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con VAE y backbones ResNet18 |
| Parametros totales | 51.673.736 (~51,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; sin ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | other |
| Formato de pesos | safetensors (checkpoint LeRobot: `config.json`, `model.safetensors`, pre/postprocesadores) |

## Arquitectura y entrenamiento

La arquitectura es un Action Chunking Transformer con encoder de 4 capas y decoder de 1 capa, `dim_model=512`, 8 cabezas de atención, `dim_feedforward=3200` y dropout de 0,1. Incorpora un VAE con `latent_dim=32` y `kl_weight=10.0`. La percepción visual se apoya en dos backbones ResNet18 preentrenados con `IMAGENET1K_V1`, uno por cámara (`front` y `wrist`, 480×640×3). La entrada de estado es un vector de 9 dimensiones (7 articulaciones del brazo más 2 de la pinza) y la salida es una acción de 8 dimensiones. El chunking de acciones usa `chunk_size=100` y `n_action_steps=100`. La normalización es MEAN_STD para las características visuales, de estado y de acción, y el entrenamiento se realizó sin AMP ni PEFT.

El entrenamiento se llevó a cabo con LeRobot 0.4.4 sobre el dataset `mega-chen/cup-stack-eval-v1` (revisión `1b47ad51f0fa34a945eef4cbbef933cb8b188e6f`), compuesto por 117 episodios, 90.675 fotogramas, 775 fotogramas por episodio a 60 fps, con perfiles alineados a evaluación (cajas de posición amplias, iluminación de 2500–8000 y temperatura de color de 3000–6500 K, pesos de referencia 0,5/0,5; 120 intentos con 117 éxitos y 3 fallos). Se usó AdamW con tasa de aprendizaje `1e-5` (backbone `1e-5`), weight decay `1e-4`, grad clip norm 10,0, batch size 8, 4 workers y semilla 1000. El entrenamiento duró 60.000 pasos (~5,3 épocas), con un tiempo de pared aproximado de 1 h 25 min y una pérdida final de ~0,037. No se aplicó aumento de imágenes ni se activó W&B.

## Capacidades

- Generación de acciones de manipulación robótica en espacio de 8 dimensiones condicionada por estado articular y observaciones de dos cámaras.
- Chunking de acciones de 100 pasos, lo que permite ejecutar secuencias largas sin replanificación a cada paso.
- Percepción visual dual (cámara frontal y de muñeca) mediante ResNet18.
- Condicionamiento multimodal estado + imagen (no hay condicionamiento por texto: ACT ignora instrucciones lingüísticas).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: VAE latente para modelar la multimodalidad de demostraciones; política de imitación entrenada específicamente para la tarea `HCIS-CupStacking-EvalAligned-SingleArm-v0`.

## Casos de uso

- Línea base de imitación robótica en simulación: sirve para comparar el rendimiento de una política ACT entrenada con 117 episodios frente a variantes posteriores (por ejemplo, Policy B con dataset v2) en la tarea de apilado de vasos del entorno de evaluación Physical AI 2026.
- Reproducción del pipeline LeRobot: el repositorio incluye `config.json`, `train_config.json` y los procesadores de pre/postnormalización, lo que permite reproducir el entrenamiento con LeRobot 0.4.4 y verificar la pérdida final (~0,037) y el número de pasos (60.000).
- Estudio de cobertura de datos: al ser un checkpoint previo a la ampliación de cobertura de poses de `blue_cup`, resulta útil para analizar cómo la ausencia de esa celda afecta al comportamiento de la política.
- Investigación en chunking de acciones: con `chunk_size=100` y `n_action_steps=100`, el modelo permite estudiar el efecto del horizonte de predicción en tareas de manipulación de precisión.
- Evaluación de percepción dual: el uso de dos cámaras (frontal y de muñeca) con ResNet18 permite experimentar con fusiones de observaciones visuales en políticas de imitación.
- Docencia y prototipado académico: el coste de entrenamiento (~1 h 25 min) y el tamaño (0,2 GB) lo hacen adecuado para prácticas de aprendizaje por imitación en entornos simulados.
- Análisis de fallos en tareas de apilado: los 3 fallos registrados en los 120 intentos del dataset permiten estudiar modos de error en la política base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados de evaluación oficiales se reportan en el informe del proyecto y que no se incluyen cifras de rendimiento no verificadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repositorio) y dos backbones ResNet18, la huella en precisión completa es del orden de unos pocos cientos de MB, pero no se proporciona una cifra oficial.
- GPU recomendadas: no disponible. Por tamaño, el modelo es ejecutable en GPUs consumer (por ejemplo, RTX 4090 o inferiores), aunque no se especifica en la información proporcionada.
- Cabe en consumer GPU: previsiblemente sí, dado el tamaño de parámetros, pero no confirmado en la model card.
- Opciones de despliegue: LeRobot 0.4.4 (librería declarada en `library_name`); no se indican otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mega-chen/cup-stack-act-v1-60k` (Policy A) | 51,7 M | no aplica | no publicado | other | Hugging Face, 8 descargas |
| Policy B (dataset v2, mencionada en la model card) | no disponible | no aplica | no disponible | no disponible | reportada por separado, no enlazada |
| `etracs14/phyai26-cs` (dataset de comparación externo) | no aplica (dataset) | no aplica | no disponible | no disponible | Hugging Face Datasets |

No se dispone de datos suficientes para una comparativa numérica con otras políticas ACT de la misma categoría; la model card solo menciona la existencia de Policy B y del dataset externo `etracs14/phyai26-cs`, sin cifras de rendimiento.

## Limitaciones y advertencias

- Entrenada únicamente con el dataset v1 (117 episodios) y sin los episodios de ampliación que cubrían la celda de pose del objeto `blue_cup`, por lo que su cobertura de poses es incompleta.
- Política ACT: ignora instrucciones o texto de tarea; el comportamiento depende solo del estado y de las observaciones de cámara.
- Diseñada exclusivamente para simulación en la tarea `HCIS-CupStacking-EvalAligned-SingleArm-v0`; no apta para despliegue en robots reales ni para tareas fuera de distribución.
- Licencia "other": no se especifican términos de uso comercial; debe consultarse con el autor antes de cualquier uso productivo.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de generalización pobre fuera del dominio de evaluación.
- Sin datos publicados de benchmarks oficiales en la model card; el rendimiento real debe consultarse en el informe del proyecto.
- Repositorio con 8 descargas y 0 likes en el momento de la consulta; ecosistema de validación muy limitado.
- El repositorio de GitHub asociado (`MegaChenTW/PHYAI-final`, rama `b_B123015003`) tenía visibilidad planificada como pública en el momento de la entrega, por lo que puede no estar accesible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mega-chen/cup-stack-act-v1-60k
- Dataset de entrenamiento: https://huggingface.co/datasets/mega-chen/cup-stack-eval-v1
- Repositorio GitHub: https://github.com/MegaChenTW/PHYAI-final (rama `b_B123015003`)
- Dataset de comparación externo mencionado: `etracs14/phyai26-cs` (revisión `95cfff3244942e420df04803f393ba3a6d5db872`)
