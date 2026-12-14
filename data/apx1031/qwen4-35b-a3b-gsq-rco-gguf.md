# APX1031/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) disperso de 35.000 millones de parametros, de los cuales 3.000 millones se activan por token, desarrollado por el equipo Qwen (Alibaba). Incorpora una ventana de contexto de 1 millon de tokens, 40 capas con atencion hibrida (30 de atencion lineal Gated DeltaNet y 10 de Qwen Sparse Attention en patron 3:1) y 256 expertos enrutados por capa (8 activos por token) mas un experto compartido. Ademas incluye una tabla de embeddings n-gram de 20.000 millones de parametros, lo que lo situa en la categoria de modelos multimodales de tipo image-text-to-text.

El repositorio que nos ocupa, APX1031/Qwen4-35B-A3B-GSQ-RCO-GGUF, no contiene el modelo original sino cuatro cuantizaciones GGUF no uniformes del mismo, producidas por el Deep Algorithms and Systems Lab (DASLab) del Institute of Science and Technology Austria mediante los metodos GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization). En lugar de aplicar un unico tipo de cuantizacion a todos los tensores, cada tensor recibe un tipo distinto asignado por una busqueda basada en gradientes que reparte la precision segun la sensibilidad por tensor bajo una restriccion de tamano total.

El resultado son cuatro builds entre 2,75 y 3,50 bits por peso (bpw) que ocupan entre 11,88 GB y 15,11 GB en GPU, lo que permite ejecutar un modelo MoE de 35B con contexto de 1M tokens en hardware de consumo. Es relevante ahora porque demuestra que la cuantizacion escalar de precision mixta puede cerrar buena parte de la brecha entre cuantizacion escalar y vectorial en regimenes de 2 a 3 bits, manteniendo el formato GGUF estandar y por tanto la compatibilidad con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atencion hibrida: 30 capas de atencion lineal Gated DeltaNet + 10 capas de Qwen Sparse Attention (patron 3:1); 40 capas; 256 expertos enrutados por capa (8 activos) + 1 experto compartido; tabla de embeddings n-gram de 20B |
| Parametros totales | 35B (34,5B medidos para el bit-width, excluyendo embedding de tokens, tabla n-gram y capa MTP); metadatos del Hub: 20.480.458.752 |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | GGUF no uniforme con tipos por tensor: IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); embedding de tokens en BF16; tabla n-gram en BF16 o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos ficheros por build; tabla n-gram en fichero separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE disperso con 40 capas que alterna dos mecanismos de atencion: 30 capas usan Gated DeltaNet, una atencion lineal con estado recurrente, y 10 capas usan Qwen Sparse Attention, en un patron repetido de tres capas lineales seguidas de una dispersa. Cada capa contiene 256 expertos enrutados, de los cuales 8 se activan por token, mas un experto compartido. La ventana de contexto alcanza 1M tokens. Los expertos enrutados concentran 32,2B de los 34,5B de pesos sobre los que se mide el bit-width, por lo que dominan tambien el presupuesto de tamano de la cuantizacion. El modelo incorpora ademas una tabla de embeddings n-gram de 20B parametros y una capa MTP (multi-token prediction).

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO): no disponible. Lo que si se documenta en detalle es el proceso de cuantizacion. GSQ es una cuantizacion escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion Gumbel-Softmax, cerrando buena parte de la brecha entre cuantizacion escalar y vectorial a 2-3 bits. RCO asigna uno de K tipos de cuantizacion a cada uno de N tensores bajo un presupuesto total de tamano, reformulando la restriccion como una variedad riemanniana suave en espacio logit que permite optimizar directamente sobre la perdida de tarea con cumplimiento exacto del presupuesto y sin hiperparametros especificos de la restriccion. La busqueda asigna el tipo por capa (no por experto, algo que GGUF no puede expresar), por separado para las proyecciones gate y up y para la proyeccion down.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) segun los benchmarks reportados sobre AIME25 y GPQA-Diamond.
- Generacion de codigo, evaluada sobre LiveCodeBench v6.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que implica capacidad de entrada multimodal.
- Razonamiento matematico de competicion (AIME25).
- Respuestas de conocimiento cientifico de nivel avanzado (GPQA-Diamond).
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir bases de codigo enteras o diffs extensos y responder preguntas de arquitectura o generar parches coherentes con el conjunto del proyecto.
- Generacion de codigo asistida en local: los builds IQ2_S e IQ3_XXS caben en GPUs de consumo (11,88-15,11 GB en VRAM), lo que permite integrar el modelo en editores o pipelines de CI/CD sin depender de APIs externas.
- Razonamiento matematico y cientifico: los benchmarks sobre AIME25 y GPQA-Diamond lo situan como candidato para asistentes de investigacion que resuelven problemas de competicion o verifican derivaciones.
- Procesamiento de documentos largos con imagen: al ser image-text-to-text, puede extraer y razonar sobre informacion de PDFs escaneados, capturas o diagramas junto con el texto asociado en una sola ventana de contexto.
- Atencion al cliente con contexto extenso: la ventana de 1M tokens permite mantener historiales de conversacion muy largos y documentacion de producto simultaneamente, con 3B parametros activos por token para mantener el coste de inferencia bajo.
- Despliegue en hardware limitado: gracias a la cuantizacion no uniforme, un MoE de 35B puede servirse en una unica GPU consumer, con la tabla n-gram leida desde SSD y el embedding de tokens en memoria de sistema, sin consumir VRAM.
- Experimentacion en investigacion de cuantizacion: los cuatro builds con distintos bpw permiten estudiar la relacion entre precision y calidad en un mismo modelo con presupuestos de tamano controlados.

