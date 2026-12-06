# CharlieBT/kd31-gva15

## Resumen

kd31-gva15 es un modelo de la familia Gemma 4 publicado por el usuario CharlieBT en Hugging Face, con un total de 31.273.088.876 parámetros (aproximadamente 31,3 mil millones) almacenados en formato safetensors. Se trata de un merge de dos modelos base: `whynotBeTop/gemma4-31b-choice-ft` y `Victory61/dm-31b-c`, ambos derivados a su vez de la arquitectura Gemma 4. El pipeline declarado en la model card es `text-classification`, aunque los tags incluyen también `image-text-to-text`, lo que sugiere capacidades multimodales heredadas de la arquitectura base.

El modelo se distribuye bajo licencia Apache 2.0, pero el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos. El repositorio ocupa 62,6 GB, coherente con pesos en precisión de 16 bits para 31,3 mil millones de parámetros. No se declaran idiomas soportados en los metadatos.

La relevancia de esta ficha es limitada: se trata de un modelo derivado (merge) sin documentación técnica publicada, sin benchmarks y con cero descargas y cero likes en el momento de la consulta. Debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, según tags del repo); detalles no disponibles |
| Parametros totales | 31.273.088.876 (31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información técnica sobre la arquitectura interna más allá de la pertenencia a la familia Gemma 4 y de los tags del repositorio (`gemma4`, `image-text-to-text`, `text-classification`). El modelo es un merge de dos checkpoints: `whynotBeTop/gemma4-31b-choice-ft` y `Victory61/dm-31b-c`. No se especifica la técnica de merge empleada (por ejemplo, SLERP, TIES, DARE o model stock), ni la proporción de mezcla, ni si hubo un paso posterior de fine-tuning.

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni la existencia de fases de RLHF o DPO. Cualquier afirmación sobre estos puntos sería especulativa. La única innovación técnica inferible es la propia combinación de dos variantes afinadas del mismo modelo base, práctica habitual para fusionar capacidades complementarias, pero sin evidencia documentada de qué capacidades aporta cada rama.

## Capacidades

- Generación de texto y clasificación de texto: el pipeline declarado es `text-classification`, aunque el tag `image-text-to-text` sugiere que la arquitectura base acepta entradas multimodales.
- Procesamiento de imagen y texto: heredado de la familia Gemma 4 según los tags, sin confirmación documental en la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; los metadatos no declaran idiomas.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Clasificación de documentos y textos: el pipeline declarado es `text-classification`, por lo que el uso más directo es etiquetar textos (categorización de tickets, moderación, routing de consultas) mediante la cabeza de clasificación o prompts de clasificación zero-shot.
- Etiquetado de pares imagen-texto: dado el tag `image-text-to-text`, podría emplearse para tareas de clasificación o descripción de imágenes, siempre que se valide empíricamente el comportamiento multimodal.
- Prototipado de investigación sobre merges: sirve como caso de estudio para analizar cómo se comporta la fusión de dos fine-tunes de Gemma 4 en tareas de clasificación frente a cada modelo base por separado.
- Generación de texto asistida en pipelines internos: con 31,3 B de parámetros y licencia Apache 2.0, puede desplegarse en infraestructura propia para tareas de redacción o resumen, previa validación de calidad.
- Evaluación comparativa de modelos derivados: útil en entornos académicos para medir la degradación o mejora que introduce un merge no documentado respecto a sus componentes.
- Filtrado y clasificación en ingesta de datos: para preprocesar grandes volúmenes de texto (o texto e imagen) antes de entrenar otros modelos, aprovechando la licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 62-63 GB solo para los pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 80 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 31-32 GB de pesos, más overhead; viable en una A100 40 GB o H100 40/80 GB con contexto moderado.
- VRAM estimada en cuantización de 4 bits: aproximadamente 16-17 GB de pesos; podría caber en una RTX 4090 (24 GB) con contexto limitado, aunque no se han publicado ficheros GGUF ni AWQ/GPTQ en el repo.
- GPU recomendadas: A100 80 GB, H100 80 GB, o múltiples GPUs consumer (2× RTX 4090) para fp16.
- Despliegue: compatible con `transformers` (librería declarada) y con `endpoints_compatible` según los tags; vLLM, TGI o llama.cpp no están confirmados para este checkpoint concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| CharlieBT/kd31-gva15 | 31,3 B | no disponible | Apache 2.0 | Gated | Merge de dos fine-tunes de Gemma 4, sin benchmarks |
| whynotBeTop/gemma4-31b-choice-ft | ~31 B (Gemma 4) | no disponible | no disponible | no disponible | Modelo base componente del merge |
| Victory61/dm-31b-c | ~31 B (Gemma 4) | no disponible | no disponible | no disponible | Modelo base componente del merge |
| Gemma 4 31B (original) | ~31 B | no disponible | no disponible | no disponible | Modelo fundacional de referencia de la familia |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay model card con detalles de entrenamiento, datos, evaluación ni uso previsto.
- Sin benchmarks publicados: no es posible verificar la calidad del merge ni compararla con los modelos base.
- Riesgo elevado de alucinación y de comportamiento impredecible al ser un merge no evaluado.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento aceptable en castellano u otros idiomas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción para despliegues automatizados.
- Cero descargas y cero likes: sin validación por parte de la comunidad.
- Aunque la licencia es Apache 2.0, conviene verificar que los modelos base componentes no impongan restricciones adicionales que pudieran propagarse al merge.
- El pipeline declarado (`text-classification`) no coincide plenamente con los tags multimodales, lo que genera ambigüedad sobre el uso previsto.
- No se han publicado ficheros cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware consumer.

## Enlaces

- Hugging Face: https://huggingface.co/CharlieBT/kd31-gva15
- Modelo base 1: https://huggingface.co/whynotBeTop/gemma4-31b-choice-ft
- Modelo base 2: https://huggingface.co/Victory61/dm-31b-c
