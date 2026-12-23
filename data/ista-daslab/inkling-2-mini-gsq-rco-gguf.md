# ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF

## Resumen

Inkling-2-Mini GSQ-RCO GGUF es un conjunto de cuantizaciones no uniformes en formato GGUF del modelo base thinkingmachines/Inkling-2-Mini, un modelo de mezcla de expertos (MoE) con 26.070.385.152 parámetros totales y una ventana de contexto de 1 millón de tokens. Lo publica ISTA-DASLab (Deep Algorithms and Systems Lab, Institute of Science and Technology Austria) aplicando dos técnicas propias: GSQ (Gumbel-Softmax Quantization) para cuantización escalar de baja precisión y RCO (Riemannian Constrained Optimization) para asignar un tipo de cuantización distinto a cada tensor bajo una restricción exacta de tamaño. El resultado son ficheros GGUF estándar de 2,75 a 3,50 bits por peso que caben en GPU de consumo.

La relevancia del repositorio es doble: por un lado, permite ejecutar un MoE de 26B con 128 expertos enrutados por capa y un contexto de 1M tokens en tarjetas gráficas de gama alta de consumo; por otro, demuestra que la cuantización escalar no uniforme, guiada por búsqueda de gradiente sobre la pérdida de la tarea, cierra buena parte de la brecha entre cuantización escalar y vectorial en el rango de 2 a 3 bits. El build recomendado (IQ3_S) se queda a menos de 1,0 punto del modelo base en AIME25, GPQA-Diamond y LiveCodeBench v6 y alcanza el 99,2% de su promedio de tarea.

El repositorio incluye además el proyector de visión (mmproj, 0,64 GB) y un borrador DSpark para decodificación especulativa (0,40 GB en Q8_0 o 0,75 GB en BF16), ambos compatibles con los cuatro builds. La licencia es Apache 2.0 y el modelo acumula 544.962 descargas y 1.184 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso con bucle (looped sparse MoE): 24 capas, las 12 centrales se ejecutan tres veces con los mismos pesos; 128 expertos enrutados por capa, 8 activos por token |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | no disponible (la model card solo indica 8 expertos activos por token, sin total de parametros activos) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); asignacion por tensor mediante GSQ + RCO; embedding de tokens fijado en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (single-file por build); mmproj BF16 y borrador DSpark Q8_0/BF16 en GGUF |

Tamaños de fichero por build (GB = 10^9 bytes):

| Build | bpw | En GPU | Embedding | Total | Notas |
|---|---|---|---|---|---|
| IQ2_S | 2,75 | 8,05 GB | 0,93 GB | 8,98 GB | El mas pequeño |
| Q2_K_XL | 3,00 | 8,86 GB | 0,93 GB | 9,79 GB | |
| IQ3_XXS | 3,25 | 9,68 GB | 0,93 GB | 10,61 GB | |
| IQ3_S | 3,50 | 10,50 GB | 0,93 GB | 11,43 GB | Recomendado; el mas cercano al modelo base |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso con bucle: 24 capas en total, de las cuales las 12 centrales se aplican tres veces reutilizando los mismos pesos, con 128 expertos enrutados por capa y 8 activos por token. Los expertos enrutados concentran la mayor parte de los 26,07B parámetros y, por tanto, dominan también el presupuesto de tamaño. La ventana de contexto es de 1M tokens. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO.

La innovación de este repositorio es el pipeline de cuantización, no el entrenamiento. GSQ (Gumbel-Softmax Quantization) es una cuantización escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación de Gumbel-Softmax; según la model card, cierra buena parte de la brecha entre cuantización escalar y vectorial a 2-3 bits manteniéndose en formatos escalares estándar como GGUF. RCO (Riemannian Constrained Optimization) asigna uno de K tipos de cuantización a cada uno de N tensores bajo un presupuesto total de tamaño: reformula la restricción como una variedad riemanniana suave en espacio de logits, lo que permite optimizar con gradiente directamente sobre la pérdida de la tarea imponiendo el presupuesto de forma exacta y sin hiperparámetros específicos de la restricción. Por limitaciones de GGUF, la asignación se hace por capa y no por experto. El embedding de tokens (`token_embd.weight`, 201.024 x 2.304, 0,93 GB) se mantiene en BF16 en todos los builds porque es una tabla de búsqueda, no un operando de matmul, y llama.cpp lo mantiene en memoria de sistema en lugar de VRAM. El repositorio incluye además un borrador DSpark para decodificación especulativa.

## Capacidades

