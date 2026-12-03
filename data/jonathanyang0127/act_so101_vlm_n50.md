# jonathanyang0127/act_so101_VLM_N50

## Resumen

ACT sobre el dataset Pac-man11/VLM_N50 es una política robótica entrenada con el algoritmo Action Chunking Transformer (ACT) para el robot manipulador SO-101 en la tarea Moving_Pills. Lo publica el usuario jonathanyang0127 dentro de un experimento comparativo de curación de datos que contrasta tres subconjuntos de 25 episodios cada uno (DemINF_N50, VLM_N50 y Random_N50), todos ellos extraídos de un conjunto mayor de 50 episodios. El checkpoint publicado es el final del entrenamiento, en el paso 40.000.

El modelo no es un modelo de lenguaje ni un VLM en el sentido habitual: es una política de imitación (behavior cloning) que mapea observaciones visuales y el estado del robot a secuencias de acciones. Su relevancia es acotada y experimental: sirve como referencia reproducible para estudiar cómo afecta la selección de datos de entrenamiento al rendimiento de una política ACT en un robot de bajo coste.

El repositorio tiene 51.668.614 parámetros en formato safetensors y ocupa 1,7 GB, lo que incluye el checkpoint final y los intermedios en `checkpoints/<step>/`. No hay información publicada sobre licencia, idiomas ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT) sobre backbone tipo transformer con codificador visual |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, precisión de entrenamiento bf16) |
| Idiomas soportados | no aplica (modelo robótico, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot 0.7.0 |
| Tarea | Moving_Pills sobre robot SO-101 |
| Dataset de entrenamiento | Pac-man11/VLM_N50 (25 episodios) |
| Pasos de entrenamiento | 40.000 (batch 8, semilla 1000) |
| Precisión de entrenamiento | bf16 mixed precision |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una arquitectura de behavior cloning que predice bloques de acciones futuras (chunks) a partir de observaciones visuales y del estado propioceptivo del robot. Combina un codificador de imágenes con un transformer que modela la secuencia de acciones, y se entrena por imitación supervisada sobre demostraciones teleoperadas. En este caso el robot es un SO-101 y la tarea es Moving_Pills.

El entrenamiento se realizó con lerobot 0.7.0, semilla 1000, precisión mixta bf16, 40.000 pasos y batch size 8. El conjunto de datos es el subconjunto VLM_N50, de 25 episodios, seleccionado mediante un criterio basado en VLM dentro de un experimento que compara curación por VLM, por DemINF y aleatoria. No se documentan en la información disponible el número total de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en este paradigma).

## Capacidades

- Control robótico por imitación: genera chunks de acciones para el robot SO-101 en la tarea Moving_Pills.
- Percepción visual: procesa observaciones de cámara como entrada para predecir acciones.
- Ejecución de una tarea concreta y acotada; no es un modelo generalista.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Sin capacidades multilingües.
- Sin modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de experimentos de curación de datos: cargar el checkpoint y comparar su rendimiento frente a los modelos entrenados con DemINF_N50 y Random_N50 para evaluar el efecto de la selección de datos.
- Baseline de referencia en robótica de imitación: usar este ACT como punto de partida para nuevas políticas sobre el mismo robot y tarea.
- Estudio de políticas ACT en robots de bajo coste: analizar el comportamiento de ACT en el SO-101 con 25 episodios de demostración.
- Evaluación de checkpoints intermedios: los checkpoints en `checkpoints/<step>/` permiten estudiar la evolución del aprendizaje a lo largo de los 40.000 pasos.
- Docencia y formación: ejemplo práctico de pipeline lerobot de extremo a extremo (dataset, entrenamiento, checkpoint, inferencia).
- Investigación sobre generalización limitada: medir la degradación del modelo ante variaciones de iluminación, posición de objetos o del propio robot en la tarea Moving_Pills.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en bf16 el peso ronda los 100 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 3060 o superior es suficiente para inferencia, y una RTX 4090 o A100 acelera el entrenamiento.
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: lerobot con `--policy.path=jonathanyang0127/act_so101_VLM_N50`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_VLM_N50 | 51,7 M | no aplica | Moving_Pills (SO-101) | no disponible | Hugging Face |
| act_so101_DemINF_N50 | no disponible | no aplica | Moving_Pills (SO-101) | no disponible | referenciado en el mismo experimento |
| act_so101_Random_N50 | no disponible | no aplica | Moving_Pills (SO-101) | no disponible | referenciado en el mismo experimento |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente específico: solo válido para la tarea Moving_Pills con el robot SO-101; no generaliza a otras tareas ni robots.
- Entrenado con solo 25 episodios, lo que limita la robustez ante variaciones del entorno.
- Sin licencia declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin información sobre sesgos, alucinación o evaluación de seguridad; en robótica, los fallos de política pueden provocar colisiones o daños físicos.
- Sin métricas de éxito publicadas: no hay evidencia cuantitativa de su rendimiento real.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria.
- Fecha de creación posterior a la actual en el momento de redactar la ficha; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jonathanyang0127/act_so101_VLM_N50
- Dataset: https://huggingface.co/datasets/Pac-man11/VLM_N50
- Librería lerobot: https://github.com/huggingface/lerobot
