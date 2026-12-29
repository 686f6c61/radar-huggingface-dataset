# mradermacher/Liberation-Muse-Glimmer-1.5-30B-i1-GGUF

## Resumen

Liberation-Muse-Glimmer-1.5-30B-i1-GGUF es un conjunto de cuantizaciones GGUF con calibracion imatrix del modelo TeskesLab/Liberation-Muse-Glimmer-1.5-30B, publicado por mradermacher el 26 de diciembre de 2026. No se trata de un modelo nuevo, sino de una redistribucion cuantizada del modelo base de 30B (27.854.794.240 parametros segun los metadatos del Hub) en 26 niveles de cuantizacion desde i1-IQ1_S (6,6 GB) hasta i1-Q6_K (23,0 GB), incluido el fichero imatrix de 0,1 GB para crear cuantizaciones propias.

El modelo base se presenta en su model card con las etiquetas uncensored, abliteration, multimodal, reasoning, muse-glimmer-1.5 y liberation, lo que indica un modelo conversacional de tipo transformer con capacidades declaradas de razonamiento y vision, y con la capa de rechazo parcialmente eliminada mediante tecnicas de abliteration. Su relevancia practica radica en que permite ejecutar un modelo multimodal y de razonamiento de ~30B en hardware de consumo o en servidores modestos mediante llama.cpp, ya que la version i1-Q4_K_M ocupa 17,0 GB y puede caber en GPUs con 24 GB de VRAM.

