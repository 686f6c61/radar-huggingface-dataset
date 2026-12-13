# mradermacher/Swift-Qwen4-35B-A3B-i1-GGUF

## Resumen

Swift-Qwen4-35B-A3B-i1-GGUF es un conjunto de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Swift-Qwen4-35B-A3B, publicado por el usuario ukisai en Hugging Face. Se trata, por tanto, de un artefacto de distribucion y no de un modelo entrenado desde cero: el repositorio contiene unicamente pesos cuantizados en formato GGUF con distintos niveles de compresion, pensados para su uso con llama.cpp y derivados (Ollama, LM Studio, etc.).

El nombre del modelo sugiere una arquitectura tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, presumiblemente derivada de la familia Qwen. Sin embargo, esta informacion no aparece confirmada en la model card disponible: la unica documentacion publicada consiste en metadatos del proceso de cuantizacion (version del cuantizador, tipos de cuantizacion generados y el enlace al modelo original).

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio no incluye pipeline declarado, licencia, idiomas ni resultados de evaluacion, y el dato de parametros reportado por la API de Hugging Face (99.759.009) no es coherente con el nombre del modelo (35B-A3B), lo que apunta a un problema de metadatos o a que el campo refleja otra magnitud. Cualquier uso en produccion deberia partir de la verificacion directa del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | 35B segun el nombre del modelo; la API de Hugging Face reporta 99.759.009 (dato no coherente, ver advertencias) |
| Parametros activos | ~3B segun el nombre del modelo (A3B); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL (small), Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix/weighted) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura del modelo base. El identificador "35B-A3B" es la convencion habitual para describir un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token, pero no se confirma en la documentacion disponible. Tampoco se detallan la composicion del dataset de entrenamiento, el numero de tokens procesados ni si hubo fases de RLHF, DPO o ajuste por preferencias.

Lo unico documentado es el proceso de cuantizacion: el autor indica que se trata de cuantizaciones "weighted/imatrix" (i1), es decir, generadas con una matriz de importancia calculada sobre un corpus de calibracion, lo que en la practica mejora la calidad de los niveles de compresion bajos (IQ2, IQ3) frente a las cuantizaciones estandar. La model card incluye metadatos del cuantizador (quantize_version 2, output_tensor_quantised 1, convert_type hf) y la lista completa de niveles generados, desde IQ1_S hasta Q6_K.

## Capacidades

- Generacion de texto: capacidad esperada de cualquier LLM de la familia Qwen, no verificada en la documentacion.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia local via llama.cpp: capacidad confirmada por el formato GGUF y los niveles de cuantizacion publicados.

## Casos de uso

- Despliegue en hardware de consumo: las cuantizaciones Q2_K a Q4_K_M permiten ejecutar un modelo de 35B teoricos en equipos con 16-24 GB de VRAM o RAM unificada, usando llama.cpp u Ollama, siempre que se valide primero el modelo base.
- Prototipado rapido en local: los niveles IQ2/IQ3 reducen el peso del modelo lo suficiente para pruebas en portatiles, a costa de una perdida de calidad que debe medirse con evaluaciones propias.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece una escalera completa de niveles (de IQ1_S a Q6_K), util para estudiar la degradacion de calidad frente al modelo original en tareas concretas.
- Investigacion sobre tecnicas imatrix: permite reproducir experimentos sobre el impacto de las matrices de importancia en cuantizaciones de baja precision.
- Integracion en pipelines con llama.cpp: al ser GGUF, se puede servir con llama-server o incrustar en aplicaciones C/C++ sin dependencias de Python.
- Uso educativo: sirve como ejemplo practico de artefacto de cuantizacion derivado y de como se documentan (o no) los modelos en el ecosistema open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable, ya que el tamano real del modelo base no esta confirmado. Para un hipotetico MoE de 35B, las cuantizaciones Q4_K_M rondarian los 20-22 GB y las Q2_K los 12-13 GB, pero son estimaciones no verificadas.
- GPU recomendadas: no disponible. Para un modelo de ese orden, serian razonables A100 40/80 GB, H100 o RTX 4090 (24 GB) en cuantizaciones medias.
- GPU de consumo: probablemente viable en RTX 4090, 3090 o 4080 con cuantizaciones Q4 o inferiores, sujeto a verificacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF. vLLM y TGI no son opciones directas para este formato sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre el modelo base ni sobre alternativas comparables verificables (parametros, contexto, rendimiento, licencia) en la documentacion proporcionada.

## Limitaciones y advertencias

- Incoherencia de metadatos: la API de Hugging Face reporta 99.759.009 parametros, mientras que el nombre del modelo indica 35B-A3B. Cualquiera de los dos datos puede ser erroneo; conviene verificar el modelo original antes de cualquier uso.
- Licencia no declarada: sin licencia explicita no se puede asumir permiso para uso comercial. Es imprescindible consultar la licencia del modelo base (ukisai/Swift-Qwen4-35B-A3B).
- Sin pipeline ni idiomas declarados: no hay garantia documentada sobre tareas soportadas ni cobertura linguistica.
- Riesgo de alucinacion: inherente a los LLM y no cuantificado para este modelo; las cuantizaciones de baja precision (IQ1, IQ2) pueden incrementar la degradacion de calidad.
- Perdida por cuantizacion: los niveles por debajo de Q4 introducen errores medibles; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de validacion por la comunidad.
- Fecha de creacion futura (2026-12-12) en los metadatos, lo que sugiere posibles anomalias en el registro del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
