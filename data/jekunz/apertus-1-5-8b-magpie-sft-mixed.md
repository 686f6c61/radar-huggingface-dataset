# jekunz/apertus-1.5-8b-magpie-sft-mixed

## Resumen

`apertus-1.5-8b-magpie-sft-mixed` es un ajuste fino completo (SFT) del modelo base `swiss-ai/Apertus-v1.5-8B-base`, desarrollado por el usuario `jekunz`. El modelo resultante tiene 8.053.338.176 parametros y esta orientado a generacion de texto conversacional multilingue, entrenado sobre el dataset sintetico `jekunz/magpie-multilingual-ift-mixes` en su configuracion `mixed`.

El entrenamiento emplea 120.000 pares instruccion-respuesta generados con Gemma-3-27B-it: 100.000 distribuidos de forma uniforme entre 38 idiomas europeos y 20.000 en ingles. La mitad de los datos son traducciones localizadas y la otra mitad datos generados de forma nativa por idioma. El modelo usa una plantilla de chat minima (turnos de usuario y asistente, sin system prompt) incluida en el tokenizer.

Es relevante ahora porque los modelos ajustados para instrucciones en idiomas europeos de bajos recursos siguen siendo escasos, y este cubre 38 lenguas europeas en un unico checkpoint de 8B. No obstante, el propio autor lo etiqueta como modelo de investigacion, sin preference tuning ni entrenamiento de seguridad, y no destinado a despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Apertus-v1.5-8B-base; detalles no disponibles) |
| Parametros totales | 8.053.338.176 (8,05B) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | 38: en, be, bg, bs, ca, cnr, cs, da, de, el, es, et, fi, fo, fr, ga, gl, hr, hu, is, it, lb, lt, lv, mk, mt, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, tr, uk |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers) |
| Tamano del repositorio | 16,2 GB |
| Modelo base | swiss-ai/Apertus-v1.5-8B-base |
| Dataset de entrenamiento | jekunz/magpie-multilingual-ift-mixes (configuracion `mixed`) |
| Plantilla de chat | Minima: turnos user y assistant, sin system prompt |

## Arquitectura y entrenamiento

El modelo parte de `swiss-ai/Apertus-v1.5-8B-base`, un transformer decoder-only de 8,05B parametros. La informacion disponible no detalla la arquitectura interna del base (atencion, capas, dimensiones), por lo que esos datos figuran como no disponibles.

El ajuste es un fine-tuning completo de una epoca con TRL y DeepSpeed ZeRO-2 en bf16. Hiperparametros: learning rate 2e-5 con schedule coseno y 10% de warm-up, batch global de 128 secuencias, longitud maxima de 4.096 tokens y perdida calculada unicamente sobre la respuesta. Los datos son 120.000 pares instruccion-respuesta generados con Gemma-3-27B-it: 100.000 repartidos equitativamente entre 38 idiomas europeos y 20.000 en ingles; la configuracion `mixed` combina al 50% traducciones localizadas y al 50% datos generados nativamente por idioma. No se aplico preference tuning (RLHF/DPO) ni entrenamiento de seguridad.

## Capacidades

- Generacion de texto conversacional multilingue en 38 idiomas europeos.
- Seguimiento de instrucciones en formato de chat de un solo turno o multiturno, con plantilla minima (user/assistant).
- Generacion de respuestas en ingles y en lenguas europeas de recursos medios y bajos (catalan, gallego, euskera no incluido, esloveno, letón, etc.).
- Capacidad de razonamiento y codigo: no documentada explicitamente por el autor; el modelo base Apertus-v1.5 es de proposito general, pero no hay evaluacion publicada para este checkpoint.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo texto.
- Modo de razonamiento explicito (etiquetas think): no documentado.

## Casos de uso

