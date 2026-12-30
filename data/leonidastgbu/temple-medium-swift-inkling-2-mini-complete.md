# LeonidasTGBU/Temple-Medium-Swift-Inkling-2-Mini-Complete

## Resumen

Temple-Medium-Swift-Inkling-2-Mini-Complete (v3 BF16) es un modelo multimodal de tipo image-text-to-text publicado por el usuario LeonidasTGBU bajo el paraguas de los proyectos temple-models y runa-os. Se trata de la versión de referencia en precisión completa BF16 (49,19 GiB de pesos) del modelo MoE recurrente número 21 de la familia Swift-Inkling, arquitectura denominada Inkling2LoopForConditionalGeneration. El modelo resuelve tareas de generación de texto con imágenes de entrada, razonamiento multi-paso mediante un bucle recurrente nativo y llamada a herramientas (tool calling), con una ventana de contexto declarada de 1.048.576 tokens.

Su relevancia inmediata radica en el endurecimiento post-entrenamiento v3: el checkpoint base sin ajustar (gen0_twostage) filtraba tokens especiales en todas las pruebas de red-team (0 % de coherencia), mientras que la versión v3 alcanza un 90,62 % (58/64, cero fugas) en Coherency v2 y un 100 % (40/40) en BFCL de tool calling. Además, incorpora un cartucho de memoria Engram v2 pre-bucle y un sidecar especulativo KV-QAT F-Head con longitud esperada de aceptación alpha = 3,02.

Este paquete BF16 está pensado para fine-tuning, auditoría y cuantización personalizada; para servir en una única GPU de 24 GB el autor remite a la versión NVFP4 hermana de 16,0 GiB. El repositorio ocupa 105,8 GB, tiene una licencia Apache 2.0 y registra 71 descargas y 0 me gusta en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE recurrente (Inkling2LoopForConditionalGeneration), 24 capas con núcleo recurrente en las capas 6..18, num_passes=3, is_varloop=false |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; el repo pesa 105,8 GB) |
| Parametros activos | no disponible (8 expertos MoE activos por token, número total de expertos no indicado) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | BF16 (este release); NVFP4 (16,0 GiB) y SuperTern-v2 ternario (13,63 GiB) en releases hermanas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), librería transformers |

Otros datos técnicos declarados: hidden_size = 2304, 24 cabezas Q / 8 cabezas KV, modo thinking configurable (none / high), reasoning_effort configurable.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE recurrente de 24 capas en la que las capas 6 a 18 forman un núcleo que se recorre tres veces por token (num_passes=3) sin varloop. Con 2304 dimensiones ocultas, 24 cabezas de consulta y 8 de clave-valor, cada token activa 8 expertos. Una ablación de profundidad de bucle medida sobre ARC-Challenge, GSM8K y GPQA-Diamond muestra una ganancia causal de +60,0 puntos porcentuales macro entre una pasada (10,0 %) y tres pasadas con thinking=high (70,0 %); con thinking=none y tres pasadas la precisión macro es del 66,7 %.

