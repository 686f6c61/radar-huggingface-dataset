# Hammington/smolvla-lift-v4-real-005600

## Resumen

`Hammington/smolvla-lift-v4-real-005600` es un checkpoint de política robótica basado en SmolVLA (Vision-Language-Action) y publicado con la librería LeRobot. Lo desarrolla el usuario Hammington como ajuste fino del modelo base `lerobot/smolvla_base`, orientado a la tarea concreta de "lift up the red cube" sobre un brazo robótico SO-101. El modelo combina un backbone de visión-lenguaje SmolVLM2-500M con un cabezal de acciones que emite chunks de 50 pasos.

El entrenamiento se realizó en dos fases: 10 épocas sobre 500 episodios simulados de Lift-v4 (`Hammington/eai_sim_lift_v4_500`) y posteriormente ajuste fino sobre demostraciones reales (`Hammington/eai_real_lift`). Esta instantánea corresponde a la época 40 del entrenamiento con datos reales, paso 5.600. El modelo tiene 450.046.176 parámetros y un tamaño de repositorio de 0,9 GB.

Su relevancia es acotada pero clara: es un ejemplo reproducible de cómo adaptar un VLA open source a una tarea de manipulación física concreta, con política de imitación entrenada en simulación y transferida a un brazo real mediante LeRobot. No es un modelo de propósito general, sino una política especializada para un único brazo y una única instrucción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (backbone VLM SmolVLM2-500M + cabezal de acciones) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones se dan en inglés: "lift up the red cube") |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio LeRobot con tokenizer, normalizer y action postprocessor) |
| Modelo base | lerobot/smolvla_base |
| Tamano del repositorio | 0,9 GB |
| Entradas de imagen | observation.images.front y observation.images.wrist, 640x480 RGB |
| Estado y accion | 6 valores en convención de articulaciones SO-101, gripper al final |
| Action chunk | 50 pasos, objetivos absolutos |

## Arquitectura y entrenamiento

El modelo sigue el esquema SmolVLA: un backbone de visión-lenguaje SmolVLM2-500M-Video-Instruct (según la model card, tomado del repositorio de HuggingFaceTB) que procesa las observaciones visuales y la instrucción textual, y un cabezal que produce una secuencia de acciones. La política está configurada para dos cámaras RGB de 640x480 (frontal y de muñeca) y emite chunks de 50 acciones absolutas en el espacio de articulaciones del SO-101, con el gripper como último valor.

El entrenamiento consta de dos etapas: 10 épocas sobre 500 episodios simulados de Lift-v4 y después ajuste fino sobre demostraciones reales, con un calendario total de 40 épocas registrado en la configuración. Esta instantánea se exporta en el paso 5.600 de la fase real. El repositorio incluye el tokenizer, el normalizador y el postprocesador de acciones, pero excluye estados de optimizador y RNG, por lo que está pensado para inferencia e inicialización de nuevos ajustes finos. La model card no detalla hiperparámetros, composición del dataset ni si hubo técnicas de RL o DPO.

## Capacidades

- Política de imitación para manipulación robótica: controla el brazo derecho del SO-101 para ejecutar la instrucción "lift up the red cube".
- Procesamiento multimodal de entrada: dos cámaras RGB (frontal y de muñeca) más la instrucción en lenguaje natural.
- Generación de acciones en chunks de 50 pasos con objetivos absolutos en el espacio de articulaciones (6 valores, gripper al final).
- Integración con LeRobot: el repositorio contiene la política, el tokenizer, el normalizador y el postprocesador listos para cargar.
- Carga offline: la model card indica cómo fijar `cfg.vlm_model_name` a la ruta del subdirectorio `smolvlm2_backbone` y `cfg.load_vlm_weights = False`.
- Uso como inicialización para nuevos ajustes finos sobre otras tareas o entornos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión generalista ni audio.

## Casos de uso

