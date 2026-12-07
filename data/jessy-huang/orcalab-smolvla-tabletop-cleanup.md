# Jessy-Huang/orcalab-smolvla-tabletop-cleanup

## Resumen

OrcaLab SmolVLA Tabletop Cleanup es una política de control robótico entrenada mediante imitación para el proyecto OrcaLab de un robot de servicio bimanual dedicado a tareas de recogida y ordenación sobre una mesa. Lo desarrolla Jessy-Huang y se publica bajo licencia MIT en Hugging Face. No es un modelo de lenguaje generalista: es un checkpoint de política (policy) que consume tres cámaras RGB, el estado del robot y una instrucción textual corta, y emite comandos de pose y pinza para el brazo activo.

El modelo se construye sobre SmolVLA, la arquitectura de visión-lenguaje-acción de LeRobot, con el backbone visual-lingüístico SmolVLM2-500M-Video-Instruct. El artefacto publicado contiene unos 450 millones de parámetros en tensores (mezcla de BF16 y FP32) y corresponde a la instantánea de entrenamiento en el paso 50.000, sobre un conjunto de 50 episodios y 52.542 fotogramas de demostraciones en simulación. El repositorio incluye además un segundo checkpoint afinado 15.000 pasos adicionales en `checkpoints/015000/`.

Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de un pipeline completo de manipulación de escritorio (percepción multicámara, instrucción en chino, selección de brazo, calibración de coordenadas y ejecución en simulación), y como referencia práctica para quien quiera adaptar SmolVLA a un robot bimanual con espacio de estados de 44 dimensiones. No está pensado como modelo de inferencia genérica ni como servicio online.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción), backbone SmolVLM2-500M-Video-Instruct |
| Parámetros totales | 450.076.896 (tensores del checkpoint; mezcla BF16 y FP32) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; ventana de observación definida por la política) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors BF16/FP32; no se documentan variantes GGUF ni INT8) |
| Idiomas soportados | en, zh (instrucciones de tarea; el parseo de chino lo realiza el código acompañante, no la política) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), más procesadores y normalizadores en safetensors/JSON |
| Snapshot de entrenamiento | paso 050000 (raíz) y checkpoint afinado 015000 en `checkpoints/015000/` |
| Entradas | 3 cámaras RGB (left→camera1, right→camera2, head→camera3), estado del robot, texto de tarea |
| Salidas | acción de 8 dimensiones: xyz (3) + cuaternión xyzw (4) + comando de pinza (1) |
| Dimensión de estado | 44 en datos y runner; feature declarada como [6] con padding interno a max_state_dim=64 |
| Dataset de entrenamiento | `Jessy-Huang/orcalab-tabletop-cleanup`, 50 episodios, 52.542 fotogramas |
| Tamaño del repositorio | 2,2 GB (sin el backbone externo de ~1,9 GiB) |
| Librería | lerobot |
| Pipeline | robotics |

## Arquitectura y entrenamiento

SmolVLA combina un backbone visión-lenguaje (SmolVLM2-500M-Video-Instruct) con una cabeza de política que transforma la representación multimodal y el estado del robot en una acción continua de 8 dimensiones. El modelo procesa tres flujos de imagen simultáneos con un mapeo fijo de cámaras (izquierda, derecha y cabeza), un vector de estado que en la práctica es de 44 dimensiones y una instrucción textual breve del tipo `pick the medbox`. Internamente el estado se rellena (padding) hasta `max_state_dim=64`; conviene notar que la configuración y los metadatos del processor siguen declarando `state shape=[6]` mientras que el normalizador opera en 44 dimensiones, una inconsistencia que el autor conserva deliberadamente para no alterar los pesos ni los estadísticos originales.

El entrenamiento es por imitación supervisada sobre 50 episodios y 52.542 fotogramas de demostraciones en simulación. Los parámetros registrados en la configuración son `steps=50000`, `batch_size=8`, `seed=1000`, `resume=true`, con referencia a una instantánea 010000 que no se incluye en el repositorio. No se documenta uso de RLHF, DPO ni un pipeline de refuerzo; tampoco se publican el optimizador, el estado del generador aleatorio ni los registros completos de entrenamiento, por lo que no es posible reanudar el proceso exacto desde los ficheros liberados. La versión de `checkpoints/015000/` se inicializa desde la política de 50.000 pasos y se afina 15.000 pasos más; no es una instantánea temprana del entrenamiento original.

