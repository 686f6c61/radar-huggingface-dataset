# jekunz/apertus-1.5-8b-magpie-sft-translated

## Resumen

`apertus-1.5-8b-magpie-sft-translated` es un ajuste fino completo (SFT) del modelo base `swiss-ai/Apertus-v1.5-8B-base`, desarrollado por el usuario jekunz sobre la familia Apertus de Swiss AI. El modelo resuelve la tarea de generacion de texto conversacional multilingue: se ha entrenado sobre la configuracion `translated` del dataset sintetico `jekunz/magpie-multilingual-ift-mixes`, que contiene 120.000 pares instruccion-respuesta generados con Gemma-3-27B-it (100.000 distribuidos equitativamente entre 38 idiomas europeos y 20.000 en ingles).

Con 8.053.338.176 parametros (aproximadamente 8.000 millones), es un transformer denso de la serie de 8B de Apertus v1.5. Su relevancia radica en que ofrece una receta reproducible de ajuste conversacional multilingue para idiomas europeos de bajos recursos, aunque el propio autor lo etiqueta explicitamente como modelo de investigacion no destinado a despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Apertus v1.5, derivado de `swiss-ai/Apertus-v1.5-8B-base`) |
| Parametros totales | 8.053.338.176 (~8,05B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (el entrenamiento uso maximo de 4.096 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | 38 idiomas europeos: en, be, bg, bs, ca, cnr, cs, da, de, el, es, et, fi, fo, fr, ga, gl, hr, hu, is, it, lb, lt, lv, mk, mt, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, tr, uk |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer denso de `swiss-ai/Apertus-v1.5-8B-base` y ha sido sometido a un ajuste fino completo (full fine-tuning) de una sola epoca sobre la configuracion `translated` del dataset `jekunz/magpie-multilingual-ift-mixes`. El dataset consta de 120.000 pares instruccion-respuesta: 100.000 repartidos de forma equitativa entre 38 idiomas europeos y 20.000 en ingles, todos generados sinteticamente con Gemma-3-27B-it. La configuracion `translated` corresponde a traducciones automaticas estandar de los datos Magpie en ingles.

El entrenamiento se realizo con TRL y DeepSpeed ZeRO-2 en bf16, con learning rate de 2e-5, schedule coseno, 10% de warm-up, batch global de 128 secuencias y longitud maxima de 4.096 tokens. La perdida se calculo unicamente sobre la respuesta (loss on the response only). El modelo utiliza una plantilla de chat minima con turnos de usuario y asistente y sin prompt de sistema, incluida en el tokenizador. No se aplico preference tuning ni entrenamiento de seguridad.

## Capacidades

- Generacion de texto conversacional multilingue en 38 idiomas europeos, con especial enfasis en idiomas de bajos recursos (fo, lb, mt, cnr, etc.).
- Seguimiento de instrucciones de un solo turno y conversaciones multi-turno basicas mediante la plantilla de chat incluida en el tokenizador.
- Generacion de respuestas en ingles y en idiomas europeos traducidas desde datos sinteticos en ingles.
- No dispone de modo de razonamiento explicito, vision, audio ni capacidades multimodales.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad de codigo y matematicas: no documentada especificamente; depende del modelo base Apertus y de los datos Magpie.

## Casos de uso

- Investigacion sobre ajuste fino multilingue: el modelo sirve como referencia reproducible para estudiar el efecto de SFT con datos sinteticos traducidos en 38 idiomas europeos, comparando con el modelo base y con variantes en otros idiomas.
- Generacion de respuestas conversacionales en idiomas europeos de bajos recursos: para experimentos academicos que necesiten un modelo que responda en idiomas como el friulano, el luxemburgues o el maltes, aunque con calidad limitada segun el propio autor.
- Evaluacion de calidad de traduccion automatica en pipelines de investigacion: el modelo puede generar respuestas en el idioma objetivo a partir de instrucciones traducidas, permitiendo medir la degradacion introducida por la traduccion de los datos.
- Prototipado de asistentes conversacionales en entornos de laboratorio: con una plantilla de chat minima y sin prompt de sistema, es adecuado para pruebas rapidas de dialogo en ingles y en idiomas europeos.
- Estudio de sesgos y seguridad en modelos multilingues: al no haber recibido preference tuning ni entrenamiento de seguridad, sirve como linea base para analizar comportamientos no alineados antes de aplicar tecnicas de alineamiento.
- Generacion de datos sinteticos adicionales en investigacion: el modelo puede usarse para producir respuestas en idiomas europeos que alimenten experimentos de destilacion o aumento de datos, siempre en contextos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 18-20 GB en la practica).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 4-5 GB (cuantizaciones no publicadas por el autor, pero generables con herramientas estandar).
- GPU recomendadas para bf16: A100 40GB, H100 80GB, L40S o RTX 4090 24GB (esta ultima con margen ajustado).
- Cabe en GPU de consumo: si, en RTX 4090 24GB en bf16, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (soporte nativo documentado); vLLM, llama.cpp, Ollama y TGI no estan documentados por el autor, aunque al ser un transformer estandar de transformers son compatibles con las herramientas habituales tras conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| `jekunz/apertus-1.5-8b-magpie-sft-translated` | ~8,05B | No disponible (entrenado a 4.096) | 38 europeos | No disponible | Modelo de investigacion, sin safety tuning |
| `swiss-ai/Apertus-v1.5-8B-base` | ~8B | No disponible | No disponible | No disponible | Modelo base del que deriva |
| Ajustes SFT multilingues equivalentes sobre bases de 7-8B | ~7-8B | Variable | Variable | Variable | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no esta destinado a despliegue en produccion.
- Sin preference tuning ni entrenamiento de seguridad: no ha recibido RLHF, DPO ni filtros de seguridad, por lo que puede generar contenido inapropiado o no alineado.
- Calidad limitada en idiomas de bajos recursos: el propio autor advierte de que la calidad en los idiomas menos representados es probablemente baja.
- Datos sinteticos traducidos: las respuestas provienen de traducciones automaticas de datos en ingles, lo que puede introducir artefactos de traduccion y sesgos culturales anglosajones.
- Riesgo de alucinacion: no se documenta evaluacion de factualidad; al ser un modelo de 8B sin datos de benchmarks, el riesgo de alucinacion es relevante.
- Licencia no disponible: no se especifica la licencia, lo que impide confirmar si se permite uso comercial.
- Sin prompt de sistema: la plantilla de chat solo admite turnos de usuario y asistente, lo que limita el control del comportamiento mediante instrucciones de sistema.
- Contexto de entrenamiento de 4.096 tokens: aunque la longitud de contexto del modelo base no se documenta, el entrenamiento se limito a 4.096 tokens, por lo que el rendimiento mas alla de esa longitud no esta garantizado.
- Sin soporte documentado de tool calling ni agentes: no es adecuado para flujos que requieran invocacion de funciones o razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/apertus-1.5-8b-magpie-sft-translated
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B-base
- Dataset de entrenamiento: https://huggingface.co/datasets/jekunz/magpie-multilingual-ift-mixes
