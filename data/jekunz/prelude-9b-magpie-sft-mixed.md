# jekunz/prelude-9b-magpie-sft-mixed

## Resumen

`jekunz/prelude-9b-magpie-sft-mixed` es un ajuste fino supervisado (SFT) de tipo full fine-tuning sobre el modelo base `openeurollm/prelude-base`, un transformer de 9.093.567.488 parámetros (unos 9,1 B) orientado a generación de texto. Lo publica el usuario `jekunz` en Hugging Face y su objetivo es dotar al modelo base de capacidades conversacionales de instrucción en 38 idiomas europeos, con especial énfasis en lenguas de recursos medios y bajos que normalmente quedan fuera de los ajustes de instrucción comerciales.

El ajuste se realizó sobre la configuración `mixed` del dataset `jekunz/magpie-multilingual-ift-mixes`: 120.000 pares instrucción-respuesta generados con Gemma-3-27B-it, de los cuales 100.000 se reparten a partes iguales entre 38 idiomas europeos y 20.000 están en inglés. La mitad de los datos son traducciones localizadas y la otra mitad son datos generados de forma nativa por idioma, una mezcla diseñada para evitar que el modelo herede artefactos de traducción.

El modelo es explícitamente de investigación: el autor advierte de que no ha recibido ajuste de preferencias ni entrenamiento de seguridad, y de que la calidad en idiomas de bajos recursos probablemente sea limitada. No obstante, resulta relevante porque cubre un hueco poco atendido —instrucción multilingüe europea en un modelo de ~9 B— y porque su receta de entrenamiento (Magpie + mezcla de traducciones y datos nativos) es reproducible y está documentada con detalle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según etiquetas del Hub); detalles internos no disponibles |
| Parametros totales | 9.093.567.488 (~9,1 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento usó secuencias de hasta 4.096 tokens |
| Tipos de cuantizacion | No disponible (repo publicado en safetensors, presumiblemente bf16; no se listan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | 38 idiomas: en, be, bg, bs, ca, cnr, cs, da, de, el, es, et, fi, fo, fr, ga, gl, hr, hu, is, it, lb, lt, lv, mk, mt, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, tr, uk |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers) |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 18,2 GB |
| Modelo base | openeurollm/prelude-base |
| Dataset de entrenamiento | jekunz/magpie-multilingual-ift-mixes (configuración `mixed`) |
| Fecha de creacion | 2026-12-16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen3, según las etiquetas del Hub, con 9.093.567.488 parámetros. La model card no detalla número de capas, dimensiones ocultas, cabezas de atención ni si emplea variantes como atención lineal o decodificación especulativa; estos datos figuran como no disponibles. El contexto máximo de entrenamiento fue de 4.096 tokens, y el contexto efectivo de inferencia no se especifica.

El entrenamiento consistió en un epoch de full fine-tuning sobre `jekunz/magpie-multilingual-ift-mixes` (configuración `mixed`), con learning rate 2e-5, scheduler coseno, 10% de warm-up, batch global de 128 secuencias, longitud máxima de 4.096 tokens y pérdida calculada únicamente sobre la respuesta. Se usó TRL junto con DeepSpeed ZeRO-2 en bf16. El dataset contiene 120.000 pares instrucción-respuesta generados con Gemma-3-27B-it: 100.000 distribuidos equitativamente entre 38 idiomas europeos y 20.000 en inglés, con una composición de mitad traducciones localizadas y mitad datos generados nativamente por idioma. No se aplicó RLHF, DPO ni ajuste de preferencias posterior.

La innovación técnica destacable es la metodología Magpie aplicada de forma multilingüe: la generación de datos sintéticos de instrucción a partir del propio modelo base, combinando traducciones con generación nativa para reducir el sesgo de traducción. Es una receta barata y reproducible que permite cubrir idiomas con poca presencia en datasets abiertos de instrucción.

## Capacidades

- Generación de texto conversacional multi-turno con un chat template mínimo (turnos de usuario y asistente, sin system prompt).
- Instrucción y seguimiento de instrucciones en 38 idiomas europeos, incluidos idiomas de recursos bajos y medios (p. ej. be, bs, cnr, fo, ga, gl, lb, mk, mt, sq, sr).
- Generación de texto en inglés, con 20.000 ejemplos dedicados en el dataset.
- Capacidad de razonamiento y respuesta abierta derivada del modelo base, aunque no se documentan evaluaciones específicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta modo de pensamiento (etiquetas think), visión, audio ni otras modalidades.
- No se documenta capacidad de código o matemáticas de forma específica.

## Casos de uso

- Asistentes conversacionales multilingües para lenguas europeas de recursos medios y bajos: el modelo puede mantener conversaciones multi-turno en idiomas como eslovaco, esloveno, letón o macedonio, donde la mayoría de modelos ajustados para instrucción tienen cobertura escasa, gracias a los 100.000 pares repartidos entre 38 idiomas.
- Prototipado de investigación en instrucción multilingüe: sirve como punto de partida para estudiar el efecto de mezclas de datos traducidos frente a nativos, ya que la receta está documentada y el dataset es público.
- Generación de respuestas en aplicaciones de bajo riesgo y uso interno: con 9,1 B de parámetros y pesos safetensors, se puede desplegar en una GPU de 24 GB en bf16 o en configuraciones cuantizadas para entornos de desarrollo, siempre que no se requiera seguridad de producción.
- Evaluación comparativa de modelos base europeos: permite contrastar `openeurollm/prelude-base` antes y después del SFT en tareas de seguimiento de instrucciones por idioma.
- Generación de datos sintéticos adicionales: al estar ajustado con datos Magpie, puede emplearse para producir más pares instrucción-respuesta en los 38 idiomas cubiertos, con revisión humana posterior.
- Fine-tuning posterior específico de dominio: su licencia no está disponible, por lo que su uso como base para ajustes adicionales debe verificarse antes de llevarlo a cabo; técnicamente es un candidato razonable por su tamaño y su chat template sencillo.
- Traducción y paráfrasis asistida entre idiomas europeos: aunque no está entrenado explícitamente para traducción, la mezcla de traducciones localizadas y datos nativos puede favorecer respuestas coherentes entre idiomas emparentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones multilingües, y el autor indica que hay un paper en preparación.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18-20 GB solo para pesos (9,1 B × 2 bytes), más overhead de KV cache; se recomienda al menos 24 GB para secuencias largas.
- VRAM estimada en cuantización de 8 bits: en torno a 10-12 GB; en 4 bits, en torno a 6-8 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4080 para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 con margen ajustado, y en RTX 3090, 4080 o 4070 Ti con cuantización.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles; llama.cpp, Ollama y vLLM no están confirmados oficialmente, aunque al ser arquitectura Qwen3 son candidatos plausibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| jekunz/prelude-9b-magpie-sft-mixed | ~9,1 B | No disponible (entrenado a 4.096) | 38 europeos + en | No disponible | SFT de investigación, sin safety tuning |
| openeurollm/prelude-base | ~9 B (no confirmado) | No disponible | No disponible | No disponible | Modelo base sin ajuste de instrucción |
| Qwen3-8B | ~8 B | No disponible en esta ficha | Multilingüe amplio | No disponible en esta ficha | Alternativa de tamaño similar; no verificado como base exacta |
| Gemma-3-27B-it | ~27 B | No disponible en esta ficha | Multilingüe | No disponible en esta ficha | Usado como generador de los datos Magpie; mucho mayor |

La comparativa es aproximada: no se dispone de datos de benchmarks ni de licencias de los modelos alternativos en la información proporcionada, y la relación exacta entre `prelude-base` y la familia Qwen3 no está detallada en la model card.

## Limitaciones y advertencias

- Modelo de investigación: el autor indica explícitamente que no está pensado para despliegue en producción.
- Sin ajuste de preferencias ni entrenamiento de seguridad: no ha pasado por RLHF, DPO ni filtros de seguridad, por lo que puede generar contenido inapropiado o dañino.
- Calidad limitada en idiomas de bajos recursos: el propio autor lo advierte; los 100.000 ejemplos repartidos entre 38 idiomas dejan una media de unos 2.600 pares por idioma, insuficiente para muchos de ellos.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad; al ser un SFT sobre datos sintéticos generados por otro modelo, puede heredar errores factuales de Gemma-3-27B-it.
- Sesgos: no se documentan análisis de sesgo; los datos sintéticos pueden reflejar sesgos del generador y de las traducciones.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse con el autor o el modelo base antes de cualquier despliegue.
- Contexto de entrenamiento limitado a 4.096 tokens: no se garantiza buen rendimiento con contextos más largos aunque la arquitectura los soporte.
- Chat template mínimo sin system prompt: no hay soporte nativo para instrucciones de sistema, lo que limita el control del comportamiento en producción.
- Sin soporte documentado de tool calling ni agentes: no es adecuado para pipelines que requieran function calling.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni informes de uso independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/prelude-9b-magpie-sft-mixed
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Dataset de entrenamiento: https://huggingface.co/datasets/jekunz/magpie-multilingual-ift-mixes
- Paper: en preparación según la model card (no disponible)