El repositorio no redistribuye el backbone VLM (aproximadamente 1,9 GiB); en `BACKBONE.json` se documenta la versión emparejada y los hashes de 11 ficheros, verificados contra el commit `7b375e1b73b11138ff12fe22c8f2822d8fe03467` del modelo upstream. La inferencia requiere el directorio completo: pesos, `policy_preprocessor.json`, `policy_postprocessor.json`, los safetensors de normalización y el tokenizador.

## Capacidades

- Predicción de acciones de manipulación de escritorio: pose objetivo (xyz + cuaternión) y apertura/cierre de pinza para el brazo activo.
- Percepción multimodal con tres cámaras RGB simultáneas, con orden de canales fijo y sensible a cambios.
- Condicionamiento por instrucción textual corta en inglés y chino (por ejemplo, `pick the medbox`), con el parseo de chino delegado al código acompañante.
- Control de robot bimanual: la política predice para el brazo activo, mientras que la selección de brazo la resuelve el runner.
- Integración con flujos de imitación de LeRobot: carga de política, preprocesador, posprocesador y normalizadores.
- Ejecución en simulación OrcaLab/OrcaGym 26.9.1, con scripts de rollout (`scripts/train/rollout_smolvla.py`).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes conversacionales ni generación de texto libre; no es un modelo de chat.

## Casos de uso

