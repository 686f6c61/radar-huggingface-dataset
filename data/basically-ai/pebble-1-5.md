# basically-ai/Pebble-1.5

## Resumen

Pebble 1.5 es el segundo modelo de lenguaje de basically AI y el mayor hasta la fecha: un modelo de 97,5 millones de parametros que lleva capacidades multilingues y multimodales a la clase de los 100M. Integra entrada de texto e imagen en un unico modelo con pesos unificados de aproximadamente 198 MB, lo que permite inferencia local en CPU y GPU. Su licencia Apache 2.0 y su tamano lo convierten en una opcion interesante para entornos con recursos muy limitados.

Arquitectura hibrida poco habitual: un 3:1 de bloques GRU y bloques de atencion con grouped-query attention (GQA), con 24 capas en total (18 GRU y 6 GQA), tamano oculto de 512 y FFN de 1.280 con SwiGLU. El codificador de vision es un MobileNetV3-Small preentrenado en ImageNet que convierte cada imagen en 49 tokens visuales.

Se entreno con 100.000 millones de tokens de computo (200.000 millones de tokens objetivo en bruto) y una fase final de postentrenamiento de 5.000 millones de tokens. El contexto configurado es de 128K, aunque el entrenamiento se realizo con secuencias de 4K y esa longitud extendida no esta validada. Soporta ingles, aleman y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida GRU + grouped-query attention (3:1), 24 capas (18 GRU, 6 GQA) |
| Parametros totales | 97.521.776 (97.509.664 segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K configurado; entrenado con secuencias de 4K y 128K no validado |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, aleman, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, codigo personalizado) |

Otras especificaciones: tamano oculto 512, FFN de 1.280, 8 cabezas de atencion y 2 cabezas KV, activacion SwiGLU, normalizacion RMSNorm, codificacion posicional RoPE con theta = 100.000, vocabulario de 32.768 tokens (BPE), embeddings atados, codificador de vision MobileNetV3-Small, resolucion de imagen 224x224, 49 tokens por imagen, conector lineal (576 a 512). Tamano del repositorio: 0,2 GB.

## Arquitectura y entrenamiento

Pebble 1.5 emplea una arquitectura hibrida con seis grupos repetidos de tres bloques GRU seguidos de un bloque GQA. La distribucion de parametros es: embeddings y cabeza LM 16.777.216, GRU 28.366.848, GQA 3.932.160, redes feed-forward 47.185.920, RMSNorm 25.088, codificador de vision 927.008 y conector visual 295.424. El codificador MobileNetV3-Small convierte cada imagen en 49 tokens visuales que un conector lineal proyecta al espacio de embeddings del modelo de lenguaje; ambos componentes estan incluidos en los pesos unificados.

El pretraining alcanzo 100.000 millones de tokens de computo. Durante el primer 20% se utilizo una tecnica propia llamada entrenamiento por superposicion de tokens (TST), en la que cada posicion representa seis tokens (20B de tokens de computo con 120B de tokens objetivo en bruto); el 80% restante uso prediccion estandar del siguiente token (80B de computo y 80B objetivo). El corpus de pretraining incluye ClimbMix (34B), TxT360-v2 (25B), FineWeb-2 en aleman y chino (15B cada uno), UltraData-Math (6B), UltraData-Code (3B), OpenMathInstruct-2 (1,5B) y datos internos de razonamiento (113M), para un total de 99,61B. La fase de postentrenamiento de 5B tokens combino SFT y continuacion del pretraining con replay de pretraining, FineWeb-Edu, Cosmopedia v2, FineMath-4+, OpenThink, Tulu 3 SFT, CodeFeedback, The Cauldron y OpenMathInstruct-2, ademas de una mezcla visual con A-OKVQA, ChartQA, CLEVR, AI2D y COCO-QA.

La optimizacion uso Muon + AdamW en BF16, con LR de Muon 5e-3 y de AdamW 2e-4 en pretraining (1,5e-3 y 8e-5 en postentrenamiento), tamano de lote de 1.048.576 tokens y secuencias de 4.096. El hardware fue NVIDIA RTX PRO 6000 y 8x NVIDIA L40S; el codificador de vision se congelo durante el postentrenamiento final.

## Capacidades

- Generacion de texto y razonamiento en ingles, aleman y chino.
- Aritmetica y matematicas: evaluado en la familia ArithMark (ArithMark-2: 51,64%, ArithMark-3: 40,40%).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con respuestas en ciencia visual (ScienceQA, subconjunto de imagenes: 41,75%).
- Comprension de codigo entrenado con datos de Python, JavaScript y C++ y CodeFeedback.
- Razonamiento con datos tipo think (OpenThink), procesados con etiquetas think.
- Soporte multilingue limitado a los tres idiomas indicados.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de agentes ni razonamiento multi-paso explicito.
- No se documenta soporte de audio.

## Casos de uso