El post-entrenamiento v3 combina tres componentes. Primero, el cartucho de memoria Engram v2 (archivo code_ds41f_v2.engram con 2.038 entradas, 15.317 buckets y 35,47 MB, más engram_v2_gate.safetensors con alpha=0,075542 en el slot de capa 2, antes del bucle), validado con un gating OOD que reporta 0 % de deriva máxima de logits fuera de distribución y 100 % de tasa de abstención OOD. Segundo, el sidecar especulativo KV-QAT F-Head (2,97 MB, d_model=2304, rank=64, horizonte de borrador 4, shortlist_k=64), con probabilidad media de aceptación por paso de 0,7342 y longitud esperada de aceptación alpha=3,02. Tercero, un pipeline de endurecimiento frente a fugas de tokens especiales que el autor valida con recibos de evaluación en el propio repositorio. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto con entrada de imágenes (pipeline image-text-to-text).
- Razonamiento multi-paso mediante bucle recurrente nativo de tres pasadas y modo thinking configurable (none / high) y reasoning_effort.
- Llamada a herramientas y funciones: 100 % (40/40) en BFCL en las variantes v3.
- Generación de código: HumanEval+ pass@1 del 81,71 % y MBPP+ pass@1 del 73,28 % en la variante NVFP4 v3.
- Matemáticas: GSM8K strict exact-match del 88,86 % en la variante NVFP4 v3.
- Seguimiento de instrucciones: IFEval strict del 71,16 % en la variante NVFP4 v3.
- Contexto largo: ventana declarada de 1M tokens, aunque la suite Long-Horizon v2 reporta 33,33 % en pruebas cortas de 4K–16K.
- Memoria externa Engram v2 con gating de abstención OOD al 100 %.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada multi-turno: el modelo admite conversaciones con historial extenso gracias a la ventana de 1M tokens y mantiene formato de respuesta tras el endurecimiento v3, que elimina las fugas de tokens especiales del checkpoint base.
- Automatización de herramientas internas y agentes: su 100 % en BFCL permite emitir llamadas JSON bien formadas para orquestar APIs, bases de datos o sistemas de tickets en flujos multi-paso con el bucle recurrente.
- Asistente de análisis de documentos con imágenes: al aceptar imagen y texto conjuntamente, puede responder preguntas sobre capturas, diagramas o documentos escaneados junto con texto adjunto.
- Generación y revisión de código en pipelines: con un 81,71 % en HumanEval+ en la variante cuantizada, es utilizable para autocompletado, generación de tests o sugerencias de parche integradas en CI, siempre con validación humana.
- Extracción estructurada de información: IFEval strict del 71,16 % lo sitúa como opción para transformar texto libre en registros con esquema fijo, aunque requiere verificación de formato en producción.
- Investigación sobre arquitecturas recurrentes: el paquete BF16, junto con los recibos de ablación incluidos en el repositorio, sirve como referencia reproducible para estudiar el efecto de la profundidad de bucle en modelos MoE.
- Fine-tuning y cuantización propia: al ser la versión de precisión completa (49,19 GiB), es la base adecuada para derivar cuantizaciones personalizadas o auditar los pesos.
- Aceleración por decodificación especulativa: el sidecar KV-QAT F-Head incluido permite medir el efecto de la aceptación de borradores (alpha=3,02) en escenarios de baja latencia.

## Benchmarks y rendimiento

Los datos provienen de los recibos de evaluación incluidos en el repositorio del autor. Las columnas con guión indican valores no publicados en la información disponible.

| Benchmark / gate | Métrica | Base (gen0_twostage) | Super v3 BF16 | Super v3 NVFP4 (engram=on) | Super v3 Neutrino |
|---|---|---:|---:|---:|---:|
| Coherency v2 / red-team | 64 pruebas, 0 fugas | 0,0 % (64 fugas) | 90,62 % (58/64) | 90,62 % (58/64) | 76,56 % (49/64) |
| BFCL tool calling | 40 tareas | no disponible | 100,0 % (40/40) | 100,0 % (40/40) | 100,0 % (40/40) |
| HumanEval+ | pass@1 (n=164) | 53,66 % | no disponible | 81,71 % (engram=off: 82,32 %) | no disponible |
| MBPP+ | pass@1 (n=378) | no disponible | no disponible | 73,28 % | no disponible |
| IFEval | prompt strict (n=541) | 27,54 % | no disponible | 71,16 % | no disponible |
| GSM8K | strict exact-match (n=1319) | 45,72 % | no disponible | 88,86 % | no disponible |
| ARC-Challenge | acc_norm (n=1172) | 69,54 % | 68,77 % | 68,09 % | 52,90 % |
| GPQA-Diamond | 0-shot acc_norm (n=198) | 46,97 % | 44,95 % | 42,42 % | 38,38 % |
| MATH-500 | exact_match (n=500) | no disponible | no disponible | 2,80 % (sin CoT) | no disponible |
| Long-Horizon Suite v2 | 4K–16K (n=6) | no disponible | no disponible | 33,33 % (2/6) | no disponible |
| Temple-Bench v1 | frontier (n=300) | no disponible | no disponible | 6,00 % (18/300) | no disponible |

Observaciones del autor: la variante BF16 y la NVFP4 coinciden en coherencia y tool calling; la ternaria sacrifica calidad a cambio de un 72,3 % menos de tamaño. La cifra de MATH-500 se midió sin andamiaje de cadena de pensamiento (reasoning_effort=none), lo que explica su valor tan bajo.

## Requisitos de hardware

