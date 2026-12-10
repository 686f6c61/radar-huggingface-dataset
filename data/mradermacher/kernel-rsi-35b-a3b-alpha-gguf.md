# mradermacher/Kernel-RSI-35B-A3B-Alpha-GGUF

## Resumen

Kernel-RSI-35B-A3B-Alpha es un modelo de lenguaje de tipo Mixture of Experts (MoE) con 34.660.610.688 parametros totales, orientado especificamente a la generacion y optimizacion de kernels de codigo y a tareas de agente. Lo desarrolla el colectivo Multilingual-Multimodal-NLP y esta publicado bajo licencia Apache 2.0. La variante que nos ocupa es una cuantizacion GGUF estatica producida por mradermacher, que permite ejecutar el modelo en hardware de consumo y en entornos de inferencia local.

El modelo se presenta como una version "Alpha" con la etiqueta "test-set-trained", lo que sugiere que ha sido entrenado o ajustado sobre conjuntos de prueba especificos de optimizacion de kernels. Esta especializacion lo aleja de los modelos generalistas y lo acerca a un uso como asistente de ingenieria de rendimiento: generacion de codigo de bajo nivel, transformacion de kernels entre lenguajes y frameworks, y razonamiento multi-paso dentro de bucles de agente.

La relevancia actual de esta ficha radica en que combina tres tendencias: arquitecturas MoE eficientes en parametros activos, especializacion vertical en codigo de sistemas y distribucion en formato GGUF para despliegue local. El repositorio GGUF ocupa 219,8 GB e incluye cuantizaciones desde Q2_K hasta Q8_0, ademas de los ficheros mmproj para el componente multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles de capas no disponibles |
| Parametros totales | 34.660.610.688 (34,66 mil millones) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3 mil millones activos, sin confirmacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 219,8 GB |
| Modelo base | Multilingual-Multimodal-NLP/Kernel-RSI-35B-A3B-Alpha |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un modelo MoE con 34,66 mil millones de parametros totales y una nomenclatura "A3B" que, por convencion en la comunidad, indica aproximadamente 3 mil millones de parametros activos por token. No obstante, el dato exacto de parametros activos no esta publicado en la model card. El modelo base es multimodal, como demuestra la presencia de ficheros mmproj (proyeccion multimodal) en el repositorio GGUF, lo que implica un encoder visual o de otro tipo acoplado al decoder de lenguaje.

Los datos de entrenamiento no estan detallados: no se especifica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La etiqueta "test-set-trained" y la especializacion en "kernel-optimization" sugieren un ajuste fino sobre tareas de generacion y optimizacion de kernels, probablemente con datos de benchmarks de rendimiento. No se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo especializado en kernels de computacion de alto rendimiento (GPU/CPU).
- Optimizacion de kernels existentes: reescritura, vectorizacion y ajuste de parametros de bloqueo.
- Razonamiento multi-paso orientado a agentes, con etiquetas think para modos de pensamiento extendido.
- Capacidades multimodales heredadas del modelo base (ficheros mmproj incluidos), aunque no se detalla que modalidades cubre.
- Soporte de conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Idiomas: unicamente ingles segun la model card.
- No se documenta soporte explicito de tool calling o function calling.

## Casos de uso

- Optimizacion de kernels CUDA en produccion: el modelo puede recibir un kernel existente y proponer versiones vectorizadas o con mejor uso de memoria compartida, adecuado por su especializacion declarada en kernel-optimization.
- Migracion de kernels entre frameworks: traduccion de implementaciones entre Triton, CUDA C++ y HIP, aprovechando el entrenamiento sobre tareas de transformacion de codigo de sistemas.
- Agente de ingenieria de rendimiento: integrado en un bucle de agente que compila, mide y reescribe kernels iterativamente, gracias a su capacidad de razonamiento multi-paso y etiquetas think.
- Asistente de revision de codigo de bajo nivel: deteccion de cuellos de botella en bucles internos y sugerencias de optimizacion, con contexto suficiente para fragmentos de kernel tipicos.
- Generacion de tests de rendimiento: produccion de microbenchmarks y casos de prueba para validar kernels optimizados, alineado con la etiqueta test-set-trained.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M (21,3 GB) y Q5_K_M (24,8 GB), puede ejecutarse en GPUs de consumo de 24 GB o en configuraciones CPU+GPU con llama.cpp.
- Prototipado de operadores personalizados: generacion rapida de implementaciones de referencia antes de optimizar a mano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~13 GB, Q3_K_M ~16,9 GB, Q4_K_S ~20 GB, Q4_K_M ~21,3 GB, Q5_K_M ~24,8 GB, Q6_K ~28,6 GB, Q8_0 ~37 GB, mas 0,7-1,0 GB del proyector multimodal.
- GPU recomendadas: A100 40/80 GB o H100 para Q6_K/Q8_0 con contexto largo; RTX 4090 (24 GB) para Q4_K_M o Q5_K_S; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o Q5_K_S; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente.
- Latencia y throughput: no disponibles; al ser MoE con ~3B activos (segun nomenclatura), se espera un throughput superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kernel-RSI-35B-A3B-Alpha (este) | 34,66B totales, ~3B activos (no confirmado) | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en kernels y agentes |
| Qwen2.5-Coder-32B | 32,5B densos | 128K (tipico) | Apache 2.0 | safetensors, GGUF | Generalista de codigo, sin especializacion en kernels |
| DeepSeek-Coder-V2-Lite | 15,7B totales, 2,4B activos | 128K | DeepSeek License | safetensors, GGUF | MoE de codigo, licencia mas restrictiva |
| CodeLlama-34B | 34B densos | 16K | Llama 2 License | safetensors, GGUF | Codigo general, sin capacidades de agente |

La comparacion es orientativa: no hay benchmarks publicados del modelo analizado que permitan una confrontacion cuantitativa.

## Limitaciones y advertencias

- Entrenado unicamente en ingles; el rendimiento en castellano no esta garantizado.
- La etiqueta "test-set-trained" indica posible contaminacion con conjuntos de prueba, lo que puede inflar resultados en benchmarks de kernels y reducir la generalizacion.
- Version Alpha: calidad y estabilidad no validadas en produccion.
- Riesgo de alucinacion en codigo de bajo nivel: kernels sintacticamente correctos pero semanticamente erroneos o no compilables.
- No se documenta soporte de tool calling, lo que limita su uso en pipelines de agente que dependan de function calling estandar.
- Contexto maximo no publicado; planificar con margen reducido hasta confirmarlo.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia de los datos de entrenamiento no esta documentada, con el riesgo legal que ello implica.
- El repositorio GGUF ocupa 219,8 GB; descargar solo la cuantizacion necesaria.
- Sin descargas ni likes en el momento de la ficha: ecosistema de validacion practicamente inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kernel-RSI-35B-A3B-Alpha-GGUF
- Modelo base: https://huggingface.co/Multilingual-Multimodal-NLP/Kernel-RSI-35B-A3B-Alpha
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Kernel-RSI-35B-A3B-Alpha-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
