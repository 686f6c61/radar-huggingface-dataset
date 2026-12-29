# guicybercode/Qwen4-35BPTBR

## Resumen
Qwen4-35BPTBR es un adaptador LoRA (formato PEFT) publicado por el usuario guicybercode sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales, aproximadamente 3.000 millones activos por token, atencion hibrida (lineal y completa), embeddings n-gram PLE y una ventana de contexto nativa de 1M de tokens. El adaptador se ha entrenado para que el modelo responda siempre en portugues de Brasil, incluido el razonamiento interno, salvo peticiones explicitas de otro idioma.

El problema que resuelve es de control de idioma: el modelo base tiende a mezclar idiomas o a filtrar caracteres CJK cuando la pregunta llega en otros alfabetos, y este adaptador lo fija a PT-BR mediante datos de entrenamiento y un prompt de sistema. Su relevancia es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se publico el 27 de diciembre de 2026.

Es un adaptador ligero, no un modelo completo: el repositorio ocupa 0,1 GB, contiene `adapter_config.json`, `adapter_model.safetensors`, `cotw_lora_bf16.safetensors` y `system_prompt.md`, y no redistribuye los pesos del modelo base, que deben cargarse desde el repositorio oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer con atencion hibrida (lineal y completa), embeddings n-gram PLE y MTP |
| Parametros totales | 35.000 millones en el modelo base; adaptador con 19,17 millones de parametros entrenables |
| Parametros activos | aproximadamente 3.000 millones por token (modelo base) |
| Longitud de contexto | 1M tokens (nativa del modelo base) |
| Tipos de cuantizacion | LoRA en bf16 (adaptador); especialistas roteados congelados en NF4 4-bit durante el entrenamiento; PLE precomputada a partir de la tabla Q4 oficial |
| Idiomas soportados | portugues de Brasil como idioma de respuesta forzado; el modelo base acepta otros idiomas de entrada (ingles, espanol, frances, aleman, italiano, japones, chino, coreano, ruso, arabe, hindi, tailandes, vietnamita, hebreo, griego y otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors (`adapter_model.safetensors`) y LoRA para el runtime COTW MLX (`cotw_lora_bf16.safetensors`) |

## Arquitectura y entrenamiento
El adaptador se aplico sobre Qwen/Qwen4-35B-A3B, un modelo MoE disperso con atencion hibrida (combinacion de atencion lineal y completa), embeddings n-gram PLE, torre de vision, MTP y niveles de esfuerzo de razonamiento `off`, `low`, `high` y `xhigh`. El LoRA tiene rango 16, alfa 32 y dropout 0,05, y se aplico sobre 250 modulos lineales del modelo de lenguaje en las capas 0 a 39 (atencion lineal, atencion completa y shared expert). Los especialistas roteados permanecieron congelados en NF4 4-bit, la PLE se precomputo con el motor COTW a partir de la tabla Q4 oficial y quedaron congelados la torre de vision, el MTP y `lm_head`.

El entrenamiento se realizo con QLoRA en dos GPU Tesla T4 de 16 GB (Kaggle). La optimizacion uso AdamW con tasa de aprendizaje 1e-4, esquema coseno con 20 pasos de warmup, 1 epoca (544 pasos) y un batch efectivo de 8 ejemplos. Los datos proceden del pipeline de Qwen3.5-4BPTBR, reescritos para la identidad y el protocolo de chat de Qwen4, e incluyen bloques de bloqueo de idioma, identidad, seguridad agentica, matematicas, JSON, herramientas e instrucciones verificables. No se documenta el volumen total de tokens de entrenamiento.

## Capacidades
- Generacion de texto conversacional en portugues de Brasil, incluso cuando la pregunta o el historial estan en otro idioma.
- Razonamiento con niveles de esfuerzo configurables (`off`, `low`, `high`, `xhigh`) y razonamiento interno mantenido en PT-BR.
- Supresion de caracteres CJK (hanzi, kanji, hiragana, katakana, hangul) en la respuesta aunque la pregunta este en esos alfabetos.
- Identidad propia: el modelo se identifica como Qwen4-35BPTBR, version de Qwen4-35B-A3B ajustada para portugues de Brasil.
- Tool calling y function calling heredados del modelo base.
- Capacidades agenticas y de razonamiento multi-paso, con un bloque de seguridad agentica en el entrenamiento.
- Vision heredada del modelo base (la torre de vision no se entreno en el adaptador).
- Formato JSON y generacion de matematicas dentro de los datos de ajuste.

## Casos de uso
- Atencion al cliente en portugues de Brasil: el modelo mantiene respuestas en PT-BR en conversaciones multi-turno de hasta 1M tokens de contexto, incluso si el cliente escribe en ingles o espanol, gracias al bloqueo de idioma aplicado en el adaptador.
- Asistentes locales en Mac Apple Silicon: el archivo `cotw_lora_bf16.safetensors` se carga en el runtime COTW MLX con 24 GB de memoria y sirve una API compatible con OpenAI en `http://127.0.0.1:8080/v1`, adecuado para entornos de desarrollo sin GPU NVIDIA.
- Despliegue en servidor con vLLM o Transformers: el formato PEFT permite cargar el adaptador sobre el modelo base en `bf16` y atender peticiones concurrentes con contexto largo.
- Normalizacion linguistica de contenidos: si se ingieren preguntas o documentos en otros alfabetos (chino, japones, coreano) y se necesita una salida uniforme en PT-BR, el adaptador evita la fuga de caracteres CJK.
- Generacion de respuestas estructuradas: con salida JSON y tool calling heredados del base, el modelo sirve para pipelines que necesitan extraer campos o invocar funciones con etiquetas en portugues.
- Agentes multi-paso en dominio brasileiro: el entrenamiento incluye un bloque de seguridad agentica, de modo que el modelo puede encadenar llamadas a herramientas manteniendo el idioma y la identidad en cada paso.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Inferencia con el adaptador PEFT en bf16: el modelo base ocupa aproximadamente 113 GB en bf16, segun la propia model card, por lo que se necesita una A100 80 GB con offload o una H200.
- Fusion del adaptador (`merge_and_unload`): requiere GPU con memoria suficiente para los 113 GB en bf16, por ejemplo A100 80 GB con offload o H200.
- Ejecucion local en Apple Silicon: el runtime COTW MLX con `cotw_lora_bf16.safetensors` esta previsto para Macs con 24 GB de memoria unificada.
- Entrenamiento: se realizo con QLoRA en 2 GPU Tesla T4 de 16 GB (Kaggle), lo que indica que el ajuste es viable en hardware modesto con especialistas en NF4 4-bit.
- Opciones de despliegue: Transformers + PEFT, vLLM (mencionado como compatible en la model card) y el runtime COTW MLX con servidor compatible con OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de otros adaptadores comparables en la informacion proporcionada. Se comparan unicamente caracteristicas declaradas frente al modelo base y frente al adaptador hermano del mismo autor.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Publicacion |
|---|---|---|---|---|---|
| Qwen4-35BPTBR (este) | 19,17 M entrenables sobre 35B MoE (3B activos) | 1M | PT-BR forzado, entrada multilingue | Apache 2.0 | Adaptador PEFT y COTW MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | 1M | Multilingue nativo | Apache 2.0 | Pesos completos |
| Qwen3.5-4BPTBR (mismo autor) | no disponible (4B segun el nombre) | no disponible | PT-BR | no disponible en la informacion | Modelo completo ajustado |

## Limitaciones y advertencias
- Repositorio practicamente sin uso: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa publicada.
- No se redistribuyen los pesos del modelo base; hay que descargarlos de Qwen/Qwen4-35B-A3B y aplicar el adaptador, lo que anade un paso de integracion.
- El adaptador no entrena la torre de vision, el MTP ni `lm_head`: las capacidades visuales dependen enteramente del base y no han sido adaptadas al portugues.
- El bloqueo de idioma puede penalizar casos donde el usuario necesita salida en otro idioma sin pedirlo de forma explicita.
- Riesgo de alucinacion inherente al modelo base; no hay evaluaciones publicadas que midan el impacto del ajuste.
- La licencia Apache 2.0 se hereda del base, pero el autor no documenta condiciones adicionales para uso comercial del adaptador.
- Requisitos de memoria muy altos en bf16 (113 GB), lo que limita el despliegue fuera de hardware de centro de datos o Macs con 24 GB mediante COTW MLX.
- El entrenamiento se hizo con 2 GPU T4 y una sola epoca (544 pasos), con 19,17 millones de parametros entrenables, lo que sugiere un ajuste de estilo e idioma mas que una mejora de capacidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/guicybercode/Qwen4-35BPTBR
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Licencia del adaptador: https://huggingface.co/guicybercode/Qwen4-35BPTBR/blob/main/LICENSE
- Adaptador hermano: https://huggingface.co/guicybercode/Qwen3.5-4BPTBR
