# CaveduckAI/DuckBERT-base

## Resumen

DuckBERT-base es un encoder de 312 millones de parámetros desarrollado por Warp Space Inc. (CaveduckAI), la empresa detrás de la plataforma de personajes de IA Caveduck. El modelo parte de jhu-clsp/mmBERT-base, un encoder multilingüe de arquitectura ModernBERT, y aplica una estrategia de *tokenizer swap*: sustituye el tokenizador Gemma 2 (256K) por el de Gemma 3 (262K) y continúa el preentrenamiento con objetivo de masked language modeling durante 132 mil millones de tokens. El resultado es un encoder especializado en coreano, chino, japonés e inglés que reduce el número de tokens necesarios para representar texto coreano en un 27,3% y chino en un 12,0%.

La motivación técnica es sólida: el tokenizador Gemma 2 inserta un espacio de prefijo delante de los tokens, lo que desalinea los límites de token con los límites de palabra en idiomas sin espaciado (chino, japonés) y en coreano, cuyas reglas de espaciado difieren del inglés. Esto perjudica tareas sensibles a los límites como NER, detección de spans o segmentación. El cambio de vocabulario rompe la tabla de embeddings, por lo que el autor reinicializa los nuevos embeddings a partir de tokens solapados y medias de sub-tokens, y después preentrena en tres fases hasta transferir el conocimiento del modelo original al nuevo vocabulario.

El modelo es relevante ahora porque demuestra que un ajuste de tokenizador con preentrenamiento continuado puede mejorar tareas downstream en idiomas CJK sin aumentar el tamaño del modelo, y porque publica una evaluación comparativa controlada frente a su modelo base en 16 tareas. Está pensado como backbone para clasificación ligera, moderación y etiquetado de secuencias dentro de la plataforma Caveduck, y se distribuye con licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, masked language modeling) |
| Parámetros totales | 312.511.745 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 posiciones máximas |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente fp32/bf16; no se documentan cuantizaciones GGUF) |
| Idiomas soportados | coreano (ko), chino (zh), japonés (ja), inglés (en), multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,9 GB) |

## Arquitectura y entrenamiento

La arquitectura es ModernBERT, un encoder transformer con atención bidireccional, orientada a tareas de comprensión (fill-mask, clasificación, NER, similitud semántica). El modelo hereda la estructura de mmBERT-base (307M parámetros) y añade unos 5M parámetros adicionales por el nuevo vocabulario del tokenizador Gemma 3 (262K entradas). El objetivo de entrenamiento es masked language modeling con longitud de secuencia 512, aproximadamente 1M de tokens por paso, autocast en bf16 y FlashAttention-2.

El entrenamiento se organiza en tres fases. La fase 1 (estabilización de embeddings) entrena solo los embeddings de tokens y la cabeza MLM con 2B tokens a learning rate 1e-4 con decaimiento coseno. La fase 2 (adaptación completa) entrena todos los parámetros con 30B tokens a 8e-5. La fase 3 (aumento de dominio) entrena todos los parámetros con 100B tokens a 8e-5, con decaimiento en los últimos 20B y reducción de la tasa de enmascaramiento del 30% al 15% en esa cola. En todas las fases la tasa de enmascaramiento inicial es del 30%. El hardware empleado fueron 4 GPU NVIDIA H200 en DDP sobre kt cloud AI Nexus, con un throughput de unos 600k tokens/s. La pérdida MLM en held-out promediada sobre los cuatro idiomas baja de 1,65 tras la fase 2 a 1,22 tras la fase 3.

Los datos de las fases 1 y 2 (32B tokens) provienen de FineWeb2 (`kor_Hang`, `cmn_Hani`, `jpn_Jpan`), Wikipedia en ko/zh/ja y FineWeb-edu para inglés. La fase 3 (100B tokens) añade HPLT v2 para coreano, chino y japonés, DCLM-baseline para inglés y corpus coreanos de AI Hub (libros, relatos, literatura clásica), construidos mediante proyectos de la National Information Society Agency de Corea (NIA). El framework es PyTorch con Transformers y Datasets de Hugging Face.

## Capacidades

- Generación de representaciones contextuales bidireccionales para texto en coreano, chino, japonés e inglés.
- Relleno de máscaras (fill-mask): predice tokens enmascarados en una secuencia, pipeline nativo del modelo.
- Clasificación de secuencias: análisis de sentimiento, clasificación temática, detección de intención, moderación de contenido.
- Etiquetado de secuencias (NER, detección de spans, segmentación), con mejora específica en coreano (KLUE-NER F1 91,2 frente a 89,7 del base).
- Similitud semántica y inferencia de lenguaje natural (NLI), con resultados medidos en KLUE-STS, KLUE-NLI, JGLUE y CLUE.
- Capacidades multilingües limitadas a los cuatro idiomas declarados; no se documenta soporte para otras lenguas.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking: es un encoder, no un modelo generativo.
- No dispone de capacidades de visión ni audio.
- No se documenta decodificación especulativa ni atención lineal más allá de FlashAttention-2 durante el entrenamiento.

