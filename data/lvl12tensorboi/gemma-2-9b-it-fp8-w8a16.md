# lvl12tensorboi/gemma-2-9b-it-FP8-W8A16

## Resumen

`lvl12tensorboi/gemma-2-9b-it-FP8-W8A16` es una cuantizacion FP8 del modelo `google/gemma-2-9b-it`, publicada por el usuario lvl12tensorboi. No se trata de un modelo nuevo sino de una copia comprimida del Gemma 2 de 9B de Google, en la que unicamente se han comprimido los pesos a FP8 mientras que las activaciones permanecen en BF16 (esquema W8A16). El objetivo declarado por el autor es servir como pieza de un estudio sobre como la cuantizacion afecta a la conformidad del modelo, es decir, a la frecuencia con la que el modelo abandona su propia respuesta cuando otros interlocutores discrepan.

El modelo base, Gemma 2 9B IT, es un transformer decoder-only de 9.240 millones de parametros con 8.192 tokens de contexto nativo, entrenado por Google DeepMind y afinado para instrucciones. Esta version FP8 conserva la arquitectura, el tokenizador y el comportamiento del original, pero reduce el tamano de los pesos a la mitad aproximadamente, lo que facilita el despliegue en GPUs con menos memoria.

La relevancia de esta ficha es limitada como modelo de produccion: es una publicacion de investigacion con cero descargas y cero likes en el momento de la consulta, el repositorio figura con 0,0 GB y no incluye datos de benchmarks propios. Debe tratarse como un artefacto experimental para estudiar efectos de cuantizacion, no como un modelo recomendado para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), cuantizado con compressed-tensors |
| Parametros totales | 9.240 millones (heredados de google/gemma-2-9b-it) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredada del modelo base) |
| Tipos de cuantizacion | FP8 en pesos (W8A16), activaciones en BF16; redondeo al mas cercano; una escala por fila de pesos |
| Idiomas soportados | no disponible en la model card; el modelo base soporta principalmente ingles y otros idiomas europeos |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | safetensors con metadatos compressed-tensors (repo de 0,0 GB reportado) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 2 9B IT: un transformer decoder-only con atencion por ventanas alternada y atencion global, normalizacion RMSNorm y activacion GeGLU, entrenado por Google DeepMind. Esta version no reentrena ni afina el modelo: solo aplica cuantizacion post-entrenamiento (PTQ) sobre los pesos. El metodo es redondeo al mas cercano (round to nearest), sin texto de calibracion, con una escala por fila de pesos. La capa `lm_head` se deja a tamano completo. La herramienta empleada es `llm-compressor` 0.15.0 y la receta exacta esta en `recipe.yaml` del repositorio.

No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni procesos de RLHF o DPO en la informacion proporcionada; esos datos corresponden al modelo base de Google y no se reproducen aqui. La innovacion tecnica de esta publicacion es exclusivamente la receta de cuantizacion W8A16 con compressed-tensors, pensada para su uso con vLLM.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas de Gemma 2 9B IT.
- Razonamiento y respuesta a instrucciones en ingles principalmente.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card; depende de las capacidades del modelo base y del runtime.
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta publicacion.
- Capacidades multilingues: no documentadas; el modelo base tiene cobertura limitada fuera del ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Estudio de conformidad bajo cuantizacion: el caso de uso declarado por el autor; permite comparar como varia la tasa de abandono de la respuesta propia ante presion social entre distintas precisiones (FP8, otras copias del set).
- Investigacion sobre degradacion por cuantizacion: util para medir la perdida de calidad al pasar de BF16 a FP8 en tareas de instrucciones, comparando contra el modelo base.
- Despliegue experimental en vLLM: el autor documenta `vllm serve lvl12tensorboi/gemma-2-9b-it-FP8-W8A16` como via de uso, adecuado para entornos de laboratorio con GPUs de memoria limitada.
- Prototipado de chatbots de bajo coste: la reduccion de pesos a FP8 permite probar un 9B en GPUs con menos VRAM que las necesarias para BF16, aunque sin garantias de calidad equivalentes.
- Evaluacion de pipelines de cuantizacion con compressed-tensors: sirve como ejemplo reproducible de receta W8A16 con `llm-compressor` para ingenieros que disenen sus propias cuantizaciones.
- Docencia y experimentacion academica: por su naturaleza de artefacto de investigacion, encaja en practicas sobre efectos de la precision numerica en modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, ni comparaciones con el modelo base en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB para los pesos en FP8, mas overhead de activaciones BF16 y cache KV; en la practica, alrededor de 12-16 GB para contexto moderado.
- GPU recomendadas: NVIDIA L4, L40S, A100, H100 y GPUs con soporte de FP8 nativo o emulado; el runtime documentado es vLLM.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, RTX 5080), siempre que el runtime soporte compressed-tensors FP8.
- Opciones de despliegue: vLLM (documentado por el autor); llama.cpp, Ollama y TGI no estan documentados para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lvl12tensorboi/gemma-2-9b-it-FP8-W8A16 | 9,24B | 8.192 | FP8 W8A16 | Gemma Terms | Hugging Face (0 descargas) |
| google/gemma-2-9b-it | 9,24B | 8.192 | BF16 | Gemma Terms | Hugging Face (oficial) |
| Otras cuantizaciones de Gemma 2 9B (GPTQ, AWQ, GGUF) | 9,24B | 8.192 | 4-8 bits | Gemma Terms | Hugging Face, amplia disponibilidad |

No se dispone de datos de rendimiento comparativo para esta cuantizacion concreta; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni validacion por la comunidad.
- El repositorio figura con 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o que el tamano reportado es incorrecto; verificar antes de descargar.
- La cuantizacion FP8 sin calibracion (round to nearest) puede degradar la calidad respecto al modelo base en tareas sensibles; no hay evaluacion publicada que lo cuantifique.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Idiomas soportados no documentados; el modelo base esta orientado principalmente al ingles.
- Licencia Gemma Terms of Use: restricciones de uso comercial y obligacion de cumplir la Gemma Prohibited Use Policy; no es una licencia permisiva tipo Apache 2.0.
- Formato dependiente de compressed-tensors y vLLM; no hay garantia de compatibilidad con otros runtimes.
- Publicacion de investigacion sin mantenimiento declarado; no recomendada para produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lvl12tensorboi/gemma-2-9b-it-FP8-W8A16
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Coleccion del estudio "Conformity under quantization": https://huggingface.co/collections/lvl12tensorboi/conformity-under-quantization-6b1d0fc96855ccb4f70abeca
- Herramienta llm-compressor: https://github.com/vllm-project/llm-compressor
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
