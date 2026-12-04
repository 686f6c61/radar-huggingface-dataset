# beileng/rewrite4-medium-nvfp4

## Resumen

rewrite4-medium-nvfp4 es una cuantización NVFP4 del modelo rewrite4-medium, un ajuste fino de Qwen/Qwen3.8-27B orientado a la reescritura de novelas web en chino. Lo desarrolla el usuario beileng y forma parte de la familia rewrite4, cuya cuarta generación se centra en tres objetivos: reforzar la expresividad NSFW, preservar el formato del texto de entrada y mantener la coherencia del idioma original durante la reescritura. El modelo se distribuye bajo licencia Apache 2.0 y está pensado exclusivamente para investigación en tareas de escritura.

La arquitectura subyacente es un transformer denso de 27 000 millones de parámetros (Qwen3.8-27B), con soporte de cadena de pensamiento larga: la model card indica que el razonamiento interno puede extenderse entre 6000 y 10 000 caracteres antes de emitir el texto reescrito. Esta versión concreta emplea cuantización NVFP4 (19,7 GB de pesos) mediante compressed-tensors y está diseñada para vLLM sobre hardware Blackwell, con un módulo MTP (multi-token prediction) reentrenado para decodificación especulativa.

Su relevancia es acotada pero clara: cubre un nicho muy específico (reescritura de ficción serial china con control de estilo y puntuación automática mediante un modelo JEV de 0,8B) y demuestra una receta de cuantización NVFP4 con MTP integrado para despliegue en vLLM. No es un modelo de propósito general: el pipeline esperado incluye un paso previo de puntuación por frases y un prompt de instrucciones propio que debe usarse sin modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8-27B), con MTP para decodificación especulativa |
| Parametros totales | 27 000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16 384 tokens en el ejemplo de despliegue vLLM; `max_tokens` de salida recomendado de 10 240 |
| Tipos de cuantizacion | NVFP4 (esta versión); la familia incluye BF16, FP8 (W8A8), GGUF Q8_0, IQ4_XS, Q4_K_M, Q3_K_M e IQ3_XS |
| Idiomas soportados | Chino (zh); la model card menciona "consistencia multilingüe" como capacidad, pero el tag de idioma declarado es solo zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (NVFP4); existen variantes GGUF en el resto de la familia |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 27B parámetros, y se ajusta mediante instrucciones para la tarea de reescritura de novelas web. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; esa información no está disponible. Sí se documenta que la generación rewrite4 se apoya en un sistema de puntuación externo (jevnovel3 0.8B) que etiqueta cada frase con una puntuación antes de la reescritura, y que el prompt INSTRUCTION.txt de esta generación cambió respecto a rewrite3 y debe usarse tal cual.

La innovación técnica destacable es la integración de MTP (multi-token prediction) reentrenado para decodificación especulativa en vLLM (método `qwen3_5_mtp`, con `num_speculative_tokens: 2`), junto con una receta de cuantización NVFP4 (denominada "v3") y un conjunto de calibración de cuatro dominios ("v15"). La familia también publica un draft model opcional (DFlash2, 3,8 GB) cuya mejora es limitada: según la model card, solo supera al MTP integrado con concurrencia menor o igual a 4.

## Capacidades

- Reescritura de texto narrativo en chino con preservación de formato de front-end (etiquetas, marcas y estructura del original).
- Generación de cadena de pensamiento larga (etiquetas think) antes del texto final, con extensiones típicas de 6000 a 10 000 caracteres.
- Control de estilo orientado a "eliminar el tono de IA" y mantener la voz y el personaje del texto fuente.
- Expresividad NSFW reforzada respecto a generaciones anteriores (declarada explícitamente en la model card).
- Consistencia de idioma: mantiene el idioma del texto de entrada durante la reescritura.
- Decodificación especulativa mediante MTP integrado para acelerar la inferencia en vLLM.
- No se documentan tool calling, function calling, capacidades de agente, visión ni audio en la información disponible.

## Casos de uso

- Reescritura de capítulos de novela web: el modelo recibe el texto original con puntuaciones JEV por frase y el INSTRUCTION.txt, y devuelve una versión reescrita con el estilo y las restricciones indicadas; es su caso de uso principal y el único validado por el autor.
- Limpieza de "tono de IA" en manuscritos: útil para autores que han generado borradores con otros modelos y quieren humanizar el registro sin perder la trama ni los personajes.
- Preservación de formato en pipelines editoriales: al mantener etiquetas y estructura del front-end, se puede insertar en un CMS o en un pipeline de publicación sin post-procesado manual intensivo.
- Localización de ficción serial: la capacidad declarada de consistencia de idioma permite reescribir textos manteniendo la lengua de origen, útil en flujos de edición multilingües.
- Investigación sobre control de estilo: el par (jevnovel3 + rewrite4) constituye un banco de pruebas reproducible para estudiar reescritura guiada por puntuación automática.
- Despliegue en vLLM sobre Blackwell: con 19,7 GB de pesos y MTP activado, encaja en servidores con GPU Blackwell para servir reescritura a varios usuarios concurrentes (`--max-num-seqs 32` en el ejemplo).
- Evaluación de recetas de cuantización: la familia publica BF16, FP8, NVFP4 y varias GGUF, lo que permite comparar degradación de calidad por formato en una tarea generativa concreta.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K). Sí presenta una ablación de parámetros de muestreo sobre 72 generaciones (6 configuraciones × 3 repeticiones) evaluadas con la métrica JEV sobre cuatro textos reales de 1259 a 2997 caracteres:

