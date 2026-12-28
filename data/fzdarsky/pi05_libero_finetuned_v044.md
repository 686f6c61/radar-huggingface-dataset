# fzdarsky/pi05_libero_finetuned_v044

## Resumen

π₀.₅ (Pi05) es un modelo Vision-Language-Action (VLA) desarrollado originalmente por Physical Intelligence, disenado para ejecutar tareas robóticas de horizonte largo en entornos del mundo real no vistos durante el entrenamiento. Este checkpoint concreto, `fzdarsky/pi05_libero_finetuned_v044`, es un ajuste fino sobre el modelo base `lerobot/pi05_libero_base` entrenado y evaluado sobre las tareas del benchmark LIBERO, publicado por el usuario fzdarsky a traves de la libreria LeRobot de Hugging Face.

El modelo combina percepción visual multi-vista, estado propioceptivo del robot (posicion y orientacion del efector final, apertura de pinza) y, opcionalmente, instrucciones en lenguaje natural para predecir acciones continuas de control. Su relevancia radica en que ofrece un pipeline abierto y reproducible de imitacion robótica sobre Franka Panda, con pesos en safetensors compatibles con LeRobot, lo que permite fine-tuning sobre datasets propios sin depender de infraestructura propietaria.

Con 3.616.757.520 parámetros y un repo de 7,5 GB, el modelo esta orientado a investigacion en manipulacion robotica y despliegue sobre hardware con GPU dedicada; la model card advierte de que solo el cabezal de acciones por flow matching esta soportado, y que otros componentes del trabajo original (prediccion de subtareas, tokenizacion de acciones, RL) no fueron liberados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en google/paligemma-3b-pt-224 con cabezal de acciones por flow matching |
| Parametros totales | 3.616.757.520 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 sugeridos para entrenamiento) |
| Idiomas soportados | Ingles (instrucciones opcionales) |
| Licencia | Gemma |
| Formato de pesos | safetensors (libreria LeRobot, pipeline robotics) |

## Arquitectura y entrenamiento

π₀.₅ es un modelo Vision-Language-Action que parte de un backbone vision-lenguaje (el contrato fisico del modelo referencia `google/paligemma-3b-pt-224` en su revision `35e4f46485b4d07967e7e9935bc3786aad50687c`) y le anade un cabezal de acciones continuo entrenado con objetivo de flow matching. Las entradas son imagenes multi-vista (camara exterior `agentview`, camara de muneca `wrist`, y una camara opcional `empty_camera_0` que, si falta, se sustituye por una mascara de fotograma negro), estado propioceptivo del robot (posicion del efector final en metros, orientacion en angulo-eje en radianes y apertura de pinza) y una instruccion de lenguaje opcional. La salida son acciones continuas en modo delta respecto al estado actual del efector final, con la pinza en modo absoluto normalizado en [-1, 1].

Segun el contrato fisico declarado en la model card, el modelo esta pensado para una plataforma Franka Panda (variante `libero_panda`, morfologia de brazo unico) a 10 Hz, con marco de referencia `base_link` y convencion de ejes ROS_FLU. El checkpoint se entrena sobre el dataset `HuggingFaceVLA/libero` mediante imitacion supervisada. La model card indica explicitamente que solo el cabezal de flow matching esta soportado en esta implementacion de LeRobot, y que componentes del trabajo original como la prediccion de subtareas, la tokenizacion de acciones o el RL no estan incluidos (aunque el equipo de LeRobot manifiesta estar trabajando en ellos). El articulo de referencia es "π0.5: A Vision-Language-Action Model with Open-World Generalization" (arXiv:2504.16054).

## Capacidades

- Generacion de acciones continuas de control robotico a partir de observaciones visuales multi-vista.
- Acondicionamiento por instruccion en lenguaje natural (opcional), en ingles.
- Percepcion visual desde camara exterior y camara de muneca simultaneamente.
- Integracion de estado propioceptivo del robot (posicion, orientacion, pinza).
- Prediccion de trayectorias de efector final en modo delta, a 10 Hz.
- Ejecucion de tareas de manipulacion del benchmark LIBERO.
- API de inferencia `select_action` y de entrenamiento `forward` sobre LeRobot.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM de texto: es un modelo de accion, no un asistente conversacional.
- No dispone de modo vision generativo, audio ni thinking mode.

## Casos de uso

