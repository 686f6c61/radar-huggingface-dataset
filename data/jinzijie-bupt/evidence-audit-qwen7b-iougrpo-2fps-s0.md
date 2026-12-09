# jinzijie-bupt/evidence-audit-qwen7b-iougrpo-2fps-s0

## Resumen

`evidence-audit-qwen7b-iougrpo-2fps-s0` es un adaptador LoRA publicado por el autor jinzijie-bupt sobre el modelo base Qwen2.5-VL-7B-Instruct, orientado a la tarea de video temporal grounding (localizar el intervalo temporal de un vídeo que responde a una consulta en lenguaje natural). El adaptador se entrena con GRPO y una recompensa basada en el IoU temporal, a 2 fps, sobre 2.400 pares de entrenamiento derivados del split de entrenamiento de Charades-STA. Se publica junto al artículo "Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding" (arXiv:2611.30320) y su repositorio de código.

Su relevancia no está en superar el estado del arte en precisión bruta, sino en servir como artefacto experimental reproducible dentro de un estudio controlado sobre la dependencia de evidencia: el modelo es una de las variantes entrenadas (semilla 0) que el paper emplea para medir si el modelo realmente usa la evidencia visual o explota atajos del dataset. El adaptador es pequeño (repo de 0,2 GB), se carga con PEFT sobre el modelo base de 7B y solo modifica el modelo de lenguaje, no la torre de visión.

