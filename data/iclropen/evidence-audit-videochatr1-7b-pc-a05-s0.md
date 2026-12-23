# iclropen/evidence-audit-videochatr1-7b-pc-a05-s0

## Resumen

`evidence-audit-videochatr1-7b-pc-a05-s0` es un adaptador LoRA de PEFT para el modelo de video-comprensión VideoChat-R1_7B (OpenGVLab), desarrollado por el grupo de investigación del paper *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027). El adaptador se entrena con un objetivo "placebo-controlled" (α = 0.5) orientado a que el modelo basee sus respuestas de localización temporal de eventos en evidencia visual real del vídeo, y no en atajos o sesgos del conjunto de datos.

El problema que aborda es el de la dependencia de evidencia en tareas de *video temporal grounding*: modelos que aciertan la respuesta sin mirar realmente el segmento relevante (por ejemplo, por priors de duración o posición). El adaptador añade márgenes de verosimilitud para que la respuesta anotada sea más probable en el vídeo limpio y en un vídeo con edición placebo fuera del evento, que en el vídeo con el evento editado.

Es relevante porque introduce una metodología de auditoría y entrenamiento reproducible (código, datos y scripts de evaluación públicos) sobre un modelo de 7B con arquitectura Qwen2.5-VL, con adaptadores separados para transformers 4.51 y 5.x. El repositorio ocupa 0,4 GB y solo modifica el modelo de lenguaje (los pesos LoRA del vision tower quedan a cero).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre VideoChat-R1_7B (base Qwen2.5-VL, transformer multimodal con vision tower) |
| Parametros totales | 7B en el modelo base; adaptador LoRA r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de vídeo: 2 fps, hasta 768 frames) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el base admite bfloat16 en los ejemplos) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); subcarpeta `transformers-v5/` con nombres de módulo para transformers 5 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre VideoChat-R1_7B, un modelo multimodal basado en Qwen2.5-VL de 7B parámetros con un vision tower y un modelo de lenguaje. El adaptador LoRA usa r=16, alpha=32, dropout 0.05 y se aplica a las proyecciones q/k/v/o y gate/up/down. Según la model card, los entrenamientos con transformers 4.51 usaron gradient checkpointing, por lo que los pesos LoRA del vision tower no recibieron gradiente y quedan a cero: el adaptador solo modifica el modelo de lenguaje.

El entrenamiento sigue el objetivo placebo-controlled de la Sección 4 del paper: mantiene la verosimilitud de la respuesta ponderada por α = 0.5 y añade dos márgenes por cada operador de edición (la respuesta anotada debe ser más probable en el vídeo limpio y en un vídeo con edición placebo fuera del evento que en el vídeo con el evento editado). Un hinge limita la caída bajo la edición placebo a ≤ 1.25 × caída de referencia + 0.10. Se usaron 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulación de gradiente 8, learning rate 5e-6, semilla 0, pesos de operador con Group-DRO y cinco operadores de edición (swap, mask, blur, tshift, shuffle, dos por ejemplo). El prompt template es `vchat` y el trainer es `code/27_papo_train_qcdro_v3seln_r5.py`.

## Capacidades

- Localización temporal de eventos en vídeo (*video temporal grounding*) sobre el dataset Charades-STA.
- Comprensión de vídeo multimodal heredada de VideoChat-R1_7B (Qwen2.5-VL): descripción y razonamiento sobre contenido visual.
- Auditoría de dependencia de evidencia: el adaptador está entrenado para que la respuesta dependa del segmento visual relevante y no de atajos.
- Procesamiento de vídeo a 2 fps con hasta 768 frames por ejemplo.
- No se documentan en la información disponible capacidades de tool calling, agentes, matemáticas, código ni audio específicas del adaptador.

## Casos de uso

