# iclropen/evidence-audit-qwen7b-pc-a1-s1

## Resumen

`evidence-audit-qwen7b-pc-a1-s1` es un adaptador LoRA (PEFT) sobre el modelo base Qwen2.5-VL-7B-Instruct, desarrollado por el grupo de investigacion detrás del paper *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (arXiv:2611.30320, aceptado en ICLR 2027). El adaptador está entrenado con un objetivo "placebo-controlled" que busca que el modelo base su dependencia de la evidencia visual real en tareas de localización temporal de eventos en vídeo (video temporal grounding), en lugar de apoyarse en atajos o correlaciones espurias del dataset.

El modelo resuelve un problema concreto: los modelos de video temporal grounding pueden acertar la respuesta sin usar realmente la evidencia del vídeo (por sesgos del dataset o del lenguaje). Este adaptador añade márgenes de entrenamiento que penalizan las respuestas que no caen cuando se edita el evento en el vídeo, manteniendo la precisión bajo ediciones placebo fuera del evento. El checkpoint se publica como parte de la release anónima de revisión de ICLR y está evaluado en el benchmark Charades-STA.

Es relevante ahora porque propone una metodología de auditoría de evidencia para modelos multimodales de vídeo, un área con creciente interés en agentes y sistemas que deben justificar sus respuestas con evidencia verificable. El adaptador es pequeño (0,2 GB) y se carga sobre el modelo base de 7B, lo que permite reproducir los experimentos con recursos moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal con vision) |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=32 sobre proyecciones q/k/v/o y gate/up/down; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar de transformers) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un modelo multimodal de visión-lenguaje de 7B parámetros. El LoRA tiene rango r=16, alpha=32 y dropout 0,05, aplicado a las proyecciones q/k/v/o y gate/up/down. El entrenamiento usa el objetivo placebo-controlled descrito en la Sección 4 del paper: mantiene la verosimilitud de la respuesta anotada ponderada por α y añade dos márgenes por cada operador de edición, de modo que la respuesta anotada debe ser más probable en el vídeo limpio y en un vídeo con edición placebo emparejada fuera del evento que en el vídeo con el evento editado. Un término hinge limita la caída bajo la edición placebo a un umbral definido por el modelo de referencia.

Los hiperparámetros de entrenamiento son: pesos de operador con Group-DRO, α = 1,0, β = 0,1, cota de placebo "placebo drop ≤ 1,25 × reference drop + 0,10", 2.400 pares de entrenamiento del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulación de gradiente 8, learning rate 5e-6, semilla 1. Se usan cinco operadores de edición (swap, mask, blur, tshift, shuffle), dos por ejemplo. La entrada de vídeo se muestrea a 2 fps con un máximo de 768 frames y se usa la plantilla de prompt `timer1_default`. El trainer es `code/27_papo_train_qcdro_v3seln_r5.py`.

## Capacidades