- Investigación en imitación visuomotora: reproducir un pipeline completo de SmolVLA sobre un robot bimanual con estado de 44 dimensiones, útil para estudiar el desajuste entre la feature declarada y el normalizador real.
- Recolección y reutilización de demostraciones: el par modelo+dataset (`orcalab-tabletop-cleanup`, 50 episodios, 52.542 fotogramas) sirve como base para añadir episodios y reentrenar con LeRobot.
- Evaluación de manipulación de escritorio en simulación: recogida de objetos tipo `medbox` y depósito en cesta, con validación de la cadena percepción-acción antes de transferir a hardware.
- Comparación de checkpoints: la coexistencia del snapshot 50k y del afinado 15k permite estudiar el efecto del ajuste fino adicional sobre la calidad de las demostraciones, aunque sin evaluación condicionada unificada.
- Base para adaptación a otros objetos o escenas: al ser una política condicionada por texto, puede reentrenarse sobre nuevas instrucciones y configuraciones de cámara manteniendo el backbone SmolVLM2.
- Docencia y divulgación técnica: ejemplo tangible de VLA pequeño (450 M de parámetros de política más un VLM de 500 M) ejecutable en un entorno de simulación con assets propios.
- Integración en un stack de robot de servicio: el modelo encaja como módulo de manipulación dentro de un flujo mayor (navegación por ruta fija, calibración de coordenadas, control de simulación) que aporta el repositorio de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el conjunto de entrenamiento carece de partición independiente de validación o test, y que esta publicación no declara tasas de éxito revalidadas, rendimiento en robot real ni generalización a escenas no vistas. Que los pesos se lean correctamente y no contengan NaN ni Inf no equivale a una validación funcional de la tarea.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, el checkpoint de política ocupa 2,2 GB en el repositorio y el backbone externo ronda 1,9 GiB; la inferencia completa requiere cargar ambos más los tensores de normalización.
- GPU recomendadas: no documentadas por el autor. El preprocesador está fijado a CUDA, por lo que se asume una GPU NVIDIA con CUDA operativo; ejecutar solo con `--device cpu` no garantiza eliminar la dependencia de CUDA.
- GPU de consumo: no confirmado. Por tamaño, una GPU con 8-12 GB de VRAM podría albergar política y backbone, pero no hay cifras publicadas ni pruebas reportadas.
- Despliegue: no es compatible con servidores de inferencia genéricos (vLLM, TGI, Ollama, llama.cpp). La vía prevista es el runner del proyecto (`scripts/train/rollout_smolvla.py`), la consola web o la línea de comandos del repositorio, con LeRobot y OrcaLab/OrcaGym 26.9.1.
- Requisitos de entorno: Windows, Python 3.12, escena y assets de OrcaLab, dataset de entrenamiento para calibración de coordenadas y muestras de replay de `examples/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrcaLab SmolVLA Tabletop Cleanup | 450 M (política) + backbone SmolVLM2-500M | 3 cámaras + estado 44D + texto | Manipulación de escritorio bimanual en simulación | MIT | Hugging Face, ModelScope, GitHub/Gitee |
| SmolVLA (LeRobot, referencia genérica) | ~450 M | Configuración estándar de LeRobot | Manipulación general con VLA pequeño | no disponible en la información proporcionada | LeRobot |
| SmolVLM2-500M-Video-Instruct | ~500 M | Video/imagen + texto | VLM base, sin cabeza de acción | no disponible en la información proporcionada | Hugging Face (HuggingFaceTB) |
| Políticas tipo ACT / Diffusion Policy | no disponible | Estado + imágenes | Imitación robótica | no disponible | LeRobot |

La comparación cuantitativa con alternativas no está disponible: no hay benchmarks publicados para este checkpoint ni métricas de éxito que permitan situarlo frente a otras políticas de manipulación.

## Limitaciones y advertencias

- Sin partición de validación o test: no se declaran tasas de éxito, rendimiento en robot real ni generalización a escenas desconocidas.
- Inconsistencia de dimensión de estado: la configuración y los metadatos del processor declaran `state shape=[6]` mientras que el normalizador usa 44 dimensiones; alterar los estadísticos exige revalidar todo el pipeline.
- Dependencia fuerte del entorno: el modelo requiere escena, calibración de coordenadas, puente de coordenadas y código de control concretos; no incluye navegación general, comprensión lingüística en chino ni estrategia de transporte de cesta entre mesas.
- Dependencia de CUDA en el preprocesador: `--device cpu` no garantiza ejecución sin CUDA.
- Orden de cámaras crítico: modificar el mapeo left/right/head cambia el significado de las entradas y degrada la política.
- No reproducible desde cero: faltan el snapshot 010000, el optimizador, el estado RNG y los registros completos de entrenamiento.
- Backbone no incluido: hay que descargar SmolVLM2-500M-Video-Instruct por separado y conservar el nombre de directorio; el runner lo relocaliza mediante `models_root`.
- Descarga: usar `ignore_patterns=["checkpoints/**"]` si solo se desea el snapshot 50k y evitar arrastrar el checkpoint afinado y su estado de entrenamiento.
- Sesgos y alucinación: no hay evaluación de sesgos; en políticas de imitación el fallo típico es la ejecución de acciones fuera de distribución ante objetos o iluminación no vistos, no la alucinación textual.
- Licencia MIT para el modelo y el código, pero los assets de simulación, el backbone y el código de terceros mantienen sus licencias originales; los assets de simulación no se incluyen en el repositorio.
- El ejemplo genérico de LeRobot/SO-101 que genera Hugging Face no es aplicable a este flujo bimanual de OrcaLab.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jessy-Huang/orcalab-smolvla-tabletop-cleanup
- Modelo en ModelScope: https://modelscope.cn/models/jessy888/orcalab-smolvla-tabletop-cleanup
- Dataset en Hugging Face: https://huggingface.co/datasets/Jessy-Huang/orcalab-tabletop-cleanup
- Dataset en ModelScope: https://modelscope.cn/datasets/jessy888/orcalab-tabletop-cleanup
- Código en GitHub: https://github.com/Jessy-Huang/orcalab-service-robot
- Código en Gitee: https://gitee.com/jessy-huang/orcalab-service-robot
- Registro de configuración y compatibilidad: https://github.com/Jessy-Huang/orcalab-service-robot/blob/main/docs/CONFIG_REVIEW_20261103.md
- Backbone SmolVLM2-500M-Video-Instruct: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- OrcaLab (松应科技): https://www.orca3d.cn/
