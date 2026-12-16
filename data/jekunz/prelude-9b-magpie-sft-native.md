# jekunz/prelude-9b-magpie-sft-native

## Resumen

`prelude-9b-magpie-sft-native` es un ajuste fino completo (SFT) del modelo base `openeurollm/prelude-base`, desarrollado por el usuario jekunz. Se ha entrenado sobre la configuración "native" del dataset sintético `jekunz/magpie-multilingual-ift-mixes`, que contiene 120.000 pares instrucción-respuesta generados con Gemma-3-27B-it: 100.000 distribuidos equitativamente entre 38 lenguas europeas y 20.000 en inglés.

El modelo tiene 9.093.567.488 parámetros (aproximadamente 9,1 mil millones), se distribuye en formato safetensors para la librería transformers y está orientado a generación de texto conversacional multilingüe. Su relevancia radica en cubrir lenguas europeas de bajos recursos (bretón, corso, feroés, gaélico, luxemburgués, maltés, etc.) que rara vez aparecen en los ajustes instruccionales habituales.

Se trata explícitamente de un modelo de investigación: el autor advierte de que no está pensado para despliegue en producción, no ha recibido entrenamiento de preferencias ni de seguridad, y su calidad en lenguas con menos recursos probablemente sea limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3` en el Hub; heredada de `openeurollm/prelude-base`) |
| Parametros totales | 9.093.567.488 (~9,1 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento usó una longitud máxima de 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | 38 lenguas europeas: en, be, bg, bs, ca, cnr, cs, da, de, el, es, et, fi, fo, fr, ga, gl, hr, hu, is, it, lb, lt, lv, mk, mt, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, tr, uk |
| Licencia | No disponible |
| Formato de pesos | safetensors (tamaño del repo: 18,2 GB) |

## Arquitectura y entrenamiento

El modelo deriva de `openeurollm/prelude-base`, un transformer de aproximadamente 9,1 mil millones de parámetros etiquetado como `qwen3` en los metadatos del Hub. La model card no detalla la arquitectura interna del base (número de capas, dimensión oculta, tipo de atención, etc.), por lo que esos datos deben consultarse en la ficha del modelo base.

El ajuste fino se realizó durante una época con fine-tuning completo (no LoRA), tasa de aprendizaje 2e-5 con planificador coseno y 10% de warm-up, batch global de 128 secuencias y longitud máxima de 4.096 tokens. La pérdida se calculó únicamente sobre la respuesta. El entrenamiento empleó TRL y DeepSpeed ZeRO-2 en precisión bf16. Los datos son 120.000 pares instrucción-respuesta sintéticos generados con Gemma-3-27B-it mediante la metodología Magpie, en la variante "native" (generación directa en cada idioma en lugar de traducción). No se aplicó RLHF, DPO ni entrenamiento de seguridad posterior.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat mínima (turnos de usuario y asistente, sin prompt de sistema).
- Instrucciones y respuestas en 38 lenguas europeas, incluidas varias de bajos recursos (bretón, corso, feroés, gaélico irlandés, luxemburgués, maltés, macedonio, etc.).
- Capacidad multilingüe nativa: los datos se generaron directamente en cada idioma, no traducidos desde el inglés.
- Razonamiento y conocimiento general heredados del modelo base y del profesor Gemma-3-27B-it (no cuantificado en la model card).
- No se documenta soporte de tool calling, function calling, modo agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistentes conversacionales en lenguas europeas de bajos recursos: el modelo puede mantener diálogos multi-turno en idiomas como bretón, feroés o luxemburgués, donde la mayoría de los modelos ajustados no ofrecen cobertura.
- Investigación sobre ajuste instruccional multilingüe: sirve como referencia reproducible para estudiar el efecto de datos Magpie nativos frente a datos traducidos, dado que el dataset y la receta están documentados.
- Generación de respuestas en catálogo o atención al cliente para mercados pequeños: con 38 idiomas cubiertos, un único modelo puede atender consultas en eslovaco, esloveno, estonio o letón sin modelos específicos por idioma.
- Evaluación comparativa de calidad multilingüe: útil como línea base SFT para medir degradación en lenguas de bajos recursos frente a modelos comerciales o ajustes en inglés.
- Prototipado de chatbots de bajo presupuesto: con ~9 B de parámetros en bf16 cabe en una GPU de 24 GB (p. ej. RTX 4090) o en una A10G/A100 40 GB con cuantización, lo que permite experimentación local.
- Generación de datos sintéticos adicionales: el modelo puede producir pares instrucción-respuesta en lenguas europeas para aumentar datasets de entrenamiento, aunque el autor advierte de que la calidad en lenguas de bajos recursos es limitada.
- Traducción asistida y paráfrasis entre lenguas europeas: aunque no es su objetivo declarado, el entrenamiento nativo en 38 idiomas permite tareas básicas de reescritura y adaptación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: ~18,2 GB de pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB de VRAM para inferencia cómoda con contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: ~9-10 GB; en 4 bits: ~5-6 GB (no se han publicado cuantizaciones oficiales GGUF/AWQ/GPTQ).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G 24 GB para bf16; RTX 4090 24 GB para bf16 con contexto moderado o cuantizado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto limitado, o en RTX 3090/4080 con cuantización 8/4 bits.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), vLLM y llama.cpp/Ollama solo si se generan conversiones a GGUF (no publicadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `jekunz/prelude-9b-magpie-sft-native` | ~9,1 B | No disponible (entrenado a 4.096) | 38 lenguas europeas | No disponible | SFT de investigación, sin safety tuning |
| `openeurollm/prelude-base` | ~9,1 B | No disponible | Europeo (según modelo base) | No disponible | Modelo base sin ajuste instruccional |
| Gemma-3-27B-it (profesor de los datos) | ~27 B | No disponible en esta ficha | Multilingüe amplio | Términos de Gemma | Modelo comercial con instruction tuning y safety |
| Qwen3-8B (referencia por etiqueta `qwen3`) | ~8 B | No disponible en esta ficha | Multilingüe amplio | No disponible | Alternativa de tamaño similar con amplia adopción |

La comparativa cuantitativa de rendimiento no está disponible porque el autor no ha publicado benchmarks.

## Limitaciones y advertencias

- Modelo de investigación: el autor indica explícitamente que no está destinado a despliegue en producción.
- Sin entrenamiento de preferencias (RLHF/DPO) ni de seguridad: puede generar contenido inapropiado o no alineado.
- Calidad limitada en lenguas de bajos recursos, según advierte el propio autor.
- Riesgo de alucinación: los datos son sintéticos generados por Gemma-3-27B-it, por lo que el modelo puede heredar errores factuales del profesor.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que consultar la licencia del modelo base `openeurollm/prelude-base` y de Gemma-3 (origen de los datos).
- Contexto de entrenamiento de 4.096 tokens: no se documenta la longitud de contexto máxima soportada en inferencia.
- Plantilla de chat mínima sin prompt de sistema: no admite instrucciones de sistema, lo que limita el control del comportamiento en producción.
- Sin soporte documentado de tool calling, agentes, visión ni modo de razonamiento.
- Cero descargas y cero likes en el Hub en el momento de la consulta: modelo sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/prelude-9b-magpie-sft-native
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Dataset de entrenamiento: https://huggingface.co/datasets/jekunz/magpie-multilingual-ift-mixes
- Paper: en preparación según la model card (no disponible)
