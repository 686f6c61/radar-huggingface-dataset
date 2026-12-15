# esdx10/Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF

## Resumen

Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF es una version cuantizada en formato GGUF del modelo DeepSeek-V4-Flash-0731 de DeepSeek, publicada por el usuario esdx10 a partir del trabajo de huihui.ai y de las cuantizaciones de antirez. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 284.334.567.511 parametros totales segun los metadatos del Hub, cuyo objetivo es ofrecer una variante "abliterated" (sin mecanismos de rechazo) del modelo base para ejecucion local en hardware de consumo y Apple Silicon.

La relevancia de esta ficha radica en dos factores: por un lado, el modelo base pertenece a la familia DeepSeek-V4-Flash, orientada a generacion de texto conversacional con arquitectura MoE; por otro, la version abliterated elimina parcialmente las capas de rechazo mediante tecnicas de abliteration, lo que permite explorar respuestas sin filtros de seguridad. El repositorio ocupa 164,6 GB e incluye cuantizaciones de 2 y 4 bits (IQ2_XXS, Q2_K, Q4_K) con soporte para llama.cpp y ds4.

Es importante senalar que la model card indica explicitamente que se trata de una implementacion "cruda y de prueba de concepto" para eliminar rechazos, y que los modulos de expertos no fueron ablacionados. Ademas, la propia model card advierte de que el modelo no es apto para produccion ni para aplicaciones comerciales de cara al publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; segun tags del repo |
| Parametros totales | 284.334.567.511 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun ejemplo de llama-cli en la model card); 32.768 en ejemplo de ds4 |
| Tipos de cuantizacion | IQ2_XXS, Q2_K, Q4_K (2-bit y 4-bit) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4-Flash-0731, un transformer de tipo Mixture-of-Experts con 284.334.567.511 parametros totales, segun los metadatos del Hub. No se dispone en la informacion proporcionada de datos sobre el numero de parametros activos por token, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF, DPO u otras.

La modificacion principal respecto al modelo base es la abliteration: una tecnica que identifica y elimina direcciones en el espacio de activaciones responsables de los rechazos, sin necesidad de reentrenar el modelo completo. Segun la model card, la implementacion usada es "cruda y de prueba de concepto" y se basa en el repositorio remove-refusals-with-transformers de Sumandora, sin emplear TransformerLens. Un detalle tecnico relevante es que los modulos de expertos no fueron ablacionados, y que la cuantizacion Q4 empleo una intensidad de ablacion mayor que la Q2, lo que reduce la tasa de rechazo en la variante de 4 bits.

Las cuantizaciones GGUF provienen del repositorio antirez/deepseek-v4-gguf, y los ficheros DSpark (pre-ablacion y post-ablacion) se tomaron de unsloth/DeepSeek-V4-Flash-0731-GGUF. El repositorio incluye tambien ficheros dspark y dspark-abliterated para su uso con llama.cpp.

## Capacidades