- Pick-and-place en laboratorio: usar el checkpoint como política base para tareas de recogida de cubos en el brazo SO-101, aprovechando que ya está ajustado sobre demostraciones reales de Lift.
- Punto de partida para ajuste fino en nuevas tareas: inicializar un entrenamiento LeRobot con estos pesos y sustituir el dataset real por demostraciones de otra tarea (por ejemplo, apilar o empujar), reduciendo el número de episodios necesarios.
- Evaluación de transferencia sim-a-real: comparar el rendimiento de la política entrenada en simulación (500 episodios Lift-v4) frente a la ajustada con datos reales, usando esta instantánea como referencia de la fase real.
- Reproducción de experimentos: reentrenar el mismo pipeline con los datasets `Hammington/eai_sim_lift_v4_500` y `Hammington/eai_real_lift` para validar la receta de 40 épocas.
- Integración en un adaptador de política de un solo brazo: cargar el directorio completo como checkpoint en el adaptador del proyecto, con las dos cámaras mapeadas a camera 1 y camera 2.
- Docencia y prototipado de VLA: servir como ejemplo mínimo de 450M parámetros para explicar cómo un backbone VLM se acopla a un cabezal de acciones en LeRobot.
- Inferencia offline en un puesto de trabajo: cargar el backbone desde disco con `load_vlm_weights = False` para evitar descargas en entornos sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ningún resultado de evaluación en hardware para esta instantánea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 450M parámetros en safetensors y un repositorio de 0,9 GB, la huella en memoria es del orden de unos pocos GB en precisión completa, pero no se documenta una cifra oficial.
- GPU recomendadas: no disponible. La model card no especifica hardware de entrenamiento ni de inferencia.
- Cabe en GPU de consumo: no confirmado; no hay datos publicados al respecto.
- Opciones de despliegue: LeRobot (carga del repositorio completo como checkpoint del adaptador de política de un solo brazo); carga offline del backbone SmolVLM2 desde el subdirectorio `smolvlm2_backbone`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hammington/smolvla-lift-v4-real-005600 | 450.046.176 | no disponible | Lift de cubo rojo en SO-101 | no disponible | Hugging Face (0 descargas, 0 likes) |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | Base VLA para ajuste fino | no disponible | Hugging Face (modelo base citado) |
| SmolVLM2-500M-Video-Instruct | no disponible en la informacion | no disponible | VLM de vídeo/imagen | no disponible | Hugging Face (backbone citado) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a su rol en la cadena de entrenamiento.

## Limitaciones y advertencias

- Alcance muy restringido: la política está entrenada para una única instrucción ("lift up the red cube") y un único brazo (SO-101, brazo derecho). No se espera generalización a otras tareas, objetos o morfologías.
- Sin evaluación en hardware: la model card declara que no se reclama ningún resultado de evaluación física para esta instantánea, por lo que el rendimiento real es desconocido.
- Licencia no disponible: no se indica la licencia del repositorio, lo que impide confirmar si el uso comercial está permitido.
- Idiomas no disponibles: la instrucción de entrenamiento está en inglés; no hay evidencia de soporte multilingüe.
- Riesgo de alucinación en el sentido de acciones fuera de distribución: al ser una política de imitación, entradas visuales o instrucciones distintas de las vistas en entrenamiento pueden producir acciones erráticas.
- Dependencia de la convención de articulaciones: el estado y la acción usan 6 valores en la convención del curso SO-101 con el gripper al final; cualquier discrepancia en el orden o la escala invalida el control.
- Exportación parcial: el repositorio excluye estados de optimizador y RNG, por lo que no permite reanudar el entrenamiento exactamente desde el paso 5.600.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni validación independiente.
- Requiere el adaptador de política de un solo brazo del proyecto LeRobot y el mapeo explícito de `observation.images.front` y `observation.images.wrist` a camera 1 y camera 2.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hammington/smolvla-lift-v4-real-005600
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Backbone VLM citado: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct/tree/4cde9d208e19519c36917aa170fffc7e381aa0ad
- Dataset simulado: https://huggingface.co/datasets/Hammington/eai_sim_lift_v4_500
- Dataset real: https://huggingface.co/datasets/Hammington/eai_real_lift
