# jekunz/apertus-1.5-8b-magpie-sft-translated-native-responses

## Resumen

`jekunz/apertus-1.5-8b-magpie-sft-translated-native-responses` es un ajuste fino completo (SFT) del modelo base `swiss-ai/Apertus-v1.5-8B-base`, desarrollado por el usuario jekunz. El modelo parte de la arquitectura Apertus v1.5 de 8.053 millones de parámetros y ha sido entrenado sobre la configuración `trnat` del dataset `jekunz/magpie-multilingual-ift-mixes`, que contiene 120.000 pares instrucción–respuesta generados con Gemma-3-27B-it: 100.000 distribuidos equitativamente entre 38 idiomas europeos y 20.000 en inglés.

El objetivo es proporcionar un modelo conversacional multilingüe para investigación, con cobertura amplia de lenguas europeas de recursos medios y bajos (desde gaélico irlandés o friulano hasta eslovaco, esloveno o macedonio). El autor lo etiqueta explícitamente como modelo de investigación, sin ajuste por preferencias ni entrenamiento de seguridad, por lo que no está pensado para despliegue en producción.

Es relevante porque los modelos abiertos con instrucciones de calidad en tantas lenguas europeas son escasos, y este ejemplo ofrece una receta reproducible de SFT multilingüe con datos sintéticos Magpie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Apertus v1.5); detalles internos no disponibles |
| Parametros totales | 8.053.338.176 (aprox. 8,05 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso 4.096 tokens como longitud maxima |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no verificadas) |
| Idiomas soportados | 38 lenguas europeas: en, be, bg, bs, ca, cnr, cs, da, de, el, es, et, fi, fo, fr, ga, gl, hr, hu, is, it, lb, lt, lv, mk, mt, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, tr, uk |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `swiss-ai/Apertus-v1.5-8B-base`, un transformer de unos 8.053 millones de parámetros. La model card no detalla la arquitectura interna del base (número de capas, atención, activaciones), por lo que esos datos quedan como no disponibles.

El ajuste fino se realizó a lo largo de una época, con full fine-tuning, learning rate 2e-5 con schedule coseno y 10% de warm-up, batch global de 128 secuencias, longitud máxima de 4.096 tokens y pérdida calculada únicamente sobre la respuesta. Se usó TRL junto con DeepSpeed ZeRO-2 en precisión bf16. El dataset de entrenamiento (`trnat`) contiene 120.000 pares instrucción–respuesta, con 100.000 repartidos por igual entre 38 idiomas europeos y 20.000 en inglés, todos generados sintéticamente con Gemma-3-27B-it. En la configuración `trnat`, las instrucciones están traducidas y las respuestas se generan directamente en cada idioma, lo que favorece la naturalidad de la respuesta en la lengua objetivo.

## Capacidades

- Generación de texto conversacional multi-turno en 38 lenguas europeas.
- Instrucciones generales de tipo assistant (SFT) sin ajuste por preferencias.
- Plantilla de chat mínima con turnos de usuario y asistente, sin system prompt, incluida en el tokenizer.
- Capacidad multilingüe amplia, con foco en lenguas europeas de recursos medios y bajos.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso explícito, visión, audio ni modo thinking en la información proporcionada.
- No se documentan capacidades de código o matemáticas específicas más allá de las que pueda tener el modelo base.

## Casos de uso

- Investigación en SFT multilingüe: sirve como punto de partida reproducible para estudiar el efecto de datos sintéticos Magpie traducidos en 38 lenguas europeas sobre un base de 8B.
- Evaluación comparativa de cobertura lingüística europea: permite medir la calidad de respuestas en lenguas de bajos recursos (gaélico irlandés, friulano, luxemburgués, macedonio, etc.) frente a modelos entrenados solo en inglés.
- Prototipado de asistentes conversacionales en lenguas minoritarias: útil para generar borradores de respuestas en idiomas donde los modelos abiertos escasean, siempre con revisión humana.
- Generación de datos sintéticos adicionales: el modelo puede producir respuestas en la lengua objetivo para aumentar datasets de instrucciones en idiomas europeos de bajos recursos.
- Experimentos académicos de alineación: al no tener ajuste de preferencias, es un objeto de estudio limpio para comparar efectos de DPO/RLHF posteriores sobre el mismo base.
- Traducción asistida y paráfrasis multilingüe en entornos de investigación: aprovechando la cobertura de 38 idiomas y la generación nativa por lengua en el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB de pesos (8,05 B parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 20-24 GB para contexto moderado.
- En cuantización de 8 bits: alrededor de 8-9 GB de pesos; en 4 bits (si se genera GGUF/AWQ, no verificado en el repo): alrededor de 4-5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX A6000 (48 GB) para inferencia en bf16.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) en bf16 con contexto moderado; en GPUs de 12-16 GB requeriría cuantización, no verificada en el repo.
- Opciones de despliegue: transformers (documentado en la model card); vLLM, TGI, llama.cpp u Ollama no están verificados para este checkpoint concreto, aunque el formato safetensors es compatible con vLLM/TGI si la arquitectura Apertus está soportada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jekunz/apertus-1.5-8b-magpie-sft-translated-native-responses | 8,05 B | no disponible (entreno a 4.096) | no disponible | Hugging Face, 0 descargas | SFT multilingüe sobre Apertus v1.5, 38 lenguas europeas, sin benchmarks |
| swiss-ai/Apertus-v1.5-8B-base | ~8 B | no disponible | no disponible | Hugging Face | Modelo base sin SFT; mismo tamaño y arquitectura |
| Otros 8B multilingües europeos (p. ej. familia Llama 3.1 8B, Mistral 7B) | 7-8 B | 8.192-128.000 | licencias comunitarias específicas | ampliamente disponibles | Cobertura europea menor que 38 lenguas; benchmarks públicos abundantes |

La comparativa se limita a lo verificable en la información proporcionada; no se dispone de benchmarks del modelo ni de datos de licencia del base.

## Limitaciones y advertencias

- Modelo de investigación: el autor indica explícitamente que no está destinado a despliegue.
- Sin ajuste por preferencias (DPO/RLHF) ni entrenamiento de seguridad: puede producir contenido inapropiado o no alineado.
- Calidad probablemente limitada en lenguas de bajos recursos, según advierte el propio autor.
- Riesgo de alucinación no evaluado; no hay benchmarks publicados.
- Licencia no disponible en la información proporcionada; verificar antes de cualquier uso, especialmente comercial.
- Plantilla de chat mínima sin system prompt: no soporta instrucciones de sistema de forma nativa.
- Longitud de contexto del base no documentada; el entrenamiento se hizo a 4.096 tokens, por lo que contextos mayores no están garantizados.
- Sin soporte documentado de tool calling, agentes, visión ni modo thinking.
- 0 descargas y 0 likes en el Hub: sin validación comunitaria ni señales de uso en producción.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/jekunz/apertus-1.5-8b-magpie-sft-translated-native-responses
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B-base
- Dataset de entrenamiento: https://huggingface.co/datasets/jekunz/magpie-multilingual-ift-mixes
