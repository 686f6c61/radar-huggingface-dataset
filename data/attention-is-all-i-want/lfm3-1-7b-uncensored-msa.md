# attention-is-all-i-want/LFM3-1.7B-Uncensored-MSA

## Resumen

LFM3-1.7B-Uncensored-MSA es una variante "abliterated" (sin censura conductual) del modelo LiquidAI/LFM3-1.7B, desarrollada por el usuario independiente attention-is-all-i-want. El modelo parte de los pesos del LFM3 de Liquid AI y aplica una receta propia denominada MSA (Minimal-Shift Abliteration), cuyo objetivo declarado es eliminar la mayor parte de los rechazos del modelo original manteniendo la distribucion de salida lo mas cercana posible al original. Con 1.728.801.600 parametros, se posiciona en la gama de modelos pequenos aptos para inferencia local.

El modelo base LFM3-1.7B pertenece a la familia LFM3 de Liquid AI, aunque la model card no detalla la arquitectura concreta mas alla de la etiqueta "lfm3". El finetune se distribuye exclusivamente en formato GGUF (BF16 y Q8_0), pensado para ejecutarse con llama.cpp, que da soporte upstream a LFM3. El repositorio ocupa 19,4 GB, coherente con la presencia de pesos en 16 bits ademas de la cuantizacion de 8 bits.

La relevancia de esta ficha es doble: por un lado documenta un caso de "abliteration" aplicada a un modelo pequeno con metodologia cuantificada (divergencia KL, cambio de top-1 y variacion de perplejidad frente al original); por otro, advierte de que el modelo acepta la mayoria de peticiones daninas que el original rechaza, lo que condiciona por completo su uso en produccion. La licencia heredada es la LFM Open License v1.0, que no es una licencia de codigo abierto permisiva al uso y requiere revision antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "lfm3"; familia LFM3 de Liquid AI) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (16 bits) y Q8_0 (8 bits) en GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0; license: other) |
| Formato de pesos | GGUF unicamente (BF16 y Q8_0) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de identificarlo como LFM3-1.7B de Liquid AI. No se especifican el numero de capas, la dimension oculta, el tipo de atencion ni si incorpora componentes hibridos (SSM, atencion lineal u otros), por lo que estos datos deben consultarse en la model card del modelo base. Tampoco se documentan los datos de entrenamiento originales: numero de tokens, composicion del corpus, fases de RLHF o DPO, ni el proceso de alineacion previo a la abliteration.

La innovacion tecnica declarada por el autor es la receta MSA (Minimal-Shift Abliteration), aplicada sobre los pesos del modelo base para reducir el comportamiento de rechazo. El autor cuantifica el impacto de la intervencion frente al GGUF Q8_0 original sobre el conjunto de test de WikiText-2 (200 secuencias de 512 tokens), usando `llama-perplexity` de llama.cpp con el token BOS anadido como en uso conversacional, y reporta tres metricas: divergencia KL, cambio de token top-1 y variacion de perplejidad. No se publican los valores numericos en el texto de la model card; solo se referencia una imagen comparativa (`assets/comparison.png`) frente a otros modelos LFM3-1.7B sin censura. Los detalles completos de la receta MSA quedan pendientes de publicacion segun el propio autor.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base LFM3-1.7B.
- Modo "thinking" desactivable: el autor indica que las evaluaciones se hicieron con thinking off, lo que implica que el modelo base dispone de un modo de razonamiento explicito.
- Respuesta a peticiones que el modelo original rechaza: el autor advierte que sigue la mayoria de solicitudes daninas que el original declina.
- Compatibilidad con plantillas de chat Jinja en llama.cpp (`--jinja`), lo que habilita el formato conversacional del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline declarado es text-generation.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.

## Casos de uso

