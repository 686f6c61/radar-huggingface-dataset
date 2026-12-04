# ModalityDance/I2S-Qwen3-8B-Confidence

## Resumen

I2S-Qwen3-8B-Confidence es un modelo de calibración de confianza desarrollado por ModalityDance, construido como un ajuste fino (finetune) de Qwen/Qwen3-8B. No es un modelo generativo de propósito general, sino un componente especializado dentro del marco Intervention-to-Skill (I2S): evalúa una acción propuesta en un entorno dado (tarea, estado visible, acciones admisibles, historial de interacción y guía procedimental) y devuelve una puntuación de confianza que indica si el actor debe ejecutar esa acción por sí mismo o solicitar asistencia a un modelo de mayor tamaño.

El modelo transforma la asistencia de un modelo grande en habilidades procedimentales reutilizables por un modelo pequeño. Su salida es la probabilidad normalizada de la etiqueta `CONFIDENT` frente a `UNCERTAIN`, calculada sobre las secuencias completas de etiquetas. Es relevante para arquitecturas de agentes que necesitan decidir dinámicamente cuándo escalar a un modelo mayor, evitando costes innecesarios de inferencia en el modelo grande.

Con 8.190.735.360 parámetros (8,19 mil millones), pesos en Float32 y un repositorio de 32,8 GB, es un modelo de tamaño medio que se apoya en la arquitectura transformer de Qwen3-8B. Los pesos permanecen fijos durante los flujos de tareas; el modelo actúa exclusivamente como evaluador de confianza, no como generador de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en Float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (sharded), Transformers |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer de Qwen3-8B y se ajusta como un modelo de lenguaje causal condicionado a etiquetas. La entrada combina la tarea, la observación del estado, las acciones admisibles, el historial de interacción y la guía procedimental junto con la acción propuesta. La salida se interpreta como la verosimilitud de las secuencias de etiquetas `UNCERTAIN` y `CONFIDENT`, y la confianza final es la probabilidad normalizada de `CONFIDENT` sobre ambas.

El entrenamiento es una calibración offline sobre ejemplos de interacción cuyas etiquetas se derivan de retroalimentación de ejecución local. La función objetivo es una entropía cruzada con ponderación de clases sobre las verosimilitudes de las secuencias completas de etiquetas. Los conjuntos de entrenamiento y validación usan identidades de tarea disjuntas para evitar filtración. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Evaluación de confianza de acciones propuestas en entornos de agente, devolviendo una puntuación entre 0 y 1.
- Clasificación binaria implícita entre `UNCERTAIN` y `CONFIDENT` mediante verosimilitud de secuencias de etiquetas.
- Integración en bucles de agente para decidir cuándo solicitar asistencia a un modelo de mayor tamaño.
- Condicionamiento a contexto estructurado: tarea, estado visible, acciones admisibles, historial y guía procedimental.
- Soporte de despliegue con Transformers y vLLM; compatible con endpoints de text-generation-inference.
- Uso en inglés exclusivamente.
- No genera acciones: actúa como evaluador complementario de un actor separado.

## Casos de uso

- Enrutamiento dinámico modelo pequeño/grande en agentes: el modelo puntúa la confianza de cada acción propuesta por el actor pequeño y activa la asistencia del modelo grande solo cuando la confianza cae por debajo de un umbral, reduciendo coste de inferencia.
- Agentes robóticos de manipulación: ante una acción como colocar un objeto, el modelo evalúa si el estado observado y la acción admisible son consistentes antes de ejecutar, evitando acciones erróneas en entornos físicos.
- Automatización de flujos con herramientas (tool calling): antes de invocar una función externa, el modelo verifica la idoneidad de la llamada propuesta según el historial y las acciones disponibles.
- Sistemas de escalado en cascada para atención al cliente: el actor pequeño gestiona la conversación y el modelo de confianza decide cuándo derivar a un modelo mayor por ambigüedad o falta de cobertura procedimental.
- Destilación de habilidades procedimentales: el modelo sirve como señal de calidad para decidir qué intervenciones del modelo grande deben consolidarse como habilidades reutilizables por el modelo pequeño.
- Evaluación offline de políticas de agente: permite medir la calibración de un actor sobre conjuntos de interacción con etiquetas derivadas de ejecución local.
- Control de calidad en pipelines de agentes multi-paso: puntuar cada paso intermedio para detectar desviaciones antes de que se propaguen en la secuencia de acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Float32: aproximadamente 32,8 GB solo para pesos, más overhead de activaciones y contexto; se recomienda al menos 40 GB para despliegue cómodo.
- GPU recomendadas: A100 40 GB o 80 GB, H100 80 GB, L40S 48 GB. En configuraciones multi-GPU con `device_map="auto"` puede distribuirse en GPUs menores.
- En GPU de consumo: no cabe en Float32 en una RTX 4090 (24 GB). Sería necesario cuantizar a 8 bits o 4 bits, aunque el repositorio no publica versiones GGUF ni cuantizadas oficiales.
- Opciones de despliegue: Transformers (formato nativo del checkpoint), vLLM, y servicio mediante `scripts/serve_models.py confidence` del paquete I2S. Compatible con endpoints de text-generation-inference.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser una evaluación de verosimilitud sobre secuencias cortas de etiquetas, la latencia por consulta es inferior a la de una generación completa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| I2S-Qwen3-8B-Confidence | 8,19 B | No disponible | Calibracion de confianza para agentes | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8,19 B | No disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Modelos de reward/critica comparables | No disponible | No disponible | Evaluacion de acciones o respuestas | No disponible | No disponible |

La comparación directa con otros modelos de calibración de confianza para agentes no está disponible en la información proporcionada. El referente más cercano es su modelo base Qwen3-8B, del que hereda arquitectura y licencia, pero con un objetivo de entrenamiento distinto (clasificación de confianza frente a generación abierta).

## Limitaciones y advertencias

- El modelo no genera acciones ni texto libre útil: su única salida válida es la puntuación de confianza sobre las etiquetas `UNCERTAIN` y `CONFIDENT`. Usarlo como generador produciría resultados sin sentido.
- Entrenado y evaluado únicamente en inglés; no se garantiza comportamiento en otros idiomas.
- La calibración depende de la distribución de tareas de entrenamiento; en dominios muy distintos puede estar mal calibrada y producir falsos positivos de confianza.
- Requiere un actor separado que proponga acciones; no es autónomo.
- Los pesos están en Float32 y no se publican versiones cuantizadas oficiales, lo que limita el despliegue en hardware de consumo.
- No se documentan sesgos específicos, tasas de alucinación ni evaluación de robustez en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el código I2S se distribuye bajo MIT; conviene revisar ambas licencias en producción.
- El modelo es reciente (creado en octubre de 2026) y con pocas descargas (48) y likes (1); la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ModalityDance/I2S-Qwen3-8B-Confidence
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Paper (arXiv): https://arxiv.org/abs/2612.05100
- Paper en Hugging Face: https://huggingface.co/papers/2612.05100
- Pagina del proyecto: https://modalitydance.github.io/I2S/
- Repositorio GitHub: https://github.com/ModalityDance/I2S
- Ejemplo de uso: https://github.com/ModalityDance/I2S#usage-example
- Evaluacion: https://github.com/ModalityDance/I2S#evaluation
- Organizacion ModalityDance: https://huggingface.co/ModalityDance
