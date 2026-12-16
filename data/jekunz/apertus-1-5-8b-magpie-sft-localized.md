# jekunz/apertus-1.5-8b-magpie-sft-localized

## Resumen

`apertus-1.5-8b-magpie-sft-localized` es un ajuste fino completo (full fine-tuning) del modelo base `swiss-ai/Apertus-v1.5-8B-base`, desarrollado por el usuario de Hugging Face `jekunz`. Se trata de un modelo de generacion de texto de 8.053 millones de parametros entrenado mediante SFT (supervised fine-tuning) sobre la configuracion "localized" del dataset `jekunz/magpie-multilingual-ift-mixes`, compuesto por 120.000 pares instruccion-respuesta generados con Gemma-3-27B-it: 100.000 distribuidos equitativamente entre 38 lenguas europeas y 20.000 en ingles.

El modelo hereda la arquitectura transformer del Apertus-v1.5-8B-base de Swiss AI y esta orientado a conversacion multilingue en lenguas europeas, incluyendo idiomas de bajos recursos como el be, bs, cnr, fo, ga, gl, lb, mk o mt. Su relevancia radica en la cobertura linguistica amplia (38 idiomas) combinada con un ajuste especificamente localizado culturalmente, algo poco comun en modelos de 8B.

Es importante senalar que se trata de un modelo de investigacion, no destinado a despliegue en produccion: no ha recibido preference tuning ni entrenamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Apertus-v1.5-8B-base) |
| Parametros totales | 8.053.338.176 (8,05B) |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 38: en, be, bg, bs, ca, cnr, cs, da, de, el, es, et, fi, fo, fr, ga, gl, hr, hu, is, it, lb, lt, lv, mk, mt, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, tr, uk |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `swiss-ai/Apertus-v1.5-8B-base`, un transformer de 8,05B parametros, y se somete a un ajuste fino completo durante una epoca. El entrenamiento usa una tasa de aprendizaje de 2e-5 con schedule coseno y un 10% de warm-up, batch global de 128 secuencias y longitud maxima de 4.096 tokens. La perdida se calcula unicamente sobre la respuesta (loss on the response only), lo que es habitual en SFT conversacional. El stack tecnico empleado es TRL junto con DeepSpeed ZeRO-2 en precision bf16.

Los datos de entrenamiento provienen de la configuracion "localized" del dataset `jekunz/magpie-multilingual-ift-mixes`: 120.000 pares instruccion-respuesta, de los cuales 100.000 se reparten de forma equitativa entre 38 lenguas europeas y 20.000 corresponden a ingles. Los datos se generaron sinteticamente con Gemma-3-27B-it, aplicando traduccion automatica del ingles y localizacion cultural. No se menciona RLHF, DPO ni preference tuning en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en 38 lenguas europeas, con especial enfasis en idiomas de bajos recursos (be, bs, cnr, fo, ga, gl, lb, mk, mt, sq, etc.).
- Instrucciones de un solo turno y conversaciones multi-turno mediante plantilla de chat minima (turnos user y assistant, sin system prompt).
- Generacion de respuestas en formato instruccion-respuesta, entrenado sobre pares sinteticos de tipo Magpie.
- Cobertura multilingue amplia con localizacion cultural en las respuestas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta vision, audio ni modo de razonamiento (thinking).

## Casos de uso

- Investigacion en SFT multilingue: sirve como referencia para estudiar el efecto de la traduccion automatica localizada frente a datos nativos en lenguas europeas de bajos recursos.
- Experimentacion academica con modelos de 8B: permite comparar el rendimiento de un ajuste Magpie localizado frente al modelo base Apertus-v1.5-8B en tareas de instruccion.
- Generacion de respuestas en lenguas minoritarias europeas (p. ej. gallego, gaélico, maltes, macedonio) para prototipos de investigacion linguistica, aprovechando la distribucion equitativa de los 100.000 pares no ingleses.
- Evaluacion de calidad de datos sinteticos: al estar generados con Gemma-3-27B-it, el modelo permite medir cuanto del comportamiento del generador se transfiere al estudiante de 8B.
- Prototipado de asistentes conversacionales multilingues en entornos controlados de laboratorio, con la advertencia de que no hay safety training.
- Base para estudios de sesgo y alucinacion en modelos europeos de 8B, dado que el modelo carece de preference tuning y es facil de auditar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB de pesos (tamano del repo: 16,2 GB), por lo que se requieren en torno a 18-20 GB de VRAM considerando activaciones y cache KV.
- GPU recomendadas para bf16: A100 40GB, H100, L40S o A6000. En consumer GPU cabe en RTX 4090 (24 GB) en bf16 con margen ajustado.
- Cuantizacion: no se han publicado versiones cuantizadas (GGUF, AWQ, GPTQ) en la informacion disponible; habria que generarlas a partir de los safetensors.
- Opciones de despliegue: transformers (documentado por el autor); vLLM, llama.cpp, Ollama o TGI no estan documentados para este modelo concreto, aunque al ser un transformer estandar de 8B son compatibles en principio.
- Latencia y throughput: no disponibles.
- Longitud de contexto de entrenamiento: 4.096 tokens, lo que limita el uso con prompts largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| jekunz/apertus-1.5-8b-magpie-sft-localized | 8,05B | 4.096 (entrenamiento) | 38 europeos | no disponible | SFT Magpie localizado, research only |
| swiss-ai/Apertus-v1.5-8B-base | 8,05B | no disponible | no disponible | no disponible | Modelo base sin SFT |
| Gemma-3-27B-it | 27B | no disponible | multilingue | no disponible | Generador de los datos sinteticos |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico frente a alternativas.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no esta destinado a despliegue en produccion.
- Sin preference tuning ni safety training: no hay garantias de comportamiento seguro ni de alineacion.
- Calidad limitada esperada en lenguas de bajos recursos, segun el propio autor.
- Datos de entrenamiento sinteticos generados por Gemma-3-27B-it y traducidos automaticamente: riesgo de artefactos de traduccion, sesgos heredados del generador y posible degradacion en matices culturales.
- Longitud de contexto de 4.096 tokens durante el entrenamiento, lo que limita tareas que requieran contexto largo.
- Licencia no disponible: no se puede confirmar si se permite uso comercial.
- Riesgo de alucinacion no cuantificado por ausencia de benchmarks.
- Plantilla de chat minima sin system prompt: no soporta instrucciones de sistema.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/apertus-1.5-8b-magpie-sft-localized
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B-base
- Dataset de entrenamiento: https://huggingface.co/datasets/jekunz/magpie-multilingual-ift-mixes