- Búsqueda de momentos concretos en vídeo: dado un vídeo y una consulta textual, el modelo devuelve el intervalo temporal donde ocurre el evento; el adaptador mejora la dependencia de evidencia visual frente a priors del dataset.
- Auditoría de modelos de grounding: usar los scripts del repositorio de código (`--model  --adapter <repo>`) para medir cuánto cae la verosimilitud de la respuesta cuando se edita el evento, y detectar modelos que aciertan sin mirar.
- Investigación reproducible en ICLR: reproducir las tablas y figuras del paper (Tablas 3, 6, 7, 10, 11, 13, 14, 16, 19, 20 y 24; Figuras 1, 2, 4 y 5) con el checkpoint publicado.
- Evaluación de robustez ante ediciones de vídeo: comparar el comportamiento del modelo en vídeo limpio, con edición placebo fuera del evento y con el evento editado.
- Análisis de segmentación de acciones en Charades-STA: entrenar o evaluar variantes del objetivo placebo-controlled con distintos valores de α y β sobre el mismo pipeline.
- Integración en pipelines de vídeo-comprensión con Qwen2.5-VL: cargar el adaptador con `PeftModel.from_pretrained` sobre el base y reutilizar el procesador `AutoProcessor` para tareas de grounding en producción o prototipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las tablas y figuras del paper (arXiv:2611.30320) para los resultados numéricos, pero no incluye los valores en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ejemplo de uso carga el base de 7B en `bfloat16` con `device_map="auto"`, lo que requiere aproximadamente 14-16 GB de VRAM para los pesos, más memoria para el procesador de vídeo (hasta 768 frames a 2 fps).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del base (7B, bfloat16) cabría en GPU consumer de gama alta con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) y en A100/H100 para mayor margen.
- Cabe en consumer GPU: sí, previsiblemente en GPUs de 24 GB o más con el base en bfloat16; no se documenta cuantización del adaptador.
- Opciones de despliegue: transformers 4.51.3 con peft 0.20.0, o transformers 5.x con peft 0.19.1 o posterior usando la subcarpeta `transformers-v5/`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-videochatr1-7b-pc-a05-s0 | 7B (base) + LoRA r=16 | no disponible | Grounding temporal con objetivo placebo-controlled | apache-2.0 | Hugging Face (iclropen y jinzijie-bupt) |
| VideoChat-R1_7B (base) | 7B | no disponible | Video-comprensión multimodal (Qwen2.5-VL) | no disponible en la información | Hugging Face (OpenGVLab) |
| Alternativas de video temporal grounding | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El adaptador solo modifica el modelo de lenguaje: los pesos LoRA del vision tower son cero por el uso de gradient checkpointing en transformers 4.51.
- Los adaptadores guardados con transformers 4.51 y 5 usan nombres de módulo distintos; cargar uno bajo la versión equivocada no lanza error pero deja los pesos LoRA sin usar. Hay que usar la versión indicada y comprobar con `tools/check_lora_keys.py`.
- Entrenado únicamente con 2.400 pares de Charades-STA y 300 pasos de optimizador: el alcance de la mejora está limitado a esa tarea y dominio.
- No se documentan idiomas soportados ni sesgos conocidos en la información disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada; el objetivo placebo-controlled está diseñado precisamente para reducir respuestas no basadas en evidencia, pero no se aportan métricas en la model card.
- Licencia apache-2.0 para el adaptador; la licencia del modelo base no se detalla en la información disponible y debe verificarse antes de uso comercial.
- El repositorio es una copia anónima para revisión de ICLR 2027; el checkpoint también se mantiene en `jinzijie-bupt/evidence-audit-videochatr1-7b-pc-a05-s0`.

## Enlaces

- Hugging Face (copia anónima): https://huggingface.co/iclropen/evidence-audit-videochatr1-7b-pc-a05-s0
- Hugging Face (mantenido por los autores): https://huggingface.co/jinzijie-bupt/evidence-audit-videochatr1-7b-pc-a05-s0
- Modelo base: https://huggingface.co/OpenGVLab/VideoChat-R1_7B
- Paper: https://arxiv.org/abs/2611.30320
- Código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos: https://huggingface.co/jinzijie-bupt
- Project page: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de código y scripts de evaluación: https://huggingface.co/iclropen/evidence-audit-code
