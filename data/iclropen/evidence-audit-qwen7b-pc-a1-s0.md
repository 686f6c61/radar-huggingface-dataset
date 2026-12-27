# iclropen/evidence-audit-qwen7b-pc-a1-s0

## Resumen
`evidence-audit-qwen7b-pc-a1-s0` es un adaptador LoRA para el modelo multimodal Qwen2.5-VL-7B-Instruct, desarrollado por el usuario `iclropen` (copia anónima para revisión de ICLR 2027) y asociado al artículo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (arXiv:2611.30320). El adaptador está entrenado para mejorar la dependencia de evidencia en tareas de grounding temporal de vídeo sobre el conjunto de datos Charades-STA, evitando que el modelo base responda correctamente sin atender realmente a la evidencia visual. Su interés actual radica en que aborda un problema metodológico en los benchmarks de grounding temporal: distinguir entre precisión superficial y una verdadera dependencia de la evidencia. Con un tamaño de repositorio de 0,2 GB, es un adaptador ligero (r=16) diseñado para cargarse sobre el modelo base de 7B parámetros mediante `transformers` y `peft`.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal) |
| Parametros totales | Modelo base Qwen2.5-VL-7B-Instruct (~7B); adaptador LoRA r=16 (peso ~0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base; el adaptador se entrenó con 2 fps y hasta 768 frames) |
| Tipos de cuantizacion | No especificados en la información; soporte depende del base (GGUF, AWQ, etc. no confirmados para el adaptador) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento
El adaptador emplea LoRA (r=16, alpha=32, dropout 0.05) aplicado sobre las proyecciones q/k/v/o y gate/up/down de Qwen2.5-VL-7B-Instruct. Se entrenó con el objetivo "placebo-controlled" descrito en la Sección 4 del artículo: mantiene la verosimilitud de la respuesta ponderada por α y añade dos márgenes por operador de edición, exigiendo que la respuesta anotada sea más probable en el vídeo limpio y en un vídeo con edición placebo fuera del evento que en el vídeo con el evento editado; un término hinge acota la caída bajo la edición placebo a 1,25 veces la caída de referencia más 0,10.

Los detalles de entrenamiento son: α=1,0, β=0,1, pesos de operadores con Group-DRO, 2.400 pares de entrenamiento del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulación de gradiente 8, learning rate 5e-6, semilla 0. Los operadores de edición son swap, mask, blur, tshift y shuffle (dos por ejemplo). La entrada de vídeo se muestrea a 2 fps con un máximo de 768 frames y usa la plantilla de prompt `timer1_default`. El script de entrenamiento es `code/27_papo_train_qcdro_v3seln_r5.py`.

## Capacidades
- Grounding temporal de vídeo: localización de eventos/steps en vídeos mediante predicción de intervalos temporales.
- Dependencia de evidencia: entrenado para que las respuestas reflejen la evidencia visual real y no atajos o artefactos.
- Razonamiento multimodal heredado de Qwen2.5-VL-7B-Instruct (visión, texto, descripción de vídeo).
- Procesamiento de vídeo a 2 fps con hasta 768 frames.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada (heredado del base si aplica).
- Capacidades multilingües: no disponibles.
- Modo "thinking" o etiquetas think: no se menciona en la información disponible.