No es un modelo autónomo: requiere descargar Qwen2.5-VL-7B-Instruct (aproximadamente 7.000 millones de parámetros) y aplicar el adaptador. Está pensado para investigadores que replican el paper o auditan el comportamiento del grounding, no como modelo de producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen2.5-VL-7B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base tiene aproximadamente 7.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors (bf16 segun el ejemplo de uso) |
| Idiomas soportados | No disponible (heredados del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal con torre de visión y modelo de lenguaje. El LoRA usa r=16, alpha=32, dropout 0,05 y se aplica sobre las proyecciones q/k/v/o y gate/up/down. Un detalle documentado por el autor: en los entrenamientos con transformers 4.51 se usó gradient checkpointing, bajo el cual los pesos LoRA de la torre de visión no recibieron gradiente y quedaron a cero; por tanto, este adaptador modifica únicamente el modelo de lenguaje, no la percepción visual.

El entrenamiento emplea GRPO con una recompensa de IoU temporal, a 2 fps y con un máximo de 768 fotogramas por vídeo, sobre 2.400 pares de Charades-STA. Hiperparámetros: coeficiente KL 0,04, 8 muestras por pregunta, 4 preguntas por paso, 20 pasos de warm-up, 600 pasos de optimizador, learning rate 1e-5, semilla 0 y plantilla de prompt `timer1_default`. El trainer es `code/29_grpo_native_iou.py` del repositorio del paper.

## Capacidades

- Localización temporal de eventos en vídeo (video temporal grounding) mediante predicción de intervalos de inicio y fin.
- Razonamiento multimodal sobre vídeo a 2 fps con hasta 768 fotogramas de entrada.
- Generación de texto en lenguaje natural para justificar o acompañar la predicción temporal, heredada del modelo base.
- Capacidades generales de Qwen2.5-VL-7B-Instruct (descripción de imágenes, OCR, respuesta a preguntas visuales), aunque el adaptador no las refuerza y solo altera el comportamiento del modelo de lenguaje.
- No se documenta soporte específico de tool calling, function calling ni modos de agente en la información proporcionada.
- No se documenta un modo de razonamiento explícito (etiquetas think) en la información proporcionada.

## Casos de uso

- Replicación de experimentos del paper: cargar el adaptador con transformers 4.51.3 y peft 0.20.0 para reproducir las tablas 23, 26, 28, 29, 32, 37 y 38 del artículo, usando los scripts de evaluación del repositorio.
- Auditoría de evidencia visual: emplear el adaptador junto a las variantes placebo-controladas para medir si el modelo depende de la evidencia del vídeo o de atajos del dataset, que es el objetivo central del estudio.
- Investigación en video temporal grounding: servir como punto de partida (semilla 0) para comparar estrategias de recompensa (IoU frente a otras) y tasas de muestreo (2 fps frente a alternativas).
- Análisis de sesgo de dataset: usar el modelo para estudiar cómo Charades-STA induce correlaciones espurias entre texto y marcas temporales, comparando predicciones con y sin evidencia visual.
- Docencia y formación: ejemplo práctico de entrenamiento GRPO con recompensa no diferenciable (IoU) sobre un modelo multimodal de 7B con LoRA, útil en cursos de RLHF/RLVR.
- Desarrollo de prototipos de búsqueda en vídeo: para demos internas de localización de momentos en archivos de vídeo, siempre que se acepte que el adaptador no está validado para producción y solo modifica el LM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas del paper (arXiv:2611.30320) para los resultados numéricos, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- El adaptador en sí ocupa unos 0,2 GB; el coste real lo determina el modelo base Qwen2.5-VL-7B-Instruct.
- Inferencia en bf16 del modelo base: aproximadamente 14-16 GB de VRAM, más el coste de los fotogramas de vídeo (hasta 768 a 2 fps), que puede elevar el uso de memoria de forma notable.
- GPU recomendadas: A100 40/80 GB o H100 para lotes grandes y vídeos largos; RTX 4090 (24 GB) viable en bf16 con lote 1 y número de fotogramas moderado.
- GPU de consumo: cabe en RTX 4090 y, con cuantización del modelo base (no incluida en este repo), potencialmente en GPUs de 16-24 GB; la cuantización del adaptador no está documentada.
- Despliegue: transformers 4.51.3 + peft 0.20.0 (versión obligatoria; con transformers 5 los pesos LoRA no se aplican silenciosamente). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-iougrpo-2fps-s0 | Adaptador sobre 7B | No disponible | LoRA GRPO con recompensa IoU temporal sobre Qwen2.5-VL-7B | apache-2.0 | Hugging Face (28 descargas) |
| Qwen2.5-VL-7B-Instruct (base) | Aproximadamente 7B | No disponible en la informacion | Modelo multimodal generalista | apache-2.0 (segun el base) | Hugging Face, ampliamente usado |
| Variantes placebo-controladas del mismo paper | Adaptador sobre 7B | No disponible | Mismo esquema sin recompensa de evidencia | apache-2.0 | Repositorio del autor |

La comparación con otros modelos de video temporal grounding (por ejemplo, enfoques especializados en Charades-STA) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo modifica el modelo de lenguaje: los pesos LoRA de la torre de visión son cero por el gradient checkpointing, así que no mejora la percepción visual.
- Dependencia estricta de versiones: transformers 4.51.3 y peft 0.20.0. Con transformers 5 la carga no falla pero los pesos LoRA quedan sin usar; el autor proporciona `tools/check_lora_keys.py` para verificarlo.
- Entrenado únicamente sobre 2.400 pares de Charades-STA: riesgo alto de sobreajuste al dominio y de generalización limitada a otros datasets de vídeo.
- Es un artefacto de investigación, no un modelo de producción; no hay validación fuera del paper ni datos de benchmarks en la model card.
- Riesgo de alucinación inherente al modelo base Qwen2.5-VL-7B-Instruct, no corregido por el adaptador.
- Sesgos del dataset Charades-STA (vídeos de actividades cotidianas, distribución lingüística concreta) que pueden propagarse al adaptador.
- Idiomas soportados no documentados; se heredan del modelo base.
- Licencia apache-2.0 en el adaptador, pero conviene verificar la licencia y condiciones del modelo base antes de uso comercial.
- Sin datos de latencia, throughput ni consumo de memoria publicados.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/evidence-audit-qwen7b-iougrpo-2fps-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper: https://arxiv.org/abs/2611.30320
- Repositorio de código y evaluación: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
