# ecogpt/humanizer-v195b-W4A16

## Resumen

EcoHuman-1 (W4A16 Int4 Marlin GPTQ) es un modelo de lenguaje denso de 122.600 millones de parámetros especializado en reescritura de texto para hacerlo sonar más humano ("humanizer"), desarrollado por Karsten Palmer y EcoGPT como fine-tuning de `mistralai/Mistral-Large-Instruct-2411`. Resuelve un problema muy concreto: tomar un borrador generado por IA y reescribirlo preservando hechos, cifras, citas, estructura y voz, pero con una cadencia y registro que los detectores de texto generado (GPTZero, Originality.ai y similares) clasifican como escritura humana.

Esta variante concreta es la cuantización W4A16 en INT4 con kernel Marlin (formato `compressed-tensors`, `lm_head` en BF16, unos 65 GiB en disco), pensada para servir el modelo en una única GPU de 80 GB (A100/H100) con vLLM usando el kernel Marlin, o repartido en cuatro GPU de 24 GB. El contexto declarado en el ejemplo de despliegue es de 4096 tokens, y el modelo solo está etiquetado para inglés, aunque el prompt certificado pide explícitamente mantener el idioma del borrador original.

Es relevante ahora porque la familia EcoHuman-1 publica una matriz amplia de cuantizaciones (BF16, FP8, INT8, NVFP4 híbrido y puro, W4A16, AWQ, GGUF y varias MLX) más destilaciones "Mini" de 27B, 14B y 9B, lo que permite elegir el equilibrio entre fidelidad de estilo y coste de inferencia. La contrapartida principal es la licencia: hereda la Mistral AI Research License, de uso exclusivamente no comercial y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct-2411) |
| Parametros totales | 122,6B (dense, 122,6B activos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens en la configuración de despliegue certificada (`--max-model-len 4096`) |
| Tipos de cuantizacion | W4A16 INT4 GPTQ con kernel Marlin (`compressed-tensors`), `lm_head` en BF16; familia completa: BF16, FP8_BLOCK, INT8, NVFP4 híbrido, NVFP4 puro, W4A16, AWQ, GGUF, MLX 8/6/4/3-bit |
| Idiomas soportados | Inglés (etiqueta `en`); el prompt certificado instruye a conservar el idioma del borrador |
| Licencia | `mrl` (Mistral AI Research License, MRL-0.1): solo investigación y uso no comercial; uso comercial requiere licencia aparte de Mistral AI |
| Formato de pesos | safetensors (`compressed-tensors`, GPTQ W4A16); tamaño del repo 64,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 122,6B parámetros obtenido por fine-tuning de `mistralai/Mistral-Large-Instruct-2411`. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO en esta fase de ajuste. La model card describe el proceso como un fine-tuning "one-shot" orientado a una tarea única de reescritura humanizadora, con un prompt de sistema certificado que fija las restricciones de fidelidad (preservar hechos, nombres propios, números, fechas, citas, URL, placeholders, encabezados y salvaguardas; no inventar datos; mantener la longitud cercana al original).

La innovación técnica relevante no está en la arquitectura sino en el pipeline de cuantización y evaluación. La variante W4A16 usa GPTQ INT4 con kernel Marlin de vLLM y `compressed-tensors`, manteniendo `lm_head` en BF16 para no degradar la distribución de salida. La familia publica además métricas de fidelidad mecánica (`RegMech` alrededor del 91-94% en el maestro y cuantizaciones de referencia) y una batería propia de evaluación, EcoSlop-9B, con subconjuntos GZ5, PG41 y Joint, además de un smoke gate interno de 16 documentos. Se reportan también métricas de retención numérica (0,938) y de ratio de longitud (1,199x) en ese smoke gate.

## Capacidades

- Reescritura de texto para reducir la "huella" de IA: transforma borradores en prosa con cadencia humana manteniendo voz, registro y punto de vista.
- Preservación estricta de contenido: instrucciones certificadas para conservar hechos, cifras, fechas, citas textuales, URL, placeholders y encabezados sin añadir conocimiento externo.
- Mantenimiento de estructura: conserva párrafos, listas numeradas y viñetas, y mantiene la longitud cercana al original (ratio mediano 1,199x en el smoke gate).
- Generación de texto en inglés (etiqueta `en`), con instrucción explícita de respetar el idioma del borrador de entrada.
- No hay información disponible sobre soporte de tool calling, function calling, uso como agente, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Formato de prompt Mistral `[INST] ... [/INST]` con parámetros de muestreo certificados: `temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`, stop tokens `["[INST]", "</s>"]`.

## Casos de uso

- Humanización de borradores antes de publicación: un pipeline toma el texto generado por un LLM, lo pasa por EcoHuman-1 con el prompt certificado y obtiene una versión que conserva todos los hechos y cifras pero con estilo humano. Es el caso de uso principal y el único para el que el modelo está calibrado.
- Redacción editorial y contenidos de blog: reescribir artículos generados para que no suenen a plantilla, manteniendo encabezados, listas y datos verificados; útil para equipos que usan IA como primer borrador y necesitan una capa de estilo final.
- Documentación técnica y notas de producto: el modelo preserva encabezados, placeholders, URL y números, lo que permite humanizar manuales o changelogs sin riesgo de alterar comandos, versiones o referencias.
- Correos y comunicaciones corporativas: reescritura de borradores para ajustar el tono a un registro humano manteniendo nombres propios, fechas y compromisos textuales.
- Evaluación de detectores y auditoría de estilo: usar el modelo como generador controlado para medir la sensibilidad de detectores como GPTZero 5.0b o Pinecone PG41 frente a variaciones de estilo, con las métricas EcoSlop-9B como referencia.
- Investigación sobre detección de texto generado: al ser un fine-tuning especializado con métricas publicadas por checkpoint, sirve como baseline reproducible en estudios académicos sobre humanización y detección (uso permitido por la licencia de investigación).
- Despliegue en una sola GPU de 80 GB: con vLLM y kernel Marlin, un único A100/H100 de 80 GB sirve el modelo con `tensor-parallel-size 1`, lo que simplifica arquitecturas de inferencia para cargas de reescritura por lotes.

## Benchmarks y rendimiento

Datos publicados en la model card para el maestro BF16 y dos cuantizaciones de referencia (no se publican resultados específicos de la variante W4A16 en la tabla principal):

| Checkpoint | Tamano | GPTZero 5.0b (All-112) | EcoSlop-9B All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `humanizer-v195b` (BF16 maestro) | 228,4 GiB | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% |
| `humanizer-v195b-FP8` (FP8_BLOCK) | 115,0 GiB | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% |
| `humanizer-v195b-nvfp4` (NVFP4+FP8 híbrido) | 79,64 GiB | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% |

En el subconjunto `student_docs_30`, el maestro BF16 certifica 93,3% en Live GZ5, 90,0% en Live PG41, 86,7% en Live Joint y 100% en Mech.

Smoke gate interno de 16 documentos sobre EcoSlop-9B con K=1: GZ5 6/16 (37,5%), PG41 12/16 (75,0%), Joint 6/16 (37,5%), fidelidad mecánica 62,5%, ratio mediano de longitud 1,199x, retención numérica 0,938 y 0 bucles o salidas defectuosas.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 64,4 GB en disco con pesos W4A16 y `lm_head` en BF16; en inferencia con vLLM Marlin se necesita aproximadamente 65-75 GB de VRAM contando pesos y caché KV para 4096 tokens.
- GPU recomendadas: 1x A100 80 GB o 1x H100 80 GB con `--tensor-parallel-size 1`; alternativa de 4x GPU de 24 GB (por ejemplo 4x RTX 4090) según indica el autor.
- GPU de consumo: no cabe en una única GPU de consumo de 24 GB; solo es viable repartido en cuatro GPU de 24 GB o mediante las variantes destiladas Mini (27B, 14B, 9B) o las cuantizaciones GGUF/MLX de la familia.
- Opciones de despliegue: vLLM con kernel Marlin (ruta certificada, con `--enable-prefix-caching` y `--generation-config vllm`); la familia ofrece GGUF para llama.cpp/Ollama y MLX 8/6/4/3-bit para Apple Silicon, aunque no hay instrucciones específicas para esta variante W4A16 fuera de vLLM.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman-1 W4A16 (este) | 122,6B dense | 4096 tokens (config. certificada) | Sin métricas propias publicadas; referencia de familia: 89-90/112 en GPTZero 5.0b | MRL-0.1, solo investigación | Hugging Face, 65 descargas |
| EcoHuman-1 BF16 (maestro) | 122,6B dense | 4096 tokens (config. certificada) | 89/112 GPTZero 5.0b, RegMech 92,9% | MRL-0.1, solo investigación | Hugging Face, 228,4 GiB |
| EcoHuman-1 NVFP4 híbrido | 122,6B dense | 4096 tokens (config. certificada) | 90/112 GPTZero 5.0b, RegMech 91,1% | MRL-0.1, solo investigación | Hugging Face, 79,64 GiB |
| Mistral-Large-Instruct-2411 (base) | 122,6B dense | No disponible en esta ficha | No disponible en esta ficha | MRL-0.1, solo investigación | Hugging Face (Mistral AI) |

No hay información disponible sobre modelos de terceros comparables en la tarea específica de humanización con métricas propias.

## Limitaciones y advertencias

- Licencia restrictiva: hereda la Mistral AI Research License (MRL-0.1), de uso exclusivamente no comercial y de investigación. Cualquier uso comercial requiere licencia separada de Mistral AI, y la atribución derivada (MRL §2.3) obliga a citar EcoGPT con enlaces a ecogpt.com y al repositorio del modelo.
- Modelo de tarea única: está calibrado para reescritura humanizadora con un prompt y unos parámetros de muestreo concretos; usarlo fuera de ese formato o para otras tareas (razonamiento, código, agentes) no está respaldado por evaluación publicada.
- Riesgo de alucinación y deriva de contenido: aunque el prompt exige preservar hechos y cifras, es un modelo generativo y puede introducir cambios sutiles; la retención numérica reportada es 0,938, no 1,0, y la fidelidad mecánica en el smoke gate es 62,5%.
- Sesgos: no hay información disponible sobre sesgos demográficos, culturales o de estilo del modelo; al estar entrenado solo con etiqueta inglesa, el comportamiento en otros idiomas no está evaluado.
- Contexto limitado: la configuración certificada usa `--max-model-len 4096`, insuficiente para documentos largos sin troceado.
- Métricas de detección: los porcentajes de GPTZero y EcoSlop son mediciones del autor en conjuntos propios y pueden no generalizar a otros detectores, versiones o dominios; además, "pasar" un detector no equivale a calidad editorial.
- Uso responsable: la especialización en evadir detectores de texto generado puede entrar en conflicto con políticas de transparencia de plataformas educativas o editoriales; conviene valorar el contexto de uso.
- Cuantización W4A16: no se publican métricas específicas de esta variante; la degradación frente al maestro es esperable y debe validarse en el dominio propio antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-W4A16
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Maestro BF16: https://huggingface.co/ecogpt/humanizer-v195b
- Variante FP8: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- Variante INT8: https://huggingface.co/ecogpt/humanizer-v195b-INT8
- Variante NVFP4 híbrido: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Variante NVFP4 puro: https://huggingface.co/ecogpt/humanizer-v195b-NVFP4-Pure
- Variante AWQ: https://huggingface.co/ecogpt/humanizer-v195b-AWQ
- Variante GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- Variantes MLX 8/6/4/3-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-8bit · https://huggingface.co/ecogpt/humanizer-v195b-MLX-6bit · https://huggingface.co/ecogpt/humanizer-v195b-MLX-4bit · https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Destilaciones Mini: https://huggingface.co/ecogpt/humanizer-mini-27b · https://huggingface.co/ecogpt/humanizer-mini-14b · https://huggingface.co/ecogpt/humanizer-mini-9b
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/ · https://ecogpt.com/about
- Proyecto ecogpt.co: https://www.ecogpt.co/ · https://www.ecogpt.co/about
- Contacto de licencias comerciales de Mistral AI: https://mistral.ai/contact/