- Asistentes conversacionales multilingues en Europa: el modelo cubre 38 idiomas con un unico checkpoint, lo que permite servir conversaciones en lenguas como neerlandes, polaco, checo o croata sin desplegar un modelo distinto por idioma, siempre que se respete la ventana de 4.096 tokens.
- Prototipado de investigacion en IFT multilingue: sirve como punto de partida para estudiar el efecto de datos sinteticos Magpie en idiomas de bajos recursos, dado que el dataset y la receta de entrenamiento estan documentados.
- Generacion de respuestas en catalan, gallego o esloveno para aplicaciones internas: es uno de los pocos modelos de 8B con cobertura explicita de estas lenguas, adecuado para entornos de baja criticidad donde no se requiere garantia de seguridad.
- Fine-tuning posterior (continued SFT o DPO): al estar en safetensors y transformers, se puede partir de este checkpoint para aplicar preference tuning en un idioma concreto, corrigiendo la ausencia de alineacion del modelo original.
- Evaluacion comparativa de datos sinteticos: permite medir la calidad de respuestas generadas por Gemma-3-27B-it en 38 idiomas frente a datos humanos, en un entorno reproducible.
- Traduccion y parafraseo asistido en lenguas europeas: el modelo puede reescribir o adaptar textos entre los idiomas del conjunto, aunque su calidad en lenguas de bajos recursos es limitada segun el propio autor.
- Base para experimentos de destilacion: al derivar de un base de 8B, se puede usar como profesor o alumno en pipelines de destilacion multilingue hacia modelos mas pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el paper esta en preparacion y no incluye tablas de evaluacion (MMLU, GSM8K, HumanEval ni similares) en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB de pesos mas overhead de activaciones y KV cache; con 4.096 tokens de contexto se recomienda al menos 20-24 GB de VRAM.
- En cuantizacion de 8 bits: alrededor de 8-9 GB de pesos, factible en GPUs de 12-16 GB con contexto moderado.
- En cuantizacion de 4 bits (si se genera GGUF/AWQ, no documentado por el autor): alrededor de 4-5 GB de pesos, posible en RTX 3060 12 GB o RTX 4070.
- GPUs recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) para inferencia en bf16 con contexto completo; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si, en RTX 3090/4090 en bf16, y en GPUs de 12-16 GB con cuantizacion de 8 bits.
- Opciones de despliegue: transformers (documentado por el autor), vLLM, TGI y llama.cpp/Ollama si se generan pesos GGUF (no publicados por el autor).
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| apertus-1.5-8b-magpie-sft-mixed | 8,05B | 4.096 | 38 europeos | No disponible | SFT sintetico, sin safety tuning |
| swiss-ai/Apertus-v1.5-8B-base | 8,05B | No disponible | No disponible | No disponible | Modelo base sin ajuste de instrucciones |
| Llama 3.1 8B Instruct | 8,03B | 128.000 | ~8 principales | Llama 3.1 Community | Contexto mucho mayor, licencia con restricciones |
| Mistral 7B Instruct | 7,24B | 32.000 | Principalmente en | Apache 2.0 | Menor cobertura multilingue europea |

La comparativa se basa en datos publicos de los modelos alternativos; no hay benchmarks del modelo de `jekunz` para comparar rendimiento numerico. La principal diferencia es la cobertura de 38 lenguas europeas frente a los 8 idiomas principales de Llama 3.1 o el enfoque casi monolingue de Mistral 7B.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no esta destinado a despliegue en produccion.
- Sin preference tuning ni entrenamiento de seguridad: no hay alineacion con preferencias humanas ni filtros de contenido; puede generar respuestas inapropiadas o daninas.
- Calidad limitada en lenguas de bajos recursos: el autor advierte que el rendimiento probablemente sea pobre en idiomas con poca representacion (p. ej. fo, lb, mt, cnr).
- Ventana de contexto corta: 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Sin system prompt: la plantilla de chat solo contempla turnos user y assistant, lo que limita el control de comportamiento via instrucciones de sistema.
- Riesgo de alucinacion: al ser un SFT sobre datos sinteticos sin RLHF, no hay mitigacion especifica de alucinaciones.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base `swiss-ai/Apertus-v1.5-8B-base`.
- Sesgos: no documentados; los datos sinteticos generados por Gemma-3-27B-it pueden heredar sesgos del generador.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Dataset sintetico: la mitad de los datos son traducciones localizadas, lo que puede introducir artefactos de traduccion en las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/apertus-1.5-8b-magpie-sft-mixed
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B-base
- Dataset de entrenamiento: https://huggingface.co/datasets/jekunz/magpie-multilingual-ift-mixes
- Referencia web sobre Apertus v1.5 (resultado de busqueda, URL no verificable): http://go/v1/ASat05KWUbMtayKnrAFRaGEzTvBt2A2w3eo8P5Keg4v0x4hDD9mkbvcuKm7eJ8lCPVdk6bJPNrucXH0Y9d7tfqRStDAKt1E-PN9CFpIQ1phtsjIhI1azTWZE3YO26qvzUEkQadfhhSIp0_G_ewZeQmXhLMKjcAWYCd0yEAtyquFFRV7KnG1k2eRQiUMu-1ciUUX8P_0I