## Casos de uso
- Evaluación de robustez de modelos de grounding temporal: usar el adaptador para medir si un modelo responde por evidencia real o por atajos, comparando rendimiento en vídeos limpios frente a vídeos con ediciones (swap, mask, blur, tshift, shuffle) en pipelines de auditoría.
- Búsqueda de momentos concretos en vídeos de acción (Charades-STA): localizar el intervalo temporal de una acción descrita en texto, útil en sistemas de búsqueda por lenguaje natural sobre archivos de vídeo.
- Investigación en metodologías de benchmarking: reproducir los experimentos del artículo para estudiar "placebo-controlled" training y dependencia de evidencia en tareas de visión-lenguaje.
- Análisis de contenido audiovisual automatizado: segmentación y anotación temporal de eventos en vídeos de entrenamiento/acción para índices de bases de datos.
- Audición de anotaciones existentes: detectar etiquetas temporales incorrectas en conjuntos de datos, usando ediciones controladas para comprobar si el modelo depende realmente de la evidencia.
- Integración en pipelines de ML con PEFT: cargar el adaptador sobre Qwen2.5-VL-7B en infraestructura existente sin reentrenar el base, para ajustar un servicio de grounding temporal con coste computacional reducido (0,2 GB de adaptador).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El artículo referenced (arXiv:2611.30320) incluye tablas y figuras donde aparece el modelo (Tablas 6–11, 13–17; Figuras 1, 2, 4, 5, 11; Apéndice A.1; Tabla 24 en Apéndice F), pero los valores numéricos no están incluidos en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: el base Qwen2.5-VL-7B-Instruct requiere aproximadamente 14–16 GB en bfloat16 (estimación estándar para 7B; no confirmada en la información); el adaptador añade ~0,2 GB.
- GPU recomendadas: A100, H100, RTX 4090, A40 o similares con ≥16 GB de VRAM.
- Cabe en GPU consumer: sí en RTX 4090 (24 GB) y, con cuantización del base (no confirmada para el adaptador), en GPUs de 12–16 GB.
- Opciones de despliegue: `transformers` 5.x (probado 5.12.1) con `peft` ≥0.19.1; vLLM, llama.cpp, Ollama y TGI no están confirmados en la información.
- Latencia y throughput: no disponibles.
- Nota crítica: adaptadores guardados con transformers 4.51 y 5 usan nombres de módulos distintos; cargar uno bajo la otra versión no da error pero deja los pesos LoRA sin usar. Usar transformers ≥5.12 y `tools/check_lora_keys.py` para verificar la carga.

## Comparativa con modelos similares
| Modelo | Base | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| evidence-audit-qwen7b-pc-a1-s0 | Qwen2.5-VL-7B-Instruct | LoRA PEFT | ~7B (adaptador ~0,2 GB) | No disponible | Apache-2.0 | Hugging Face (iclropen) |
| Qwen2.5-VL-7B-Instruct | — | Multimodal | ~7B | No disponible | Apache-2.0 | Hugging Face (Qwen) |
| Adaptadores del grupo jinzijie-bupt | Qwen2.5-VL-7B-Instruct | LoRA PEFT | No disponible | No disponible | No disponible | Hugging Face (jinzijie-bupt) |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias
- Orientado específicamente a grounding temporal de vídeo en Charades-STA; su rendimiento fuera de este dominio no está documentado.
- Entrenado con 2.400 pares y 300 pasos de optimizador: la capacidad de generalización fuera de Charades-STA es limitada y no se ha verificado en la información disponible.
- Riesgo de alucinación propio de modelos multimodales de 7B; el adaptador no corrige alucinaciones fuera del objetivo de dependencia de evidencia.
- Idiomas soportados no disponibles; la evaluación probablemente se centró en inglés (Charades-STA).
- Restricciones de licencia: Apache-2.0 (permite uso comercial) pero el adaptador es una copia anónima para revisión de ICLR 2027; verificar términos del artículo y del modelo base.
- Incompatibilidad crítica de versiones: requiere transformers ≥5.12 y peft ≥0.19.1; con versiones anteriores los pesos LoRA se ignoran silenciosamente.
- No se han publicado resultados de benchmarks en la información disponible, por lo que el rendimiento real frente al base no se puede evaluar sin consultar el artículo.
- La información sobre soporte de tool calling, agentes, multimodalidad avanzada y contexto máximo no está confirmada en la ficha del adaptador.

## Enlaces
- Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a1-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper: https://arxiv.org/abs/2611.30320
- Código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos: https://huggingface.co/jinzijie-bupt
- Página del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de código/evaluación: https://huggingface.co/iclropen/evidence-audit-code
