# HYHero/sgeai-1213-gr00t-n17-parts-v4

## Resumen

`sgeai-1213-gr00t-n17-parts-v4` es un ajuste fino (fine-tune) del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, desarrollado por el usuario HYHero. Se trata de un modelo de política visuomotora orientado a la manipulación de piezas ("parts") en tareas de servicio de cámara ("chamber service"), que predice secuencias de 24 acciones a 50 Hz para una configuración de encarnación concreta (`new_embodiment`).

El modelo se construye sobre la pila de NVIDIA Cosmos y hereda la arquitectura y el conocimiento del GR00T N1.7 base, de 3B parámetros. Su relevancia radica en que demuestra el flujo de trabajo típico de robótica con modelos fundacionales: partir de un checkpoint generalista de NVIDIA y especializarlo con datos propios de una tarea y un robot concretos, manteniendo el formato de entrada/salida del modelo base.

Al ser un modelo de robótica (pipeline `robotics`) y no un modelo de lenguaje, la información disponible sobre idiomas, benchmarks de texto o cuantizaciones es escasa o inexistente. El repositorio ocupa 152,1 GB, lo que refleja la inclusión de múltiples checkpoints (carpetas `best_validation` y `latest`) y pesos en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de robótica visuomotora basado en NVIDIA GR00T N1.7 (construido sobre NVIDIA Cosmos); detalles internos de la arquitectura no disponibles |
| Parametros totales | ~3B (heredados del modelo base `nvidia/GR00T-N1.7-3B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; las instrucciones se proporcionan por tarea en `inputs.json`) |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`, etiqueta `other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint `nvidia/GR00T-N1.7-3B`, un modelo fundacional de robótica de NVIDIA que forma parte de la familia GR00T N1.7 y que se apoya en la pila NVIDIA Cosmos. La model card indica que el ajuste está orientado a la configuración de encarnación `new_embodiment` y que predice 24 acciones a una frecuencia de 50 Hz. Cada tarea se define mediante una instrucción única en el fichero `inputs.json`.

El entrenamiento se organiza por grupos de tareas, con un objetivo de 20.000 actualizaciones del optimizador por grupo. El repositorio publica dos conjuntos de checkpoints: `best_validation`, que contiene el checkpoint con el menor error de acción en validación retenida hasta la fecha, y `latest`, con el checkpoint más reciente. El fichero `retained.json` registra los números de paso de cada checkpoint. Es importante señalar que, según la propia model card, estos errores de validación no miden el éxito en bucle cerrado (closed-loop success), por lo que no deben interpretarse como una métrica de rendimiento real en el robot.

No se dispone de información sobre el número de tokens o episodios de entrenamiento, la composición del dataset, ni sobre el uso de RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones técnicas específicas del fine-tune más allá de la herencia de la arquitectura GR00T N1.7.

## Capacidades

- Predicción de acciones robóticas: genera secuencias de 24 acciones a 50 Hz para la configuración de encarnación `new_embodiment`.
- Control visuomotor: el modelo está diseñado para mapear observaciones (presumiblemente visuales y de estado del robot) a acciones de manipulación de piezas.
- Ejecución de tareas guiadas por instrucción: cada tarea se asocia a una instrucción textual única definida en `inputs.json`.
- Especialización en manipulación de piezas ("parts") en el contexto de "chamber service".
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües, modo de pensamiento, visión general o audio. Al ser un modelo de robótica, estas capacidades no aplican en el sentido habitual de un LLM.

## Casos de uso

- Manipulación de piezas en entornos de servicio de cámara: el modelo puede ejecutar políticas de agarre y colocación de componentes en una celda o cámara de servicio, aprovechando su entrenamiento específico en tareas de "parts" y su salida de 24 acciones a 50 Hz para control de alta frecuencia.
- Automatización de ensamblaje o clasificación de componentes: al estar ajustado sobre GR00T N1.7, puede integrarse en celdas robotizadas donde se requiera recoger, orientar y depositar piezas siguiendo una instrucción por tarea.
- Investigación en aprendizaje por imitación: sirve como punto de partida para experimentos de fine-tuning sobre nuevas tareas de manipulación, ya que el flujo de trabajo (checkpoints `best_validation`/`latest`, `inputs.json`, `retained.json`) está documentado y es reproducible.
- Evaluación de políticas visuomotoras en simulación o laboratorio: los checkpoints publicados permiten comparar el error de acción en validación retenida entre distintas etapas de entrenamiento antes de desplegar en hardware real.
- Desarrollo de configuraciones de encarnación personalizadas: el modelo está entrenado para `new_embodiment`, por lo que puede servir de referencia para adaptar GR00T N1.7 a nuevos robots o efectorres finales.
- Prototipado de pipelines de robótica con NVIDIA Cosmos: al requerir acceso separado a `nvidia/Cosmos-Reason2-2B`, el modelo encaja en flujos de trabajo que combinan modelos de razonamiento visual con políticas de acción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona errores de acción en validación retenida (sin cifras concretas) y advierte explícitamente de que estos no miden el éxito en bucle cerrado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~3B parámetros en precisión completa (fp32) se requerirían del orden de 12 GB solo para pesos, más memoria para activaciones y observaciones; en fp16/bf16, aproximadamente 6-8 GB para pesos. Estas cifras son estimaciones basadas en el tamaño del modelo base y no están confirmadas en la información proporcionada.
- GPU recomendadas: no disponible. Por el tamaño del modelo y su origen NVIDIA, cabría esperar compatibilidad con GPUs NVIDIA de datacenter (A100, H100) y posiblemente consumer de gama alta (RTX 4090), pero no se especifica.
- Cabe en GPU consumer: no confirmado; probablemente sí en GPUs con 16 GB o más en precisión reducida, pero no hay datos oficiales.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama, TGI ni frameworks de robótica específicos. El modelo requiere acceso separado a `nvidia/Cosmos-Reason2-2B`.
- Latencia y throughput estimados: no disponible. La salida es de 24 acciones a 50 Hz, lo que implica un requisito de control en tiempo real de 20 ms por paso, pero no se detalla el rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `HYHero/sgeai-1213-gr00t-n17-parts-v4` | ~3B (base GR00T N1.7) | no disponible | error de validación no publicado; sin métricas de bucle cerrado | NVIDIA Open Model License | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `nvidia/GR00T-N1.7-3B` | ~3B | no disponible | no disponible en la información proporcionada | NVIDIA Open Model License | Hugging Face (modelo base oficial) |
| `nvidia/Cosmos-Reason2-2B` | ~2B | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face (acceso separado requerido) |

No se dispone de datos suficientes para comparar rendimiento numérico entre estos modelos. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un modelo de robótica ajustado a tareas concretas, su comportamiento fuera de la distribución de entrenamiento es incierto.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones de acción incorrectas o inseguras fuera de las tareas entrenadas.
- Limitaciones de contexto o idioma: no disponible. Las instrucciones se definen por tarea en `inputs.json`, lo que sugiere una cobertura limitada de instrucciones.
- Restricciones de licencia: la NVIDIA Open Model License puede imponer condiciones para uso comercial, redistribución y atribución; es necesario revisar el texto completo de la licencia antes de un despliegue en producción.
- Los errores de validación publicados no miden el éxito en bucle cerrado, según advierte la propia model card; no deben usarse como garantía de funcionamiento en un robot real.
- El modelo requiere acceso separado a `nvidia/Cosmos-Reason2-2B`, lo que añade una dependencia externa y posiblemente restricciones adicionales de acceso.
- El repositorio ocupa 152,1 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.
- El modelo está especializado en la configuración `new_embodiment` y en tareas de "parts"; su generalización a otras encarnaciones o tareas no está garantizada.
- No se dispone de información sobre cuantizaciones, lo que limita las opciones de despliegue en hardware con memoria reducida.

## Enlaces

- Hugging Face: https://huggingface.co/HYHero/sgeai-1213-gr00t-n17-parts-v4
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia del modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B/blob/main/LICENSE
- Dependencia externa: `nvidia/Cosmos-Reason2-2B` (acceso separado requerido; no se proporciona URL directa en la información disponible)
