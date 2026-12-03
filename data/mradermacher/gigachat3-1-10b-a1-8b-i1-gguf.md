# mradermacher/GigaChat3.1-10B-A1.8B-i1-GGUF

## Resumen

GigaChat3.1-10B-A1.8B-i1-GGUF es una cuantizacion en formato GGUF del modelo GigaChat3.1-10B-A1.8B, publicada por el usuario mradermacher. El modelo base procede del repositorio airparadox/GigaChat3.1-10B-A1.8B, una variante de la familia GigaChat 3.1 de Sber. La nomenclatura del nombre (10B-A1.8B) sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 10.000 millones de parametros totales y 1.800 millones de parametros activos por token, aunque esta informacion no se confirma de forma explicita en la model card disponible.

Este repositorio concreto es un artefacto de cuantizacion, no el modelo original: recoge multiples variantes de cuantizacion generadas con pesos ponderados (imatrix), orientadas a reducir el peso del modelo para su despliegue en hardware con memoria limitada mediante llama.cpp y ecosistemas compatibles. El repositorio tiene un tamano de 0,1 GB y no registra descargas ni likes en el momento de la consulta.

La relevancia de esta ficha es practica: permite a desarrolladores evaluar si las cuantizaciones GGUF del modelo GigaChat 3.1 son adecuadas para su infraestructura. No obstante, la informacion publicada en este repositorio es muy escasa (sin licencia, idiomas ni pipeline declarados), por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre; no confirmada en la model card) |
| Parametros totales | 15.797.785 (dato de safetensors del repo; no coincide con el nombre comercial de 10B) |
| Parametros activos | 1.800 millones (inferido del sufijo A1.8B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

La model card del repositorio no describe la arquitectura del modelo base. Por el nombre del modelo (GigaChat3.1-10B-A1.8B) se infiere una arquitectura transformer con mezcla de expertos (MoE), con unos 10.000 millones de parametros totales y 1.800 millones activos, pero esta inferencia no se confirma en la informacion proporcionada. Tampoco se detallan los datos de entrenamiento, el numero de tokens procesados, la composicion del corpus ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico documentado en este repositorio es el proceso de cuantizacion: se trata de cuantizaciones con pesos ponderados mediante imatrix (marcadas como "weighted/imatrix quants"), generadas a partir del modelo airparadox/GigaChat3.1-10B-A1.8B con la herramienta de conversion de llama.cpp (convert_type: hf). La model card incluye metadatos tecnicos de la conversion (quantize_version 2, output_tensor_quantised 1) y una etiqueta "nicoboss", sin mas explicacion.

## Capacidades

- Generacion de texto: capacidad esperada de un modelo de lenguaje de gran escala, aunque no se detalla en la informacion disponible.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en GPU consumer o incluso en CPU con llama.cpp, reduciendo el requisito de memoria frente al modelo base en safetensors.
- Prototipado rapido en local: usar Ollama o llama.cpp con una cuantizacion Q5_K_M para probar el comportamiento del modelo GigaChat 3.1 sin aprovisionar infraestructura de servidor.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de 20 variantes (desde IQ1_S hasta Q6_K), lo que permite medir la degradacion de calidad frente al ahorro de memoria en un mismo modelo.
- Servicio de inferencia en CPU: las variantes de baja precision (Q2_K, IQ2_M) posibilitan ejecutar el modelo en servidores sin GPU para tareas de baja concurrencia.
- Integracion en pipelines offline: el formato GGUF es compatible con llama-cpp-python, lo que facilita incrustar el modelo en aplicaciones de escritorio o procesos batch.
- Pruebas de concepto multilingues: si el modelo base soporta ruso e ingles (habitual en la familia GigaChat), estas cuantizaciones permiten validar ese soporte antes de adoptar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo MoE de ~10B totales, una cuantizacion Q4_K_M rondaria los 6-7 GB en disco, y las variantes Q2/IQ2 quedarian en torno a 3-4 GB, aunque estas cifras son estimaciones y no datos publicados.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: probablemente si en tarjetas con 8-12 GB de VRAM para cuantizaciones Q4 o inferiores, segun el tamano real del modelo base (no confirmado).
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones comparables de otros modelos de la misma categoria.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base (airparadox/GigaChat3.1-10B-A1.8B) antes de usarlo en produccion.
- El campo de parametros totales de safetensors (15.797.785) no coincide con el nombre comercial del modelo (10B), lo que genera incertidumbre sobre el tamano real y la arquitectura.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan la calidad de forma significativa; no se recomiendan para tareas de razonamiento o codigo.
- No se declaran idiomas soportados; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje, agravado por la falta de documentacion sobre alineacion y entrenamiento.
- El repositorio no registra descargas ni validacion de la comunidad, por lo que la calidad de las cuantizaciones no esta contrastada.
- Al ser un artefacto de cuantizacion de terceros, no hay garantia de soporte ni mantenimiento por parte del autor del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/GigaChat3.1-10B-A1.8B-i1-GGUF
- Modelo base: https://huggingface.co/airparadox/GigaChat3.1-10B-A1.8B