## Benchmarks y rendimiento

La model card incluye una grafica comparativa del modelo base frente a las cuantizaciones GSQ-RCO sobre AIME25, GPQA-Diamond y LiveCodeBench v6, pero no se proporcionan los valores numericos en el texto disponible. No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM en GPU con `-ngl 99` (lo que llama.cpp coloca en VRAM): 11,88 GB (IQ2_S), 12,96 GB (Q2_K_XL), 14,03 GB (IQ3_XXS), 15,11 GB (IQ3_S).
- Tamano total en disco por build: 13,39 GB, 14,46 GB, 15,54 GB y 16,61 GB respectivamente, incluyendo el embedding de 1,02 GB.
- La tabla n-gram ocupa 40,96 GB en BF16 (recomendado) o 21,76 GB en Q8_0, se almacena en SSD y no consume VRAM; el embedding de tokens se mantiene en memoria de sistema.
- Cabe en GPUs de consumo: los cuatro builds entran en tarjetas con 16 GB de VRAM (por ejemplo RTX 4080/4090 o equivalentes); IQ2_S e IQ3_XXS caben incluso en GPUs de 12 GB.
- GPUs de datacenter (A100, H100) no son necesarias para la inferencia, aunque permitirian mayor paralelismo y throughput.
- Despliegue mediante llama.cpp con soporte de Qwen4; el formato es GGUF estandar, por lo que otras herramientas compatibles con GGUF podrian utilizarlo, aunque el layout de dos ficheros y la tabla n-gram siguen la implementacion de llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B | 3B | 1M | BF16 original | Apache 2.0 |
| Qwen4-35B-A3B GSQ-RCO IQ2_S | 35B | 3B | 1M | 2,75 bpw, 11,88 GB VRAM | Apache 2.0 |
| Qwen4-35B-A3B GSQ-RCO IQ3_S | 35B | 3B | 1M | 3,50 bpw, 15,11 GB VRAM | Apache 2.0 |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada: no disponible.

## Limitaciones y advertencias

- Las cuantizaciones a 2,75-3,50 bpw introducen perdida de calidad respecto al modelo base; la propia model card indica que IQ3_XXS ofrece la misma calidad que IQ3_S dentro del ruido, lo que sugiere degradacion medible en regimenes bajos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- La tabla n-gram es imprescindible para el funcionamiento segun el layout de llama.cpp y anade 21,76-40,96 GB de almacenamiento en disco, ademas de requerir lectura desde SSD durante la inferencia.
- Los metadatos del Hub indican 20.480.458.752 parametros de pesos, cifra que no coincide con los 35B nominales; conviene verificar la integridad de los ficheros antes de desplegar en produccion.
- No se especifican idiomas soportados, por lo que el rendimiento en castellano no esta garantizado.
- No hay informacion sobre sesgos conocidos, tasas de alucinacion ni soporte de tool calling o agentes.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las limitaciones del modelo base Qwen4-35B-A3B, cuya model card no se incluye en la informacion disponible.
- El modelo requiere una version de llama.cpp con soporte especifico para Qwen4 (atencion hibrida y tabla n-gram); versiones antiguas no podran cargarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/APX1031/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- GitHub DASLab: https://github.com/IST-DASLab
