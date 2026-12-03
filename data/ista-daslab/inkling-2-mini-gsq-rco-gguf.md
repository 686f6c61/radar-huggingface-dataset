# ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF

## Resumen

Inkling-2-Mini GSQ-RCO GGUF es una familia de cuantizaciones no uniformes del modelo base thinkingmachines/Inkling-2-Mini, un MoE disperso con arquitectura "looped" de 26.070 millones de parámetros. Lo desarrolla el Deep Algorithms and Systems Lab (DASLab) del Institute of Science and Technology Austria (ISTA), que aplica dos técnicas propias de compresión: GSQ (Gumbel-Softmax Quantization) para la cuantización escalar de cada tensor y RCO (Riemannian Constrained Optimization) para asignar un tipo de cuantización distinto a cada tensor bajo una restricción de tamaño total.

El modelo base es un transformer MoE de 24 capas, de las cuales las 12 centrales se ejecutan tres veces reutilizando los mismos pesos, con 128 expertos enrutados por capa (8 activos por token) y una ventana de contexto de 1M de tokens. Esta combinación de bucle de capas y enrutamiento disperso reduce el coste computacional por token manteniendo una capacidad paramétrica alta, lo que lo hace atractivo para razonamiento de contexto largo y tareas agénticas.

La relevancia de este repositorio es práctica: ofrece el modelo en formato GGUF estándar con cuatro tamaños entre 2,75 y 3,50 bits por peso, lo que permite ejecutar un modelo de 26B en GPUs de consumo con 8-11 GB de VRAM para los pesos en GPU. La build IQ3_S se sitúa a menos de 1,0 punto del modelo base en AIME25, GPQA-Diamond y LiveCodeBench v6, alcanzando el 99,2 % de su media de tarea (88,61). La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con capas en bucle (24 capas, las 12 centrales repetidas 3 veces) |
| Parámetros totales | 26.070.385.152 (26,07B) |
| Parámetros activos | 8 de 128 expertos enrutados por capa (número de parámetros activos no disponible) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); embedding en BF16 en todas las builds |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo por build); pesos base en safetensors |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un MoE disperso con 24 capas, de las cuales las 12 intermedias se ejecutan tres veces con los mismos pesos (arquitectura "looped"). Cada capa contiene 128 expertos enrutados, de los que se activan 8 por token. Los expertos enrutados concentran la mayor parte de los parámetros, por lo que también dominan el presupuesto de tamaño en la cuantización. El modelo soporta una ventana de contexto de 1M de tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) en la información proporcionada.

La innovación de este repositorio es el pipeline de cuantización, no el entrenamiento. GSQ es una cuantización escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación Gumbel-Softmax, cerrando buena parte de la brecha entre cuantización escalar y vectorial a 2-3 bits. RCO asigna uno de K tipos de cuantización a cada uno de N tensores bajo un presupuesto de tamaño total, reformulando la restricción como una variedad riemanniana suave en el espacio de logits, lo que permite optimizar directamente sobre la pérdida de tarea con la restricción de presupuesto exacta. El resultado es una asignación de precisión por tensor (y por capa para los expertos, ya que GGUF no puede expresar tipos por experto). El token embedding se mantiene en BF16 en todas las builds porque llama.cpp lo aloja en memoria del sistema y no consume VRAM.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo de pensamiento extendido implícito en el modelo base.
- Razonamiento matemático y de competición (evaluado en AIME25).
- Razonamiento científico de nivel experto (evaluado en GPQA-Diamond).
- Generación de código (evaluado en LiveCodeBench v6).
- Capacidad multimodal: el repositorio incluye el proyector de visión `mmproj-Inkling-2-Mini-BF16.gguf` (0,64 GB), compatible con todas las builds.
- Decodificación especulativa mediante el draft DSpark (`dspark-Inkling-2-Mini-Q8_0.gguf` de 0,40 GB o `dspark-Inkling-2-Mini-BF16.gguf` de 0,75 GB), compatible con todas las builds.
- Procesamiento de contexto largo gracias a la ventana de 1M de tokens.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Razonamiento matemático asistido: el modelo mantiene una precisión cercana al base en AIME25 con la build IQ3_S, lo que permite desplegar un solucionador de problemas de competición en una única GPU de consumo con 10,5 GB de VRAM para los pesos.
- Análisis de documentación técnica extensa: con 1M de tokens de contexto, se puede cargar un repositorio completo o un conjunto de especificaciones y realizar preguntas cruzadas sin fragmentación por chunks.
- Generación de código en local: la build IQ3_S se mantiene a menos de 1,0 punto del base en LiveCodeBench v6, lo que la hace viable para autocompletado y generación de funciones en entornos sin acceso a la nube.
- Evaluación científica y QA de dominio experto: GPQA-Diamond se usa como referencia de rendimiento; el modelo sirve para responder preguntas de nivel posgrado en física, química y biología con degradación controlada respecto al base.
- Asistente multimodal con imágenes: el proyector `mmproj-Inkling-2-Mini-BF16.gguf` añade visión a cualquier build, útil para extracción de información de capturas, diagramas y documentos escaneados.
- Despliegue en hardware limitado: la build IQ2_S ocupa 8,05 GB en GPU más 0,93 GB de embedding en RAM del sistema, lo que permite ejecutar un modelo de 26B en GPUs de 8-12 GB.
- Servicio de inferencia con latencia reducida: la decodificación especulativa con el draft DSpark acelera la generación en llama.cpp sin cambiar los pesos del modelo principal.