- Generacion de texto conversacional en formato de chat (pipeline text-generation, tag "conversational").
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base DeepSeek-V4-Flash, aunque no se detallan en la informacion disponible.
- Soporte de contexto largo: los ejemplos de la model card usan ventanas de 262.144 tokens en llama.cpp y de 32.768 tokens en ds4.
- Ejecucion local en Apple Silicon con Metal y en GPU NVIDIA con CUDA (segun los tags y ejemplos de ds4).
- Capacidad de "uncensored": la abliteration reduce la tasa de rechazos, especialmente en la cuantizacion Q4.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar el comportamiento de un LLM con filtros de rechazo reducidos en entornos controlados, comparando las respuestas de la variante abliterated con las del modelo base DeepSeek-V4-Flash-0731.
- Evaluacion de tecnicas de abliteration: al incluir ficheros DSpark pre-ablacion y post-ablacion, sirve para medir el impacto de la ablacion sobre la tasa de rechazo y la calidad de las respuestas.
- Ejecucion local en estaciones de trabajo con Apple Silicon: las cuantizaciones GGUF de 2 y 4 bits permiten probar un MoE de 284.000 millones de parametros en hardware de consumo mediante llama.cpp con Metal.
- Experimentos de generacion de texto sin restricciones en entornos de laboratorio: util para analizar sesgos y comportamientos del modelo cuando se relajan las capas de seguridad.
- Benchmarking de cuantizacion: comparar IQ2_XXS, Q2_K y Q4_K en terminos de perplejidad, velocidad y tasa de rechazo sobre el mismo modelo base.
- Desarrollo de prototipos de agentes conversacionales de contexto largo: los 262.144 tokens de contexto permiten mantener conversaciones extensas en pruebas internas, siempre que se asuma la falta de garantias de seguridad.
- Analisis de robustez frente a prompts maliciosos: util para equipos rojos que necesitan un modelo que no rechace solicitudes para estudiar vectores de ataque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 164,6 GB, por lo que la cuantizacion Q2 (IQ2_XXS/Q2_K) deberia requerir del orden de 70-90 GB y la Q4_K del orden de 150-170 GB, aunque estos valores son estimaciones basadas en el tamano del repo y no datos oficiales.
- GPU recomendadas: no se especifican en la informacion disponible; los ejemplos de ds4 muestran ejecucion en una o varias GPU NVIDIA con CUDA_VISIBLE_DEVICES.
- Cabe en GPU de consumo: no hay confirmacion en la informacion disponible; por el tamano del modelo (284.000 millones de parametros totales) no es esperable que quepa en una RTX 4090 de 24 GB ni en GPUs de consumo similares, salvo con cuantizaciones extremas y offloading.
- Opciones de despliegue: llama.cpp (ejemplo con `llama-cli -m ... -c 262144`) y ds4 (rama ds4f-mxfp4, con soporte single-GPU y multi-GPU). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF | 284.334.567.511 | 262.144 (ejemplo llama.cpp) | MIT | GGUF | Version abliterated, cuantizada por antirez, publicada por esdx10 |
| deepseek-ai/DeepSeek-V4-Flash-0731 | no disponible | no disponible | no disponible | no disponible | Modelo base oficial de DeepSeek |
| antirez/deepseek-v4-gguf | no disponible | no disponible | no disponible | GGUF | Origen de las cuantizaciones GGUF |
| unsloth/DeepSeek-V4-Flash-0731-GGUF | no disponible | no disponible | no disponible | GGUF | Origen de los ficheros DSpark |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que el filtrado de seguridad se ha reducido significativamente, con riesgo de generar contenido sensible, controvertido o inapropiado.
- No es apto para publico general, menores ni aplicaciones que requieran alta seguridad.
- La model card recomienda uso exclusivamente de investigacion, pruebas o entornos controlados, evitando produccion y aplicaciones comerciales de cara al publico.
- Los modulos de expertos no fueron ablacionados, por lo que el comportamiento de la abliteration es parcial.
- La implementacion de abliteration es "cruda y de prueba de concepto", sin TransformerLens.
- La cuantizacion Q2 tiene una tasa de rechazo mayor que la Q4, ya que esta ultima uso una intensidad de ablacion mas fuerte.
- La licencia MIT se aplica al artefacto publicado, pero el modelo base DeepSeek-V4-Flash-0731 tiene su propia licencia que no se detalla en la informacion disponible; conviene verificarla antes de cualquier uso.
- Riesgo de alucinacion: no se documenta, pero es inherente a los LLM y no hay evaluaciones publicadas para esta variante.
- Idiomas soportados: no disponibles.
- El autor declara no asumir responsabilidad por las consecuencias derivadas del uso del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esdx10/Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Cuantizaciones GGUF de origen: https://huggingface.co/antirez/deepseek-v4-gguf
- Ficheros DSpark de origen: https://huggingface.co/unsloth/DeepSeek-V4-Flash-0731-GGUF/tree/main/dspark
- Repositorio de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
- ds4: https://github.com/antirez/ds4/tree/ds4f-mxfp4
- Repositorio huihui-ai (referencia en la model card): https://huggingface.co/huihui-ai/Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF
- DSpark en el repo de huihui-ai: https://huggingface.co/huihui-ai/Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF/tree/main/dspark
- DSpark abliterated: https://huggingface.co/huihui-ai/Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF/tree/main/dspark-abliterated
- X/Twitter de huihui.ai: https://x.com/support_huihui
- Ko-fi de huihui.ai: https://ko-fi.com/huihuiai
