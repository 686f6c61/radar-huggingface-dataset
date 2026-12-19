# jinzijie-bupt/evidence-audit-timezero7b-pc-a05-s0

## Resumen

`evidence-audit-timezero7b-pc-a05-s0` es un adaptador LoRA publicado por jinzijie-bupt sobre el modelo base `wwwyyy/TimeZero-Charades-7B`, un modelo multimodal de 7.000 millones de parámetros orientado a la localización temporal de eventos en vídeo (video temporal grounding) sobre el conjunto Charades-STA. El adaptador se ha entrenado con el objetivo "placebo-controlled" descrito en el artículo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027), cuyo propósito es que el modelo base sus respuestas en la evidencia visual real del vídeo y no en atajos estadísticos o sesgos del dataset.

El modelo base es de la familia Qwen2.5-VL (la carga en el ejemplo de uso emplea `Qwen2_5_VLForConditionalGeneration`), por lo que hereda su arquitectura de transformer multimodal con encoder visual y su ventana de contexto de 32.768 tokens. El adaptador ocupa unos 0,4 GB y se distribuye en formato safetensors bajo la librería PEFT, con licencia "other" y sin idiomas declarados. Su relevancia radica en que aborda un problema metodológico concreto: medir y penalizar la dependencia de la evidencia visual mediante operadores de edición (swap, mask, blur, tshift, shuffle) y un margen de placebo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Qwen2.5-VL (modelo base `wwwyyy/TimeZero-Charades-7B`) |
| Parametros totales | 7B en el modelo base; el adaptador LoRA tiene r=16, alpha=32 sobre proyecciones q/k/v/o y gate/up/down |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (heredado de Qwen2.5-VL; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 0,4 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `wwwyyy/TimeZero-Charades-7B`, un modelo de la familia Qwen2.5-VL de 7.000 millones de parámetros con encoder visual y transformer de lenguaje, especializado en localización temporal de eventos en vídeo. El entrenamiento del LoRA emplea el objetivo placebo-controlled de la sección 4 del artículo: mantiene la verosimilitud de la respuesta ponderada por α=0,5 y añade dos márgenes por cada operador de edición, de modo que la respuesta anotada debe ser más probable en el vídeo limpio y en un vídeo con edición placebo fuera del evento que en el vídeo con el evento editado. Un término hinge limita la caída bajo la edición placebo a 1,25 veces la caída de referencia más 0,10.

Los detalles de entrenamiento son: 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador con acumulación de gradiente de 8, tasa de aprendizaje 5e-6, semilla 0, pesos de operador mediante Group-DRO, LoRA con r=16, alpha=32 y dropout 0,05 sobre proyecciones q/k/v/o y gate/up/down. Los operadores de edición son swap, mask, blur (pixelación según la media de una rejilla de 16×16 bloques), tshift y shuffle (dos por ejemplo). La entrada de vídeo se muestrea a 2 fps con un máximo de 768 fotogramas y se usa la plantilla de prompt `timer1_default`. El entrenador es `code/27_papo_train_qcdro_v3seln_r5.py`.

## Capacidades

- Localización temporal de eventos en vídeo (video temporal grounding) sobre el dominio Charades-STA.
- Generación de respuestas condicionadas por evidencia visual, con dependencia reducida de atajos del dataset gracias al objetivo placebo-controlled.
- Procesamiento multimodal vídeo-texto con muestreo a 2 fps y hasta 768 fotogramas.
- Razonamiento multi-paso sobre la secuencia de vídeo (heredado del modelo base Qwen2.5-VL).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento explícito (thinking mode): no disponible.
- Capacidades de visión general (descripción, OCR, VQA): heredadas del modelo base, no verificadas en esta ficha.

## Casos de uso

- Búsqueda de momentos concretos en vídeo: dado un vídeo y una consulta en lenguaje natural ("el momento en que la persona abre la nevera"), el modelo devuelve el intervalo temporal del evento; es adecuado porque el adaptador está entrenado específicamente para que la predicción dependa de la evidencia visual y no de sesgos del conjunto.
- Auditoría de modelos de grounding: el adaptador y sus scripts de evaluación permiten medir cuánto cambia la predicción al editar el evento (swap, mask, blur, tshift, shuffle) frente a una edición placebo, útil para detectar modelos que aciertan por atajos.
- Anotación asistida de datasets de vídeo: generar propuestas de intervalos temporales para acelerar el etiquetado de Charades-STA o datasets similares, con revisión humana posterior.
- Indexación y recuperación de fragmentos en archivos de vídeo: localizar segmentos relevantes para un sistema de búsqueda sobre grabaciones largas, aprovechando el muestreo a 2 fps y hasta 768 fotogramas.
- Investigación en robustez multimodal: comparar el adaptador con el modelo base en experimentos de edición controlada para cuantificar la dependencia de evidencia.
- Evaluación de alineación vídeo-texto en pipelines de anotación: usar el adaptador como referencia para validar que las etiquetas temporales de un dataset son consistentes con el contenido visual.
- Detección de sesgos en sistemas de vigilancia o análisis deportivo: el objetivo placebo-controlled ayuda a reducir respuestas basadas en contexto no visual, aunque no elimina el riesgo de alucinación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las tablas 2, 4(b), 5–7, 8(a), 9 y 10 y a las figuras 1(b), 3(a,b,c), 5(a,b), 7 y 8(c) del artículo *Accuracy Is Not Evidence* (ICLR 2027), pero no incluye los valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7B en bfloat16 requiere aproximadamente 14–16 GB de VRAM; el adaptador LoRA añade menos de 0,5 GB. En cuantización de 4 bits el modelo base cabría en torno a 5–6 GB, aunque no se han publicado cuantizaciones específicas para este adaptador.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; RTX 3090 (24 GB) también es suficiente para el modelo base sin cuantizar.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización, en GPUs de 8–12 GB (no verificado para este adaptador).
- Opciones de despliegue: transformers 5.x (probado con 5.12.1) y peft 0.19.1 o posterior, según la model card; vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-timezero7b-pc-a05-s0 | 7B base + LoRA r=16 | 32.768 (base) | Video temporal grounding (Charades-STA) | other | Hugging Face, PEFT |
| wwwyyy/TimeZero-Charades-7B | 7B | 32.768 | Video temporal grounding | no disponible | Hugging Face |
| Qwen2.5-VL-7B-Instruct | 7B | 32.768 | Multimodal general | Apache 2.0 (según el modelo original) | Hugging Face |
| Otros modelos de Charades-STA | no disponible | no disponible | Video temporal grounding | no disponible | no disponible |

La comparativa se limita al modelo base y a la familia Qwen2.5-VL; no se dispone de datos de rendimiento ni de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se especifican los términos de uso comercial; es necesario consultar la licencia del modelo base `wwwyyy/TimeZero-Charades-7B` antes de usarlo en producción.
- El adaptador está entrenado únicamente sobre el dominio Charades-STA (2.400 pares); su generalización a otros datasets de vídeo no está verificada.
- Riesgo de alucinación: aunque el objetivo placebo-controlled reduce la dependencia de atajos, no elimina la posibilidad de predicciones incorrectas o inventadas en vídeos fuera de distribución.
- Incompatibilidad de versiones: los adaptadores guardados con transformers 4.51 y 5 usan nombres de módulo distintos; cargar uno con la versión equivocada no da error pero deja los pesos LoRA sin usar. Se recomienda transformers 5.x y peft 0.19.1 o posterior, y usar `tools/check_lora_keys.py` para verificar la carga.
- Idiomas soportados no declarados; el modelo base Qwen2.5-VL es multilingüe, pero no hay confirmación para este adaptador.
- El muestreo a 2 fps con máximo de 768 fotogramas limita la resolución temporal en vídeos muy largos.
- No se han publicado benchmarks ni métricas de rendimiento en la información disponible; la evaluación debe hacerse con los scripts del repositorio del artículo.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/evidence-audit-timezero7b-pc-a05-s0
- Modelo base: https://huggingface.co/wwwyyy/TimeZero-Charades-7B
- Artículo (arXiv): https://arxiv.org/abs/2611.30320
- Repositorio de código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
