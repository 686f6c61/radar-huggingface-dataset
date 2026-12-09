# LiberalMind/robot-policy

## Resumen

LiberalMind/robot-policy es un checkpoint de pesos entrenados (`best.pt`) para una política de control robótico destinada al manipulador Franka Emika Panda, un brazo de 7 grados de libertad con pinza paralela. Lo publica LiberalMind, una iniciativa independiente de investigación en IA centrada en inteligencia encarnada, robótica y aprendizaje por refuerzo. El modelo no es un modelo de lenguaje: es una política neuronal que mapea observaciones del entorno a acciones de control articular.

El repositorio se limita al archivo de pesos. La model card reconoce explícitamente que el checkpoint es "un conjunto de pesos aprendidos" y que, para ejecutar la política, es necesario disponer también de la arquitectura original, el preprocesado de observaciones y el mapeo de acciones del código de entrenamiento. La hoja de ruta del proyecto lista como tareas pendientes la reconstrucción de la arquitectura, la conexión con el simulador y la evaluación de manipulación autónoma, lo que sitúa el trabajo en una fase temprana de investigación.

El entrenamiento se realizó en simulación con PyBullet sobre el modelo URDF `franka_panda/panda.urdf`. Su relevancia actual es limitada pero concreta: sirve como referencia para quienes investigan políticas de manipulación en entornos simulados y como ejemplo de publicación de pesos de robótica en Hugging Face, aunque su utilidad práctica queda condicionada a la disponibilidad del código de arquitectura, que no se incluye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal; arquitectura no publicada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de la model card; no aplica a la tarea) |
| Licencia | other |
| Formato de pesos | PyTorch `.pt` (checkpoint `best.pt`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red. Se indica únicamente que se trata de una política neuronal entrenada mediante aprendizaje por refuerzo (pipeline `reinforcement-learning`) para controlar un Franka Emika Panda de 7 grados de libertad con pinza paralela. El entorno de entrenamiento es PyBullet, con paso de simulación de 1/240 s y gravedad estándar de -9,81 m/s². No se especifican el número de tokens, episodios, pasos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, algo que en cualquier caso no aplica a este tipo de política.

El checkpoint se distribuye como un diccionario de PyTorch que debe cargarse con `torch.load(..., weights_only=False)`. La model card advierte que la integración completa requiere respetar exactamente el formato de observación, la normalización, la dimensionalidad de salida y las convenciones de control usadas durante el entrenamiento. El bucle de inferencia descrito es: simulación, observación, política neuronal, predicción de acción, control articular, física y siguiente estado. No se documentan innovaciones técnicas como decodificación especulativa ni atención lineal, ya que no se trata de un modelo generativo.

## Capacidades

- Control de un manipulador Franka Emika Panda de 7 grados de libertad con pinza paralela en simulación PyBullet.
- Predicción de acciones de control articular a partir de observaciones del entorno, condicionada al formato de observación del entrenamiento.
- Aprendizaje por refuerzo aplicado a manipulación robótica (categoría `robot-manipulation`, `robot-control`).
- Integración en pipelines de investigación en inteligencia encarnada y agentes autónomos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No dispone de capacidades multilingües, visión, audio ni modo de razonamiento explícito.
- No se documentan capacidades de generalización fuera del entorno de entrenamiento.

## Casos de uso

- Investigación en aprendizaje por refuerzo para manipulación: el checkpoint sirve como punto de partida para reproducir o comparar políticas sobre el Panda en PyBullet, siempre que se reconstruya la arquitectura y el preprocesado.
- Docencia y formación en robótica simulada: permite ilustrar el ciclo observación-acción-física con un brazo de 7 grados de libertad en un entorno gratuito como PyBullet.
- Pruebas de integración de simulación: útil para validar pipelines de carga de pesos, normalización de observaciones y mapeo de acciones antes de entrenar políticas propias.
- Evaluación comparativa de controladores: puede actuar como referencia base frente a controladores clásicos (cinemática inversa, PD) en tareas de alcance y posicionamiento.
- Prototipado de transferencia sim-a-real: como paso previo a experimentos de transferencia al hardware Franka, aunque la model card lista esta fase como pendiente.
- Reproducibilidad de publicaciones: al estar los pesos en Hugging Face con descarga programática vía `hf_hub_download`, facilita la verificación de resultados en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, recompensas medias, curvas de aprendizaje ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,1 GB, por lo que los pesos son pequeños y previsiblemente caben en cualquier GPU consumer, aunque el dato exacto de memoria no se publica.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint, una GPU consumer moderna (por ejemplo, serie RTX 30/40) sería suficiente en la práctica.
- Cabe en GPU consumer: sí, a tenor del tamaño del repositorio (0,1 GB), aunque no se confirma oficialmente.
- Opciones de despliegue: PyTorch nativo con `torch.load`, más PyBullet para la simulación. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye políticas comparables de otros autores, ni datos de rendimiento que permitan establecer una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio contiene solo el checkpoint `best.pt`; sin la arquitectura, el preprocesado de observaciones y el mapeo de acciones, la política no es ejecutable.
- La hoja de ruta marca como pendientes la reconstrucción de la arquitectura, la conexión con el simulador y la evaluación de manipulación autónoma, por lo que no hay evidencia publicada de funcionamiento en bucle cerrado.
- El script de ejemplo de la model card es una prueba de humo con una pose articular predefinida, no una ejecución de la política entrenada.
- No se documentan sesgos, pero al ser una política entrenada en simulación, es esperable una brecha de realidad (sim-to-real gap) no cuantificada.
- No se especifican limitaciones de contexto ni de idioma porque no aplican; la etiqueta `en` es meramente administrativa.
- La licencia es "other": no se detallan los términos de uso comercial, por lo que debe consultarse al autor antes de cualquier despliegue productivo.
- El proyecto está en fase de investigación y tiene un volumen muy bajo de adopción (39 descargas, 1 like en el momento de la consulta), lo que reduce la validación comunitaria.
- No debe tratarse como un modelo de lenguaje ni usarse para tareas de generación de texto, código o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiberalMind/robot-policy
- PyBullet (entorno de simulación): https://pybullet.org
- Repositorio de pybullet_data y URDF de Franka Panda: https://github.com/bulletphysics/bullet3
- Documentación de Hugging Face Hub para descarga de checkpoints: https://huggingface.co/docs/huggingface_hub
- Franka Emika Panda (plataforma robótica): https://www.franka.de