| Grupo de muestreo | Configuración | Tasa de truncado | JEV total medio (menor es mejor) | Proporción ≥0,3 |
|---|---|---|---|---|
| Línea base antigua | t=0,90, p=0,95, rp=1,05 | 0/12 | 0,0659 | 3,3 % |
| Solo sin penalización | t=0,90, p=0,95, rp=1,00 | 3/12 | 0,0860 | 6,1 % |
| Penalización ligera | t=0,85, p=0,90, k=20, rp=1,02 | 1/12 | 0,1033 | 9,2 % |
| Baja temperatura | t=0,80, p=0,85, k=20, rp=1,00 | 3/12 | 0,1304 | 15,0 % |
| Recomendada | t=0,85, p=0,90, k=20, rp=1,00 | 0/12 | 0,1010 | 8,7 % |

El texto original de referencia obtiene JEV 0,1662 y una proporción ≥0,3 del 21,1 %. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM para esta versión NVFP4: 19,7 GB de pesos; requiere GPU Blackwell para las instrucciones NVFP4 nativas.
- Alternativas de la familia: IQ4_XS (14,4 GB) funciona en GPU de 16 GB; Q4_K_M (17,0 GB) en 24 GB; Q3_K_M (13,7 GB) e IQ3_XS (12,2 GB) para 16 GB y 12 GB respectivamente; FP8 (30,4 GB) para 48 GB o más; BF16 (54,7 GB) como referencia de calidad.
- GPU recomendadas: Blackwell (serie B200 o RTX 50) para NVFP4; A100/H100 para FP8; RTX 4090/3090 para las variantes GGUF de 4 bits.
- Despliegue: vLLM con `--speculative-config '{"method":"qwen3_5_mtp","num_speculative_tokens":2}'`, `--kv-cache-dtype fp8`, `--max-model-len 16384` y `--max-num-seqs 32`; también llama.cpp u Ollama con las variantes GGUF.
- Latencia y throughput: no disponibles de forma numérica; la model card solo indica que el draft DFlash2 mejora al MTP integrado con concurrencia ≤ 4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium-nvfp4 | 27B (denso) | 16 384 tokens (config. de despliegue) | Reescritura de novela web en chino | Apache 2.0 | Hugging Face, vLLM (Blackwell) |
| rewrite3 (generación anterior, mismo autor) | No disponible | No disponible | Reescritura con prompt anterior | Apache 2.0 (presumible) | Hugging Face |
| Qwen3.8-27B (base) | 27B (denso) | No disponible en la información | Modelo generalista | No disponible en la información | Hugging Face |
| Otras variantes rewrite4 (BF16, FP8, GGUF) | 27B (denso) | Igual que esta versión | Misma tarea, distinto formato | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoría fuera de la familia rewrite4.

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente para reescritura de ficción en chino; su rendimiento en otras tareas no está validado.
- Dependencia estricta del prompt: usar INSTRUCTION.txt de rewrite3 o prescindir de instrucciones degrada notablemente el resultado según el autor.
- `repetition_penalty` debe mantenerse en 1,0; valores tan bajos como 1,02 provocan pérdida de palabras, sustituciones extrañas y errores de concordancia de sujeto y objeto.
- El modo MTP de vLLM no soporta `min_p` (devuelve error 400); hay que usar `top_k=20` con `top_p=0,90`.
- Riesgo de truncado en textos largos si `max_tokens` es inferior a 10 240.
- Contenido NSFW: el modelo está reforzado para expresividad explícita; requiere filtrado y políticas de uso en producción.
- Riesgo de alucinación y de alteración de hechos del original, documentado en la propia ablación (configuraciones con penalización ligera muestran "alteración ocasional de hechos").
- Idioma: aunque se menciona consistencia multilingüe, el único idioma declarado es zh; el soporte real de otros idiomas no está cuantificado.
- Licencia Apache 2.0 permite uso comercial, pero la model card restringe explícitamente el modelo a fines de investigación y prohíbe usos ilegales; conviene revisar esa discrepancia antes de desplegarlo en producción.
- NVFP4 exige hardware Blackwell; en GPU anteriores hay que recurrir a las variantes FP8 o GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- Versión BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Versión FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- GGUF IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-medium-q3km
- GGUF IQ3_XS: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- Draft model DFlash2: https://huggingface.co/beileng/rewrite4-medium-dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
