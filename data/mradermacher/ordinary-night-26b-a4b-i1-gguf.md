# mradermacher/Ordinary-Night-26B-A4B-i1-GGUF

## Resumen

Ordinary-Night-26B-A4B-i1-GGUF es una cuantizacion en formato GGUF del modelo Ordinary-Night-26B-A4B, publicada por el usuario mradermacher en Hugging Face. Se trata de una version cuantizada con imatrix (matriz de importancia) que genera el autor a partir de los pesos originales de Sorihon/Ordinary-Night-26B-A4B. El nombre sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token (sufijo A4B), aunque esta informacion no se confirma en los metadatos disponibles.

La relevancia de esta publicacion es practica: los archivos GGUF permiten ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas derivadas (Ollama, LM Studio, entre otras), algo imposible con los pesos completos en precision original. El repositorio incluye un conjunto amplio de cuantizaciones que abarca desde IQ1_S hasta Q6_K, lo que permite elegir el equilibrio entre calidad y consumo de memoria.

No obstante, la informacion publica es extremadamente limitada: el repositorio no incluye model card descriptiva, no declara licencia, idiomas ni pipeline, y no se han publicado resultados de benchmarks. Esta ficha documenta lo que puede verificarse y marca explicitamente como no disponible todo lo demas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE con ~4B activos, sin confirmar) |
| Parametros totales | 28.444.095 (dato del safetensors del repo; no coincide con el "26B" del nombre, probablemente metadato incompleto o parcial) |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo original Ordinary-Night-26B-A4B. El nombre del repositorio indica una convencion habitual en modelos de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y alrededor de 4.000 millones activos por token, pero no hay documentacion que lo confirme. Tampoco se conocen los datos de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico verificable es el proceso de cuantizacion: mradermacher ha generado las versiones GGUF a partir de los pesos de Sorihon/Ordinary-Night-26B-A4B, empleando cuantizacion ponderada con imatrix (matriz de importancia) y la version 2 del esquema de cuantizacion, segun los metadatos del README. El repositorio ocupa 0,1 GB, un tamano que resulta llamativamente pequeno para un modelo de 26.000 millones de parametros incluso en cuantizaciones agresivas, lo que sugiere que la publicacion puede estar incompleta o que los archivos no se han subido en su totalidad.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de lenguaje, aunque no documentada.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Vision: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

No se ha publicado ninguna evaluacion funcional del modelo en la informacion disponible.

## Casos de uso

Dado que no se documentan capacidades especificas, los casos de uso solo pueden plantearse de forma generica para un modelo de lenguaje cuantizado en GGUF:

- Inferencia local en hardware de consumo: las cuantizaciones Q4_K_M o IQ4_XS permitirian ejecutar el modelo con llama.cpp u Ollama en equipos con GPU de gama alta o incluso solo CPU, segun el tamano real de los pesos.
- Prototipado rapido sin infraestructura cloud: al ser GGUF, se puede desplegar en un portatil o estacion de trabajo para pruebas de generacion de texto sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes, lo que permite medir la degradacion de calidad entre IQ1_S y Q6_K en tareas concretas.
- Integracion en LM Studio o interfaces similares: el formato es compatible con las herramientas de escritorio mas habituales para modelos locales.
- Filtrado y generacion de texto por lotes en entornos con recursos limitados: las cuantizaciones de 2-3 bits permiten procesar volumenes moderados de texto en maquinas modestas.
- Experimentacion academica: util como base para estudiar el efecto de la cuantizacion con imatrix en modelos de gran tamano.

No se recomienda su uso en produccion sin antes validar el comportamiento del modelo, dada la ausencia total de documentacion y benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Para un modelo de ~26B en MoE con ~4B activos, una cuantizacion Q4_K_M requeriria del orden de 15-16 GB si los parametros totales fueran 26B; las versiones IQ2/IQ1 podrian bajar a 7-9 GB. Estas cifras son estimaciones basadas en el nombre del modelo, no en datos publicados.
- GPU recomendadas: no disponible. Por tamano, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) serian candidatas para cuantizaciones de 4 bits; A100/H100 para precisiones mayores.
- Cabe en GPU de consumo: probablemente si en cuantizaciones de 2-4 bits, sin confirmacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (llama-cpp-python). vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables documentados en la informacion proporcionada, y el modelo original (Sorihon/Ordinary-Night-26B-A4B) carece de ficha publica con datos verificables.

## Limitaciones y advertencias

- Ausencia total de model card: no hay descripcion de arquitectura, entrenamiento, licencia ni idiomas.
- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor original antes de cualquier despliegue productivo.
- Inconsistencia en el numero de parametros: el safetensors reporta 28.444.095 parametros, muy lejos de los 26B del nombre, lo que sugiere metadatos incompletos o archivos no subidos correctamente.
- Tamano del repositorio de 0,1 GB: incompatible con un modelo de 26B completo; es probable que los archivos GGUF no esten disponibles o que la publicacion sea parcial.
- Riesgo de alucinacion: desconocido, sin evaluaciones.
- Sesgos: desconocidos, sin documentacion.
- Limitaciones de contexto e idioma: desconocidas.
- Sin benchmarks: imposible comparar su calidad con alternativas.
- Procedencia del modelo base incierta: Sorihon/Ordinary-Night-26B-A4B no esta documentado en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ordinary-Night-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Ordinary-Night-26B-A4B
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub del autor: https://github.com/mradermacher
