# mradermacher/Prompt-Omni-Qwen4-35B-A3B-Uncensored-i1-GGUF

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo Prompt-Omni-Qwen4-35B-A3B-Uncensored, publicada por el usuario mradermacher. Se trata de una conversion a cuantizacion de tipo imatrix (importance matrix) realizada con llama.cpp sobre los pesos originales en formato Hugging Face, pensada para facilitar la inferencia local en hardware de consumo. El modelo base se presenta como una variante "uncensored" (sin alineamiento de rechazo) de una supuesta familia Qwen4 con arquitectura MoE de 35B de parametros totales y aproximadamente 3B activos, segun indica el nombre.

El repositorio tiene un tamano de 25,6 GB y contiene multiples niveles de cuantizacion que van desde IQ1_S hasta Q6_K, pasando por Q2_K, Q3_K, Q4_K, Q5_K e IQ4_XS, entre otros. Los pesos originales en safetensors suman 55.518.065.792 parametros (unos 55,5B), un dato que no coincide con la cifra "35B" del nombre del modelo, lo que sugiere que el identificador comercial del modelo base no refleja el conteo real de parametros o que la denominacion "35B-A3B" corresponde a otra variante.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio no incluye model card descriptiva, no declara licencia, no especifica idiomas y no aporta informacion sobre arquitectura, entrenamiento ni benchmarks. Todo lo que se puede afirmar con rigor procede del nombre del modelo, de los metadatos del repositorio y de la estructura de cuantizaciones publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | 55.518.065.792 (55,5B) segun safetensors del modelo base |
| Parametros activos | No disponible (el nombre indica "A3B", es decir, ~3B activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizado con llama.cpp, imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El nombre del repositorio sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 35B de parametros totales y 3B activos, pero el conteo real de parametros del safetensors (55,5B) contradice esa cifra, por lo que no es posible confirmar ni el tipo de arquitectura ni la distribucion de parametros.

Tampoco hay datos sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de los datos ni si se aplicaron tecnicas de alineamiento como RLHF o DPO. La etiqueta "Uncensored" en el nombre indica que el modelo base ha sido sometido a algun proceso de eliminacion o reduccion de los mecanismos de rechazo, pero no se documenta la metodologia. La unica innovacion tecnica verificable es el uso de cuantizacion con importance matrix (imatrix) por parte del publicador, una tecnica de llama.cpp que pondera la cuantizacion de pesos en funcion de su impacto en la perplejidad, mejorando la calidad respecto a la cuantizacion uniforme en niveles bajos de bits.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Razonamiento y codigo: no confirmado por documentacion; el nombre "Omni" podria sugerir capacidades multimodales, pero no hay evidencia en los metadatos.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Inferencia local en equipos de sobremesa: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo con llama.cpp u Ollama en GPUs de consumo con 16-24 GB de VRAM, aunque el tamano real de 55,5B parametros hace que incluso las cuantizaciones de 4 bits ronden los 30 GB.
- Experimentacion con modelos sin alineamiento: util para investigadores que estudian el comportamiento de modelos "uncensored" y comparan respuestas con la version alineada.
- Despliegue en servidores con multiples GPUs: las cuantizaciones Q6_K e IQ4_XS ofrecen un equilibrio entre calidad y huella de memoria para entornos con A100 o H100.
- Pruebas de robustez y seguridad: permite evaluar la facilidad con la que un modelo sin filtros genera contenido problematico, como parte de auditorias de seguridad.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica 24 niveles distintos, lo que permite medir la degradacion de calidad entre IQ1_S y Q6_K sobre el mismo modelo base.
- Prototipado de asistentes conversacionales: la etiqueta "conversational" y el formato GGUF lo hacen adecuado para integrarse en aplicaciones de chat locales mediante llama.cpp o servidores compatibles con la API de OpenAI.
- Fine-tuning ligero sobre cuantizaciones (si el soporte de la herramienta lo permite): no recomendado en general, ya que el fine-tuning sobre GGUF es limitado y requeriria los pesos originales en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para una cuantizacion Q4_K_M de un modelo de 55,5B parametros, el peso ronda los 30-32 GB; Q6_K supera los 40 GB; IQ1_S puede situarse en torno a 15-18 GB. Estas cifras son estimaciones basadas en el conteo de parametros, no en mediciones del repositorio.
- GPU recomendadas: A100 80 GB o H100 80 GB para cuantizaciones altas (Q5_K_M, Q6_K); RTX 4090 (24 GB) solo para cuantizaciones muy bajas (IQ1_S, IQ2_XXS) o con offloading a RAM.
- GPU de consumo: posible en RTX 3090/4090 con cuantizaciones IQ1/IQ2 y offloading parcial, con degradacion de calidad y velocidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (el repositorio incluye la etiqueta "endpoints_compatible").
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma familia, tamano o tarea con datos verificables.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre arquitectura, entrenamiento, licencia ni idiomas, lo que impide evaluar el modelo con rigor.
- Discrepancia de parametros: el nombre indica 35B pero el safetensors declara 55,5B; es necesario verificar el modelo base antes de usarlo en produccion.
- Modelo "uncensored": la eliminacion de mecanismos de rechazo implica un riesgo elevado de generar contenido danino, ilegal o inapropiado; no apto para aplicaciones de cara al publico sin filtros adicionales.
- Licencia no declarada: no se puede confirmar el uso comercial permitido; usar en produccion sin verificar la licencia del modelo base es un riesgo legal.
- Riesgo de alucinacion: no cuantificado por el autor; al ser una variante sin alineamiento, la fiabilidad factual puede ser menor.
- Cuantizaciones muy bajas (IQ1_S, IQ2_XXS): degradacion significativa de calidad; no recomendadas para tareas que requieran precision.
- Idiomas no declarados: no se puede garantizar un rendimiento adecuado en castellano.
- Repositorio con 0 descargas y 1 like: sin validacion por parte de la comunidad; la fecha de creacion (2026-12-08) es futura respecto a la mayoria de modelos publicados, lo que puede indicar un artefacto de metadata.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Prompt-Omni-Qwen4-35B-A3B-Uncensored-i1-GGUF
- Modelo base referenciado: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
