# jinzijie-bupt/evidence-audit-qwen7b-iougrpo-2fps-s0

## Resumen

`evidence-audit-qwen7b-iougrpo-2fps-s0` es un adaptador LoRA publicado por `jinzijie-bupt` sobre el modelo base Qwen2.5-VL-7B-Instruct, orientado a la tarea de video temporal grounding (localizar el intervalo temporal que responde a una consulta sobre un vídeo). El adaptador se entrenó con GRPO (Group Relative Policy Optimization) usando una recompensa basada en el IoU temporal, sobre 2.400 pares de entrenamiento extraídos del split de entrenamiento de Charades-STA, procesando el vídeo a 2 fps y con un máximo de 768 fotogramas.

El modelo acompaña al artículo "Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding" (ICLR 2027), que estudia hasta qué punto los modelos de grounding dependen realmente de la evidencia visual y no de atajos. Este repositorio contiene la semilla 0 (seed 0) de los modelos IoU-GRPO del paper, y aparece referenciado en varias tablas y figuras del mismo.

Es relevante porque demuestra un pipeline de ajuste fino con RL sobre un VLM de 7B para grounding temporal, con un adaptador ligero (0,2 GB) que se carga sobre el modelo base sin necesidad de reentrenarlo. El adaptador solo modifica el modelo de lenguaje: los pesos LoRA de la torre de visión quedaron a cero por el uso de gradient checkpointing durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal visión-lenguaje) |
| Parametros totales | No disponible (adaptador LoRA: r=16, alpha=32, dropout 0.05, sobre proyecciones q/k/v/o y gate/up/down) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | No disponibles (heredados del modelo base; no se especifican) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un modelo multimodal de visión-lenguaje. El ajuste se realiza mediante LoRA con rango 16, alpha 32 y dropout 0.05, aplicado a las proyecciones q/k/v/o y gate/up/down del modelo de lenguaje. Los pesos LoRA de la torre de visión son cero, por lo que el adaptador solo altera el modelo de lenguaje.

El entrenamiento emplea GRPO con una recompensa de IoU temporal, a 2 fps y con un máximo de 768 fotogramas por vídeo. Se usan 2.400 pares de entrenamiento del split de Charades-STA, 600 pasos del optimizador, learning rate 1e-5, coeficiente KL 0.04, 8 muestras por pregunta, 4 preguntas por paso y 20 pasos de warm-up. La plantilla de prompt es `timer1_default` y el entrenador es `code/29_grpo_native_iou.py`. Se trata de la semilla 0 (seed 0) de los modelos IoU-GRPO del paper.

## Capacidades

- Video temporal grounding: localización del intervalo temporal que responde a una consulta textual sobre un vídeo.
- Generación de texto y razonamiento multimodal heredados del modelo base Qwen2.5-VL-7B-Instruct.
- Procesamiento de vídeo a 2 fps con hasta 768 fotogramas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): visión heredada del modelo base; no se documentan otras.

## Casos de uso

- Búsqueda de momentos en vídeo: dado un vídeo y una consulta textual, el modelo devuelve el intervalo temporal que responde a la consulta, útil en sistemas de búsqueda y recuperación de vídeo.
- Anotación asistida de datasets de grounding: generar propuestas de intervalos temporales sobre vídeos de Charades-STA u otros datasets para acelerar el etiquetado.
- Evaluación de evidencia visual: auditar si un modelo de grounding depende de la evidencia visual o de atajos, usando los scripts de auditoría del repositorio de código.
- Investigación en RL para VLMs: servir como referencia reproducible (semilla 0) para comparar variantes de GRPO con recompensa de IoU temporal.
- Análisis de contenido audiovisual: localizar segmentos relevantes en vídeos largos (hasta 768 fotogramas a 2 fps) para resúmenes o indexación.
- Integración en pipelines de investigación: cargar el adaptador sobre el modelo base con transformers 4.51.3 y peft 0.20.0 para reproducir los resultados de las tablas del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen2.5-VL-7B-Instruct (el adaptador añade 0,2 GB).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en consumer GPU: no disponible en la información proporcionada.
- Opciones de despliegue: carga con transformers 4.51.3 y peft 0.20.0 (probado); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-iougrpo-2fps-s0 | LoRA sobre Qwen2.5-VL-7B-Instruct | No disponible | No disponible | Apache 2.0 | Hugging Face (PEFT) |
| Qwen2.5-VL-7B-Instruct (modelo base) | 7B | No disponible en la información | No disponible en la información | Apache 2.0 | Hugging Face |
| Otras semillas IoU-GRPO del paper | LoRA sobre Qwen2.5-VL-7B-Instruct | No disponible | No disponible | Apache 2.0 | No disponible en la información |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo modifica el modelo de lenguaje: los pesos LoRA de la torre de visión son cero, por lo que no mejora la percepción visual del modelo base.
- Los adaptadores guardados con transformers 4.51 y 5 usan nombres de módulo distintos; cargar uno bajo la otra versión no da error pero deja los pesos LoRA sin usar. Usar transformers 4.51.3 y peft 0.20.0, y verificar con `tools/check_lora_keys.py`.
- Entrenado a 2 fps y con un máximo de 768 fotogramas; el rendimiento fuera de esas condiciones no está documentado.
- Entrenado sobre 2.400 pares de Charades-STA; posible sobreajuste al dominio y a la distribución de ese dataset.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0, permite uso comercial; verificar las condiciones del modelo base Qwen2.5-VL-7B-Instruct.
- Caveat para producción: es un adaptador de investigación (semilla 0 de un paper), no un modelo listo para producción; requiere el modelo base y versiones específicas de librerías.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/evidence-audit-qwen7b-iougrpo-2fps-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper (arXiv): https://arxiv.org/abs/2611.30320
- Repositorio de código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