## Benchmarks y rendimiento

La model card incluye una comparación gráfica entre el modelo base y las cuantizaciones GSQ-RCO en AIME25, GPQA-Diamond y LiveCodeBench v6, pero los valores numéricos por benchmark no se detallan en el texto proporcionado. El único dato numérico explícito es la media de tarea del modelo base (88,61) y la afirmación de que la build IQ3_S alcanza el 99,2 % de esa media, manteniéndose a menos de 1,0 punto en los tres benchmarks. La build Q2_K_XL cede 1,0 punto de media de tarea a cambio de 1,6 GB menos de tamaño.

| Build | bpw | Tamaño en GPU | Media de tarea relativa al base |
|---|---|---|---|
| IQ2_S | 2,75 | 8,05 GB | no disponible |
| Q2_K_XL | 3,00 | 8,86 GB | base menos 1,0 punto |
| IQ3_XXS | 3,25 | 9,68 GB | no disponible |
| IQ3_S | 3,50 | 10,50 GB | 99,2 % (88,61 de base) |

No se han publicado resultados numéricos desglosados por benchmark en la información disponible.

## Requisitos de hardware

- VRAM para pesos en GPU: 8,05 GB (IQ2_S), 8,86 GB (Q2_K_XL), 9,68 GB (IQ3_XXS) y 10,50 GB (IQ3_S).
- Memoria del sistema adicional: 0,93 GB para el token embedding en BF16, que llama.cpp aloja siempre en CPU independientemente de `-ngl`.
- VRAM adicional para el proyector de visión: 0,64 GB si se usa el modo multimodal.
- VRAM adicional para el draft especulativo: 0,40 GB (Q8_0) o 0,75 GB (BF16).
- GPU de consumo: todas las builds caben en GPUs con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4070 Ti). La IQ2_S y la Q2_K_XL caben ajustadamente en GPUs de 8-10 GB, aunque el contexto largo consume VRAM adicional para la caché KV.
- GPU de datacenter: A100, H100 y L40S pueden ejecutar cualquier build con contexto largo holgado.
- Despliegue: llama.cpp es el runtime de referencia (formato GGUF); también es compatible con cualquier frontend que consuma GGUF, como Ollama o LM Studio. vLLM y TGI no se mencionan en la información disponible para este formato.
- Latencia y throughput: no disponibles. La decodificación especulativa con DSpark está pensada para reducir la latencia de generación en llama.cpp, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini GSQ-RCO (IQ3_S) | 26,07B (MoE, 8/128 activos) | 1M | Apache 2.0 | GGUF, 10,50 GB en GPU | 99,2 % de la media de tarea del base |
| Inkling-2-Mini (base) | 26,07B (MoE, 8/128 activos) | 1M | Apache 2.0 | safetensors | Referencia de precisión completa |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

No se dispone de información sobre otros modelos de la misma categoría (MoE de ~26B con contexto de 1M) en la documentación proporcionada, por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- La cuantización a 2,75-3,50 bpw introduce degradación medible: la IQ3_S pierde hasta 1,0 punto en cada benchmark respecto al base, y las builds de menor precisión (IQ2_S, Q2_K_XL) degradan más.
- La asignación de precisión por capa para los expertos es una aproximación: GGUF no permite tipos de cuantización por experto individual, por lo que la búsqueda de RCO opera a granularidad de capa.
- El token embedding en BF16 añade 0,93 GB de RAM del sistema que no se puede eliminar ni mover a VRAM en llama.cpp.
- El contexto de 1M de tokens requiere VRAM adicional significativa para la caché KV; no se dispone de cifras exactas en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; aplica el riesgo habitual de los modelos generativos, sin datos específicos de mitigación.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad fuera del inglés sin evaluación previa.
- Soporte de tool calling y comportamiento agéntico: no documentado explícitamente para este modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini, ya que la cuantización hereda sus restricciones.
- Los benchmarks publicados son tres (AIME25, GPQA-Diamond, LiveCodeBench v6); no hay evaluación de MMLU, HumanEval ni GSM8K en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- GitHub del laboratorio: https://github.com/IST-DASLab