- Investigacion sobre alineacion y abliteration: el modelo sirve como caso de estudio reproducible para medir cuanto se desplaza la distribucion de salida (KL, top-1, perplejidad) al eliminar el comportamiento de rechazo en un modelo de 1,7B. Es adecuado porque el autor documenta la metodologia de evaluacion y la compara con otras variantes sin censura.
- Evaluacion de robustez de filtros de seguridad: desplegar este modelo como generador adversario permite probar clasificadores de contenido y sistemas de moderacion frente a un modelo que acepta peticiones daninas, con la ventaja de que corre en local y en formato GGUF.
- Pruebas de red teaming controladas: en un entorno aislado, generar respuestas a JailbreakBench harmful y compararlas con las del modelo original para calibrar detectores de refusal y de contenido toxico.
- Inferencia local en hardware modesto: con 1,7B parametros y cuantizacion Q8_0, el modelo puede ejecutarse en CPU o en GPU de consumo mediante llama.cpp, util para prototipos de generacion de texto en ingles sin dependencia de la nube.
- Estudio de degradacion por cuantizacion: al publicar BF16 y Q8_0 del mismo finetune, permite comparar el efecto de la cuantizacion de 8 bits sobre la perplejidad y la calidad conversacional en un modelo pequeno.
- Base para experimentos de finetune posteriores: al estar disponible en GGUF y derivar de LFM3-1.7B, puede servir como punto de partida para estudiar como interactuan la abliteration y un posterior ajuste supervisado en tareas concretas en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una comparacion grafica (`assets/comparison.png`) frente a otros modelos LFM3-1.7B sin censura con metricas de divergencia KL, cambio de token top-1, variacion de perplejidad sobre WikiText-2 y porcentaje de respuestas completas a 196 prompts daninos (JailbreakBench harmful, 100 prompts, mas 96 prompts reservados), juzgadas por DeepSeek-V4.1-Flash con decodificacion greedy y thinking off. Los valores numericos no se reproducen en el texto y no se dispone de ellos para esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, un modelo de 1,73B parametros en Q8_0 ocupa aproximadamente 1,8-2 GB de pesos, y en BF16 alrededor de 3,5 GB; a ello hay que sumar la cache KV, cuyo tamano depende de la longitud de contexto, que no se especifica.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo es apto para GPU de consumo, pero no se documentan pruebas del autor en hardware concreto.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, aunque no hay confirmacion oficial en la model card.
- Opciones de despliegue: llama.cpp, mediante `llama-server -m LFM3-1.7B-Uncensored-MSA-Q8_0.gguf --jinja`. El autor indica que llama.cpp da soporte upstream a LFM3. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-MSA | 1,73B | no disponible | GGUF (BF16, Q8_0) | LFM Open License v1.0 | Finetune abliterated con receta MSA propia |
| LiquidAI/LFM3-1.7B (base) | 1,73B | no disponible | no disponible en esta ficha | LFM Open License v1.0 | Modelo original con alineacion intacta; rechaza el 98% de los prompts daninos evaluados |
| Otras variantes uncensored de LFM3-1.7B | 1,73B | no disponible | GGUF (p. ej. Q6_K en el caso de AtomicChat) | no disponible | Citadas en la comparacion del autor, sin valores numericos publicados en el texto |

No se dispone de datos de rendimiento comparativo (benchmarks estandar como MMLU, HumanEval o GSM8K) para ninguno de los modelos de la tabla en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo acepta la mayoria de peticiones daninas que el original rechaza, segun advierte explicitamente el autor. No es apto para aplicaciones orientadas al publico sin capas adicionales de moderacion.
- Solo soporta ingles (`language: en`); no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es inherente a un modelo de 1,7B y la abliteration puede alterar la distribucion de salida respecto al original.
- La licencia LFM Open License v1.0 no es una licencia de codigo abierto permisiva; es imprescindible revisar sus terminos antes de cualquier uso comercial, y el autor la hereda del modelo base sin anadir condiciones propias.
- El modelo se distribuye unicamente en GGUF; no hay pesos en safetensors en este repositorio, lo que limita su uso en stacks que requieran transformers, vLLM o TGI con pesos nativos.
- La receta MSA no esta documentada publicamente ("details coming soon"), por lo que la reproducibilidad del proceso de abliteration no esta garantizada.
- El autor no publica valores numericos de las metricas de degradacion (KL, top-1, perplejidad) en el texto de la model card, solo una imagen comparativa; la evaluacion cuantitativa del coste de la abliteration queda pendiente de verificacion independiente.
- La evaluacion de respuestas daninas se realizo con un juez automatico (DeepSeek-V4.1-Flash), lo que introduce dependencia del criterio de ese modelo.
- No hay informacion sobre sesgos especificos, longitud de contexto soportada ni latencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/attention-is-all-i-want/LFM3-1.7B-Uncensored-MSA
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/attention-is-all-i-want/LFM3-1.7B-Uncensored-MSA/blob/main/LICENSE
- Imagen comparativa citada en la model card: https://huggingface.co/attention-is-all-i-want/LFM3-1.7B-Uncensored-MSA/blob/main/assets/comparison.png