## Casos de uso

- Moderación de contenido en plataformas de personajes de IA: el modelo actúa como backbone de clasificadores ligeros que etiquetan mensajes de usuario en coreano, chino, japonés e inglés; su ventana de 8.192 posiciones permite clasificar conversaciones multi-turno completas sin truncar.
- Reconocimiento de entidades nombradas en coreano: la mejora en KLUE-NER (F1 91,2) y la reducción del 27,3% de tokens coreanos lo hacen adecuado para extraer entidades de reseñas, noticias o textos de soporte con menor coste de cómputo por documento.
- Clasificación temática de tickets de soporte en CJK: con KLUE-TC macro F1 de 82,3 y CLUE TNEWS de 55,8, se puede enrutar automáticamente consultas de usuarios hacia el equipo adecuado en coreano, chino y japonés.
- Búsqueda semántica y deduplicación de documentos: los embeddings del encoder permiten construir índices vectoriales para recuperación en corpus multilingües CJK, con la ventaja de que el texto coreano ocupa un 27,3% menos de tokens en el índice.
- Detección de similitud y parafraseo para control de calidad de contenido generado: con KLUE-STS Pearson 92,5 y JGLUE JSTS 91,9, se puede comparar respuestas generadas con respuestas de referencia para filtrar duplicados o derivas.
- Análisis de sentimiento y opinión en reseñas de productos: fine-tuning sobre KLUE-NLI (85,8 de accuracy) o CLUE AFQMC (75,0) permite clasificar polaridad y detectar contradicciones en reseñas coreanas y chinas.
- Etiquetado de secuencias para extracción de información en literatura y libros coreanos: los corpus de AI Hub usados en la fase 3 incluyen libros, relatos y literatura clásica, lo que favorece tareas de NER y segmentación sobre ese dominio.
- Backbone para pipelines de moderación en tiempo real: al ser un encoder de 312M parámetros, la inferencia es mucho más barata que la de un modelo generativo del mismo orden, lo que permite desplegarlo en CPU o GPU de gama media para clasificación por lotes.

## Benchmarks y rendimiento

Los resultados provienen de una comparación controlada entre mmBERT-base y DuckBERT-base con un protocolo reducido: pesos en fp32, fine-tuning con los ficheros de tokenizador de cada repo, 20k muestras de entrenamiento por tarea, 3 épocas, batch 32, mejor de dos learning rates (3e-5 y 5e-5), entradas truncadas a 512 tokens y evaluación sobre hasta 3k muestras held-out. Las puntuaciones están multiplicadas por 100 y provienen de una sola semilla; diferencias inferiores a 0,5 en una tarea se consideran ruido. El autor advierte que no son comparables con números de leaderboards.

| Tarea | Idioma | Métrica | mmBERT-base | DuckBERT-base | Δ |
|---|---|---|---|---|---|
| KLUE-TC | ko | macro F1 | 81,3 | 82,3 | +1,0 |
| KLUE-NLI | ko | accuracy | 84,4 | 85,8 | +1,4 |
| KLUE-STS | ko | Pearson | 91,5 | 92,5 | +1,0 |
| KLUE-NER | ko | F1 | 89,7 | 91,2 | +1,5 |
| WikiAnn ko | ko | F1 | 88,5 | 87,9 | -0,6 |
| JGLUE MARC-ja | ja | accuracy | 95,9 | 96,1 | +0,2 |
| JGLUE JNLI | ja | accuracy | 91,1 | 92,1 | +1,0 |
| JGLUE JSTS | ja | Pearson | 92,2 | 91,9 | -0,3 |
| WikiAnn ja | ja | F1 | 68,8 | 70,2 | +1,4 |
| CLUE TNEWS | zh | accuracy | 54,6 | 55,8 | +1,2 |
| CLUE OCNLI | zh | accuracy | 74,3 | 74,6 | +0,3 |
| CLUE CMNLI | zh | accuracy | 78,5 | 79,0 | +0,5 |
| CLUE AFQMC | zh | accuracy | 74,0 | 75,0 | +1,0 |
| WikiAnn zh | zh | F1 | 77,2 | 78,2 | +1,0 |
| XNLI en | en | accuracy | 84,1 | 82,9 | -1,2 |
| WikiAnn en | en | F1 | 83,1 | 81,8 | -1,3 |

Promedios por idioma:

| Idioma | mmBERT-base | DuckBERT-base | Δ |
|---|---|---|---|
| Coreano (5 tareas) | 87,1 | 87,9 | +0,8 |
| Japonés (4 tareas) | 87,0 | 87,6 | +0,6 |
| Chino (5 tareas) | 71,7 | 72,5 | +0,8 |
| ko + ja + zh (14 tareas) | 81,6 | 82,3 | +0,7 |
| Inglés (2 tareas) | 83,6 | 82,3 | -1,3 |

DuckBERT-base supera a su modelo base en 12 de las 14 tareas CJK, con retrocesos en WikiAnn ko (-0,6), JGLUE JSTS (-0,3) y en las dos tareas inglesas (XNLI -1,2 y WikiAnn en -1,3). El autor atribuye el retroceso en inglés a la pérdida de capacidad por el cambio de tokenizador y al foco del preentrenamiento en CJK.