- Generación de texto conversacional en formato GGUF, con pipeline `text-generation`.
- Razonamiento y matemáticas de competición: la model card reporta evaluaciones en AIME25 y GPQA-Diamond.
- Generación de código: evaluado en LiveCodeBench v6.
- Capacidad multimodal de visión mediante el proyector `mmproj-Inkling-2-Mini-BF16.gguf` (0,64 GB), compartido por los cuatro builds.
- Decodificación especulativa con el borrador DSpark (`dspark-Inkling-2-Mini-Q8_0.gguf`, 0,40 GB, o `dspark-Inkling-2-Mini-BF16.gguf`, 0,75 GB).
- Contexto largo de hasta 1M tokens, adecuado para tareas que requieren arrastrar documentos extensos.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub figura como no disponible).
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios y documentos extensos: con 1M tokens de contexto, el modelo puede ingerir un codebase mediano o un conjunto de informes completos en una sola pasada y responder preguntas cruzadas sin troceado previo, algo inviable en modelos de 8K-32K.
- Asistente de programación en local: el build IQ3_S (11,43 GB totales, 10,50 GB en GPU) cabe en una GPU de consumo de gama alta y permite autocompletado, revisión de parches y generación de tests sin depender de APIs externas.
- Razonamiento matemático y científico asistido: los benchmarks AIME25 y GPQA-Diamond indican que el modelo está orientado a problemas de competición y preguntas de nivel graduado; encaja en herramientas de estudio o validación de soluciones.
- Atención al cliente multi-turno con historial largo: la ventana de 1M tokens permite mantener conversaciones con todo el historial de tickets y documentación de producto en contexto, reduciendo la pérdida de información por truncado.
- Despliegue en estaciones de trabajo con presupuesto de VRAM ajustado: el build IQ2_S (8,05 GB en GPU) permite ejecutar un MoE de 26B en tarjetas de 12-16 GB, útil para prototipado y entornos de desarrollo.
- Aceleración de inferencia con decodificación especulativa: el borrador DSpark incluido (0,40 GB en Q8_0) puede cargarse junto al modelo para reducir la latencia de generación en despliegues interactivos.
- Procesamiento de imágenes con texto asociado: el proyector de visión (0,64 GB) habilita tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados combinadas con el contexto largo.
- Evaluación comparativa de técnicas de cuantización: el repositorio publica cuatro puntos de operación con bpw y tamaño explícitos, lo que lo convierte en una referencia práctica para medir el compromiso precisión/tamaño en MoE.

## Benchmarks y rendimiento

La model card incluye una gráfica comparativa (base model frente a cuantizaciones GSQ-RCO) sobre AIME25, GPQA-Diamond y LiveCodeBench v6, pero no tabula los valores numéricos por benchmark en el texto extraído. Los únicos datos cuantitativos disponibles son:

| Metrica | Valor |
|---|---|
| Promedio de tarea del modelo base | 88,61 |
| Promedio de tarea de IQ3_S | 99,2% del base (dentro de 1,0 punto en los tres benchmarks) |
| Diferencia de Q2_K_XL respecto a IQ3_S | 1,0 punto de promedio de tarea a cambio de 1,6 GB menos |

No se han publicado resultados numéricos desglosados por benchmark en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,05 GB (IQ2_S), 8,86 GB (Q2_K_XL), 9,68 GB (IQ3_XXS) y 10,50 GB (IQ3_S), según la tabla de la model card. El embedding de tokens (0,93 GB) queda en memoria de sistema, no en VRAM.
- Tamaño total en disco: 8,98 GB, 9,79 GB, 10,61 GB y 11,43 GB respectivamente, más 0,64 GB del proyector de visión y 0,40-0,75 GB del borrador DSpark si se usan.
- GPU recomendadas: no disponible de forma explícita en la información proporcionada. Por tamaño de VRAM, los builds encajan en tarjetas de consumo de 12 GB o más (por ejemplo, RTX 3060 de 12 GB para IQ2_S y IQ3_S con margen justo, RTX 4070 Ti/4080/4090 para todos los builds) y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU de consumo: sí, todos los builds, siempre que la tarjeta tenga al menos 12 GB de VRAM para IQ3_S; IQ2_S puede caber en 10-12 GB.
- Opciones de despliegue: llama.cpp (formato nativo, con gestión del embedding en CPU), Ollama y servidores compatibles con GGUF; la model card menciona `-ngl` como parámetro de offload de capas. vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La referencia más directa es el propio modelo base sin cuantizar, thinkingmachines/Inkling-2-Mini, frente al que se mide el compromiso de precisión:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| thinkingmachines/Inkling-2-Mini (base) | 26,07B | 1M | apache-2.0 | safetensors (presumible, no confirmado) | Referencia de precisión; promedio de tarea 88,61 |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF (IQ3_S) | 26,07B | 1M | apache-2.0 | GGUF, 3,50 bpw | 99,2% del promedio de tarea del base, 10,50 GB en GPU |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF (IQ2_S) | 26,07B | 1M | apache-2.0 | GGUF, 2,75 bpw | 8,05 GB en GPU, el build más pequeño |

Otros modelos de la misma categoría (MoE de ~25-30B con cuantizaciones GGUF de terceros) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card; los benchmarks reportados son de razonamiento y código, no de fidelidad factual.
- Idiomas soportados: no disponible; el campo de idiomas del Hub figura como no disponible, por lo que no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; conviene conservar el aviso de licencia y el reconocimiento a ISTA-DASLab y a thinkingmachines.
- La asignación de precisión se hace por capa y no por experto, porque GGUF no puede expresar cuantización por experto; esto limita la granularidad de la optimización dentro de cada capa.
- El embedding de tokens se mantiene en BF16 (0,93 GB) en todos los builds y reside en memoria de sistema con llama.cpp; hay que contar con esa RAM adicional y con el comportamiento de offload correspondiente.
- Los builds de menor bpw (IQ2_S, Q2_K_XL) degradan el promedio de tarea; para producción conviene IQ3_S salvo que la VRAM sea el cuello de botella.
- El proyector de visión y el borrador DSpark son ficheros separados: sin ellos no hay capacidades multimodales ni decodificación especulativa.
- El contexto de 1M tokens no implica que el modelo mantenga calidad uniforme en toda la ventana; no se han publicado evaluaciones de recuperación en contexto largo.
- No se han publicado datos de latencia ni throughput, por lo que las estimaciones de rendimiento en producción deben medirse en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- Organización DASLab en GitHub: https://github.com/IST-DASLab
- Gráfica de benchmarks: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF/resolve/main/assets/plots/Inkling-2-Mini-benchmarks_bars.png
