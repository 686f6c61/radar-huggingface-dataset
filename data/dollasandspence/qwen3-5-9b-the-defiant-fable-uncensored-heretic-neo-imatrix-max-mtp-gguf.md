# DollasAndSpence/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF

## Resumen

Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF es una cuantizacion GGUF publicada por DollasAndSpence a partir del modelo base DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP, un fine-tune multi-etapa y merge de varios modelos de 9B de la familia Qwen 3.5. El objetivo declarado del autor es elevar la inteligencia general y el seguimiento de instrucciones, manteniendo el modelo "abliterated" (sin censura) y con el bloque de razonamiento compactado.

El modelo tiene 8.953.803.264 parametros (aproximadamente 9B) en bfloat16/16-bit, con pipeline image-text-to-text, y soporta 16 idiomas: arabe, chino, ingles, frances, aleman, hindi, indonesio, italiano, japones, coreano, polaco, portugues, ruso, espanol, tailandes y vietnamita. El repositorio ocupa 204,9 GB e incluye cuantizaciones regulares y MTP (multi-token prediction) con imatrix NEO.

La relevancia de esta ficha radica en que el autor publica comparativas frente a modelos Qwen 3.5 9B, Qwen 3.5 27B, Qwen 3.6 27B y Qwen 3.6 35B-A3B en siete benchmarks (ARC-C, ARC-E, BoolQ, HellaSwag, OpenBookQA, PIQA y WinoGrande), afirmando que el modelo supera al Qwen 3.5 9B base en todos ellos y alcanza o supera a modelos de mayor tamano en varios casos, tanto en 4 bits como en 8 bits. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen 3.5, transformer multimodal image-text-to-text; detalles de arquitectura interna no especificados) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en bfloat16/16-bit, mxfp8, mxfp4, Q6, Q8; variantes regulares y MTP (multi-token prediction) con imatrix NEO |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (Qwen 3.5), mas alla de que el pipeline es image-text-to-text y que el modelo es multimodal. El modelo es un fine-tune multi-etapa y merge multi-modelo realizado por DavidAU y Nightmedia sobre hardware local, partiendo de varios fine-tunes de 9B de Qwen 3.5. El objetivo declarado fue aumentar la inteligencia general y el seguimiento de instrucciones del modelo.

El modelo ha sido sometido a "heretic'ing" (abliteracion) antes del entrenamiento posterior, de modo que el autor lo describe como "fully uncensored" y "hace lo que le pides sin hacer preguntas". El bloque de razonamiento (thinking) ha sido compactado y, segun el autor, es mas fuerte en muchos casos. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. Las etiquetas del repositorio mencionan "unsloth", "multi-stage tuned" y "NEO Imatrix", lo que indica el uso de tecnicas de cuantizacion con imatrix y de ajuste fino por etapas.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text).
- Razonamiento y modo thinking, con bloque de razonamiento compactado; soporte de "Qwen 3.8 Reasoning Modes" segun la model card (5 modos de razonamiento y 5 modos instruct, con conmutacion en tiempo real via API y en el chat).
- Generacion de codigo y tareas de programacion (etiqueta "coder").
- Escritura creativa, ficcion y roleplaying (etiquetas "creative", "writing", "fiction", "roleplaying").
- Seguimiento de instrucciones reforzado mediante fine-tune multi-etapa.
- Multilingue: 16 idiomas declarados.
- Modelo "uncensored"/"abliterated": sin rechazos por contenido sensible.
- Soporte de tool calling y function calling: no disponible explicitamente en la informacion proporcionada (se menciona una version "tools" Q6/Q8, pero no se detalla su funcionamiento).
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente.

## Casos de uso

- Escritura creativa y ficcion sin restricciones: el modelo esta afinado para escritura creativa, ficcion y roleplaying, y al estar "abliterated" no aplica filtros de contenido, lo que lo hace adecuado para autores que necesitan generar narrativa sin rechazos.
- Roleplaying y personajes conversacionales: las etiquetas "roleplaying" y "conversational", junto con el modo thinking compactado, permiten mantener personajes coherentes en conversaciones multi-turno.
- Generacion de codigo asistida: la etiqueta "coder" y el seguimiento de instrucciones reforzado permiten usarlo como asistente de programacion en entornos locales con cuantizaciones Q4/Q8.
- Razonamiento local en hardware de consumo: con aproximadamente 9B de parametros y cuantizaciones mxfp4/mxfp8, puede desplegarse en GPU de consumo (por ejemplo, RTX 4090) para tareas de razonamiento y generacion de texto sin depender de la nube.
- Evaluacion e investigacion de modelos "abliterated": util para investigadores que estudian el efecto de la abliteracion y del fine-tune multi-etapa sobre benchmarks de razonamiento (ARC, BoolQ, HellaSwag, etc.).
- Procesamiento multimodal imagen-texto: al declarar pipeline image-text-to-text, puede emplearse en tareas de descripcion de imagenes o preguntas sobre imagenes, aunque no se detallan capacidades de vision especificas.
- Atencion multilingue: con 16 idiomas soportados, puede usarse en generacion de contenido y traduccion asistida en espanol, frances, aleman, chino, japones, etc.

## Benchmarks y rendimiento

El autor publica resultados en siete benchmarks (ARC-C, ARC-E, BoolQ, HellaSwag, OpenBookQA, PIQA y WinoGrande) comparando el modelo en modo instruct con el Qwen 3.5 9B Instruct base y con modelos Qwen de mayor tamano. Los datos son los siguientes (formato: arc/c, arc/e, boolq, hswag, obkqa, piqa, wino):

