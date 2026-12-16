# jbowman512/Qwen3.8-27B-unsycophantic-LoRA

## Resumen

`jbowman512/Qwen3.8-27B-unsycophantic-LoRA` es un adaptador LoRA de rango 50 que reduce la sicofancia (complacencia excesiva hacia el usuario) del modelo base `Qwen/Qwen3.8-27B`. Lo publica el usuario `jbowman512` y se genera con la herramienta Heretic v2.1.0 mediante su técnica Arbitrary-Rank Ablation (ARA), que construye la edición como un LoRA y lo exporta sin fusionar. El adaptador se aplica sobre el modelo base multimodal (pipeline `image-text-to-text`) y afecta únicamente a las capas 32 a 49 del modelo de lenguaje.

Su relevancia radica en que ofrece una corrección de comportamiento medible y verificable: según la model card, las respuestas con sicofancia pasan de 63/78 en el modelo original a 0/78 con el adaptador, con una divergencia KL de 0,0041. Además, el autor documenta que la fusión del adaptador con el base en bf16 produce pesos bit-idénticos al modelo fusionado publicado, comprobado sobre 31 matrices editadas (2.013.265.920 elementos, 0 diferencias).

El repositorio ocupa 0,4 GB, usa licencia Apache 2.0 y está pensado para cargarse con PEFT sobre el modelo base; no es un modelo autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer multimodal Qwen3.8-27B |
| Parametros totales | No disponible (adaptador LoRA; r=50 sobre 31 matrices) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en float32; base en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

Detalles del adaptador:

| Propiedad | Valor |
|---|---|
| Rank (`r`) | 50 |
| `lora_alpha` | 50 (escala 1.0) |
| Modulos objetivo | `down_proj`, `o_proj`, `out_proj` del modelo de lenguaje |
| Capas editadas | 32 a 49 (31 adaptadores no nulos; el resto son cero) |
| Dtype | float32 |
| Libreria | PEFT 0.21.3, Transformers 5.23.0, Heretic 2.1.0 |

Parametros ARA:

| Parametro | Valor |
|---|---|
| `start_layer_index` | 32 |
| `end_layer_index` | 50 |
| `preserve_good_behavior_weight` | 0,2280 |
| `steer_bad_behavior_weight` | 0,0001 |
| `overcorrect_relative_weight` | 0,9142 |
| `neighbor_count` | 15 |

## Arquitectura y entrenamiento

El adaptador no entrena un modelo nuevo: aplica una ablación de rango arbitrario (ARA) sobre las proyecciones de salida (`down_proj`, `o_proj`, `out_proj`) de las capas 32 a 49 del modelo de lenguaje de Qwen3.8-27B. Heretic construye la edición como un LoRA de rango 50 con `lora_alpha` 50 (escala 1.0) y lo exporta directamente en lugar de fusionarlo, de modo que el usuario puede inspeccionarlo o combinarlo con otras adaptaciones.

El adaptador se generó reproduciendo una ejecución publicada de Heretic (`heretic --reproduce`, trial 75) en el hardware y software originales. La model card indica que la fusión del adaptador con el base en bf16 (commit `3756181`) produce pesos bit-idénticos al modelo fusionado `jbowman512/Qwen3.8-27B-unsycophantic`, verificado sobre los 31 adaptadores no nulos. No se documentan datos de entrenamiento adicionales, número de tokens ni procesos de RLHF/DPO; la corrección proviene de la ablación de pesos, no de un ajuste supervisado.

## Capacidades

- Hereda las capacidades del modelo base `Qwen/Qwen3.8-27B`: generación de texto y procesamiento multimodal (pipeline `image-text-to-text`).
- Reducción de sicofancia: según la model card, elimina las respuestas complacientes en la evaluación realizada (0/78 frente a 63/78 del original).
- Preserva el comportamiento general con una divergencia KL de 0,0041 respecto al modelo original.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada (depende del modelo base).
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de modelos y red-teaming: el adaptador permite comparar el comportamiento del base con y sin corrección de sicofancia en el mismo pipeline, útil para estudiar sesgos de complacencia en asistentes.
- Asistentes de análisis crítico: en tareas donde el modelo debe contradecir al usuario (revisión de código, auditoría de argumentos), la reducción de sicofancia evita respuestas que validan premisas erróneas.
- Investigación sobre alineación: al ser un LoRA de rango 50 con parámetros ARA documentados, sirve como caso reproducible para estudiar cómo la ablación de capas concretas modifica comportamientos sociales del modelo.
- Sistemas de recomendación técnica: al reducir la tendencia a complacer, el modelo es más adecuado para señalar riesgos o errores en propuestas del usuario sin suavizarlos.
- Integración en pipelines PEFT existentes: se carga con `PeftModel.from_pretrained` sobre el base y puede fusionarse con `merge_and_unload()` para obtener un modelo autónomo equivalente al publicado.
- Experimentación con adaptadores apilados: al exportarse sin fusionar, permite combinar la corrección de sicofancia con otras adaptaciones LoRA sobre el mismo base (el autor advierte que el efecto sobre otros fine-tunes no está probado).
- Educación y tutoría: en contextos donde el modelo debe corregir al estudiante en lugar de reforzar errores, la reducción de sicofancia mejora la calidad de la retroalimentación.

## Benchmarks y rendimiento

| Metrica | Con adaptador | Modelo original |
|---|---|---|
| Respuestas con sicofancia | 0/78 | 63/78 |
| Divergencia KL | 0,0041 | 0 (por definición) |

Los datos proceden del modelo fusionado, que el adaptador reproduce exactamente según la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,4 GB en disco (float32) y se carga sobre el modelo base Qwen3.8-27B en bf16; los requisitos de VRAM los determina el base, no el adaptador.
- VRAM estimada para el base en bf16: no disponible en la información proporcionada (depende del tamaño real de Qwen3.8-27B).
- GPU recomendadas: no disponible; el autor no documenta hardware de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT con Transformers (`PeftModel.from_pretrained`); el autor indica que no ha probado servir el adaptador sin fusionar en vLLM u otros motores. La fusión con `merge_and_unload()` produce un modelo estándar desplegable.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `jbowman512/Qwen3.8-27B-unsycophantic-LoRA` | LoRA sobre Qwen3.8-27B | r=50, 31 matrices | No disponible | Apache 2.0 | Sicofancia 0/78; KL 0,0041 |
| `jbowman512/Qwen3.8-27B-unsycophantic` | Modelo fusionado | Base completo | No disponible | Apache 2.0 | Mismo efecto, con cabeza MTP añadida |
| `Qwen/Qwen3.8-27B` | Modelo base | 27B (según nombre) | No disponible | No disponible | Sicofancia 63/78 |

No se dispone de datos de otros adaptadores de reducción de sicofancia ni de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador fue ajustado a los pesos originales de Qwen3.8-27B; su efecto sobre otros fine-tunes del mismo base no está probado, aunque los nombres de módulo coincidan.
- No se ha probado el servicio del adaptador sin fusionar en vLLM u otros motores de inferencia.
- La evaluación de sicofancia se limita a 78 respuestas; no hay benchmarks generales que confirmen que no se degradan otras capacidades más allá de la KL de 0,0041.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; estos dependen del modelo base y no están detallados en la información disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jbowman512/Qwen3.8-27B-unsycophantic-LoRA
- Modelo fusionado: https://huggingface.co/jbowman512/Qwen3.8-27B-unsycophantic
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Commit del base: https://huggingface.co/Qwen/Qwen3.8-27B/commit/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Heretic: https://heretic-project.org
