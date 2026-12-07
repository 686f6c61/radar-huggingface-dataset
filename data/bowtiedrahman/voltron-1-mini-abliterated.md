# bowtiedrahman/voltron-1-mini-abliterated

## Resumen

voltron-1-mini-abliterated es una versión modificada de Akahsizrr/voltron-1-mini, un fine-tune del modelo LFM3-1.7B de Liquid AI. La modificación consiste en una abliteración (eliminación direccional del comportamiento de rechazo) aplicada con la herramienta Heretic v1.4.0, que edita directamente los pesos en lugar de reentrenar. El resultado es un modelo de 1.728 millones de parámetros (1.7B) orientado a generación de texto conversacional, sin filtros de seguridad y pensado para investigación sobre comportamiento de rechazo y uso local.

El modelo conserva la arquitectura LFM3 de 24 capas del original, con atención, convoluciones y bloques MLP, y se distribuye tanto en safetensors (bf16) como en cuantizaciones GGUF (Q4_K_M y q8_0) para inferencia en CPU. La relevancia actual radica en que demuestra una técnica de ablación reproducible sobre un modelo pequeño y desplegable en hardware de consumo, aunque con caveats importantes sobre la transferibilidad de los parámetros de ablación y la ausencia de garantías de calidad.

Es un modelo de nicho: su interés es metodológico (cómo se elimina el rechazo editando pesos) más que de rendimiento bruto, y su uso en producción está fuertemente condicionado por la licencia y por la falta de filtrado de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (transformer híbrido con convoluciones, 24 capas) |
| Parametros totales | 1.728.801.536 (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors), GGUF Q4_K_M, GGUF q8_0 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (heredada del modelo base) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base voltron-1-mini es un fine-tune de LFM3-1.7B con el mismo layout de 24 capas. La arquitectura LFM3 combina mecanismos de atención con proyecciones de salida de atención, proyecciones de salida de convolución y proyecciones down de MLP, lo que se refleja en el proceso de abliteración: para cada una de esas proyecciones se restó la componente de la matriz de pesos alineada con una "dirección de rechazo", con una intensidad de eliminación que varía según la profundidad de la capa.

La dirección de rechazo y el calendario de intensidades provienen de una búsqueda de Heretic: 120 ensayos en una única GPU L4. Cada ensayo calculaba medias residuales sobre 400 prompts inocuos y 400 dañinos, ortogonalizaba la dirección resultante, ablacionaba los pesos y puntuaba los rechazos en prompts dañinos de validación frente a la divergencia KL respecto al modelo original. Los parámetros ganadores están en `heretic_trial.json`. Como voltron-1-mini comparte el layout de 24 capas con LFM3-1.7B, el calendario se transfirió desde la búsqueda del modelo base sin reejecutarla. En el modelo base, la búsqueda midió 98 rechazos por cada 100 prompts dañinos antes de la ablación y 11 después, con una divergencia KL de 0.055; esas cifras describen el modelo base y no se han vuelto a medir en este fine-tune.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el fine-tune original.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones (heredado del fine-tune base, sin datos de benchmark disponibles).
- Comportamiento de rechazo reducido: produce contenido que el modelo original rechaza, incluida información sobre actividades ilegales o dañinas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Inferencia en CPU mediante llama.cpp y en GPU/CPU mediante transformers con `trust_remote_code`.

## Casos de uso

