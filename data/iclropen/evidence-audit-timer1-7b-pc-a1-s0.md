# iclropen/evidence-audit-timer1-7b-pc-a1-s0

## Resumen
`evidence-audit-timer1-7b-pc-a1-s0` es un adaptador LoRA (PEFT) sobre el modelo base Time-R1-7B, desarrollado por el grupo de investigación asociado a la publicación ICLR 2027 *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*. Su propósito no es ser un modelo generalista, sino una herramienta experimental para medir y entrenar la dependencia de evidencia en tareas de localización temporal de vídeo (*video temporal grounding*), garantizando que las respuestas del modelo se basen en el contenido real del vídeo y no en atajos estadísticos.

El adaptador se entrenó con un objetivo "placebo-controlled" que penaliza las predicciones que se mantienen correctas incluso cuando el evento objetivo ha sido editado en el vídeo. Esto lo convierte en un artefacto de investigación para auditar sesgos de evidencia en modelos de razonamiento temporal, en lugar de un modelo listo para producción.

Tiene relevancia ahora porque introduce una metodología formal para detectar cuándo un modelo "acierta por casualidad" en grounding temporal, un problema crítico para pipelines de vídeo en los que la fiabilidad de las marcas temporales es esencial. Es un repositorio pequeño (0,2 GB) y específico, orientado a reproducibilidad académica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre base Qwen2.5-VL-7B (Time-R1-7B) |
| Parametros totales | No disponible (adaptador: r=16; base 7B) |
| Parametros activos | No aplica (no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; el modelo base soporta bfloat16 segun la guia de uso |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador se monta sobre Time-R1-7B, un modelo basado en Qwen2.5-VL-7B que combina un transformer multimodal con capacidad de razonamiento temporal reforzado. El LoRA se aplica a las proyecciones q/k/v/o y gate/up/down con r=16, alpha=32 y dropout 0,05.

El entrenamiento sigue el objetivo *placebo-controlled* descrito en la Sección 4 del paper: se mantiene la verosimilitud de la respuesta anotada ponderada por α=1.0 y se añaden dos márgenes por cada operador de edición. La respuesta anotada debe ser más probable en el vídeo limpio y en un vídeo con una edición placebo (*fuera* del evento) que en el vídeo con el evento editado. Un término hinge acota la caída bajo la edición placebo (caída ≤ 1,25 × caída de referencia + 0,10). Se usaron pesos de operadores mediante Group-DRO, con β=0,1.

Los datos de entrenamiento consisten en 2.400 pares del split de entrenamiento de Charades-STA. Se aplicaron operadores de edición (swap, mask, blur, tshift, shuffle; dos por ejemplo). Otros hiperparámetros: 300 pasos del optimizador, acumulación de gradiente 8, learning rate 5e-6, semilla 0. La entrada de vídeo se muestreó a 2 fps con un máximo de 768 fotogramas, con la plantilla de prompt `timer1_default`.

## Capacidades
- Localización temporal de eventos en vídeo (predicción de intervalos de inicio y fin) en el dominio de Charades-STA.
- Razonamiento temporal multimodal apoyado en el modelo base Qwen2.5-VL-7B (entrada de vídeo a 2 fps, hasta 768 fotogramas).
- Auditoría de dependencia de evidencia: el adaptador está entrenado para que las predicciones dependan del contenido real del evento y no de atajos.
- Robustez frente a ediciones del vídeo: penaliza explícitamente mantener la respuesta correcta cuando el evento ha sido manipulado.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y capacidades de agente: no disponibles en la información proporcionada (heredadas en su caso del modelo base, no documentadas para el adaptador).

## Casos de uso
- Auditoría de modelos de grounding temporal: el adaptador sirve como referencia para evaluar si otros modelos predicen intervalos basándose en evidencia visual real o en sesgos del dataset, aplicando los operadores de edición del paper.
- Investigación reproducible en ICLR 2027: reproducir las tablas 6, 7, 10, 13, 14 y 21 y las figuras 1, 4 y 5 del paper usando este checkpoint junto con los scripts de `iclropen/evidence-audit-code`.
- Detección de atajos en datasets de vídeo: entrenar o evaluar adaptadores para identificar qué modelos generalizan mal cuando se modifica el vídeo fuera del evento objetivo.
- Filtrado de anotaciones ruidosas en Charades-STA: usar la caída de verosimilitud ante ediciones placebo como señal para detectar pares anotación-vídeo sospechosos.
- Base para adaptadores en dominios similares: reutilizar la receta de entrenamiento (objetivo placebo-controlled, Group-DRO, operadores de edición) sobre otros conjuntos de grounding temporal.
- Estudio de robustez multimodal: medir sistemáticamente el efecto de blur, mask, swap y tshift sobre la predicción temporal de un VLM de 7B en entornos controlados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El paper referencia al adaptador en las tablas 6, 7, 10, 13, 14 y 21 y figuras 1, 4 y 5, pero los valores numéricos no aparecen en la información proporcionada.

## Requisitos de hardware
- El adaptador en sí ocupa 0,2 GB; el modelo base Time-R1-7B (Qwen2.5-VL-7B) requiere aproximadamente 14-16 GB en bfloat16 para inferencia.
- GPU recomendadas: A100 40GB o H100 para lotes grandes y entrada de vídeo de 768 fotogramas; RTX 4090 (24GB) suficiente para inferencia en bfloat16 con `device_map="auto"`.
- Cabe en GPU de consumo: RTX 4090, RTX 3090 (24GB) y, con cuantización del base (no documentada aquí para el adaptador), en GPUs de 16GB como RTX 4080.
- Opciones de despliegue: transformers ≥5.12 con peft ≥0.19.1 y qwen-vl-utils (probado con transformers 5.12.1 y peft 0.19.1). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en el adaptador.
- Latencia y throughput: no disponibles.
- Advertencia de compatibilidad: adaptadores guardados con transformers 4.51 y 5 usan nombres de módulo distintos; cargar uno con la versión equivocada no da error pero deja los pesos LoRA sin usar. Usar `tools/check_lora_keys.py` para verificar la carga.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| evidence-audit-timer1-7b-pc-a1-s0 | LoRA sobre Time-R1-7B | 7B base + adaptador r=16 | No disponible | Video temporal grounding + auditoría de evidencia | Apache 2.0 | Hugging Face (público) |
| Time-R1-7B (Boshenxx) | VLM base | 7B | No disponible | Razonamiento temporal en vídeo | No disponible en esta informacion | Hugging Face |
| Qwen2.5-VL-7B | VLM | 7B | No disponible en esta informacion | Multimodal vídeo/imagen | No disponible en esta informacion | Hugging Face |

No se dispone de datos comparativos de rendimiento en la información proporcionada.

## Limitaciones y advertencias
- Es un artefacto de investigación (copia anónima para revisión ICLR 2027), no un modelo de producción; su alcance se limita a Charades-STA y a la tarea de auditoría de evidencia.
- Riesgo de alucinación: no cuantificado en la información disponible; al basarse en un VLM de 7B, mantiene los riesgos habituales del modelo base.
- Compatibilidad frágil: requiere exactamente transformers ≥5.12 y peft ≥0.19.1; una carga silenciosamente fallida puede llevar a conclusiones erróneas si no se verifica con `tools/check_lora_keys.py`.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingüe más allá del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador está entrenado sobre un dominio muy específico y no está validado fuera de él; evaluar antes de cualquier despliegue.
- Entrada de vídeo limitada a 2 fps y un máximo de 768 fotogramas; vídeos más largos o con eventos muy breves pueden quedar fuera de la granularidad del muestreo.
- El adaptador depende del modelo base; cualquier cambio o versión distinta de Time-R1-7B invalida los resultados.

## Enlaces
- Hugging Face: https://huggingface.co/iclropen/evidence-audit-timer1-7b-pc-a1-s0
- Modelo base: https://huggingface.co/Boshenxx/Time-R1-7B
- Paper (arXiv): https://arxiv.org/abs/2611.30320
- Código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del proyecto: https://huggingface.co/jinzijie-bupt
- Project page: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Código y scripts de evaluación: https://huggingface.co/iclropen/evidence-audit-code