- Investigacion en manipulacion robotica con LIBERO: el modelo esta entrenado y evaluado sobre las tareas de LIBERO, por lo que sirve como baseline reproducible para comparar algoritmos de imitacion sobre Franka Panda en simulacion.
- Fine-tuning sobre datasets propios de robot: la model card lo define como "base model to fine tune on your specific use case"; con `lerobot-train` se puede adaptar a tareas concretas del laboratorio o planta.
- Recoleccion de datos asistida: usar el modelo como politica inicial para teleoperar o generar rollouts que aumentar el dataset de imitacion.
- Prototipado de politicas VLA en laboratorio: pipelines de investigacion que necesitan comparar arquitecturas VLA con un checkpoint abierto y ligero (3,6 B de parametros) frente a alternativas propietarias.
- Validacion de pipelines de control a 10 Hz: comprobar infraestructura de camaras, sincronizacion y publicacion de acciones antes de entrenar politicas mas costosas.
- Benchmarking interno: emplear LIBERO como prueba de regresion para medir el impacto de cambios en preprocesado, cuantizacion o normalizacion de acciones.
- Educacion y formacion: ejemplo didactico completo de flujo LeRobot (carga de dataset, `select_action`, postprocesado) para ensenar imitacion robótica de extremo a extremo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos suman 3.616.757.520 parametros; en bfloat16 (2 bytes por parametro) implican aproximadamente 7,2 GB solo en pesos, mas activaciones y buffers, por lo que se recomienda al menos 12-16 GB de VRAM en FP16/BF16. No hay datos publicados de cuantizacion en la informacion disponible.
- GPU recomendadas: no hay recomendaciones explicitas del autor; por tamano, encaja en una RTX 4090 (24 GB), A10, L40S o A100/H100. El codigo de ejemplo usa `torch.device("cuda" if torch.cuda.is_available() else "cpu")`.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB de VRAM (RTX 4080/4090, RTX A5000), siempre que se use bfloat16 o cuantizacion adicional.
- Opciones de despliegue: libreria LeRobot (`pip install "lerobot[pi]@git+https://github.com/huggingface/lerobot.git"`), con carga via `PI05Policy.from_pretrained`; la referencia original de Physical Intelligence es `openpi`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un VLA con cabezal de acciones).
- Latencia y throughput estimados: no disponible en la informacion proporcionada; el contrato fisico declara una frecuencia de control de 10 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Platforma | Disponibilidad |
|---|---|---|---|---|---|
| fzdarsky/pi05_libero_finetuned_v044 | 3.616.757.520 | no disponible | Gemma | Franka Panda (LIBERO) | Hugging Face, 39 descargas |
| lerobot/pi05_libero_base | no disponible | no disponible | Gemma | Franka Panda (LIBERO) | Hugging Face (modelo base) |
| lerobot/pi05_libero_finetuned (checkpoint referenciado en la model card) | no disponible | no disponible | Gemma | Franka Panda (LIBERO) | Hugging Face |
| Otras arquitecturas VLA (no especificadas en la informacion disponible) | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion fiable con los datos disponibles es frente a los checkpoints base de LeRobot; no se han encontrado datos de benchmarks que permitan contrastar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Alcance limitado: solo se soporta el cabezal de acciones por flow matching; no estan incluidos la prediccion de subtareas, la tokenizacion de acciones ni el RL del trabajo original.
- Entrenado y evaluado solo en LIBERO: su generalizacion fuera de ese benchmark no esta documentada en la informacion disponible.
- Idiomas: solo ingles como lenguaje de instruccion opcional.
- Plataforma robotica concreta: el contrato fisico esta fijado a Franka Panda (variante `libero_panda`, brazo unico, 10 Hz, convencion ROS_FLU). Usarlo en otro robot requiere adaptar el dataset y reentrenar.
- Riesgo de alucinacion: como modelo de accion, el riesgo se manifiesta como acciones potencialmente invalidas o inseguras fuera de la distribucion de entrenamiento; no se han publicado evaluaciones de seguridad.
- Sesgos: no se documentan sesgos en la model card; el dataset LIBERO limita la diversidad de escenarios.
- Licencia Gemma: consultar las condiciones de uso de la Gemma License antes de uso comercial o redistribucion; la model card no detalla restricciones adicionales.
- `inference: false` en los metadatos de la model card: no se garantiza la inferencia directa en el Hub sin la libreria LeRobot.
- No hay resultados de benchmarks publicados en la informacion disponible.
- Tamano de repo de 7,5 GB: requiere espacio en disco y tiempo de descarga considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fzdarsky/pi05_libero_finetuned_v044
- Modelo base: https://huggingface.co/lerobot/pi05_libero_base
- Paper original π0.5: https://huggingface.co/papers/2504.16054
- Implementacion de referencia (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/installation
- Dataset libero (HuggingFaceVLA/libero): https://huggingface.co/datasets/HuggingFaceVLA/libero
- Repositorio LeRobot: https://github.com/huggingface/lerobot