| Modelo | arc/c | arc/e | boolq | hswag | obkqa | piqa | wino |
|---|---|---|---|---|---|---|---|
| Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic (bf16) | 0.649 | 0.832 | 0.895 | 0.713 | 0.482 | 0.783 | 0.699 |
| Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic (mxfp8) | 0.647 | 0.836 | 0.895 | 0.706 | 0.460 | 0.784 | 0.695 |
| Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic (mxfp4) | 0.640 | 0.824 | 0.886 | 0.703 | 0.468 | 0.780 | 0.691 |
| Qwen3.5-9B-Instruct (base, no heretic, mxfp8) | 0.571 | 0.719 | 0.895 | 0.683 | 0.426 | 0.770 | 0.671 |
| Qwen3.8-27B (base, no heretic, mxfp8) | 0.591 | 0.782 | 0.896 | 0.746 | 0.448 | 0.801 | 0.711 |
| Qwen3.8-27B (base, no heretic, mxfp4) | 0.581 | 0.771 | 0.889 | 0.738 | 0.442 | 0.798 | 0.713 |
| Qwen3.6-27B-Instruct (base, no heretic, mxfp8) | 0.647 | 0.803 | 0.910 | 0.773 | 0.450 | 0.806 | 0.742 |
| Qwen3.5-27B-Instruct (base, no heretic, mxfp8) | 0.557 | 0.711 | 0.868 | 0.533 | 0.452 | 0.706 | 0.695 |
| Qwen3.6-35B-A3B-Instruct (base, no heretic, mxfp8) | 0.581 | 0.757 | 0.892 | 0.751 | 0.428 | 0.803 | 0.688 |

Notas del autor: los modelos se prueban en modo "Instruct" porque funciona mejor con el harness de evaluacion; en modo "thinking" los resultados cambian pero no reflejan todo el potencial. El autor afirma que el modelo supera los 7 benchmarks frente a Qwen 3.5 9B, Qwen 3.5 27B, Qwen 3.6 35B-A3B y, en algunos casos, iguala a Qwen 3.6 27B, tanto en 4 bits como en 8 bits. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona un dato exacto, pero para un modelo de aproximadamente 9B en GGUF, las cuantizaciones Q4 rondarian los 5-6 GB y las Q8 los 9-10 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor indica que el fine-tune se realizo en hardware local, pero no especifica que GPU.
- Cabe en GPU de consumo: si, presumiblemente en tarjetas con 8-12 GB o mas de VRAM en cuantizaciones Q4, aunque no se confirma explicitamente.
- Opciones de despliegue: al ser formato GGUF, es compatible con llama.cpp y Ollama; no se mencionan vLLM ni TGI en la informacion disponible. El autor menciona "endpoints_compatible" en las etiquetas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (arc/c, arc/e, boolq) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic (este modelo) | ~9B | no disponible | 0.649 / 0.832 / 0.895 (bf16) | Apache 2.0 | GGUF, repo Hugging Face |
| Qwen3.5-9B-Instruct (base) | ~9B | no disponible | 0.571 / 0.719 / 0.895 (mxfp8) | Apache 2.0 (segun modelo base) | no disponible en esta ficha |
| Qwen3.5-27B-Instruct | 27B | no disponible | 0.557 / 0.711 / 0.868 (mxfp8) | no disponible | no disponible en esta ficha |
| Qwen3.6-27B-Instruct | 27B | no disponible | 0.647 / 0.803 / 0.910 (mxfp8) | no disponible | no disponible en esta ficha |

El modelo de 9B supera al Qwen 3.5 9B base en ARC-C, ARC-E, HellaSwag, OpenBookQA, PIQA y WinoGrande, y supera al Qwen 3.5 27B en todos los benchmarks listados. Frente al Qwen 3.6 27B queda por debajo en HellaSwag, PIQA, WinoGrande y BoolQ, aunque lo iguala en ARC-C. Frente al Qwen 3.6 35B-A3B lo supera en ARC-C, ARC-E, BoolQ, OpenBookQA y WinoGrande. Los datos provienen del propio autor y no se han verificado de forma independiente.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al ser un modelo "abliterated" y sin censura, puede generar contenido sensible o inapropiado sin filtros.
- Riesgo de alucinacion: no se documenta, pero es inherente a los modelos de lenguaje; el modo thinking compactado podria reducir la trazabilidad del razonamiento.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; los 16 idiomas declarados no implican calidad uniforme en todos ellos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los fine-tunes intermedios pueden tener condiciones adicionales no detalladas en la informacion proporcionada.
- Caveats para produccion: el autor no garantiza que el modelo supere a los de mayor tamano en todas las tareas; los benchmarks son autoinformados y no verificados; el repositorio ocupa 204,9 GB, lo que puede ser un problema de almacenamiento; el modelo no tiene descargas ni likes registrados en el momento de la consulta, lo que sugiere poca validacion comunitaria.
- La model card menciona modos de razonamiento "Qwen 3.8" y versiones "plusIQ" que no se detallan en la informacion disponible; su disponibilidad real en este repositorio concreto no esta confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/DollasAndSpence/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Perfil del autor del modelo base: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Modelos en tendencia del autor: https://huggingface.co/models?sort=trending&search=DavidAU
- FAQ y soporte: https://huggingface.co/DavidAU/support
- Modelo relacionado (27B Fable Fusion 711): https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
- Coleccion Turbo Brilliance: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
