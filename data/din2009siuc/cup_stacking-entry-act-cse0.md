# din2009siuc/cup_stacking-entry-act-cse0

## Resumen

cup_stacking-entry-act-cse0 es una política de robótica entrenada con el algoritmo ACT (Action Chunking Transformer) y empaquetada con la librería LeRobot de Hugging Face. La desarrolla el usuario din2009siuc y está especializada en una única tarea de manipulación: apilar vasos (cup stacking) en un entorno de laboratorio denominado "Entry". No es un modelo de lenguaje: es un modelo de control motor que mapea observaciones visuales y de estado del robot a secuencias de acciones.

El modelo cuenta con 51.673.736 parámetros (aproximadamente 51,7 millones) y se distribuye en formato safetensors con un tamaño de repositorio de 0,2 GB. Se entrenó sobre el dataset luluboy/cs-e0-default durante 100.000 pasos con un tamaño de lote de 8 y una pérdida final de entrenamiento de 0,027, lo que indica un ajuste muy estrecho a la distribución de demostraciones del dataset.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un pipeline completo de imitación robótica con LeRobot, útil para investigadores que quieran replicar el entrenamiento, comparar hiperparámetros o evaluar la generalización de ACT en tareas de ensamblaje simple. No está pensado para uso general ni para despliegue fuera de su dominio de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación visomotora |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; horizonte de acción definido por la configuración de ACT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación visomotora que predice "chunks" de acciones (secuencias de varios pasos de control) a partir de observaciones compuestas por imágenes de cámara y el estado de las articulaciones del robot. La arquitectura combina un codificador visual (típicamente ResNet preentrenado), un codificador de estado y un decodificador transformer con consultas aprendidas que emiten el chunk de acciones. El modelo aquí publicado tiene 51,7 millones de parámetros, coherente con una configuración ACT de tamaño medio.

El entrenamiento se realizó sobre el dataset luluboy/cs-e0-default (revisión 82e64648fd) durante 100.000 pasos, con batch size 8, semilla 1000 y aumento de imagen desactivado. La pérdida final de entrenamiento fue de 0,027. El código de entrenamiento corresponde a la rama `training`, commit a31efcd, con el fichero de configuración `training/runs/cup_stacking-entry-act-cse0.yaml` y los ajustes completos en `train_config.json`. No se documenta en la información disponible el número de episodios del dataset, la composición exacta de las demostraciones ni si se aplicaron técnicas de regularización adicionales más allá de la desactivación del aumento de imagen.

## Capacidades

- Control robótico de manipulación para la tarea específica de apilar vasos en el entorno "Entry".
- Predicción de chunks de acciones a partir de observaciones visuales y de estado del robot.
- Imitación de políticas a partir de demostraciones teleoperadas (behavior cloning).
- Integración nativa con el ecosistema LeRobot: carga mediante `hf download` y ejecución con `scripts/rollout.py` usando `--policy_type=lerobot-act`.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del control motor.

## Casos de uso

- Replicación de experimentos de imitación robótica: sirve como checkpoint de referencia (step 100k) para comparar curvas de pérdida y comportamiento frente a otros entrenamientos ACT con distintos hiperparámetros sobre el mismo dataset.
- Evaluación de generalización en apilamiento de vasos: permite medir hasta qué punto una política ACT entrenada con aumento de imagen desactivado generaliza a posiciones, iluminaciones o fondos no vistos durante el entrenamiento.
- Base para fine-tuning en tareas de ensamblaje similares: al estar en formato LeRobot y con configuración de entrenamiento publicada, se puede reentrenar sobre datasets propios de manipulación con objetos cilíndricos.
- Docencia y formación en robótica de imitación: el pipeline completo (descarga, rollout, configuración) es reproducible y de tamaño reducido (0,2 GB), lo que facilita su uso en cursos y talleres.
- Benchmark interno de infraestructura de inferencia robótica: con 51,7 millones de parámetros, es adecuado para medir latencia de política en bucles de control a alta frecuencia en GPUs de gama media.
- Estudio de sensibilidad a la configuración de entrenamiento: la publicación de `train_config.json` y del fichero YAML permite analizar el efecto de la semilla, el batch size y el aumento de imagen en el rendimiento final.
- Prototipado de sistemas de pick-and-place en laboratorio: como punto de partida para pipelines de manipulación con una sola tarea antes de escalar a políticas más generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la pérdida final de entrenamiento (0,027) tras 100.000 pasos, que no constituye una métrica de evaluación sobre conjuntos de validación o de generalización.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 51,7 millones de parámetros (unos 207 MB solo en pesos), más el coste del codificador visual y de los buffers de inferencia; en la práctica, menos de 2 GB en total.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se puede ejecutar en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problema.
- Cabe holgadamente en GPU de consumo, incluidas las de gama de entrada con 4-6 GB.
- Opciones de despliegue: LeRobot con `scripts/rollout.py` y `--policy_type=lerobot-act`; también es posible cargar los pesos safetensors directamente con PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerá de la GPU, del codificador visual y de la frecuencia de control del robot.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints ACT comparables ni datos de rendimiento que permitan establecer una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (apilar vasos en el entorno "Entry"); no se espera que funcione en otras tareas de manipulación sin reentrenamiento.
- La licencia no está especificada, lo que impide confirmar si se permite el uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- El aumento de imagen está desactivado durante el entrenamiento, lo que puede reducir la robustez frente a cambios de iluminación, fondo o posición de cámara en el entorno real.
- La pérdida de entrenamiento muy baja (0,027) puede indicar sobreajuste a las demostraciones del dataset; no se aportan métricas de validación que lo descarten.
- No se documenta el número de episodios del dataset ni la diversidad de las demostraciones, por lo que se desconoce el grado de cobertura de situaciones.
- Riesgo de alucinación no aplica en el sentido de los modelos de lenguaje, pero sí existe riesgo de acciones erráticas fuera de la distribución de entrenamiento.
- No hay información sobre sesgos, ya que no es un modelo de lenguaje ni de visión general.
- El repositorio tiene un tamaño de 0,2 GB y solo 31 descargas, lo que sugiere un uso muy limitado y poca validación por parte de la comunidad.
- La fecha de creación indicada (2026-12-10) es posterior a la fecha actual en muchos contextos; conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/din2009siuc/cup_stacking-entry-act-cse0
- Dataset de entrenamiento: https://huggingface.co/datasets/luluboy/cs-e0-default
- LeRobot (librería): https://github.com/huggingface/lerobot
- Paper de ACT (Action Chunking Transformer): no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
