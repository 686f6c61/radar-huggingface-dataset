# jinzijie-bupt/evidence-audit-videochatr1-7b-pc-a05-s0

## Resumen

`evidence-audit-videochatr1-7b-pc-a05-s0` es un adaptador LoRA publicado por el usuario `jinzijie-bupt` sobre el modelo base `OpenGVLab/VideoChat-R1_7B`, orientado a la tarea de localización temporal de eventos en vídeo (video temporal grounding), evaluada sobre el conjunto Charades-STA. No es un modelo completo, sino un conjunto de pesos PEFT de 0,4 GB que modifica únicamente el modelo de lenguaje del base, dejando intacta la torre de visión.

El adaptador se entrena con el objetivo "placebo-controlled" descrito en el artículo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027), que penaliza que el modelo responda correctamente apoyándose en atajos o en ediciones fuera del evento en lugar de en la evidencia visual real del segmento anotado. Con α = 0,5 y un límite de placebo, el LoRA busca que la verosimilitud de la respuesta anotada caiga de forma controlada cuando se edita el evento, y no cuando se edita una región irrelevante.

Es relevante porque aborda un problema poco tratado en video grounding: la diferencia entre precisión aparente y dependencia real de la evidencia. El repositorio incluye dos carpetas de pesos (`root` para transformers 4.51 y `transformers-v5/` para transformers 5.x) y scripts de auditoría en el repositorio de código asociado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL (base VideoChat-R1_7B) |
| Parámetros totales | No disponible (adaptador de 0,4 GB; r=16, alpha=32) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base VideoChat-R1_7B) |
| Tipos de cuantización | No disponible (pesos del adaptador en safetensors; base en bfloat16 en los ejemplos) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `VideoChat-R1_7B`, que a su vez se construye sobre `Qwen2_5_VLForConditionalGeneration` (Qwen2.5-VL de 7B parámetros). El LoRA se inserta en las proyecciones q/k/v/o y gate/up/down del modelo de lenguaje, con rango r = 16, alpha = 32 y dropout 0,05. Según la model card, los pesos LoRA de la torre de visión quedaron a cero porque el entrenamiento usó gradient checkpointing, de modo que el adaptador modifica solo el modelo de lenguaje.

El entrenamiento emplea el objetivo placebo-controlled de la Sección 4 del artículo: mantiene la verosimilitud de la respuesta ponderada por α y añade dos márgenes por operador de edición, exigiendo que la respuesta anotada sea más probable en el vídeo limpio y en un vídeo con edición placebo fuera del evento que en el vídeo con el evento editado. Un hinge limita la caída bajo la edición placebo a 1,25 × la caída de referencia + 0,10. Los operadores de edición son swap, mask, blur (pixelación en una rejilla de 16 × 16 bloques), tshift y shuffle (dos por ejemplo). Se usaron 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador con acumulación de gradiente 8, learning rate 5e-6, semilla 0, pesos de operador con Group-DRO, β = 0,1 y entrada de vídeo a 2 fps con un máximo de 768 fotogramas.

## Capacidades

- Localización temporal de eventos en vídeo (predicción de intervalos de inicio y fin) sobre Charades-STA.
- Razonamiento visual sobre secuencias de vídeo heredado del base VideoChat-R1_7B.
- Auditoría de dependencia de evidencia: el adaptador está diseñado para que la respuesta dependa del segmento anotado y no de ediciones fuera del evento.
- Soporte de evaluación mediante los scripts del repositorio de código con `--model  --adapter <repo>`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes y modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de robustez en video temporal grounding: usar el adaptador para medir cuánto cae la precisión cuando se edita el evento frente a cuando se edita una región irrelevante, comparando con el modelo base sin adaptador.
- Investigación en dependencia de evidencia: reproducir las tablas y figuras del artículo (Tablas 2, 5, 6(a), 7(a), 9(a,b), 10(a); Figuras 1(b), 3(a,c), 5(a,b), 7, 8(c)) con los scripts de auditoría del repositorio.
- Detección de atajos en modelos de vídeo: aplicar los operadores swap, mask, blur, tshift y shuffle a un conjunto propio y comprobar si el modelo sigue acertando cuando la evidencia real se destruye.
- Búsqueda de momentos en vídeo para prototipos: integrar el adaptador sobre VideoChat-R1_7B para localizar intervalos en vídeos de hasta 768 fotogramas a 2 fps en tareas de recuperación de contenido.
- Análisis de edición de vídeo y postproducción: localizar el segmento exacto de un evento para recortes o anotaciones automáticas en flujos de trabajo con Charades-STA como referencia.
- Base para adaptadores derivados: reutilizar la receta de entrenamiento (2.400 pares, 300 pasos, lr 5e-6, Group-DRO) para entrenar adaptadores equivalentes sobre otros conjuntos de grounding temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las tablas y figuras del artículo para los resultados, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 0,4 GB y el base de 7B en bfloat16 requiere aproximadamente 14-16 GB de VRAM, más el coste de procesar hasta 768 fotogramas de vídeo.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del base, caben en A100, H100, L40S o RTX 4090 con cuantización o procesamiento por lotes reducido.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) con el base en bfloat16 y vídeo de longitud moderada; no confirmado en la información disponible.
- Opciones de despliegue: carga mediante `transformers` (4.51.3 con peft 0.20, o 5.12.1 con peft 0.19.1 o superior usando la subcarpeta `transformers-v5/`) y `PeftModel.from_pretrained`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-videochatr1-7b-pc-a05-s0 (este) | Adaptador LoRA sobre 7B | No disponible | No disponible en la ficha | Apache 2.0 | Hugging Face, 33 descargas |
| OpenGVLab/VideoChat-R1_7B (base) | 7B | No disponible | No disponible en la ficha | No disponible en la ficha | Hugging Face |
| Otros adaptadores de grounding temporal sobre Qwen2.5-VL | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El adaptador solo modifica el modelo de lenguaje; los pesos LoRA de la torre de visión son cero, por lo que no hay adaptación visual.
- Los adaptadores guardados para transformers 4.51 y 5.x usan nombres de módulo distintos: cargar uno con la versión equivocada no da error pero deja los pesos LoRA sin usar. Hay que usar la versión indicada y comprobar con `tools/check_lora_keys.py`.
- Entrenado exclusivamente con 2.400 pares de Charades-STA y 300 pasos: el dominio y el conjunto de datos son muy acotados, con riesgo de sobreajuste y de escasa generalización a otros datasets de vídeo.
- La entrada de vídeo se limita a 2 fps y 768 fotogramas, lo que puede perder eventos cortos o rápidos.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera de Charades-STA.
- Riesgo de alucinación: no evaluado en la información disponible; el objetivo placebo-controlled está pensado precisamente para reducir respuestas no basadas en evidencia, pero no elimina el riesgo.
- Licencia Apache 2.0 en el adaptador; la licencia y las condiciones del modelo base deben verificarse por separado antes de uso comercial.
- El repositorio tiene 33 descargas y 0 likes: es un artefacto de investigación, no un modelo validado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/evidence-audit-videochatr1-7b-pc-a05-s0
- Modelo base: https://huggingface.co/OpenGVLab/VideoChat-R1_7B
- Artículo: https://arxiv.org/abs/2611.30320
- Repositorio de código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
