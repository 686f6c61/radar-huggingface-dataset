# DuaneKiser/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF

## Resumen

Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF es una cuantización en formato GGUF de un ajuste fino multi-etapa del modelo Qwen3.5-9B, publicado por el usuario DuaneKiser a partir del trabajo original de DavidAU (con colaboración de Nightmedia). El modelo parte de una base abliterada y "heretic" (eliminación deliberada de los mecanismos de rechazo del modelo original), y se ha afinado en varias fases combinando varios ajustes finos propios del autor sobre Qwen 3.5 9B, con el objetivo declarado de elevar la inteligencia general y el seguimiento de instrucciones.

El resultado es un modelo de aproximadamente 8.950 millones de parámetros con soporte multimodal (pipeline `image-text-to-text`), ventana de contexto no especificada en la información proporcionada, y una licencia Apache 2.0. Se distribuye en cuantizaciones GGUF "regulares" y "MTP" (multi-token prediction), con calibración mediante NEO Imatrix, y soporta 16 idiomas, entre ellos el español.

Su relevancia radica en que, según los datos del autor, este ajuste de 9B supera en varios benchmarks clásicos (ARC-C, ARC-E, BoolQ, HellaSwag, OpenBookQA, PIQA, WinoGrande) a los modelos base Qwen3.5-9B, Qwen3.5-27B e incluso iguala a algunos modelos de 27B en ciertas pruebas, manteniendo un tamaño que puede ejecutarse en hardware de consumo. Es, además, un modelo explícitamente sin censura, orientado a casos de uso creativos y de rol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5), con soporte multimodal image-text-to-text; no se detalla la arquitectura interna exacta |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (regulares y MTP), incluyendo bf16, mxfp8, mxfp4; calibración NEO Imatrix |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo; el modelo base sí se distribuye en bfloat16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino multi-etapa y multi-modelo realizado sobre Qwen 3.5 9B, según la model card, en hardware local por DavidAU y Nightmedia. Se combinaron varios ajustes finos previos del autor sobre la misma base para construir un merge multi-etapa orientado a mejorar la inteligencia general y el seguimiento de instrucciones.

Un rasgo distintivo es que se trata de un modelo "heretic" y "abliterated": el proceso de abliteración elimina las direcciones de activación asociadas al rechazo, y el ajuste posterior se realizó después de ese paso. La model card indica que el bloque de razonamiento ("thinking") ha sido compactado y, en muchos casos, reforzado. También se ofrecen variantes MTP (multi-token prediction) para acelerar la decodificación, y el autor menciona modos de razonamiento e instruct conmutables en tiempo de ejecución (incluyendo modos denominados "Spoon" y "Einstein") en versiones Q6/Q8 de la familia, aunque no se detalla si todas esas variantes están presentes en este repositorio concreto. No se proporcionan datos sobre número de tokens de entrenamiento ni composición del dataset.

## Capacidades

