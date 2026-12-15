# MintIce/act_cup_v4_te

## Resumen

`MintIce/act_cup_v4_te` es una política de referencia basada en ACT (Action Chunking with Transformers) entrenada para una tarea de apilamiento de vasos (cup-stacking) con un brazo robótico Franka Panda simulado en Isaac Sim. Lo publica el usuario MintIce como parte de un proyecto de curso de robótica, dentro de la librería LeRobot de Hugging Face, y se apoya en el dataset `MintIce/cup_v4` (170 episodios).

El modelo resuelve el problema de generar trayectorias de acción continuas a partir de observaciones robóticas, empleando *temporal ensembling* en inferencia (`temporal_ensemble_coeff=0.01`, `n_action_steps=1`, `chunk_size=100`) para suavizar las predicciones de acción. Con 51,7 millones de parámetros y un repositorio de 0,2 GB en formato safetensors, es una política ligera orientada a control robótico de imitación, no a generación de texto ni a tareas de lenguaje.

Es relevante como referencia reproducible y como línea base en un curso de robótica física: el autor reporta tasas de éxito de 80/100, 79/100 y 76/100 en tres semillas distintas, y señala que la política final del proyecto es `MintIce/act_cup_v8_te`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tamano del repositorio | 0,2 GB |
| Pipeline | robotics |
| Dataset de entrenamiento | MintIce/cup_v4 (170 episodios) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT, un transformer de tipo *chunking* que predice bloques de acciones futuras (chunks de 100 pasos según la configuración de inferencia) a partir de observaciones del entorno, en lugar de generar una acción por paso. En inferencia aplica *temporal ensembling* con coeficiente 0,01 y `n_action_steps=1`, técnica que promedia las predicciones de múltiples chunks solapados para reducir el ruido en las trayectorias de control.

El entrenamiento se realizó sobre el dataset `MintIce/cup_v4`, compuesto por 170 episodios de demostración de la tarea de apilamiento de vasos con Franka Panda en Isaac Sim. Se entrenó durante 40.000 pasos con tamaño de batch 16 y semilla de entrenamiento 1000. La model card no detalla la composición exacta del dataset, el número total de tokens de acción ni si se aplicó algún tipo de refinamiento posterior (RLHF/DPO no aplica en este dominio). La innovación técnica destacable es precisamente el uso de *temporal ensembling* para estabilizar la política en tareas de manipulación.

## Capacidades

- Control robótico de manipulación: generación de trayectorias de acción continuas para un brazo Franka Panda.
- Ejecución de la tarea específica de apilamiento de vasos (cup-stacking) en entorno simulado Isaac Sim.
- Predicción de chunks de acción de longitud 100 con *temporal ensembling* para suavizado.
- Compatible con el ecosistema LeRobot de Hugging Face para entrenamiento e inferencia.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general ni multilingüismo.
- No dispone de soporte de tool calling, function calling ni agentes multi-paso.
- No dispone de modo *thinking*, audio ni otras capacidades especiales.

## Casos de uso

- Línea base para proyectos de aprendizaje por imitación: sirve como política de referencia para comparar experimentos propios de ACT en tareas de manipulación con Franka Panda, gracias a que el autor documenta semilla, pasos y configuración de inferencia.
- Reproducción de resultados en simulación: permite replicar las tasas de éxito reportadas (80/100, 79/100, 76/100 en semillas 31, 7 y 2026) en Isaac Sim para validar pipelines de evaluación propios.
- Evaluación de *temporal ensembling*: útil para estudiar el efecto del coeficiente de ensamblado (0,01) y del tamaño de chunk (100) sobre la estabilidad de la política en tareas de apilamiento.
- Docencia en robótica física: adecuado como ejemplo práctico de entrenamiento de ACT con LeRobot sobre un dataset pequeño (170 episodios), con código fuente disponible en el repositorio `physical-ai-labs`.
- Punto de partida para *fine-tuning* en tareas de apilamiento: al ser una política ligera (51,7 M de parámetros, 0,2 GB), puede ajustarse en hardware modesto para variantes de la tarea (distintos objetos, posiciones o número de vasos).
- Integración en pipelines de simulación a realidad: puede servir como política inicial para transferencia *sim-to-real* en un brazo Franka, dado que el entorno de entrenamiento es Isaac Sim y la acción se predice en chunks.
- Comparación con la política final del proyecto: permite contrastar `act_cup_v4_te` frente a `MintIce/act_cup_v8_te` para analizar la mejora entre versiones.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tasa de exito (semilla 31) | 80/100 |
| Tasa de exito (semilla 7) | 79/100 |
| Tasa de exito (semilla 2026) | 76/100 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors y un repositorio de 0,2 GB, la política cabe holgadamente en cualquier GPU consumer moderna (por debajo de 1 GB de pesos en precisión completa).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente para la política, aunque la simulación Isaac Sim requiere una GPU con soporte RTX (por ejemplo, RTX 3060 o superior) para ejecutar el entorno.
- Cabe en GPU consumer: sí, por el tamaño de la política; el cuello de botella real es el simulador Isaac Sim, no el modelo.
- Opciones de despliegue: LeRobot (librería declarada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MintIce/act_cup_v4_te | 51,7 M | no disponible | 76-80/100 en tres semillas | no disponible | Hugging Face (LeRobot) |
| MintIce/act_cup_v8_te | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face (LeRobot) |
| Otras politicas ACT de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa directamente comparable documentada es `MintIce/act_cup_v8_te`, que el autor identifica como la política final del proyecto; no se han proporcionado sus métricas ni su tamaño en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado sobre 170 episodios de un único entorno simulado, es esperable una generalización limitada fuera de la distribución de demostraciones.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero la política puede generar trayectorias de acción erróneas o inestables fuera de las condiciones de entrenamiento.
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje ni tiene ventana de contexto textual; su entrada son observaciones robóticas.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveat para producción: las tasas de éxito reportadas (76-80 %) se obtuvieron en simulación (Isaac Sim) y con semillas concretas; no hay evidencia de transferencia a un robot físico ni de robustez ante variaciones de iluminación, posición o fricción.
- El modelo está entrenado para una tarea muy específica (apilamiento de vasos con Franka Panda); no es reutilizable directamente en otras tareas sin reentrenamiento o *fine-tuning*.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (15 de diciembre de 2026), lo que indica que es una publicación reciente y poco validada por la comunidad.
- No se especifica el formato de cuantización ni requisitos de hardware oficiales; cualquier despliegue en producción requeriría validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MintIce/act_cup_v4_te
- Dataset de entrenamiento: https://huggingface.co/datasets/MintIce/cup_v4
- Política final del proyecto: https://huggingface.co/MintIce/act_cup_v8_te
- Código fuente: https://github.com/SoWiEee/physical-ai-labs (carpeta `final/`)
