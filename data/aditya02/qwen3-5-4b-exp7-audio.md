# Aditya02/Qwen3.5-4B-exp7-audio

## Resumen
Qwen3.5-4B-exp7-audio es un ajuste fino (SFT) del modelo multimodal Qwen/Qwen3.5-4B, desarrollado por el usuario Aditya02 y publicado en Hugging Face. El checkpoint está especializado en una tarea muy concreta: la extracción de transcripciones de audio en formato JSON estricto (RFC-8259), con indentación canónica de dos espacios y validación de esquema. Se ha entrenado sobre un conjunto sintético de 200 filas de entrenamiento y 50 de validación (`synthetic_audio_v1`), partiendo de un checkpoint intermedio previo (`Aditya02/Qwen3.5-4B-exp6-ep1`) y fusionando los pesos en el formato oficial bfloat16 del modelo base.

El modelo conserva la arquitectura multimodal completa de Qwen3.5-4B: 4.659.865.088 parámetros totales, 738 tensores (690 en BF16 y 48 vectores F32 para `A_log`/`norm` del mecanismo GDN), incluyendo los 15 tensores `mtp.*` y los 297 tensores `visual.*` del modelo original. El repositorio ocupa 18,7 GB y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia es acotada pero práctica: demuestra cómo un ajuste fino pequeño y dirigido puede mejorar de forma medible tareas de extracción estructurada sobre transcripciones largas (6K–50K tokens) con hablantes múltiples, un caso frecuente en pipelines de actas de reuniones y llamadas B2B. No es un modelo de propósito general mejorado, sino un especialista con regresiones documentadas en otras áreas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda Qwen3.5-4B; incluye tensores `visual.*` y `mtp.*`, y mecanismo GDN con `A_log`/`norm` en F32) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; cuantizaciones posteriores no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (690 tensores BF16 + 48 tensores F32, 2 shards) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con torre visual (297 tensores `visual.*`) y módulos `mtp.*` (15 tensores), presumiblemente relacionados con predicción multi-token. El ajuste fino se ha fusionado en el formato oficial bfloat16 del modelo base, preservando la totalidad de los tensores originales, incluidos los 48 vectores F32 del mecanismo GDN (`A_log` y `norm`). No se documentan cambios estructurales en la arquitectura, solo un SFT dirigido.

El entrenamiento consistió en 3 épocas sobre 200 filas verificadas por un validador (`verifier-gated`) y 50 filas de validación del dataset sintético `synthetic_audio_v1`, partiendo de `Aditya02/Qwen3.5-4B-exp6-ep1`. Las remediaciones objetivo fueron cuatro: JSON estricto con `indent=2` para evitar errores de profundidad de corchetes en transcripciones AMI de 6K–50K tokens; disciplina de `additionalProperties: false` y enums sensibles a mayúsculas; prohibición de `null` en hojas no anulables; y agregación multi-hablante con aritmética de llamadas B2B. No se menciona RLHF ni DPO, solo SFT supervisado.

## Capacidades
- Extracción de transcripciones de audio a JSON estricto conforme a RFC-8259, con indentación de dos espacios.
- Cumplimiento de esquemas con `additionalProperties: false` y enums cerrados sensibles a mayúsculas.
- Respeto de tipos no anulables en campos `string`, `integer` y `object`.
- Agregación multi-hablante sobre transcripciones largas con marcas `[mm:ss] SPEAKER:`.
- Aritmética de llamadas B2B: ajustes de coste presupuestario y cálculos multi-revisión.
- Extracción de elementos de acción de reuniones completas y criterios de evaluación de prototipos.
- Procesamiento multimodal heredado del modelo base (pipeline `image-text-to-text`, tensores visuales preservados), aunque el ajuste se centra en audio transcrito.
- Soporte de tool calling y agentes: no documentado en la información disponible.

## Casos de uso
- Actas de reuniones a partir de transcripciones AMI: el modelo convierte transcripciones largas con múltiples hablantes en JSON estructurado con elementos de acción, aprovechando las remediaciones específicas sobre `audio_ami`.
- Extracción de datos de llamadas comerciales B2B: genera objetos JSON con aritmética de costes y múltiples revisiones, cubierto por el slice `audio_call` con un 0,740 de overall.
- Pipelines de post-procesado de ASR: al emitir JSON estricto y parseable, se puede encadenar directamente a validadores de esquema sin pasos intermedios de limpieza.
- Evaluación de prototipos con criterios estructurados: el modelo extrae criterios y los serializa en campos tipados, útil en herramientas internas de QA.
- Generación de informes estructurados desde audio de atención al cliente: los campos no anulables evitan huecos en la salida y facilitan su ingesta en bases de datos.
- Integración en flujos con salida validada por esquema: al reducir errores de `JSONDecodeError` y deriva de cierre de raíz, disminuye la tasa de reintentos en producción.
- Procesamiento de documentos con imagen y texto: aunque el foco es audio, conserva la torre visual del modelo base para entradas mixtas, si bien el slice `sob_image` muestra regresión frente a la base.

## Benchmarks y rendimiento

Comparativa publicada por el autor (formato Overall / Val.Acc / Ungated Val.Acc):

