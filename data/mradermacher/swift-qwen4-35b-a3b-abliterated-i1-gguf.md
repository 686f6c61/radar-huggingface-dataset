# mradermacher/Swift-Qwen4-35B-A3B-Abliterated-i1-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Abliterated-i1-GGUF es una cuantizacion GGUF del modelo andrewting/Swift-Qwen4-35B-A3B-Abliterated, publicada por el usuario mradermacher, especializado en generar versiones cuantizadas de modelos abiertos para su uso en inferencia local. El nombre sugiere una base de la familia Qwen con arquitectura de mezcla de expertos (MoE) de 35B de parametros totales y 3B activos, sometida a un proceso de "abliteration" (eliminacion o atenuacion de mecanismos de rechazo) y posteriormente cuantizada con el metodo i1 de mradermacher, que emplea calibracion con imatrix.

El repositorio contiene unicamente pesos en formato GGUF, organizados en multiples niveles de cuantizacion (desde IQ1_S hasta Q6_K), lo que lo hace util para despliegue en hardware de consumo mediante llama.cpp y derivados. El dato de parametros reportado en la informacion disponible (56.376.690.560) no coincide con la denominacion 35B-A3B del nombre, por lo que debe tratarse con cautela: probablemente corresponda a otro modelo base o a un error de metadatos.

La relevancia de esta ficha es limitada y debe interpretarse con precaucion: el modelo tiene cero descargas, un solo like, licencia no declarada y una model card practicamente vacia. Se trata de un artefacto de cuantizacion de un modelo derivado, no de un modelo original con documentacion tecnica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer MoE con 35B totales y 3B activos) |
| Parametros totales | 56.376.690.560 segun safetensors del repo; el nombre indica 35B (dato contradictorio) |
| Parametros activos | 3B segun el nombre del modelo (no confirmado en documentacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones weighted/imatrix, convert_type hf, quantize_version 2) |

## Arquitectura y entrenamiento

No se dispone de informacion tecnica sobre la arquitectura del modelo base en la documentacion proporcionada. El nombre "Qwen4-35B-A3B" apunta a un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, pero esta inferencia no esta confirmada por la model card. El sufijo "Abliterated" indica que el modelo base paso por un proceso de abliteration, una tecnica que modifica los pesos en las direcciones de activacion asociadas al rechazo para reducir las negativas del modelo.

El proceso de cuantizacion documentado en la model card es el estandar de mradermacher: conversion desde formato Hugging Face (convert_type: hf), cuantizacion con version 2 del pipeline y uso de calibracion imatrix (weighted/imatrix quants). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base.

## Capacidades

- Generacion de texto conversacional: la unica etiqueta funcional presente es "conversational".
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que el formato GGUF puede servirse mediante APIs compatibles con llama.cpp.
- Razonamiento, codigo y matematicas: no documentado.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentado.
- Capacidades especiales (modo thinking, vision, audio): no documentado.

## Casos de uso

- Inferencia local en hardware de consumo: el modelo puede desplegarse con llama.cpp u Ollama usando las cuantizaciones Q4_K_M o Q5_K_M, que ofrecen un equilibrio razonable entre calidad y uso de memoria en GPUs con 24 GB o menos.
- Experimentacion con modelos "abliterated": util para investigadores que estudian el efecto de la abliteration sobre el comportamiento del modelo y su tasa de rechazo en prompts sensibles.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 24 variantes de cuantizacion, lo que permite medir el impacto de la precision numerica en la calidad de las respuestas sobre un mismo modelo base.
- Prototipado de chatbots conversacionales: con la etiqueta "conversational", puede usarse como base para asistentes de chat en entornos de prueba, siempre que se valide su calidad previamente.
- Servicio mediante endpoints compatibles: al ser GGUF con tag endpoints_compatible, puede integrarse en infraestructuras de inferencia que expongan una API OpenAI-compatible sobre llama.cpp.
- Investigacion sobre sesgos y seguridad: el proceso de abliteration altera los mecanismos de rechazo, por lo que el modelo es un caso de estudio para analizar como cambia la tasa de respuestas daninas tras la modificacion de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un modelo MoE de 35B totales, las cuantizaciones Q4_K_M ocuparian aproximadamente 20-22 GB y las Q2_K en torno a 13-15 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no disponibles. Para cuantizaciones de 4 bits de un modelo de este tamano se requeririan GPUs con 24 GB o mas (RTX 3090, RTX 4090, A100 40 GB, H100).
- Cabe en GPU de consumo: probablemente si, en cuantizaciones bajas (Q2_K, IQ2_M, IQ3_XS) sobre GPUs de 16-24 GB, aunque no hay confirmacion oficial.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF que soporten el tag endpoints_compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Abliterated-i1-GGUF | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | GGUF | Repo Hugging Face, 0 descargas |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | 30B totales / 3B activos | no disponible | no disponible en la informacion | GGUF | Repo Hugging Face |
| andrewting/Swift-Qwen4-35B-A3B-Abliterated | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | safetensors (presumiblemente) | Repo Hugging Face |

La comparativa se limita a modelos de la misma familia de cuantizaciones de mradermacher, ya que no se dispone de datos de rendimiento ni de especificaciones verificables de alternativas externas.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del modelo, lo que impide determinar si el uso comercial esta permitido. Es un riesgo legal relevante para produccion.
- Metadatos contradictorios: el numero de parametros reportado (56.376.690.560) no coincide con la denominacion 35B del nombre, lo que sugiere posibles errores en el repositorio.
- Model card practicamente vacia: no hay informacion sobre contexto, idiomas, datos de entrenamiento ni evaluaciones.
- Abliteration: el proceso elimina o atenua los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado sin las salvaguardas habituales.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks, no puede estimarse su fiabilidad factual.
- Cero descargas y un solo like: no hay evidencia de uso real ni de validacion por parte de la comunidad.
- Cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS): degradan notablemente la calidad y no son recomendables para produccion.
- Sin garantias de soporte: el autor es un cuantizador individual, no el desarrollador original del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-Abliterated-i1-GGUF
- Modelo base referenciado: https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated
- Perfil de mradermacher en Hugging Face: https://huggingface.co/mradermacher
- Repositorio GitHub de mradermacher: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Cuantizacion relacionada de la familia Qwen3: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