- Investigación sobre comportamiento de rechazo: el modelo sirve para estudiar cómo la abliteración afecta las respuestas ante prompts dañinos, comparando la tasa de rechazo y la divergencia KL respecto al modelo original, tal como se hizo en la búsqueda de Heretic.
- Evaluación de técnicas de edición de pesos: permite reproducir y auditar el pipeline de ablación direccional (ortogonalización de la dirección de rechazo, calendario por profundidad) sobre un modelo pequeño y desplegable en una sola GPU.
- Uso local en máquinas de 8 GB: la cuantización Q4_K_M (1.1 GB) permite ejecutar el modelo en CPU con llama.cpp para tareas de generación de texto sin conexión, útil en entornos aislados o de pruebas.
- Prototipado de asistentes conversacionales sin filtros: en contextos de investigación donde el filtrado del modelo base interfiere con trabajo legítimo (por ejemplo, redacción de ficción o análisis de contenido sensible), el modelo responde sin bloqueos.
- Docencia y demostraciones sobre seguridad en IA: sirve para ilustrar de forma práctica qué es la abliteración, sus límites y el compromiso entre eliminación de rechazo y divergencia respecto al modelo original.
- Referencia para despliegue de arquitecturas LFM3: el repositorio incluye el código custom (`configuration_lfm3.py`, `modeling_lfm3.py`, `lfm3_conv.py`) necesario para cargar el modelo con transformers y `trust_remote_code`, útil para quien integre la familia LFM3 en sus pipelines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas del proceso de abliteración sobre el modelo base (98 rechazos por 100 prompts dañinos antes de la ablación, 11 después, con KL de 0.055), que no constituyen benchmarks de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: la cuantización Q4_K_M ocupa 1.1 GB y la q8_0 1.8 GB; los pesos en bf16 rondan los 3.5 GB (1.728 millones de parámetros × 2 bytes), más overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para bf16; una L4 fue suficiente para la búsqueda de ablación (120 ensayos).
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más (RTX 3060, RTX 4060, RTX 4070, etc.) e incluso en CPU con las cuantizaciones GGUF.
- Opciones de despliegue: llama.cpp (requiere build de master posterior al 2026-10-27, ya que las versiones precompiladas antiguas rechazan la arquitectura con `unknown model architecture: 'lfm3'`), transformers con `trust_remote_code=True`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| voltron-1-mini-abliterated | 1.7B | no disponible | LFM Open License v1.0 | Abliterado con Heretic; sin filtros |
| Akahsizrr/voltron-1-mini (base) | 1.7B | no disponible | LFM Open License v1.0 | Fine-tune de LFM3-1.7B con rechazo intacto |
| LFM3-1.7B (Liquid AI) | 1.7B | no disponible | LFM Open License v1.0 | Modelo original de la familia |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sin filtrado de seguridad: el modelo genera contenido que el original rechaza, incluidas instrucciones para actividades ilegales o dañinas. No debe desplegarse donde un modelo sin filtros llegue a usuarios finales.
- Transferibilidad incierta de la ablación: las intensidades de eliminación se ajustaron sobre el modelo base, por lo que la eliminación en este fine-tune puede ser más débil o más fuerte que las cifras de la búsqueda. No se han vuelto a medir.
- Eliminación desigual: la abliteración elimina comportamiento de rechazo, no límites de capacidad, y no lo hace de forma completa; se espera un comportamiento irregular ante prompts distintos de la distribución de entrenamiento de la ablación.
- Riesgo de alucinación: no cuantificado en la información disponible; es un modelo de 1.7B, por lo que la fiabilidad factual debe tratarse con cautela.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas y longitud de contexto: no disponibles, lo que limita la planificación de despliegues multilingües o con ventanas largas.
- Licencia: LFM Open License v1.0; el uso comercial está condicionado al umbral de ingresos de la licencia. La redistribución exige conservar la licencia, marcar los archivos modificados y mantener la atribución.
- Compatibilidad de herramientas: llama.cpp requiere build de master posterior al 2026-10-27; versiones precompiladas antiguas fallan con la arquitectura lfm3.
- Advertencia del autor: Liquid AI no respalda esta build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bowtiedrahman/voltron-1-mini-abliterated
- Modelo base: https://huggingface.co/Akahsizrr/voltron-1-mini
- Demo (Q4_K_M): https://huggingface.co/spaces/bowtiedrahman/voltron-1-mini-abliterated-demo
- Heretic (herramienta de abliteración): https://heretic-project.org
