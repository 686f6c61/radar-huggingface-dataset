# MurakumoKyo/Summerwise-27B-GGUF-BF16

## Resumen

Summerwise-27B-GGUF-BF16 es la conversión a formato GGUF en precisión BF16 del modelo Summerwise-27B, un ajuste fino (fine-tune) desarrollado por Pleochroic-Ltd sobre Qwen3.8-27B. La conversión la ha realizado el usuario MurakumoKyo y su único propósito es empaquetar los pesos originales en un formato distribuible mediante la librería transformers. No se trata de un modelo nuevo: es el mismo Summerwise-27B con los tensores fusionados y serializados en GGUF.

El modelo está especializado en escritura literaria en chino, con soporte secundario de inglés. Según la model card del autor original, mejora la prosa, la ficción, la poesía y la no ficción respecto a su base, conservando el modo de razonamiento nativo de Qwen3.8 (planificar, redactar y revisar) y manteniendo la misma longitud de razonamiento. Es relevante para quienes necesitan generación literaria de formato largo en chino con un modelo de 27.000 millones de parámetros y licencia Apache-2.0.

La arquitectura subyacente es la de Qwen3.8-27B, un transformer causal con atención híbrida (los tensores fusionados `ssm_beta_alpha` y `attn_qkv_gate` indican componentes de estado y compuertas de atención). El repositorio ocupa 54,7 GB y contiene 770 tensores, incluyendo MTP (multi-token prediction).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (base Qwen3.8-27B) con atención híbrida y MTP; 770 tensores |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (la model card indica "same as the base model", sin cifra) |
| Tipos de cuantizacion | BF16 (esta conversión); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | Chino (principal), inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (BF16), convertido desde safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer causal de 27.000 millones de parámetros con modo de razonamiento nativo estructurado en tres fases (planificar, redactar, revisar). La conversión a GGUF ha requerido fusionar tensores: `ssm_alpha` y `ssm_beta` se combinan en `ssm_beta_alpha`, y `attn_gate` y `attn_qkv` en `attn_qkv_gate`, lo que confirma la presencia de componentes de atención con compuerta y de estado recurrente en la arquitectura. El total de 770 tensores incluye los correspondientes a MTP (multi-token prediction).

Sobre el entrenamiento del fine-tune, la model card original indica que Summerwise se construyó mediante ajuste fino supervisado y DPO (la etiqueta `dpo` aparece en los tags) sobre Qwen3.8-27B. No se especifican el número de tokens de entrenamiento ni la composición del dataset. Las mejoras declaradas se concentran en contenido (profundidad emocional, detalle concreto, dominio del lenguaje) y son mayores en poesía y no ficción. La conversión a GGUF no altera los pesos, solo su serialización.

## Capacidades

- Generación de texto literario de formato largo: prosa, ficción, poesía y no ficción en chino, con mejora declarada sobre Qwen3.8-27B en las cuatro categorías.
- Modo de razonamiento nativo (etiquetas think) con planificación, redacción y revisión; la longitud de razonamiento se mantiene igual que en el modelo base.
- Conversación multi-turno con plantilla de chat idéntica a la de Qwen3.8-27B.
- Generación en inglés como idioma secundario.
- Compatibilidad directa con infraestructura de servicio de Qwen3.8-27B (misma plantilla y parámetros de muestreo).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Escritura de ficción por capítulos: el modelo mantiene el modo de razonamiento de planificación y revisión, adecuado para tramas largas con coherencia entre capítulos en chino.
- Generación de poesía en chino: es la categoría donde la model card declara mayores ganancias frente a la base, por lo que resulta idónea para composición poética con métrica y tono controlados.
- Redacción de no ficción y ensayo: la mejora en detalle concreto y dominio del lenguaje se orienta a textos expositivos y argumentativos de calidad editorial.
- Asistencia a guionistas y novelistas: como motor de borradores y variantes de escena, con la misma plantilla de chat que Qwen3.8-27B para integrarlo en herramientas existentes.
- Localización creativa zh→en: al soportar ambos idiomas, puede adaptar textos literarios manteniendo registro y estilo entre las dos lenguas.
- Despliegue en pipelines existentes de Qwen3.8-27B: al ser drop-in compatible en plantilla y parámetros de muestreo, se puede sustituir el modelo base sin reconfigurar el servicio.
- Experimentación con GGUF en transformers: el formato BF16 permite cargar los pesos con la librería transformers para evaluación o ajuste posterior.

## Benchmarks y rendimiento

La model card original publica resultados en HoWToBench de escritura literaria (escala no especificada, valores en torno a 7):

| Metrica | Summerwise-27B | Qwen3.8-27B |
|---|---|---|
| Literary writing (HoWToBench, global) | 7,34 | 7,24 |
| Content (emoción, detalle, lenguaje, estructura, lógica) | 7,22 | 7,06 |
| Format (adherencia a la forma pedida) | 7,14 | 7,14 |
| Impression (impresión global de lectura) | no disponible en el extracto | no disponible en el extracto |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 54,7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica requiere GPU de 80 GB (A100 80GB, H100 80GB) para inferencia cómoda.
- En consumer GPU no cabe en BF16: una RTX 4090 (24 GB) no puede alojar los pesos completos; sería necesaria una cuantización inferior (Q8, Q4) que no está disponible en este repositorio.
- Opciones de despliegue: el repo declara compatibilidad con transformers y formato GGUF, por lo que es apto para llama.cpp y, previsiblemente, Ollama; vLLM y TGI no están confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Summerwise-27B-GGUF-BF16 | 27,3 B | no disponible | Escritura literaria zh/en | Apache-2.0 | GGUF BF16 en HF |
| Qwen3.8-27B (base) | 27 B | no disponible | Propósito general | no disponible en la información | HF |
| Otras alternativas de escritura creativa | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es contra Qwen3.8-27B, su modelo base, donde Summerwise mejora el global de HoWToBench (7,34 frente a 7,24) y la dimensión de contenido (7,22 frente a 7,06), con empate en formato (7,14). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado a escritura literaria en chino; su rendimiento en tareas de código, matemáticas o razonamiento general no está documentado y podría degradarse respecto a la base.
- Idioma: el chino es el idioma principal; el inglés es secundario y no hay soporte declarado de castellano.
- Longitud de contexto sin cifra concreta: la model card remite al modelo base sin especificarla, lo que impide planificar despliegues con requisitos de contexto definidos.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual; en no ficción conviene verificar datos.
- Sesgos: no se publica análisis de sesgos; al estar entrenado sobre todo en chino, puede reflejar sesgos culturales y lingüísticos de ese corpus.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.8-27B y el fine-tune original deben verificarse por separado; esta conversión solo reclama crédito al autor original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de la conversión.
- Solo se ofrece BF16: no hay cuantizaciones ligeras en este repo, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MurakumoKyo/Summerwise-27B-GGUF-BF16
- Modelo original: https://huggingface.co/Pleochroic-Ltd/Summerwise-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
