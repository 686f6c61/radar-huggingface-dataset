# lollofam/Inkling-2-Mini-TTH-v1

## Resumen

Inkling-2-Mini-TTH-v1 es un adaptador LoRA publicado por Lorenzo Famiglini (usuario lollofam) sobre el modelo base thinkingmachines/Inkling-2-Mini, un modelo de lenguaje con arquitectura en bucle (looped). El adaptador transforma el modelo base en lo que el autor denomina un motor de decisión tipado y calibrado, mediante una técnica propia llamada Think-Then-Head (TTH). La idea central es resolver decisiones estructuradas y sencillas con cero tokens generados, leyendo directamente una representación bidireccional de la capa 17 (L17) fusionando los bucles 2 y 3, y escalar únicamente las consultas de margen bajo a un razonamiento acotado con etiquetas think seguido de un re-prefill de L17.

El modelo cubre cinco modalidades de decisión tipadas (noul, choice, score, multi_choice y rank) que se pueden empaquetar en un único prefill compartido con múltiples preguntas en paralelo. Según la model card, alcanza un 81,00 % de precisión en el conjunto OOD-Dev con cero tokens generados y sube al 88,50 % escalando solo el 40,33 % de las entradas mediante un umbral conformal. El adaptador se entrenó destilando 45.000 trazas de razonamiento de un modelo profesor mucho mayor (Inkling-2-Small, 594B parámetros) en una LoRA sobre las capas 6 a 17 más una cabeza de 49M parámetros, todo ello en una sola GPU A100.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación muy reciente (publicado en diciembre de 2026), sin descargas ni interacciones registradas, y del que no se dispone de información sobre el modelo base más allá de lo que cita la propia model card. La licencia es Apache 2.0. El tamaño del repositorio es de 0,2 GB, coherente con un adaptador LoRA y no con un modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base con arquitectura en bucle (Inkling-2-Mini); cabecera de decisión de 49M parámetros sobre lectura bidireccional de L17 (fusión de bucles 2 y 3) |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; el modelo base no se especifica) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (la model card menciona razonamiento acotado a 1024 tokens en modo TTH, no la ventana del modelo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El adaptador se apoya en un modelo base con arquitectura en bucle (looped), en el que el autor identifica una representación latente en la capa 17 que resulta informativa para decisiones estructuradas. Sobre esa representación entrena una LoRA que cubre las capas 6 a 17 y una cabeza de decisión de 49M parámetros. La técnica Think-Then-Head consta de dos vías: una vía System-1 que lee L17 de forma bidireccional en un único prefill y produce la decisión con cero tokens generados, y una vía de escalado que, cuando el margen de la predicción cae por debajo de un umbral conformal (τ = 0,8503 con α = 0,10), genera un razonamiento acotado con etiquetas think y vuelve a hacer prefill sobre L17 para refinar la respuesta.

El entrenamiento combina varias fuentes. La supervisión principal de las modalidades noul y choice proviene de una destilación de etiquetas suaves desde Inkling-2-Small (594B parámetros): 45.000 trazas de razonamiento destiladas en la LoRA de L17 y la cabeza, usando 32.000 ejemplos y un coste aproximado de 11 dólares en trazas del profesor, ejecutado en una sola A100 y con cero filtraciones entre entrenamiento y evaluación. Las modalidades score, multi_choice y rank se supervisan mediante un pool multitarea denominado heavy_p5_50k. Las funciones de pérdida son específicas por modalidad: BCE más una Flip-KL de peso 0,25 para noul, entropía cruzada más una Sym-KL de peso 0,35 para choice, entropía cruzada más EMD ordinal para score, BCE multietiqueta para multi_choice y Plackett-Luce para rank. El modo tth_per_question permite bloquear a cero tokens las subpreguntas que superan el umbral de margen y escalar solo las ambiguas, con un ahorro medido del 39,0 % de las subpreguntas multi-Q.

## Capacidades

- Decisión tipada calibrada en cinco modalidades: noul (probabilidad calibrada de verdadero más margen), choice (softmax sobre 2 a 150+ opciones), score (distribución ordinal con puntuación esperada), multi_choice (probabilidades independientes por opción) y rank (permutación listwise con puntuaciones).
- Decisión System-1 con cero tokens generados: responde consultas estructuradas leyendo una representación interna sin emitir texto.
- Escalado selectivo con razonamiento acotado: solo las consultas con margen inferior al umbral conformal generan razonamiento con etiquetas think y re-prefill de L17.
- Empaquetado de múltiples preguntas tipadas sobre un mismo estado compartido en un único prefill, con bloqueo paralelo por pregunta.
- Calibración de confianza: la model card reporta ECE de 0,0487 en OOD-Dev en modo System-1 y 0,0244 con escalado selectivo al 25 %.
- Simetría metamórfica ante el orden de opciones: 97,0 % de simetría AA con una deriva TV media de 0,0741.
- Uso previsto en enrutamiento de herramientas, intención, guardarraíles, abstención, escalas de severidad y reordenación de candidatos.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio ni tool calling conversacional; el adaptador está orientado a decisión estructurada.

## Casos de uso

- Guardarraíles y abstención en pipelines RAG: la modalidad noul devuelve una probabilidad calibrada de que una afirmación esté respaldada por el contexto, con margen asociado, lo que permite descartar respuestas de baja confianza sin generar tokens y derivar solo los casos dudosos al modo de razonamiento.
- Enrutamiento de herramientas e intención: la modalidad choice selecciona entre 2 y 150+ opciones (la model card cita BFCL, API-Bank y CLINC150), adecuada para decidir qué API o flujo activar en un agente sin coste de generación en los casos claros.
- Triaje de tickets de soporte: un único registro empaquetado puede responder a la vez si es fraude (noul), qué equipo lo posee (choice), su severidad en escala 1 a 5 (score), qué banderas de riesgo aplican (multi_choice) y el orden de acciones urgentes (rank), todo con un solo prefill.
- Moderación de contenido con múltiples etiquetas: la modalidad multi_choice produce probabilidades independientes por política, útil para marcar un mismo contenido con varias banderas simultáneas.
- Reordenación de candidatos en recuperación: la modalidad rank aplica un modelo Plackett-Luce para ordenar documentos o resultados de búsqueda según relevancia, con puntuaciones por elemento.
- Evaluación de calidad o severidad en escalas ordinales: la modalidad score modela la distribución ordinal completa, lo que permite obtener una puntuación esperada y su incertidumbre para decisiones de priorización.
- Control de coste en producción: el escalado conformal con umbral τ = 0,8503 reduce la tasa de escalado al 40,33 % en OOD-Dev, de modo que la mayoría de decisiones se resuelven sin generación y solo una fracción paga el coste del razonamiento acotado.

## Benchmarks y rendimiento

Resultados reportados en la model card:

| Suite y modo | Precision | ECE | AURC | AUROC (1-m) | Tasa de escalado |
|---|---|---|---|---|---|
| OOD-Dev (600), S1 (0 tokens) | 81,00 % | 0,0487 | 0,0594 | 0,8351 | 0,0 % |
| OOD-Dev (600), selectivo 25 % | 88,33 % | 0,0244 | — | — | 25,0 % |
| OOD-Dev (600), CP (α=0,10, τ=0,8503) | 88,50 % | — | — | — | 40,33 % |
| OOD-Dev (600), TTH (100 %) | 88,17 % | 0,0513 | 0,0268 | 0,8805 | 100,0 % |
| core_800 (800), S1 (0 tokens) | 76,12 % | — | 0,1155 | 0,7861 | 0,0 % |
| core_800 (800), CP (α=0,10, τ=0,8503) | 84,38 % | — | — | — | 48,12 % |
| core_800 (800), TTH (100 %) | 86,38 % | 0,0302 | — | 0,7953 | 100,0 % |

Resultados adicionales citados:

| Prueba | Resultado |
|---|---|
| Simetría metamórfica de orden de opciones (n=100) | 97,0 % AA-Symmetry; deriva TV media 0,0741 |
| Decision Index 0.3 emparejado (n=2.132), S1 (0 tokens) | 60,58 % bruto / 41,01 de habilidad |
| Decision Index 0.3 emparejado (n=2.132), TTH 1024 tokens | 68,81 % bruto / 53,92 de habilidad |
| Bloqueo por pregunta en Decision Index 0.3 | 39,0 % de subpreguntas (1.536/3.935) resueltas a 0 tokens |
| Precisión S1 por dominio | ARC 93,3 %; QNLI 91,7 %; CLINC150 90,0 %; SciTail 89,3 %; BANKING77 86,5 % |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo base; el adaptador en sí ocupa 0,2 GB en safetensors. El requisito real depende del modelo base thinkingmachines/Inkling-2-Mini, cuyas dimensiones no se especifican en la información proporcionada.
- GPU recomendadas: la model card indica que el entrenamiento se ejecutó en una sola A100; no se detallan requisitos de inferencia.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador se distribuye para la librería transformers; la model card lo etiqueta como endpoints_compatible. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modo System-1 evita la generación de tokens y el modo TTH acota el razonamiento a 1024 tokens, lo que reduce el coste frente a una generación libre, pero no se ofrecen cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-TTH-v1 | No disponible (adaptador de 0,2 GB) | No disponible | Decisión tipada calibrada con escalado selectivo | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | No disponible | No disponible | Modelo de lenguaje en bucle | No disponible | Hugging Face |
| Inkling-2-Small | 594B | No disponible | Modelo profesor de razonamiento | No disponible | No disponible |

No se dispone de información sobre modelos alternativos de la misma categoría (motores de decisión tipados con calibración conformal) en la documentación proporcionada, por lo que la comparativa con terceros no está disponible.

## Limitaciones y advertencias

- Artefacto de investigación muy reciente: 0 descargas y 0 interacciones en el momento de la consulta, sin validación externa conocida.
- No es un modelo de lenguaje general: el adaptador está diseñado para decisión estructurada sobre esquemas tipados, no para generación libre, código, matemáticas o conversación abierta.
- Dependencia total del modelo base: cualquier limitación, sesgo o restricción de thinkingmachines/Inkling-2-Mini se hereda; la información sobre ese modelo base no está disponible en la documentación consultada.
- Idiomas soportados no documentados: no hay garantía de comportamiento multilingüe ni de calidad fuera del inglés.
- Riesgo de calibración fuera de distribución: los umbrales conformales (τ = 0,8503, α = 0,10) se fijaron sobre conjuntos concretos (OOD-Dev, core_800); su validez en dominios nuevos no está garantizada y requeriría recalibración.
- Supervisión desigual entre modalidades: noul y choice recibieron destilación de 45.000 trazas y escalado a 28 dominios, mientras que score, multi_choice y rank solo se supervisaron con el pool heavy_p5_50k, lo que puede traducirse en menor robustez en esas tres modalidades.
- Riesgo de alucinación en la vía de razonamiento: el modo TTH genera hasta 1024 tokens de razonamiento; aunque la decisión final se re-prefija sobre L17, no se documentan evaluaciones de fidelidad del razonamiento intermedio.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del modelo base antes de desplegar en producción.
- Sin datos de latencia, throughput ni huella de memoria del modelo base, lo que impide estimar el coste real de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/lollofam/Inkling-2-Mini-TTH-v1
- Repositorio de código: https://github.com/lorenzofamiglini/inkling-2-mini-tth
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
