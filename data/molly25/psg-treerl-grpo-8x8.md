# Molly25/psg-treerl-grpo-8x8

## Resumen

PSG-TreeRL GRPO 8x8 es un conjunto de adaptadores LoRA entrenados sobre el modelo base Qwen/Qwen3.5-4B para la tarea de localización temporal de vídeo (video-temporal-localization). Lo desarrolla el usuario Molly25 y se publica bajo el formato PEFT, con dos checkpoints de inferencia correspondientes a los pasos 100 y 130 de un proceso de entrenamiento con GRPO (Group Relative Policy Optimization).

El modelo resuelve el problema de identificar, dentro de un vídeo, el intervalo temporal que responde a una consulta en lenguaje natural. Para ello aplica un esquema de muestreo de ocho consultas distintas por paso y ocho trayectorias independientes por consulta, lo que da nombre al release (8x8). Cada adaptador tiene rango 32 y alpha 64, y se exporta como 496 tensores a partir de ocho shards FSDP.

La relevancia del release es doble: por un lado, demuestra la aplicación de RL con GRPO a una tarea de grounding temporal sobre un modelo multimodal de 4B parámetros; por otro, publica métricas concretas de recompensa temporal y mIoU ponderado por fotogramas sobre un conjunto de validación de 20 consultas, lo que permite reproducir y comparar el efecto del entrenamiento entre los pasos 100 y 130.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen/Qwen3.5-4B |
| Parametros totales | no disponible (adaptadores LoRA de rango 32; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA; 496 tensores) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre Qwen/Qwen3.5-4B, un modelo multimodal de tipo imagen-texto (la carga se realiza con `AutoModelForImageTextToText`). El entrenamiento emplea GRPO, un algoritmo de optimización por política con recompensas relativas dentro de un grupo de muestras. En cada paso se muestrean ocho consultas distintas y ocho trayectorias independientes por consulta, lo que configura el esquema 8x8 del nombre del release.

Los adaptadores se exportaron desde ocho shards FSDP y contienen 496 tensores cada uno. Se publican dos checkpoints: el paso 100, con recompensa temporal de 0,6210 y mIoU ponderado por fotogramas de extremo a extremo de 0,6601, y el paso 130, con recompensa temporal de 0,6441 (sin evaluación de mIoU). Las métricas proceden del mismo conjunto de 20 consultas de validación. La integración con el pipeline de inferencia se realiza mediante PEFT, fusionando el adaptador con el modelo base (`merge_and_unload`).

## Capacidades

- Localización temporal de vídeo: identifica intervalos temporales en un vídeo a partir de una consulta en lenguaje natural.
- Procesamiento multimodal imagen-texto heredado del modelo base Qwen3.5-4B.
- Razonamiento multi-paso orientado a la tarea de grounding temporal, entrenado con GRPO.
- Soporte de inferencia mediante PEFT con fusión del adaptador sobre el modelo base.
- Dos checkpoints alternativos (paso 100 y paso 130) para comparar el efecto del entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión general o audio: no disponibles para este adaptador.

## Casos de uso

- Búsqueda de momentos concretos en archivos de vídeo: dado un catálogo de grabaciones, el modelo localiza el intervalo que responde a una consulta del usuario, adecuado por su entrenamiento específico en localización temporal.
- Indexación y anotación automática de vídeo: genera intervalos temporales que alimentan un índice de búsqueda o una base de datos de anotaciones, reduciendo el trabajo manual de etiquetado.
- Resumen de contenido audiovisual: a partir de la localización de segmentos relevantes, se pueden extraer clips para resúmenes o highlights.
- Moderación y revisión de contenido: localizar en un vídeo los tramos que cumplen un criterio descrito en texto para su revisión posterior por un operador humano.
- Investigación en RL para grounding temporal: los dos checkpoints publicados permiten reproducir el efecto de GRPO con muestreo 8x8 y comparar recompensa y mIoU entre pasos.
- Sistemas de preguntas y respuestas sobre vídeo: el intervalo localizado se pasa a un módulo de descripción o VQA para responder preguntas sobre el contenido concreto del segmento.
- Integración en pipelines de análisis de vigilancia o deporte: localización de eventos descritos en lenguaje natural dentro de grabaciones largas, con el modelo base como extractor multimodal.

## Benchmarks y rendimiento

| Checkpoint | Recompensa temporal | mIoU ponderado por fotogramas (end-to-end) |
|---|---:|---:|
| Paso 100 | 0,6210 | 0,6601 |
| Paso 130 | 0,6441 | no evaluado |

Las métricas se calculan sobre el mismo conjunto de 20 consultas de validación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene 4B parámetros y los adaptadores LoRA son ligeros (repo de 0,3 GB), por lo que la carga principal corresponde al modelo base en bfloat16.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: probablemente sí para el modelo base de 4B en precisión reducida, aunque no se confirma en la documentación.
- Opciones de despliegue: PEFT + Transformers (carga con `AutoModelForImageTextToText` y `PeftModel`), fusión con `merge_and_unload` y guardado en safetensors; pipeline de inferencia PSG-TreeRL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de localización temporal de vídeo ni de adaptadores equivalentes en la documentación proporcionada. Los datos de comparación con alternativas de la misma categoría figuran como no disponibles.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor o al modelo base.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Evaluación limitada a 20 consultas de validación, lo que reduce la significación estadística de las métricas.
- El paso 130 no tiene mIoU evaluado, por lo que la comparación entre checkpoints es parcial.
- Riesgo de alucinación de intervalos temporales no cuantificado; conviene validar las salidas en producción.
- Dependencia del pipeline de inferencia específico (rama `grpo-step-000090`), lo que puede limitar la portabilidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Es un adaptador, no un modelo completo: requiere cargar el modelo base Qwen/Qwen3.5-4B y fusionarlo para su uso.

## Enlaces

- Hugging Face: https://huggingface.co/Molly25/psg-treerl-grpo-8x8
- Pipeline de inferencia PSG-TreeRL: https://github.com/Molly6040/psg-treerl-inference/tree/grpo-step-000090
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