- Generación de texto en 16 idiomas, con especial énfasis en inglés y soporte para español, francés, alemán, italiano, portugués, ruso, árabe, chino, japonés, coreano, hindi, indonesio, polaco, tailandés y vietnamita.
- Razonamiento y modo "thinking" con bloque de razonamiento compactado; el autor indica que el rendimiento en modo thinking es superior al mostrado en los benchmarks en modo instruct.
- Generación de código y tareas de programación (etiqueta "coder").
- Escritura creativa, ficción y roleplaying (etiquetas "creative", "writing", "fiction", "roleplaying").
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`), aunque no se detallan tareas concretas de visión.
- Seguimiento de instrucciones reforzado mediante el ajuste multi-etapa.
- Modelo sin censura (uncensored/abliterated): no aplica rechazo automático a solicitudes.
- Soporte de decodificación acelerada mediante variantes MTP (multi-token prediction).
- No se menciona explícitamente soporte de tool calling, function calling ni uso agéntico en la información disponible.

## Casos de uso

- Escritura creativa y ficción: el modelo está etiquetado específicamente para escritura y ficción, y su naturaleza sin censura permite generar narrativa sin rechazos por contenido sensible, útil para autores que necesitan borradores sin filtros.
- Roleplaying y personajes conversacionales: la combinación de seguimiento de instrucciones reforzado y ausencia de censura lo hace adecuado para chatbots de personaje en entornos controlados donde el operador asume la responsabilidad del contenido.
- Asistente de programación local: con ~9B parámetros y cuantizaciones GGUF, puede ejecutarse en una GPU de consumo para autocompletado y generación de código en entornos sin conexión.
- Razonamiento en modo thinking para tareas analíticas: el bloque de razonamiento compactado permite resolver problemas de varios pasos con un coste de tokens reducido frente a modelos con cadenas de pensamiento más largas.
- Procesamiento multilingüe: al cubrir 16 idiomas, sirve para tareas de traducción, resumen o generación en español y otras lenguas europeas y asiáticas sin necesidad de modelos separados.
- Evaluación comparativa de ajustes finos: investigadores interesados en el efecto de la abliteración y el merge multi-etapa pueden usar este modelo como caso de estudio frente a Qwen3.5-9B-Instruct base.
- Despliegue en hardware limitado: las cuantizaciones mxfp4 y mxfp8 permiten ejecutar el modelo en GPUs de 8-16 GB de VRAM manteniendo métricas cercanas al bf16 según los datos del autor.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor (evaluación en modo instruct):

| Modelo | Cuantización | ARC-C | ARC-E | BoolQ | HellaSwag | OpenBookQA | PIQA | WinoGrande |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-9B-The-Defiant-Fable (este modelo) | bf16 | 0,649 | 0,832 | 0,895 | 0,713 | 0,482 | 0,783 | 0,699 |
| Qwen3.5-9B-The-Defiant-Fable (este modelo) | mxfp8 | 0,647 | 0,836 | 0,895 | 0,706 | 0,460 | 0,784 | 0,695 |
| Qwen3.5-9B-The-Defiant-Fable (este modelo) | mxfp4 | 0,640 | 0,824 | 0,886 | 0,703 | 0,468 | 0,780 | 0,691 |
| Qwen3.5-9B-Instruct (base) | mxfp8 | 0,571 | 0,719 | 0,895 | 0,683 | 0,426 | 0,770 | 0,671 |
| Qwen3.5-27B-Instruct (base) | mxfp8 | 0,557 | 0,711 | 0,868 | 0,533 | 0,452 | 0,706 | 0,695 |
| Qwen3.6-27B-Instruct (base) | mxfp8 | 0,647 | 0,803 | 0,910 | 0,773 | 0,450 | 0,806 | 0,742 |
| Qwen3.6-35B-A3B-Instruct (base) | mxfp8 | 0,581 | 0,757 | 0,892 | 0,751 | 0,428 | 0,803 | 0,688 |
| Qwen3.8-27B (base) | mxfp8 | 0,591 | 0,782 | 0,896 | 0,746 | 0,448 | 0,801 | 0,711 |

Según el autor, el modelo supera a Qwen3.5-9B-Instruct y Qwen3.5-27B-Instruct en las siete métricas, y en algunos casos iguala a Qwen3.6-27B-Instruct. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Para un modelo de ~8,95B parámetros, las cuantizaciones mxfp4 (4 bits) ocuparían aproximadamente 5-6 GB de pesos, mxfp8 (8 bits) en torno a 9-10 GB, y bf16 unos 18 GB, más overhead de contexto.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de consumo como RTX 3060 12 GB (mxfp4/mxfp8 con contexto moderado), RTX 4070/4080/4090 (mxfp8 y bf16), y en GPUs de datacenter como A100 o H100 para bf16 con contexto largo.
- Cabe en GPU de consumo: sí, presumiblemente en cuantizaciones mxfp4/mxfp8 en GPUs de 8-12 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el autor indica "endpoints_compatible". Las variantes MTP requieren soporte específico de multi-token prediction en el runtime.
- Latencia y throughput: no disponibles. Las variantes MTP están diseñadas para acelerar la decodificación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (Defiant-Fable 9B GGUF) | ~8,95B | no disponible | Apache 2.0 | Ajuste heretic/abliterated, 16 idiomas, multimodal, benchmarks propios superiores al base 9B |
| Qwen3.5-9B-Instruct (base) | ~9B | no disponible | Apache 2.0 | Modelo original sin abliterar; métricas inferiores en los benchmarks del autor |
| Qwen3.5-27B-Instruct (base) | ~27B | no disponible | Apache 2.0 | Mayor tamaño; el autor reporta métricas inferiores a este 9B en las siete pruebas |
| Qwen3.6-27B-Instruct (base) | ~27B | no disponible | no disponible | Métricas superiores en HellaSwag, PIQA y WinoGrande; comparable en ARC-C |

La comparativa se basa únicamente en los datos aportados por el autor; no se dispone de evaluaciones independientes.

## Limitaciones y advertencias

- Modelo explícitamente sin censura (abliterated/heretic): no aplica rechazos automáticos, por lo que el operador debe implementar sus propias salvaguardas si lo despliega en producción.
- Riesgo de alucinación no cuantificado; no hay datos de evaluación en tareas de conocimiento factual (MMLU no disponible).
- Los benchmarks son autoinformados por el autor y se centran en pruebas de comprensión clásicas (ARC, BoolQ, HellaSwag, etc.), no en tareas generativas o de código.
- Longitud de contexto no especificada; no se puede garantizar el comportamiento en conversaciones largas.
- El proceso de abliteración puede degradar capacidades de razonamiento o seguridad en dominios sensibles; no hay estudios independientes sobre el impacto.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede tener implicaciones legales y éticas que recaen en el usuario.
- El repositorio ocupa 204,9 GB por incluir múltiples cuantizaciones; la descarga selectiva de un solo archivo GGUF es imprescindible.
- No se menciona soporte verificado de tool calling ni uso agéntico; no asumir su funcionamiento sin pruebas.
- El modelo es una cuantización de terceros (DuaneKiser) del trabajo de DavidAU; la trazabilidad y reproducibilidad de las cuantizaciones no están documentadas en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DuaneKiser/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Perfil del autor original: https://huggingface.co/DavidAU
- Colecciones de DavidAU: https://huggingface.co/DavidAU/collections
- Modelos en tendencia de DavidAU: https://huggingface.co/models?sort=trending&search=DavidAU
- FAQ y soporte: https://huggingface.co/DavidAU/support
- Modelo relacionado (Qwen3.6-27B Fable Fusion 711): https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
- Colección Turbo Brilliance: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
