# mradermacher/Fractured-Light-26B-A4B-Version-A-i1-GGUF

## Resumen

Fractured-Light-26B-A4B-Version-A-i1-GGUF es un repositorio de cuantizaciones en formato GGUF generado por mradermacher a partir del modelo base Fractured-Light-26B-A4B-Version-A, publicado por el usuario Sorihon. El nombre indica un modelo de tipo Mixture of Experts (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones de parametros activos por token, aunque el repositorio no incluye la model card del modelo original ni metadatos tecnicos que lo confirmen.

El repositorio se limita a ofrecer los pesos cuantizados en multiples precisiones (desde IQ1_S hasta Q6_K, pasando por Q2_K, Q3_K, Q4_K, Q5_K e IQ4_XS, entre otras), lo que permite ejecutar el modelo en hardware con memoria limitada mediante llama.cpp y sus derivados. Es relevante ahora porque las cuantizaciones GGUF son el mecanismo habitual para desplegar modelos grandes en GPUs de consumo y en CPU, y este repositorio cubre un rango amplio de niveles de compresion.

La informacion disponible es muy escasa: no se publican datos de arquitectura detallada, entrenamiento, benchmarks ni licencia. El tamano del repositorio (0,1 GB) sugiere que no contiene todos los ficheros de pesos, por lo que conviene verificar la integridad de las descargas antes de usarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre "26B-A4B"; no confirmada en la model card) |
| Parametros totales | ~26.000 millones (segun el nombre); metadatos del Hub: 28.444.095 |
| Parametros activos | ~4.000 millones (segun el nombre "A4B"; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones de tipo weighted/imatrix) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base en los datos disponibles. El nombre del repositorio sugiere una arquitectura Mixture of Experts con unos 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, pero se trata de una inferencia a partir de la nomenclatura y no de un dato confirmado.

Tampoco hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. Las cuantizaciones de este repositorio se han generado con el metodo "i1" de mradermacher, que utiliza informacion de importancia (imatrix) para reducir el error de cuantizacion, segun la etiqueta "weighted/imatrix quants" de la model card.

## Capacidades

- Generacion de texto: capacidad esperada de cualquier modelo de lenguaje, pero no documentada en la informacion disponible.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

No se han documentado capacidades especificas en la model card del repositorio.

## Casos de uso

- Ejecucion local en equipos con GPU de consumo: las cuantizaciones Q4_K_M o Q4_K_S permiten cargar un modelo de ~26B en GPUs con 16-24 GB de VRAM mediante llama.cpp u Ollama, aunque el rendimiento real no se puede estimar sin datos del modelo base.
- Despliegue en CPU y servidores sin GPU: las cuantizaciones de baja precision (Q2_K, IQ2_M, IQ3_M) reducen el peso del modelo a un rango manejable para inferencia en CPU con llama.cpp, a costa de una mayor perdida de calidad.
- Prototipado de aplicaciones de generacion de texto: el formato GGUF y las multiples precisiones permiten ajustar el equilibrio entre calidad y memoria en fases de desarrollo.
- Integracion en pipelines con llama-cpp-python: la biblioteca de Python permite cargar los ficheros GGUF directamente en scripts de generacion de texto o en servicios HTTP.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes de cuantizacion, lo que permite medir el impacto de la precision en la calidad de las respuestas para un mismo modelo base.
- Uso en entornos con memoria restringida: las variantes IQ1_S e IQ1_M permiten cargar modelos de gran tamano en dispositivos con menos de 8 GB de memoria, aunque con degradacion significativa de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion elegida. Para un modelo de ~26B, las cuantizaciones Q4_K_M suelen ocupar del orden de 15-17 GB, las Q6_K alrededor de 21-22 GB y las Q2_K en torno a 10-11 GB. Son estimaciones basadas en el tamano nominal del modelo, no en mediciones del repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, las cuantizaciones Q4_K_M podrian caber en GPUs de 24 GB (RTX 3090, RTX 4090) y las de menor precision en GPUs de 12-16 GB.
- Cabe en GPU de consumo: probablemente si, en funcion de la cuantizacion y de la VRAM disponible; no hay datos confirmados.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python y otros motores compatibles con GGUF. vLLM y TGI no son compatibles con GGUF de forma nativa en todos los casos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni especificaciones detalladas de este modelo que permitan una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta disponible: no se puede confirmar si el uso comercial esta permitido. Conviene consultar el repositorio del modelo base (Sorihon/Fractured-Light-26B-A4B-Version-A) antes de usarlo en produccion.
- El tamano del repositorio (0,1 GB) es muy inferior al esperado para un modelo de ~26B en GGUF, lo que sugiere que faltan ficheros o que el repositorio esta incompleto. Verificar la integridad de las descargas.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS) degradan notablemente la calidad de las respuestas; se recomienda usar Q4_K_M o superior cuando la memoria lo permita.
- El modelo base no tiene documentacion publica en los datos disponibles, por lo que no se puede evaluar su calidad ni su adecuacion para tareas concretas.
- No se han publicado benchmarks ni evaluaciones independientes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Fractured-Light-26B-A4B-Version-A-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Fractured-Light-26B-A4B-Version-A