## Requisitos de hardware

- VRAM estimada para inferencia: con 312M parámetros, en fp32 ocupa aproximadamente 1,25 GB de pesos; en bf16/fp16 unos 0,63 GB; una cuantización a 8 bits lo dejaría en torno a 0,31 GB. No se publican cuantizaciones oficiales, por lo que estas cifras son estimaciones a partir del número de parámetros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32 en batch pequeño. Para fine-tuning, una RTX 4090 (24 GB) es suficiente para batch 32 a 512 tokens en bf16; para entrenamiento a mayor escala se usaron 4× H200 en el preentrenamiento original.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090, así como en GPUs de portátil con 6-8 GB para inferencia en batch pequeño.
- Opciones de despliegue: Transformers (pipeline `fill-mask`), vLLM no aplica de forma nativa a encoders de este tipo, llama.cpp/Ollama no ofrecen soporte documentado para ModernBERT, TGI puede servir el modelo como encoder con tareas de clasificación. Para producción de clasificación se recomienda ONNX Runtime o TorchScript.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor solo reporta throughput de entrenamiento (unos 600k tokens/s en 4× H200).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| DuckBERT-base | 312M | 8.192 | ko, zh, ja, en | MIT | Tokenizador Gemma 3, preentrenamiento continuado 132B tokens |
| jhu-clsp/mmBERT-base | 307M | 8.192 | multilingüe | no disponible en la información | Modelo base; tokenizador Gemma 2 (256K) |
| XLM-RoBERTa base | 278M | 512 | multilingüe (100 idiomas) | MIT | Encoder multilingüe clásico, contexto mucho menor |
| ModernBERT-base | 149M | 8.192 | principalmente inglés | Apache 2.0 | Referencia arquitectónica; no especializado en CJK |

La comparación más directa es con mmBERT-base, del que DuckBERT-base hereda arquitectura y conocimiento. Frente a XLM-RoBERTa base, DuckBERT ofrece el doble de contexto (8.192 frente a 512) y un tokenizador más eficiente para CJK, aunque XLM-R cubre muchos más idiomas. No se dispone de datos de benchmarks de XLM-RoBERTa o ModernBERT-base en la información proporcionada para comparar rendimiento de forma directa.

## Limitaciones y advertencias

- El modelo es un encoder de masked language modeling, no un modelo generativo: no produce texto libre ni mantiene conversaciones, y no soporta tool calling ni razonamiento multi-paso.
- Los benchmarks publicados usan un protocolo reducido (20k muestras, 3 épocas, una sola semilla) y el propio autor advierte que no son comparables con números de leaderboards; las diferencias inferiores a 0,5 en una tarea deben tratarse como ruido.
- Retroceso medido en inglés: XNLI baja 1,2 puntos y WikiAnn en baja 1,3 respecto a mmBERT-base, por lo que para tareas puramente inglesas el modelo base puede ser preferible.
- Retroceso en WikiAnn ko (-0,6) y JGLUE JSTS (-0,3): no hay mejora universal en todas las tareas CJK.
- Cobertura lingüística limitada a coreano, chino, japonés e inglés; no se documenta rendimiento en otras lenguas y el preentrenamiento se centró en esos cuatro idiomas.
- Riesgo de sesgo y alucinación: al ser un encoder, no genera texto y el riesgo de alucinación se traslada a las cabezas de clasificación que se le añadan; los sesgos de los corpus web (FineWeb2, HPLT v2, DCLM) pueden propagarse a las representaciones.
- El modelo se entrenó con corpus web y con corpus de AI Hub procedentes de proyectos de la NIA; no se detalla la composición exacta ni los filtros de calidad aplicados, lo que dificulta auditar sesgos.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las licencias de los datasets de entrenamiento (FineWeb2, HPLT v2, DCLM, Wikipedia, AI Hub) si se redistribuye el modelo o derivados.
- No se publican cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni guías de despliegue en llama.cpp u Ollama; el soporte de producción se limita a Transformers y, presumiblemente, ONNX.
- El repositorio tiene pocas descargas (195) y ningún like en el momento de la consulta, lo que indica adopción todavía muy limitada y poca validación externa independiente.
- El modelo se creó en noviembre de 2026 y se actualizó a finales de ese mismo mes; no hay historial de versiones ni issues públicos que permitan evaluar su estabilidad a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaveduckAI/DuckBERT-base
- Modelo base jhu-clsp/mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Web de Caveduck / Warp Space Inc.: https://caveduck.io
- Paper de referencia (arXiv:2509.06888): https://arxiv.org/abs/2509.06888
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset HPLT v2: https://huggingface.co/datasets/HPLT/HPLT2.0_cleaned
- Dataset DCLM-baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset FineWeb-edu-score-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu-score-2
- Resultados de evaluación en el repo: https://huggingface.co/CaveduckAI/DuckBERT-base/tree/main/evaluation