- Clasificacion y filtrado de contenido en entornos embebidos: con 198 MB de pesos en BF16 y soporte de CPU, el modelo puede ejecutar tareas de moderacion o etiquetado en dispositivos sin GPU dedicada.
- Generacion de texto multilingue en aplicaciones locales: su cobertura de ingles, aleman y chino permite ofrecer respuestas basicas y redaccion asistida en aplicaciones de escritorio con almacenamiento reducido.
- Resolucion de problemas aritmeticos sencillos en herramientas educativas: ArithMark-2 al 51,64% lo hace util para ejercicios de calculo de baja complejidad en entornos interactivos sin conexion.
- Respuesta a preguntas sobre imagenes en aplicaciones ligeras: el codificador MobileNetV3-Small con 49 tokens por imagen posibilita prototipos de VQA con un coste computacional muy bajo.
- Experimentacion academica en arquitecturas hibridas GRU/attention: el modelo sirve como referencia reproducible con licencia Apache 2.0 para estudiar el equilibrio entre bloques recurrentes y atencion en la clase de 100M.
- Asistencia de codigo basica en editores con recursos limitados: el entrenamiento en UltraData-Code y CodeFeedback permite autocompletado y explicaciones de fragmentos simples de Python, JavaScript y C++.
- Prototipado rapido de pipelines de razonamiento con datos tipo think: el modelo puede usarse para validar cadenas de razonamiento compactas en investigacion sobre modelos pequenos.

## Benchmarks y rendimiento

Todos los resultados son zero-shot. Las evaluaciones de texto usaron LM Evaluation Harness v0.4.9.1, con precision normalizada para ARC y HellaSwag y precision en bruto para el resto. ScienceQA usa verosimilitud normalizada de la respuesta en 2.017 ejemplos con imagen (40,56% sin imagenes).

| Benchmark | Resultado |
|---|---|
| Intelligence Index | TBD |
| ARC-Easy | 43,14% |
| ARC-Challenge | 25,43% |
| HellaSwag | 33,74% |
| PIQA | 64,96% |
| ArithMark-2 | 51,64% |
| ArithMark-3 | 40,40% |
| ArithMark-4 | TBD |
| XNLI (aleman) | 33,19% |
| XNLI (chino) | 33,41% |
| ScienceQA (subconjunto de imagenes) | 41,75% |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan aproximadamente 198 MB (BF16), por lo que la inferencia cabe en cualquier GPU con 1 GB o mas de VRAM; en CPU se puede ejecutar directamente. Los tipos de cuantizacion no estan documentados.
- GPU recomendadas: no hay una lista oficial; por tamano de pesos, cualquier GPU consumer (GTX/RTX de cualquier generacion reciente) es suficiente. La model card no menciona A100, H100 ni RTX 4090.
- Cabida en GPU consumer: si, el modelo esta disenado explicitamente para inferencia local en CPU y GPU.
- Opciones de despliegue: libreria transformers con codigo personalizado (requiere `torch>=2.6` segun las instrucciones de uso parciales de la model card). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Hardware de entrenamiento: NVIDIA RTX PRO 6000 y 8x NVIDIA L40S.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| basically-ai/Pebble-1.5 | 97,5M | 128K configurado (no validado) | Apache 2.0 | Hugging Face, transformers |
| Alternativas de ~100M | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La ventana de contexto de 128K esta configurada pero no validada; el entrenamiento se hizo con secuencias de 4K, por lo que el rendimiento mas alla de esa longitud es incierto.
- Los resultados en ARC-Challenge (25,43%), HellaSwag (33,74%) y las tareas XNLI (en torno al 33%) son bajos en terminos absolutos, lo que refleja la capacidad limitada de un modelo de 100M y aumenta el riesgo de respuestas incorrectas.
- Riesgo de alucinacion alto en conocimiento factual dado el tamano y la calidad de los benchmarks.
- Soporte multilingue restringido a ingles, aleman y chino; el rendimiento en aleman y chino es notablemente inferior al de tareas en ingles comparables.
- Las capacidades multimodales son limitadas: imagenes a 224x224, 49 tokens por imagen y ScienceQA en torno al 41,75%.
- No se documenta soporte de tool calling ni de function calling, lo que limita su integracion en flujos de agentes.
- El modelo requiere codigo personalizado (`custom_code`) y `transformers` con dependencias especificas (torch>=2.6); hay que verificar la ejecucion remota segura antes de usar `trust_remote_code`.
- La ficha del modelo esta recien publicada (creada el 2026-12-28) con 0 descargas y 1 like; no hay evidencia de uso en produccion ni pruebas de estabilidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento citados (algunos con condiciones propias) si se requiere trazabilidad legal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/basically-ai/Pebble-1.5
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset ClimbMix: https://huggingface.co/datasets/OptimalScale/ClimbMix
- Dataset TxT360-v2: https://huggingface.co/datasets/IFM/TxT360-v2
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset OpenThink: https://huggingface.co/datasets/slmconsortium/OpenThink
- Dataset Tulu 3 SFT: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Dataset CodeFeedback: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset The Cauldron: https://huggingface.co/datasets/HuggingFaceM4/the_cauldron
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