Los idiomas declarados son ingles, portugues y chino; la licencia es Apache 2.0; y el repositorio completo ocupa 303,4 GB. El modelo tiene 6.685 descargas en el Hub y 0 likes en la fecha de la consulta. Los ficheros de proyeccion multimodal (mmproj) no se incluyen en este repositorio, sino en el repositorio estatico enlazado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no detallada en la informacion disponible) |
| Parametros totales | 27.854.794.240 (~27,9B; etiquetado como 30B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; mas fichero imatrix |
| Idiomas soportados | Ingles (en), portugues (pt), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna del modelo base: se etiqueta como transformer en el campo generico de transformers del Hub, pero no hay datos sobre numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como decodificacion especulativa o atencion lineal. La model card del repositorio de mradermacher unicamente indica que el modelo es multimodal (visio) y de razonamiento, y que ha sufrido un proceso de abliteration del modelo original, lo que sugiere que la version "Liberation" elimina o reduce las capas de rechazo del modelo fuente Muse-Glimmer 1.5.

No se especifica el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF, DPO o entrenamiento con refuerzo. El autor de la cuantizacion tampoco publica la metodologia de imatrix: solo indica que las cuantizaciones usan pesos ponderados/imatrix (convert_version 2, output_tensor_quantised 1, convert_type hf), lo que implica que los calibradores se generaron con el fichero imatrix incluido en el propio repositorio.

## Capacidades

- Generacion de texto conversacional en ingles, portugues y chino.
- Razonamiento de multiples pasos, segun la etiqueta "reasoning" de la model card.
- Capacidades multimodales (vision): el autor indica que es un "vision model", aunque los ficheros mmproj que necesitan los runners para procesar imagenes estan en el repositorio estatico de cuantizaciones, no en este repositorio i1.
- Comportamiento "uncensored" por abliteration: la model card no documenta politicas de seguridad, y se advierte de que la eliminacion de capas de rechazo puede aumentar la generacion de contenido sensible.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se documenta soporte explicito de tool calling, function calling, uso como agente, modo "thinking" ni capacidades de audio.

## Casos de uso

- Despliegue local en estaciones de trabajo con una unica GPU de 24 GB: usar la cuantizacion i1-Q4_K_M (17,0 GB) con llama.cpp u Ollama permite ejecutar un modelo de ~28B de parametros con vision y razonamiento sin depender de la nube y con datos que no salen del equipo.
- Atencion al cliente automatizada en tres idiomas: el modelo cubre ingles, portugues y chino, lo que lo hace adecuado para soporte multilingue conversacional; conviene validar el comportamiento sin filtros de abliteration antes de ponerlo en produccion.
- Generacion de codigo asistida en portatiles de gama alta: con i1-Q4_K_S (16,2 GB) o i1-IQ4_XS (15,3 GB) puede caber en GPUs consumer de 24 GB y usarse como asistente de programacion offline; no obstante, no se documentan benchmarks de HumanEval ni de soporte de tool calling, por lo que el rendimiento en codigo debe medirse empiricamente.
- Analisis de imagenes en entornos con requisitos de privacidad: al ser un modelo multimodal con cuantizaciones de 16-20 GB y mmproj en el repositorio estatico, permite clasificar documentos escaneados o describir imagenes en local; la calidad de vision a partir de cuantizaciones i1 de 2-3 bits debe validarse antes de usarla.
- Experimentos de investigacion sobre abliteration y alineacion: al ser una version "Liberation" con cuantizaciones de 1 a 6 bits, es util para estudiar como la cuantizacion agresiva afecta a la tasa de rechazo y a la coherencia en modelos sin capas de seguridad.
- Prototipado de agentes conversacionales con un solo servidor A100 o H100: la cuantizacion i1-Q5_K_M (19,9 GB) o i1-Q6_K (23,0 GB) permite servir el modelo con vLLM u Ollama con margen de VRAM para cache KV; la longitud de contexto real debe derivarse de la configuracion del modelo base, no disponible aqui.
- Evaluacion comparativa de cuantizaciones: los 26 niveles publicados (de 6,6 GB a 23,0 GB) permiten medir la degradacion de calidad por tamano en un modelo de ~28B, usando el fichero imatrix de 0,1 GB para reproducir las cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de mradermacher no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y no se aportan datos del modelo base TeskesLab/Liberation-Muse-Glimmer-1.5-30B mas alla de sus etiquetas.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: i1-IQ1_S (6,6 GB) cabe en GPUs de 8 GB; i1-IQ2_M (9,9 GB) en GPUs de 12 GB; i1-Q3_K_M (13,8 GB) y i1-Q4_K_S (16,2 GB) en GPUs de 16-24 GB; i1-Q4_K_M (17,0 GB), i1-Q5_K_M (19,9 GB) e i1-Q6_K (23,0 GB) en GPUs de 24-32 GB. Hay que sumar la cache KV, que depende de la longitud de contexto y no esta documentada.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para las cuantizaciones Q4-Q6; RTX 3090 24 GB, RTX 4080 16 GB o RTX 4070 Ti 16 GB para Q3-Q4; GPUs de 8-12 GB solo para IQ1-IQ2, con perdida de calidad notable.
- Cabe en GPU consumer: si, en RTX 4090/3090 24 GB con i1-Q4_K_M (17,0 GB) y margen para contexto moderado; en GPUs de 16 GB con i1-Q4_K_S (16,2 GB) o inferiores; en GPUs de 12 GB con i1-IQ2_M (9,9 GB).
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF nativo); tambien es posible usarlo con servidores compatibles con GGUF como llama-cpp-python o KoboldCpp. vLLM y TGI no son compatibles de forma nativa con GGUF en la informacion disponible; para vLLM/TGI habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles. La model card no aporta mediciones.
- Nota sobre vision: para procesar imagenes se necesita el fichero mmproj, que no esta en este repositorio sino en el repositorio estatico de mradermacher; llama.cpp y Ollama requieren ese mmproj adicional.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni de arquitectura de modelos comparables de ~30B multimodales con abliteration, y no se pueden elaborar comparaciones numericas fiables. Como referencia estructural, este modelo se distribuye en Apache 2.0 y con 26 cuantizaciones GGUF, pero no se dispone de cifras para contrastarlo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. El modelo se distribuye con la etiqueta "uncensored" y ha sufrido abliteration, lo que puede aumentar la generacion de contenido ofensivo, violento o sensible sin aviso.
- Riesgo de alucinacion: no se documenta; al ser un modelo cuantizado en 1-4 bits (especialmente IQ1 e IQ2), la coherencia y la fidelidad pueden degradarse notablemente respecto al modelo original.
- Limitaciones de contexto o idioma: solo se declaran ingles, portugues y chino; no se indica la longitud de contexto, por lo que no se puede garantizar el rendimiento en conversaciones largas. No se declara soporte de espanol.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribucion, con las obligaciones habituales de atribucion; no obstante, el uso de un modelo "uncensored" en productos orientados al publico puede requerir filtros adicionales de moderacion.
- Caveats para produccion: la model card solo publica cuantizaciones i1 con imatrix, sin pruebas de calidad por nivel; las cuantizaciones i1-IQ1_S y i1-IQ1_M se describen explicitamente como "for the desperate" y "mostly desperate". El repositorio ocupa 303,4 GB, por lo que la descarga completa no es practica; conviene descargar solo el fichero deseado. Los ficheros mmproj para vision no estan en este repositorio. La informacion sobre arquitectura, contexto y entrenamiento es practicamente inexistente, lo que impide hacer afirmaciones rigurosas sobre el comportamiento en tareas especificas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Liberation-Muse-Glimmer-1.5-30B-i1-GGUF
- Modelo base: https://huggingface.co/TeskesLab/Liberation-Muse-Glimmer-1.5-30B
- Cuantizaciones estaticas (incluye ficheros mmproj): https://huggingface.co/mradermacher/Liberation-Muse-Glimmer-1.5-30B-GGUF
- Pagina de descargas y vision general: https://hf.tst.eu/model#Liberation-Muse-Glimmer-1.5-30B-i1-GGUF
- Guia de uso de GGUF de TheBloke (referencia citada por el autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Fichero imatrix (0,1 GB): https://huggingface.co/mradermacher/Liberation-Muse-Glimmer-1.5-30B-i1-GGUF/resolve/main/Liberation-Muse-Glimmer-1.5-30B.imatrix.gguf