- Localización temporal de eventos en vídeo (video temporal grounding): identifica intervalos temporales de eventos descritos en lenguaje natural.
- Auditoría de dependencia de evidencia: el adaptador está diseñado para que las respuestas caigan cuando se edita el evento en el vídeo, permitiendo medir si el modelo usa evidencia real.
- Razonamiento multimodal vídeo-lenguaje heredado del base Qwen2.5-VL-7B-Instruct.
- Procesamiento de vídeo a 2 fps con hasta 768 frames por ejemplo.
- No se documentan capacidades de tool calling, function calling ni agentes en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de robustez de modelos de video temporal grounding: usar el adaptador junto con los scripts de auditoría del repositorio de código para medir la caída de precisión bajo ediciones del evento y comparar con ediciones placebo, verificando si el modelo depende de evidencia visual real.
- Investigación en sesgos de dataset: analizar si un modelo base acierta en Charades-STA por atajos lingüísticos o de duración en lugar de por contenido visual, usando el adaptador como referencia entrenada con el objetivo placebo-controlled.
- Reproducción de experimentos del paper: cargar el adaptador con transformers 5.x y peft 0.19.1 o superior para reproducir las Tablas 6, 9 y 16, la Figura 5 y el Apéndice A.1 del paper.
- Desarrollo de sistemas de verificación de evidencia en vídeo: integrar el adaptador en pipelines que necesiten justificar localizaciones temporales con evidencia comprobable, por ejemplo en anotación asistida de vídeo o control de calidad de datasets.
- Benchmarking de adaptadores LoRA multimodales: usar este checkpoint como caso de estudio de cómo un adaptador pequeño (0,2 GB) modifica el comportamiento de evidencia de un modelo de 7B sin reentrenar el base.
- Docencia y formación en evaluación de modelos multimodales: ilustrar con un ejemplo reproducible cómo diseñar objetivos de entrenamiento que penalicen atajos y midan dependencia de evidencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el adaptador aparece en las Tablas 6, 9 y 16, la Figura 5 y el Apéndice A.1 del paper (arXiv:2611.30320), pero los valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,2 GB; el modelo base Qwen2.5-VL-7B-Instruct en bfloat16 requiere aproximadamente 14-16 GB de VRAM, más el coste de procesar hasta 768 frames de vídeo a 2 fps.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de gama alta con 24 GB (RTX 3090/4090) para el base en bfloat16; con cuantizacion de 8 o 4 bits el base puede caber en GPUs de 16 GB o menos, aunque no se documenta soporte específico del adaptador con cuantizacion.
- Cabe en consumer GPU: sí, en RTX 3090/4090 con el base en bfloat16; en GPUs de 16 GB probablemente con cuantizacion del base (no verificado en la información proporcionada).
- Opciones de despliegue: transformers 5.x (probado con 5.12.1) y peft 0.19.1 o superior, con `qwen-vl-utils`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-pc-a1-s1 (este) | LoRA sobre 7B | No disponible | Video temporal grounding con auditoría de evidencia | Apache 2.0 | Hugging Face (iclropen) |
| Qwen2.5-VL-7B-Instruct (base) | 7B | No disponible en la información proporcionada | Visión-lenguaje general | Apache 2.0 | Hugging Face (Qwen) |
| Otros adaptadores del mismo paper (variantes α, β, semilla) | LoRA sobre 7B | No disponible | Video temporal grounding | Apache 2.0 | Hugging Face (jinzijie-bupt) |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas con alternativas.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente con 2.400 pares del split de entrenamiento de Charades-STA; su generalización a otros datasets de video temporal grounding no está documentada en la información proporcionada.
- Requiere transformers 5.x (probado con 5.12.1) y peft 0.19.1 o superior. Cargar el adaptador con transformers 4.51 no da error pero deja los pesos LoRA sin usar, lo que produce resultados silenciosamente incorrectos. El script `tools/check_lora_keys.py` del repositorio de código verifica que el adaptador se ha cargado.
- Riesgo de alucinación: no evaluado en la información proporcionada; el objetivo placebo-controlled está diseñado para reducir la dependencia de atajos, pero no elimina el riesgo de respuestas incorrectas.
- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse sobre Charades-STA, puede heredar los sesgos de ese dataset (distribución de duraciones, vocabulario de acciones, dominios de vídeo).
- Idiomas soportados: no disponibles; el prompt template `timer1_default` y el dataset Charades-STA son en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct tiene su propia licencia que debe respetarse.
- Es un checkpoint de revisión anónima de ICLR 2027; la model card indica que se mantiene sin cambios como parte de la release de revisión.
- No se documentan capacidades de tool calling, agentes ni multilingüismo para este adaptador.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a1-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper: https://arxiv.org/abs/2611.30320
- Código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
- Página del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de código y scripts de evaluación (Hugging Face): https://huggingface.co/iclropen/evidence-audit-code