| Benchmark | Base | Exp 5 | Exp 6 | Exp 7 Audio |
|---|---|---|---|---|
| SOB aggregate | 0,836 / 0,761 / 0,799 | 0,797 / 0,702 / 0,756 | 0,870 / 0,805 / 0,843 | 0,877 / 0,810 / 0,846 |
| `sob_audio` | 0,690 / 0,182 / 0,190 | 0,388 / 0,108 / 0,118 | 0,556 / 0,155 / 0,166 | 0,717 / 0,205 / 0,216 |
| `sys130` | 0,691 / 0,500 / 0,520 | 0,644 / 0,431 / 0,475 | 0,641 / 0,446 / 0,481 | 0,604 / 0,416 / 0,445 |
| `sob_image` | 0,688 / 0,535 / 0,538 | 0,561 / 0,400 / 0,409 | 0,690 / 0,566 / 0,573 | 0,744 / 0,597 / 0,599 |
| `sob_text` | 0,848 / 0,787 / 0,827 | 0,819 / 0,732 / 0,789 | 0,887 / 0,833 / 0,873 | 0,888 / 0,836 / 0,874 |

Slices de `sys130`:

| Slice | Base | Exp 5 | Exp 6 | Exp 7 Audio |
|---|---|---|---|---|
| `all130` | 0,691 / 0,500 / 0,520 | 0,644 / 0,431 / 0,475 | 0,641 / 0,446 / 0,481 | 0,604 / 0,416 / 0,445 |
| `clean115` | 0,714 / 0,563 / 0,565 | 0,690 / 0,490 / 0,525 | 0,683 / 0,503 / 0,531 | 0,625 / 0,465 / 0,484 |
| `text` | 0,766 / 0,712 / 0,712 | 0,766 / 0,680 / 0,680 | 0,761 / 0,685 / 0,685 | 0,765 / 0,681 / 0,681 |
| `image` | 0,701 / 0,501 / 0,506 | 0,647 / 0,403 / 0,458 | 0,640 / 0,423 / 0,467 | 0,544 / 0,362 / 0,393 |
| `audio_call` | 0,686 / 0,578 / 0,578 | 0,751 / 0,552 / 0,552 | 0,741 / 0,549 / 0,549 | 0,740 / 0,552 / 0,552 |
| `audio_ami` | 0,526 / 0,048 / 0,194 | 0,314 / 0,000 / 0,114 | 0,333 / 0,032 / 0,123 | 0,458 / 0,060 / 0,164 |

Recuento de fallos (unparseable / schema-invalid / hit-limit):

| Benchmark | Base | Exp 6 | Exp 7 Audio |
|---|---|---|---|
| `sob_audio` | 2/5/2 | 23/4/7 | 1/1/1 |
| `sys130` | 0/3/0 | 3/8/1 | 15/4/0 |
| `sob_image` | 7/18/4 | 14/11/3 | 4/7/3 |
| `sob_text` | 3/164/0 | 6/17/2 | 0/25/0 |

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB solo para pesos (4,66 mil millones de parámetros), más overhead de activaciones y del procesador multimodal; en la práctica, se recomienda un mínimo de 12–16 GB.
- En cuantización de 8 bits, el peso baja a unos 4,7 GB; en 4 bits, a unos 2,4 GB, aunque no se publican cuantizaciones oficiales ni se garantiza el comportamiento tras cuantizar.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue en producción; una RTX 4090 (24 GB) es suficiente para inferencia en BF16 de un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB, ajustado) y, con cuantización, en GPUs de 8–12 GB.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI y llama.cpp/Ollama si se generan cuantizaciones GGUF; no se documentan despliegues probados por el autor.
- Latencia y throughput: no disponibles. El coste de generación será alto en transcripciones de 6K–50K tokens por la longitud de salida JSON.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-exp7-audio | 4,66 B | no disponible | SFT para JSON de audio | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | 4,66 B | no disponible | Modelo base multimodal | Apache 2.0 (según base) | Hugging Face |
| Aditya02/Qwen3.5-4B-exp6-ep1 | 4,66 B | no disponible | Checkpoint intermedio del mismo autor | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada. Frente a su base, exp7 mejora `sob_audio` (0,717 frente a 0,690) y `sob_text` (0,888 frente a 0,848), pero empeora `sys130` (0,604 frente a 0,691) y el slice `image` (0,544 frente a 0,701).

## Limitaciones y advertencias
- Regresión clara en `sys130` (0,604 frente a 0,691 de la base) y en el slice `image` (0,544 frente a 0,701): no es un sustituto general del modelo base.
- Aumento de fallos `unparseable` en `sys130` (15 frente a 0 en la base) y de `schema-invalid` en `sob_text` (25 frente a 164 en la base, aunque empeora respecto a exp6).
- El slice `audio_ami` sigue siendo débil (0,458 de overall, 0,060 de Val.Acc), por lo que la agregación de reuniones largas dista de ser fiable.
- Entrenamiento sobre datos sintéticos (`synthetic_audio_v1`) con solo 200 filas: riesgo de sobreajuste al formato y de generalización limitada a transcripciones reales.
- Riesgo de alucinación en campos JSON y en aritmética de llamadas; se recomienda validación de esquema en producción.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo es un experimento personal con 0 descargas y 0 likes en el momento de la ficha.
- Longitud de contexto no documentada; las pruebas se hicieron con transcripciones de 6K–50K tokens, pero no se especifica el límite del modelo.

## Enlaces
- [Hugging Face: Aditya02/Qwen3.5-4B-exp7-audio](https://huggingface.co/Aditya02/Qwen3.5-4B-exp7-audio)
- [Modelo base: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Checkpoint previo: Aditya02/Qwen3.5-4B-exp6-ep1](https://huggingface.co/Aditya02/Qwen3.5-4B-exp6-ep1)
