# mradermacher/GotongRoyong-MixtralMoE-7Bx4-v1.0-GGUF

## Resumen

GotongRoyong-MixtralMoE-7Bx4-v1.0 es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por azale-ai, del cual mradermacher ha publicado una coleccion de cuantizaciones GGUF estaticas. El modelo base combina cuatro expertos de aproximadamente 7.000 millones de parametros cada uno, lo que da un total de 24.153.690.112 parametros segun los pesos en safetensors. El nombre "GotongRoyong" remite al concepto indonesio de trabajo cooperativo, lo que sugiere un enfoque en eficiencia computacional mediante la activacion selectiva de expertos.

Esta ficha documenta especificamente el repositorio de cuantizaciones GGUF, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, sin necesidad de GPUs de datacenter. El repositorio ofrece once variantes de cuantizacion entre Q2_K (8,9 GB) y Q8_0 (25,8 GB), lo que cubre un rango amplio de presupuestos de VRAM y RAM.

La relevancia actual del modelo radica en su relacion tamano-calidad: al ser un MoE con aproximadamente 24.000 millones de parametros totales pero con activacion dispersa, puede ofrecer un rendimiento cercano a modelos densos de mayor tamano con un coste de inferencia menor. La licencia y los idiomas soportados no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, con 4 expertos (segun el nombre del modelo) |
| Parametros totales | 24.153.690.112 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (segun la model card del repositorio GGUF) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con cuatro expertos, segun se deduce del sufijo "7Bx4" del nombre. Cada experto tiene aproximadamente 7.000 millones de parametros, y el total de 24.153.690.112 parametros indicado en los safetensors es coherente con esa estructura. La arquitectura subyacente es un transformer con capas de mezcla de expertos, aunque no se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de enrutamiento ni numero de expertos activos por token.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de los datos ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El repositorio GGUF es una conversion estatica del modelo base azale-ai/GotongRoyong-MixtralMoE-7Bx4-v1.0 realizada por mradermacher, sin modificaciones en los pesos mas alla de la cuantizacion.

## Capacidades

- Generacion de texto en ingles: el modelo esta etiquetado con el idioma "en" en la model card, lo que sugiere un enfoque principal en ingles.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de su categoria, aunque no se documentan explicitamente en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma; no se documentan otros idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que el modelo puede desplegarse en infraestructuras de inferencia compatibles con la API de Hugging Face.

## Casos de uso

- Inferencia local en hardware de consumo: las cuantizaciones Q4_K_M (14,7 GB) y Q4_K_S (13,8 GB) permiten ejecutar el modelo en GPUs con 16 GB de VRAM o en configuraciones CPU+GPU con RAM suficiente, lo que facilita prototipado y experimentacion sin costes de nube.
- Generacion de texto en ingles en entornos con recursos limitados: la variante Q2_K (8,9 GB) puede ejecutarse en GPUs de 8-10 GB, adecuada para tareas de generacion de texto donde la calidad extrema no es critica.
- Despliegue en servidores sin GPU dedicada: las cuantizaciones GGUF funcionan con llama.cpp en CPU, lo que permite servir el modelo en maquinas con 32-64 GB de RAM para cargas de trabajo de baja concurrencia.
- Experimentacion con arquitecturas MoE: investigadores pueden estudiar el comportamiento de un MoE de 24.000 millones de parametros en entornos controlados sin necesidad de infraestructura de datacenter.
- Fine-tuning ligero sobre cuantizaciones: aunque las cuantizaciones GGUF no son ideales para entrenamiento, el modelo base en safetensors permite ajuste fino con LoRA en GPUs de 24-48 GB.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once variantes que permiten medir el impacto de la cuantizacion en calidad (perplejidad) y velocidad, util para seleccionar el equilibrio adecuado en produccion.
- Integracion en pipelines de generacion de texto con llama.cpp: la compatibilidad con la libreria transformers y el formato GGUF facilita su uso en herramientas como Ollama, LM Studio o servidores compatibles con la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del archivo GGUF mas overhead de contexto):
  - Q2_K: 8,9 GB (adecuado para GPUs de 10-12 GB)
  - Q3_K_S: 10,5 GB; Q3_K_M: 11,7 GB; Q3_K_L: 12,6 GB
  - IQ4_XS: 13,1 GB; Q4_K_S: 13,8 GB; Q4_K_M: 14,7 GB
  - Q5_K_S: 16,7 GB; Q5_K_M: 17,2 GB
  - Q6_K: 19,9 GB
  - Q8_0: 25,8 GB
- GPUs recomendadas: RTX 4090 (24 GB) para Q6_K o Q8_0 con contexto moderado; RTX 4080/4070 Ti Super (16 GB) para Q4_K_M; RTX 4060 Ti (16 GB) para Q4_K_S; GPUs de 10-12 GB para Q2_K y Q3_K_S.
- Cabe en GPU de consumo: si, en la mayoria de variantes. Q4_K_M y Q4_K_S son las recomendadas por el autor para velocidad y calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (gracias a la etiqueta endpoints_compatible), y la libreria transformers para el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependen en gran medida del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| GotongRoyong-MixtralMoE-7Bx4-v1.0 (GGUF) | 24,15 B | no disponible | no disponible | no disponible | GGUF |
| Mixtral 8x7B (referencia) | 46,7 B | 12,9 B | 32k | Apache 2.0 | safetensors, GGUF |
| Qwen1.5-MoE-A2.7B (referencia) | 14,3 B | 2,7 B | 32k | Apache 2.0 | safetensors, GGUF |

La comparativa con Mixtral 8x7B y Qwen1.5-MoE-A2.7B se incluye como referencia de categoria (MoE de tamano medio), pero no se dispone de datos de rendimiento del modelo GotongRoyong que permitan una comparacion cuantitativa. El modelo de azale-ai se situa en un punto intermedio de parametros totales entre ambos, con un numero de expertos menor (4 frente a 8 en Mixtral) y sin datos publicos de parametros activos.

## Limitaciones y advertencias

- Idiomas: la model card solo declara ingles ("en"), por lo que el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base azale-ai/GotongRoyong-MixtralMoE-7Bx4-v1.0 antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar informacion falsa o inventada, especialmente en tareas de conocimiento factual.
- Sesgos: no se documentan los datos de entrenamiento ni los sesgos conocidos; se recomienda evaluacion especifica antes de uso en produccion.
- Parametros activos desconocidos: al no conocerse el numero de expertos activos por token, no se puede estimar con precision el coste computacional real por inferencia.
- Contexto desconocido: la longitud maxima de contexto no esta documentada, lo que limita la planificacion de cargas con ventanas largas.
- Cuantizaciones de baja calidad: las variantes Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad; para produccion se recomienda Q4_K_M o superior.
- Repositorio de cuantizacion, no modelo original: esta ficha documenta el repositorio GGUF de mradermacher; para informacion completa sobre entrenamiento y capacidades debe consultarse el modelo base de azale-ai.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/GotongRoyong-MixtralMoE-7Bx4-v1.0-GGUF
- Modelo base: https://huggingface.co/azale-ai/GotongRoyong-MixtralMoE-7Bx4-v1.0
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/GotongRoyong-MixtralMoE-7Bx4-v1.0-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#GotongRoyong-MixtralMoE-7Bx4-v1.0-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
