# Andikaasaputraa/viwan-26b-a5b-iq4-nl

## Resumen

Viwan-26b-a5b-iq4-nl es una cuantizacion GGUF en formato IQ4 (probablemente IQ4_XS o IQ4_NL, segun el sufijo "nl") de un modelo de lenguaje de 26.070.385.152 parametros totales, con aproximadamente 5.000 millones de parametros activos segun el sufijo "a5b" del nombre, lo que sugiere una arquitectura de mezcla de expertos (MoE). El modelo ha sido publicado por el usuario Andikaasaputraa en Hugging Face bajo licencia Apache 2.0, con acceso restringido que requiere aceptar condiciones en la plataforma.

El repositorio, de 17,6 GB, esta etiquetado como compatible con endpoints, incluye una matriz de importancia (imatrix) para mejorar la calidad de la cuantizacion y esta orientado a uso conversacional. No se dispone de informacion publica sobre el modelo base original, el desarrollador primario, la composicion del dataset de entrenamiento ni los idiomas soportados, por lo que esta ficha se limita a los datos verificables del repositorio.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de 26B parametros totales con solo ~5B activos en hardware de consumo, gracias a la cuantizacion IQ4 a aproximadamente 4 bits por peso. El sufijo "nl" en el nombre hace referencia al tipo de cuantizacion IQ4_NL (non-linear), una variante de la familia IQ de llama.cpp que aplica una cuantizacion no lineal por bloques para preservar mejor la calidad en modelos con matrices de pesos de distribucion irregular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) inferida del sufijo "a5b"; detalles no disponibles |
| Parametros totales | 26.070.385.152 |
| Parametros activos | ~5.000 millones (inferido del sufijo "a5b") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ4_NL (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. El nombre "viwan-26b-a5b" indica 26.000 millones de parametros totales con aproximadamente 5.000 millones activos por token, patron caracteristico de los transformers con capas MoE dispersas (similar a la familia Qwen3-30B-A3B o Mixtral). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones.

La innovacion tecnica verificable es la cuantizacion IQ4_NL con imatrix. El formato IQ4_NL (non-linear 4-bit) de llama.cpp usa una cuantizacion por bloques con escalas no lineales que reduce el error en pesos con colas pesadas, y la imatrix (importance matrix) calibra dinamicamente la cuantizacion usando activaciones de un corpus de calibracion, lo que tipicamente mejora la perplejidad frente a una cuantizacion Q4_K_M estandar en modelos MoE donde algunos expertos reciben pocas activaciones.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational" del repositorio.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de 26B con ~5B activos, aunque no verificadas en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles; el sufijo "nl" se refiere a la cuantizacion, no al idioma neerlandes.
- Modo thinking, vision o audio: no disponibles.
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").

## Casos de uso

- Despliegue en hardware de consumo: al ser un GGUF IQ4_NL de 17,6 GB, puede ejecutarse en una GPU con 24 GB de VRAM (RTX 3090, RTX 4090) o en CPU con RAM suficiente, lo que permite probar un modelo de 26B parametros totales sin infraestructura de datacenter.
- Chat conversacional local: la etiqueta "conversational" y el formato GGUF lo hacen adecuado para asistentes de escritorio con llama.cpp u Ollama, manteniendo los datos en local.
- Prototipado de agentes con MoE eficiente: los ~5B parametros activos reducen el coste computacional por token frente a un modelo denso de 26B, lo que abarata iteraciones en pipelines de agentes durante desarrollo.
- Servicio de inferencia en endpoints: la etiqueta "endpoints_compatible" permite desplegarlo en infraestructuras compatibles con la API de Hugging Face, util para pruebas A/B de modelos cuantizados frente a versiones en precision completa.
- Evaluacion comparativa de cuantizaciones: al incluir imatrix, sirve como referencia para medir la perdida de calidad de IQ4_NL frente a Q4_K_M o Q5_K_M en un MoE de este tamano.
- Educacion e investigacion: permite estudiar el comportamiento de un MoE de 26B/5B activos en entornos con recursos limitados, sin necesidad de GPUs de 80 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~17,6 GB para el archivo GGUF IQ4_NL completo; con overhead de contexto, se recomienda al menos 20-22 GB de VRAM para offload total en GPU.
- GPU recomendadas: RTX 3090, RTX 4090 (24 GB) para carga completa; A100 40/80 GB o H100 para mayor contexto y throughput.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y RTX 5090; en GPUs de 16 GB requeriria offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que habria que convertir a safetensors o usar variantes especificas.
- Latencia y throughput: no disponibles; dependeran del hardware y del numero de tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| viwan-26b-a5b-iq4-nl | 26,07B | ~5B (inferido) | no disponible | Apache 2.0 | GGUF IQ4_NL |
| Qwen3-30B-A3B | 30,5B | 3,3B | 32K (extensible) | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B | 46,7B | 12,9B | 32K | Apache 2.0 | safetensors, GGUF |
| Gemma 3 27B | 27B | denso | 128K | Gemma license | safetensors, GGUF |

La comparativa con Qwen3-30B-A3B y Mixtral es orientativa por categoria (MoE de tamano medio); no se dispone de datos de rendimiento del modelo viwan para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio tiene acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- No se dispone de informacion sobre el modelo base, el desarrollador original ni el proceso de entrenamiento, lo que impide auditar sesgos, datos o alineacion.
- Riesgo de alucinacion no evaluado; al ser una cuantizacion de 4 bits, la perdida de calidad frente a precision completa es esperable, especialmente en tareas de razonamiento y codigo.
- La cuantizacion IQ4_NL con imatrix puede degradar mas algunos expertos que otros en modelos MoE, con efectos dificiles de predecir sin evaluacion.
- Idiomas soportados no documentados; el sufijo "nl" no indica idioma neerlandes sino cuantizacion non-linear.
- Licencia Apache 2.0 permite uso comercial, pero al no conocerse el modelo base subyacente, conviene verificar que la licencia del original sea compatible.
- Longitud de contexto no documentada; el rendimiento con contextos largos en GGUF puede degradarse por la cuantizacion de las capas de atencion.
- 523 descargas y 0 likes en el momento de la consulta: modelo con muy poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Andikaasaputraa/viwan-26b-a5b-iq4-nl
