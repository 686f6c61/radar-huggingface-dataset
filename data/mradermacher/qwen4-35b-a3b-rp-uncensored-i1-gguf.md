# mradermacher/Qwen4-35B-A3B-RP-Uncensored-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-RP-Uncensored-i1-GGUF` es un conjunto de cuantizaciones GGUF publicadas por mradermacher a partir del modelo base `master-is-six/Qwen4-35B-A3B-RP-Uncensored`. El nombre sugiere un modelo derivado de la familia Qwen con arquitectura Mixture of Experts (MoE), 35 000 millones de parametros totales y 3 000 millones activos por token, ajustado para roleplay y sin censura. Sin embargo, la informacion disponible es muy limitada y presenta inconsistencias graves que se detallan a continuacion.

El repositorio contiene unicamente los ficheros cuantizados en formato GGUF generados con imatrix (cuantizacion ponderada con matriz de importancia), no los pesos originales en safetensors ni la model card del modelo base. El tamano del repo es de 0,4 GB, lo que resulta incompatible con un modelo de 35 000 millones de parametros (un Q4_K_M de ese tamano rondaria los 20 GB), lo que sugiere que la publicacion esta incompleta o que el modelo real es de dimensiones mucho menores.

La relevancia practica de esta ficha es limitada: no hay descargas ni interacciones, la licencia no esta declarada y el pipeline no esta definido. Se documenta como referencia tecnica de un artefacto de cuantizacion, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE tipo Qwen, sin confirmar) |
| Parametros totales | 35B segun el nombre; 97.310.637 segun el campo safetensors del repo (dato contradictorio) |
| Parametros activos | 3B segun el nombre (A3B), no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small-IQ4_NL), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base. El nombre `Qwen4-35B-A3B` apunta a un transformer con capas MoE de la familia Qwen, con 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token, pero no hay model card, configuracion ni paper que lo confirme. El sufijo `RP-Uncensored` indica un ajuste fino orientado a roleplay y con filtros de seguridad eliminados, presumiblemente mediante fine-tuning supervisado o DPO sobre el modelo base original.

El proceso de cuantizacion documentado en el README es el habitual de mradermacher: conversion a GGUF con `convert_type: hf`, cuantizacion ponderada con matriz de importancia (`weighted/imatrix quants`) y `output_tensor_quantised: 1`. El autor etiqueta el artefacto con `nicoboss`, probablemente en referencia a la herramienta o al pipeline de cuantizacion utilizado. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF.

## Capacidades

- Generacion de texto y roleplay: el ajuste `RP` sugiere conversacion multi-turno orientada a personajes y narrativa.
- Modo sin censura: el ajuste `Uncensored` implica la eliminacion de rechazos ante contenido sensible, con los riesgos asociados.
- Razonamiento y codigo: no confirmado; si el modelo base es Qwen, es probable que conserve capacidades generales, pero no hay evidencia en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Roleplay y narrativa interactiva en local: el modelo, en sus cuantizaciones Q4_K_M o Q5_K_M, podria emplearse con llama.cpp u Ollama para generar dialogos de personaje en entornos de escritorio, siempre que se verifique primero la integridad del artefacto.
- Experimentacion con cuantizaciones imatrix: util para investigadores que quieran comparar la degradacion de calidad entre los distintos niveles i1 publicados (desde IQ1_S hasta Q6_K) sobre un mismo modelo base.
- Prototipado de asistentes conversacionales sin restricciones de contenido: en entornos controlados de investigacion sobre seguridad y alineamiento, para estudiar respuestas de modelos sin filtros.
- Despliegue en hardware de consumo: las variantes Q4_0, Q4_1 e IQ4_XS permitirian, en teoria, ejecutar el modelo en GPUs de 24 GB o en CPU con RAM suficiente, si el tamano real coincide con el nombre.
- Fine-tuning posterior sobre GGUF: no es un caso directo, pero los pesos cuantizados pueden servir de referencia para validar conversiones antes de reentrenar el modelo base.
- Evaluacion de sesgos en modelos sin censura: util para auditar que tipo de contenido genera un modelo RP sin filtros y documentar riesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con fiabilidad. Si el modelo fuera realmente de 35B, un Q4_K_M ocuparia aproximadamente 20-22 GB y un Q8_0 rondaria los 37 GB; sin embargo, el tamano del repo (0,4 GB) contradice estas cifras.
- GPU recomendadas: no disponible. Para un hipotetico 35B MoE con 3B activos, una RTX 4090 (24 GB) podria alojar cuantizaciones Q4, y una A100 80 GB o H100 permitirian Q8_0.
- Cabe en GPU de consumo: no confirmado; dependeria del tamano real de los pesos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mradermacher/Qwen4-35B-A3B-RP-Uncensored-i1-GGUF | 35B (segun nombre) / 97M (segun repo) | no disponible | no disponible | GGUF, 0 descargas |
| Modelo base master-is-six/Qwen4-35B-A3B-RP-Uncensored | 35B (segun nombre) | no disponible | no disponible | no verificado |
| Otras cuantizaciones de la familia Qwen MoE (p. ej. Qwen3-30B-A3B) | 30B totales / 3B activos | 32K-128K segun variante | Apache 2.0 en la mayoria | Amplia |

La comparativa con alternativas consolidadas no es posible con rigor porque faltan datos verificables del modelo base. Cualquier modelo MoE de la familia Qwen con licencia Apache 2.0 y cuantizaciones oficiales seria una alternativa mas fiable para produccion.

## Limitaciones y advertencias

- Inconsistencia de datos critica: el campo de parametros del repo (97 310 637) no cuadra con el nombre (35B), y el tamano del repo (0,4 GB) es incompatible con un modelo de ese tamano. Verificar la integridad antes de cualquier uso.
- Licencia no declarada: no se puede asumir uso comercial permitido; contactar con el autor o consultar el modelo base.
- Modelo sin censura: el ajuste `Uncensored` elimina filtros de seguridad, lo que incrementa el riesgo de generar contenido danino, ilegal o toxico. No apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no evaluado; los modelos RP sin censura suelen priorizar coherencia narrativa sobre veracidad factual.
- Sesgos conocidos: no documentados, pero probables sesgos de genero, raza y cultura heredados del dataset de entrenamiento del modelo base.
- Idiomas: no declarados; el rendimiento fuera del ingles y el chino es incierto.
- Sin benchmarks ni evaluaciones publicas: no hay evidencia de calidad frente a alternativas.
- Cero descargas y cero likes: artefacto sin validacion por la comunidad.
- Fecha de creacion futura (2026-12-06): posible error de metadatos o publicacion programada; tratar con cautela.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-RP-Uncensored-i1-GGUF
- Modelo base referenciado: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Perfil del autor: https://huggingface.co/mradermacher
