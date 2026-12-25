# Liu7389/act_three_cup_44ep

## Resumen

`Liu7389/act_three_cup_44ep` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), un método presentado en el artículo arXiv 2304.13705 que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales. El modelo ha sido entrenado y publicado en el Hub con la librería LeRobot de Hugging Face, y está asociado al dataset `Liu7389/three-cup-stacking`, orientado a una tarea de apilado de tres vasos.

Se trata de un checkpoint pequeño (51.673.736 parámetros según los metadatos del Hub, con un repositorio de 0,2 GB) y licencia Apache 2.0, lo que lo hace ligero para ejecución en GPU de consumo. Su relevancia radica en que ejemplifica el flujo completo de entrenamiento y evaluación de políticas de imitación con LeRobot: datos de teleoperación, entrenamiento de una política ACT y despliegue sobre un brazo robótico tipo SO100.

No hay información sobre idiomas, cuantizaciones ni benchmarks publicados en la ficha del modelo. El autor no aporta detalles sobre número de episodios de entrenamiento, composición del dataset ni métricas de éxito, más allá de la mención a 44 épocas en el nombre del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.673.736 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual, un transformer y un decodificador de acciones que predice un chunk de acciones futuras en lugar de una sola acción por paso. Este diseño reduce el problema de la acumulación de errores en tareas de manipulación y permite obtener tasas de éxito altas a partir de datos de teleoperación. El artículo de referencia es arXiv 2304.13705.

El modelo se ha entrenado con LeRobot sobre el dataset `Liu7389/three-cup-stacking`, presumiblemente una tarea de apilado de tres vasos grabada mediante teleoperación. El sufijo `44ep` del identificador sugiere 44 épocas de entrenamiento, aunque no se documenta el número de episodios, la composición del dataset ni si se aplicó algún tipo de aumento de datos o regularización. No se indica el uso de RLHF, DPO ni técnicas de alineación, lo cual es coherente con un modelo de robótica por imitación supervisada.

## Capacidades

- Generación de acciones robóticas en forma de chunks a partir de observaciones visuales.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Control de un brazo robótico seguidor (el README muestra el ejemplo `so100_follower`).
- Integración nativa con el ecosistema LeRobot para entrenamiento, registro y evaluación.
- No se documentan capacidades de lenguaje natural, tool calling, razonamiento multi-paso ni procesamiento de audio.
- No se documentan capacidades multilingües ni de visión general fuera del contexto de la política.

## Casos de uso

- Apilado de vasos en laboratorio: la política está entrenada específicamente para la tarea `three-cup-stacking`, por lo que su uso principal es reproducir esa maniobra sobre un brazo SO100 u otro compatible con LeRobot.
- Evaluación de pipelines de imitación: sirve como checkpoint de referencia para comparar curvas de éxito frente a otras políticas ACT entrenadas con los mismos datos.
- Prototipado de robótica de bajo coste: al tener 51,7 M de parámetros y pesos safetensors de 0,2 GB, puede ejecutarse en estaciones con GPU de consumo para validar el flujo completo de LeRobot.
- Fine-tuning sobre nuevas tareas: el checkpoint puede reinicializarse como punto de partida para entrenar ACT en tareas de manipulación cercanas (por ejemplo, apilado de otros objetos) mediante `lerobot-train`.
- Generación de datos de evaluación: combinado con `lerobot-record`, permite grabar episodios etiquetados como `eval_` para analizar el comportamiento cualitativo de la política.
- Docencia y demostraciones: útil para ilustrar cómo funciona el action chunking frente a políticas que predicen una acción por paso, usando un caso pequeño y reproducible.
- Integración en cadenas de experimentación: puede servir como baseline en estudios comparativos de métodos de imitación dentro de LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 51,7 M de parámetros y pesos safetensors en un repositorio de 0,2 GB, el modelo cabe holgadamente en cualquier GPU con más de 1 GB de memoria en precisión completa.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el README de LeRobot usa `--policy.device=cuda`, por lo que se espera ejecución en GPU, aunque el tamaño permite también CPU para pruebas.
- GPU de consumo: sí, cabe en tarjetas como RTX 3060, RTX 4060 o superiores sin problema.
- Opciones de despliegue: LeRobot (`lerobot-train` y `lerobot-record`) es el flujo documentado; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Liu7389/act_three_cup_44ep | 51.673.736 | No disponible | Apache 2.0 | Hugging Face Hub |
| Otras políticas ACT en LeRobot | No disponible | No disponible | Según checkpoint | Hugging Face Hub |
| Políticas diffusion (Diffusion Policy) | No disponible | No disponible | Según checkpoint | Hugging Face Hub |

No se dispone de datos comparativos cuantitativos con otros checkpoints ACT o Diffusion Policy en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado para una única tarea (apilado de tres vasos); no es un modelo generalista ni de propósito múltiple.
- No se documentan métricas de éxito, número de episodios ni composición del dataset, por lo que no es posible estimar su robustez real sin evaluarlo.
- Riesgo de sobreajuste a las condiciones de la demostración (iluminación, posición de cámara, brazo robótico concreto).
- No hay información sobre idiomas ni sesgos, dado que no es un modelo de lenguaje.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la política es específica para una tarea y un robot, por lo que su uso en producción requiere reentrenamiento o validación propia.
- Cualquier integración en producción debe verificar compatibilidad del robot, del formato de las observaciones y del espacio de acciones utilizado durante el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Liu7389/act_three_cup_44ep
- Dataset asociado: https://huggingface.co/datasets/Liu7389/three-cup-stacking
- Artículo ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas de imitación: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
