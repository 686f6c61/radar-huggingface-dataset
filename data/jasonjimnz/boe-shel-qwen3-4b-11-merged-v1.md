# jasonjimnz/BOE-SHEL-qwen3-4b-11-merged-v1

## Resumen

BOE-SHEL-qwen3-4b-11-merged-v1 es un modelo de generacion de texto de dominio legal en espanol, obtenido mediante fine-tuning con LoRA sobre Qwen/Qwen3-4B y publicado como pesos completos con el adaptador fusionado (merge_and_unload). Lo desarrolla el usuario jasonjimnz y forma parte de la linea automatizada de entrenamiento BOE-SHEL, que encadena iteraciones donde cada checkpoint parte del merge de la anterior (en este caso, la iteracion 2 de la tematica 11).

El modelo conserva la arquitectura del Qwen3-4B original (transformer causal, 4.022.468.096 parametros) y esta orientado a generacion conversacional con etiquetas instruct en el ambito legal espanol, segun los tags del repositorio. Es relevante para desarrolladores que quieran un modelo pequeno (4B) ajustado a terminologia y tareas legales en espanol, desplegable en GPU de consumo y con licencia MIT, aunque no existen evaluaciones publicadas que respalden su calidad.

El repositorio ocupa 8,1 GB en safetensors y se publico el 26 de diciembre de 2026; no registra descargas ni likes, y el dataset de entrenamiento es privado (un sub-dataset generado del tema, almacenado en RustFS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors en el repositorio) |
| Idiomas soportados | No disponible (tag "es" y tematica legal; no se declara cobertura) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer causal denso de 4.022.468.096 parametros. Sobre esa base se aplico un fine-tuning con LoRA descrito por el autor como entrenado en "Nan dedicated GPUs" con datos en formato JSONL `messages`, y posteriormente se fusiono el adaptador con `merge_and_unload` de PEFT en CPU para obtener safetensors completos. La iteracion es la segunda de la tematica 11 y el checkpoint de entrenamiento se identifica como `ckpt-qwen3-4b-11-it1`, construido sobre el merged de la iteracion previa de la cadena.

El dataset de entrenamiento es privado: se describe como un sub-dataset generado del tema, almacenado en RustFS, sin detalles de volumen de tokens, composicion, filtros ni uso de RLHF o DPO. El autor no documenta innovaciones tecnicas adicionales ni hiperparametros de entrenamiento (learning rate, rango LoRA, epocas o rango de contexto de entrenamiento). La publicacion se realizo de forma automatica mediante `train/chain.py` el 2026-12-26T21:01:33Z.

## Capacidades

- Generacion de texto conversacional en formato instruct, segun el tag `conversational` del repositorio.
- Orientacion al dominio legal espanol (tags `legal` y `es`), presumiblemente ajustado a terminologia y tareas del Boletin Oficial (linea BOE)
- Herencia de las capacidades de Qwen3-4B: generacion de codigo, razonamiento y matematicas de nivel 4B, aunque sin evaluacion publicado en esta ficha
- Etiquetas think del Qwen3 base: no se confirma su conservacion ni su comportamiento tras el fine-tuning
- No disponible: soporte de tool calling, function calling, agentes, vision o audio (no declarados)
- No disponible: capacidades multilingues verificadas o cobertura de idiomas distinta del espanol

## Casos de uso

- Asistencia en consultas sobre normativa: el modelo puede responder preguntas sobre terminologia y estructura de documentos oficiales espanoles, dado su ajuste tematico `boe-shel`.
- Resumen de textos legales: para condensar articulos, disposiciones o notas del BOE en apartados breves, aprovechando el formato instruct.
- Clasificacion y etiquetado de tramites o materias legales en pipelines internos, con validacion humana posterior.
- Prototipado rapido de chatbots legales sobre GPU de consumer, gracias a sus 4B de parametros y licencia MIT para uso comercial.
- Generacion de borradores de plantillas administrativas (instancias, recursos, informes) con revision obligatoria por un profesional.
- Fine-tuning adicional: el checkpoint merged sirve como punto de partida para nuevas iteraciones LoRA sin volver a fusionar adaptadores.
- Demos academicas de NLP juridico en espanol en entornos con presupuesto limitado de VRAM.
- Integracion via transformers o text-generation-inference, ya que el repositorio declara `endpoints_compatible` y `text-generation-inference` en sus tags.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card deja constancia explicita de "sin eval registrado todavia".

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB solo de pesos, mas activaciones (del orden de 9-10 GB en cargas reales); 16 bits no cabe en GPU de 8 GB sin cuantizar.
- Estimacion orientativa en cuantizacion (no declarada en el repositorio): ~2,5-3 GB en 4 bits (Q4_K_M/NF4) y ~4,5-5 GB en 8 bits; requiere convertir safetensors a GGUF o AWQ/GPTQ manualmente.
- GPU recomendadas: A100 40 GB o H100 para procesado por lotes; RTX 4090/3090 (24 GB) para FP16 comodo; RTX 4070/4060 Ti 16 GB viable en FP16 con contexto moderado.
- GPU de consumo de 8 GB: viable solo con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (uso documentado en el README), vLLM (mencionado por el autor en el pipeline de merge), text-generation-inference (tag `endpoints_compatible`); llama.cpp y Ollama requiren conversion previa a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BOE-SHEL-qwen3-4b-11-merged-v1 | 4.022.468.096 | No disponible | MIT | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B (modelo base) | 4B | No disponible en la informacion | Apache 2.0 (segun modelo base, no verificado aqui) | Publico en Hugging Face |
| Alternativas legales en espanol de tamano comparable | No disponible | No disponible | No disponible | No disponible |

No hay evaluaciones publicadas que permitan comparar rendimiento entre este modelo y su base o alternativas; la unica diferencia documentada es el ajuste tematico legal en espanol.

## Limitaciones y advertencias

- Ausencia total de evaluaciones: no hay benchmarks que verifiquen calidad, alucinacion o adherencia al dominio legal.
- Dataset privado: no se conoce su composicion, volumen ni sesgos; el modelo puede haber aprendido patrones no auditables.
- Riesgo de alucinacion relevante en contexto legal: las respuestas pueden citar articulos o normativa inexistente, por lo que cualquier uso en asesoramiento legal requiere revision profesional humana.
- Documentacion incompleta: no se declara longitud de contexto, idiomas soportados, cuantizaciones disponibles ni hiperparametros de entrenamiento.
- Idiomas: solo hay un tag "es" y tematica legal; el comportamiento en otros idiomas o en espanol no legal no esta garantizado.
- Licencia MIT: permite uso comercial, pero no se documentan restricciones adicionales ni la licencia de los datos privados empleados.
- Repositorio sin descargas ni likes: no hay evidencia comunitaria de uso ni de estabilidad; el modelo se publico de forma automatica y muy reciente, por lo que conviene validarlo en el propio dominio antes de integrarlo.
- Formato: abreviaciones como Qwen3 y PEFT se mantienen como nombres propios; el repositorio no incluye GGUF, por lo que la cuantizacion para CPU o Ollama exige conversion externa.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-qwen3-4b-11-merged-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- No se encontraron otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