- VRAM para inferencia: el paquete BF16 ocupa 49,19 GiB solo en pesos, por lo que requiere al menos dos aceleradores de 48 GB o una GPU de 80 GB con margen para KV cache, activaciones y contexto largo; la variante NVFP4 ocupa 16,0 GiB y la ternaria 13,63 GiB.
- GPU recomendadas: H100 80 GB o A100 80 GB para el release BF16; la NVFP4 (16,0 GiB) está pensada por el autor para servir en una sola GPU de 24 GB (RTX 4090, L4, A10G).
- GPUs de consumo: el BF16 no cabe en una GPU de consumo; la NVFP4 cabe en tarjetas de 24 GB y la SuperTern-v2 en tarjetas de 16–24 GB.
- Despliegue: librería transformers (el repositorio usa custom_code, dado que la arquitectura Inkling2Loop requiere código propio), además de endpoints compatibles; no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El sidecar especulativo reporta una longitud esperada de aceptación de 3,02 (alpha=3,02 en el resumen; 2,704 como media medida en el recibo), indicador indirecto de aceleración, sin cifras de tokens por segundo.

## Comparativa con modelos similares

No hay modelos de la misma categoría (MoE recurrente multimodal con bucle nativo) comparables en la información disponible. La comparativa más fiable es interna a la familia, entre las tres variantes publicadas por el autor:

| Variante | Tamaño | Coherency v2 | BFCL | ARC-C | GPQA-D | Caso de uso |
|---|---:|---:|---:|---:|---:|---|
| Super v3 BF16 (este) | 49,19 GiB | 90,62 % | 100 % | 68,77 % | 44,95 % | Fine-tuning y auditoría |
| Super v3 NVFP4 | 16,0 GiB | 90,62 % | 100 % | 68,09 % | 42,42 % | Servicio diario en 24 GB |
| Super v3 Neutrino (SuperTern-v2) | 13,63 GiB | 76,56 % | 100 % | 52,90 % | 38,38 % | Máxima compresión |

## Limitaciones y advertencias

- Reputación y trazabilidad: el modelo lo publica un usuario individual (LeonidasTGBU), con 71 descargas y 0 me gusta, y un repositorio de 105,8 GB; conviene revisar los recibos de evaluación afirmados antes de usarlo en producción.
- Recuento de parámetros no verificado: la propia ficha de Hugging Face advierte que el número de parámetros no está verificado, por lo que no debe inferirse tamaño ni VRAM desde ese dato.
- Alucinación y razonamiento débil sin CoT: MATH-500 strict marca 2,80 % sin andamiaje de cadena de pensamiento y Temple-Bench v1 solo 6,00 %; en tareas de razonamiento complejo requiere prompting específico y verificación.
- Contexto largo poco fiable: aunque la ventana declarada es de 1M tokens, Long-Horizon Suite v2 (4K–16K) da 33,33 % (RULER 50 %, NoLiMa 50 %).
- Idiomas: no se declara cobertura multilingüe; no debe asumirse buen rendimiento fuera del inglés.
- Integración: los modelos con custom_code no son directamente compatibles con motores estándar y pueden requerir actualizaciones de transformers y código confiable.
- Cuantización ternaria: la variante SuperTern-v2 pierde más de 13 puntos en coherencia y 15 puntos en ARC-C respecto a BF16; usar solo si la restricción de memoria es extrema.
- Licencia: Apache 2.0 permite uso comercial, pero los archivos engram y el sidecar especulativo asociados podrían tener condiciones no especificadas en la información disponible.
- Fuga de tokens especiales: el checkpoint base filtraba tokens en el 100 % de las pruebas de red-team; asegurarse de cargar la versión v3 y no un derivado intermedio.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/LeonidasTGBU/Temple-Medium-Swift-Inkling-2-Mini-Complete
- Variante NVFP4: https://huggingface.co/LeonidasTGBU/Temple-Medium-Swift-Inkling-2-Mini-NVFP4
- Camino de la variante ternaria SuperTern-v2 / Neutrino: https://huggingface.co/LeonidasTGBU/Temple-Medium-Swift-Inkling-2-Mini-Neutrino (referencia en el texto de la model card; no verificado en la búsqueda)
- Resultados de la búsqueda web (artículo de Shield Finance sobre una ronda de 780 000 USD): https://coincheckup.com/blog/shield-finance-completes-a-780k-round-to-create-a-defi-insurance-aggregator-leading-up-to-an-ido — sin relación aparente con el modelo; se incluye únicamente por transparencia sobre la búsqueda realizada.
- Paper, blog o demo oficiales: no disponibles.
