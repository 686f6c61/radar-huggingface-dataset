# ibizaca/cro-magnon-162m-base

## Resumen

cro-magnon-162m-base es un modelo de lenguaje decoder-only de 162,4 millones de parametros desarrollado por ibizaca (Ivan Bizaca) y entrenado desde cero exclusivamente con texto monolingue en croata. Sigue la arquitectura Qwen3 (18 capas, hidden size 768, atencion GQA con 12 cabezas de consulta y 4 de clave/valor, MLP SwiGLU) y utiliza un tokenizador BPE propio de 64.000 entradas denominado cro-bpe-64k. Se publica como modelo base, sin ajuste de instrucciones.

Su relevancia radica en que demuestra que un modelo competitivo para un idioma de bajos recursos como el croata puede entrenarse en una sola GPU de consumo (AMD Radeon RX 7900 XTX) en aproximadamente 6,5 dias, procesando 24,7 mil millones de tokens en una unica pasada. En evaluaciones de bits por byte sobre un holdout de 18.131 documentos croatas obtiene 0,941, mejor que Qwen3-0.6B-Base (1,598) y Gemma-3-270m (1,585), con una sexta parte de los parametros de este ultimo.

La longitud de contexto es de 4.096 tokens, ampliada desde 2.048 durante la fase de decaimiento del learning rate. La licencia Apache 2.0 y el formato safetensors en float32 facilitan su integracion en pipelines de transformers y en despliegues compatibles con text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3): 18 capas, hidden size 768, GQA (12 Q / 4 KV), head size 64, QK-norm, MLP SwiGLU (2.048) |
| Parametros totales | 162.428.928 (embedding compartido con la capa de salida) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (2.048 durante la mayor parte del entrenamiento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en float32; al ser safetensors, admite cuantizacion posterior a GGUF/AWQ mediante herramientas externas, pero el autor no la documenta) |
| Idiomas soportados | croata (hr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), libreria transformers |

## Arquitectura y entrenamiento

El modelo emplea un transformer decoder-only con la misma configuracion arquitectonica que la familia Qwen3: 18 bloques, dimension oculta de 768, atencion con 12 cabezas de consulta y 4 cabezas de clave/valor (GQA), dimension de cabeza 64 y normalizacion QK. La MLP usa SwiGLU con dimension intermedia de 2.048 y el embedding de entrada esta atado a la capa de salida. El vocabulario es de 64.000 tokens con el tokenizador cro-bpe-64k; cada documento de entrenamiento iba precedido del token `<|endoftext|>`, que actua tambien como fin de texto.

El entrenamiento consume 24,7 mil millones de tokens en una unica pasada, extraidos de diez corpus croatas con licencias abiertas (CC0, CC-BY, CC-BY-SA, ODC-By y dominio publico), entre ellos FineWeb-2, ParlaSpeech-HR y Multi-EurLex (texto web, Wikipedia, actas parlamentarias y legislacion de la UE), tras eliminacion de duplicados exactos y casi duplicados. La ventana de contexto fue de 2.048 tokens durante la mayor parte del entrenamiento y se amplio a 4.096 en la fase de decaimiento del learning rate. No se documenta RLHF ni DPO: es un modelo base. El entrenamiento completo se ejecuto en una Radeon RX 7900 XTX en unos 6,5 dias.

## Capacidades

- Generacion de texto continuando una entrada en croata, con fluidez gramatical y de estilo.
- Modelado del lenguaje: util como base para ajuste fino en tareas especificas del croata.
- Razonamiento linguistico basico y puntuacion de plausibilidad de frases (util para clasificacion y evaluacion por log-verosimilitud).
- Capacidades multilingues: solo croata; no hay soporte documentado de otros idiomas.
- Tool calling / function calling: no disponible (modelo base sin ajuste de instrucciones).
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento / thinking: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Evaluacion de tecnicas de entrenamiento de LLM de bajo coste: el modelo sirve como referencia reproducible para experimentar con arquitecturas tipo Qwen3 y configuraciones pequeñas en una sola GPU de consumo.
- Continuacion y autocompletado de texto croata: con una ventana de 4.096 tokens y 0,941 bits/byte en el holdout, generar parrafos coherentes en croata a partir de un prefijo, aunque sin control exacto del contenido.
- Puntuacion y ranking de frases en croata: oficialmente se evalua por log-verosimilitud (acc_norm por byte); el modelo puede usarse como modelo de scoring para clasificacion de opciones multiples, filtrado de calidad de texto o deteccion de frases agramaticales (83,8% en BLiMP-HR).
- Ajuste fino supervisado (SFT) para dominios concretos: al ser Apache 2.0 y 162M de parametros, cabe en una GPU de 8-16 GB para fine-tuning como chat, extraccion de informacion o clasificacion de documentos croatas.
- Generacion de datos sinteticos en croata: util para aumentar corpus de entrenamiento o benchmarking de otros modelos, con revision humana obligatoria por la tasa de alucinacion.
- Miniaturizacion en entornos sin GPU de datacenter: desplegable en CPU o en GPUs modestas para prototipos, demos o tareas de baja latencia como tokenizacion/sugerencia de texto.
- Base para investigacion linguistica del croata: comparacion de rendimiento por bytes y fenomenos gramaticales usando BLiMP-HR y WikiText-2-HR.

## Benchmarks y rendimiento

Bits por byte (menor es mejor), sobre holdout de 18.131 documentos croatas y WikiText-2-HR (traduccion automatica del test de WikiText-2 al croata):

| Modelo | Parametros | Holdout | WikiText-2-HR |
|---|---|---|---|
| cro-magnon-162m-base | 162 M | 0,941 | 1,020 |
| Qwen3-0.6B-Base | 596 M | 1,598 | 1,523 |
| Gemma-3-270m | 268 M | 1,585 | 1,622 |
| EuroLLM-1.7B | 1,66 B | 1,128 | 0,982 |
| concept-memory-140m (solo ingles) | 141,5 M | 2,890 | 2,826 |

Evaluation de opcion multiple (precision en %, `acc_norm` por byte salvo COPA-HR y BLiMP-HR que usan `acc`):

| Modelo | HellaSwag-HR | COPA-HR | Belebele | ARC-Easy-HR | BLiMP-HR |
|---|---|---|---|---|---|
| cro-magnon-162m-base | 32,5 | 61,6 | 30,7 | 37,1 | 83,8 |
| Qwen3-0.6B-Base | 31,9 | 52,0 | 34,9 | 32,0 | 66,6 |
| Gemma-3-270m | 29,3 | 48,4 | 30,6 | 30,2 | 67,2 |
| EuroLLM-1.7B | 40,0 | 58,0 | 36,8 | 40,4 | 74,8 |
| concept-memory-140m (solo ingles) | 29,4 | 51,6 | 33,3 | 28,5 | 51,8 |
| azar (chance) | 25,0 | 50,0 | 25,0 | 25,0 | 50,0 |
| suelo trivial | 25,7 | 52,0 | 27,9 | 26,7 | 50,2 |

Errores estandar aproximados: 0,5 puntos en HellaSwag-HR y BLiMP-HR; 1,0 en ARC-Easy-HR; 1,5 en Belebele; 2,2 en COPA-HR. El autor indica que excluir elementos de benchmark con secuencias de 13 tokens compartidas con el entrenamiento no cambia ningun resultado en mas de 0,3 puntos.

## Requisitos de hardware

- El modelo se publica en float32 con 162,4 M de parametros, lo que supone aproximadamente 0,65 GB de pesos (el repositorio ocupa 0,7 GB). En float16/bf16 serian unos 0,33 GB.
- Una GPU de consumo con 2-4 GB de VRAM es suficiente para inferencia en float32 o float16; cabe ampliamente en una RTX 4090, RTX 3090, RTX 3060 de 12 GB, Radeon RX 7900 XTX u otras de gama media.
- Entrenamiento: el autor realizo el pretraining completo en una AMD Radeon RX 7900 XTX en 6,5 dias, lo que confirma que el modelo cabe en una GPU de consumo tambien para fine-tuning.
- Despliegue: compatible con transformers, text-generation-inference (tag `text-generation-inference`, `endpoints_compatible`), vLLM y conversion a GGUF para llama.cpp/Ollama mediante herramientas comunitarias (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Holdout (bpb) | BLiMP-HR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cro-magnon-162m-base | 162 M | 4.096 | 0,941 | 83,8 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-Base | 596 M | no disponible en esta ficha | 1,598 | 66,6 | no disponible en esta ficha | Hugging Face |
| Gemma-3-270m | 268 M | no disponible en esta ficha | 1,585 | 67,2 | no disponible en esta ficha | Hugging Face |
| EuroLLM-1.7B | 1,66 B | no disponible en esta ficha | 1,128 | 74,8 | no disponible en esta ficha | Hugging Face |

En equivalencia de coste por parametro, cro-magnon-162m-base supera en bits por byte a Qwen3-0.6B-Base y Gemma-3-270m con menos parametros, y en benchmarks croatas gana en COPA-HR y BLiMP-HR a todos los comparados, aunque EuroLLM-1.7B lo supera en HellaSwag-HR, ARC-Easy-HR, Belebele y WikiText-2-HR al ser diez veces mayor.

## Limitaciones y advertencias

- Es un modelo base: no esta ajustado a instrucciones ni a dialogos; responder a preguntas directas requiere ajuste fino posterior.
- Genera texto fluido pero a menudo factualmente incorrecto; riesgo de alucinacion elevado, propio de un modelo de 162M entrenado sobre 24,7B tokens.
- Cobertura de idiomas limitada al croata; no traduce ni mantiene coherencia fuera de ese idioma.
- Ventana de contexto de 4.096 tokens, con solo dos de las fases finales de entrenamiento a esa longitud, por lo que el rendimiento en contextos largos puede degradarse.
- El tokenizador requiere que la entrada empiece por el token `<|endoftext|>`, como en el entrenamiento; omitirlo altera la distribucion.
- Sesgos: al entrenarse con corpus web, Wikipedia, actas parlamentarias y legislacion de la UE, el modelo puede reflejar sesgos de esas fuentes; no se han documentado auditorias de sesgo.
- Licencia Apache 2.0 permite uso comercial, modificacion y redistribucion, con atribucion e inclusion del aviso de licencia.
- En produccion, cualquier salida debe someterse a revision o filtrado automatico y monitorizacion de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibizaca/cro-magnon-162m-base
- Tokenizador cro-bpe-64k: https://huggingface.co/ibizaca/cro-bpe-64k
- Repositorio del proyecto: https://github.com/ibizaca/cro-magnon
- Documentacion de datos: https://github.com/ibizaca/cro-magnon/blob/main/docs/data.md
- Dataset WikiText-2-HR: https://huggingface.co/datasets/ibizaca/wikitext-2-hr
- Dataset ARC-Easy-HR: https://huggingface.co/datasets/ibizaca/arc-easy-hr
- Dataset BLiMP-HR: https://huggingface.co/datasets/ibizaca/blimp-hr
- Benchmark HellaSwag-HR (m_hellaswag): https://huggingface.co/datasets/alexandrainst/m_hellaswag
- Benchmark COPA-HR: https://huggingface.co/datasets/classla/copa_hr
- Benchmark Belebele: https://huggingface.co/datasets/facebook/belebele
- Corpus FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Corpus ParlaSpeech-HR: https://huggingface.co/datasets/classla/ParlaSpeech-HR
- Corpus Multi-EurLex: https://huggingface.co/datasets/coastalcph/multi_eurlex
- Cita BibTeX (Bizaca, 2026): https://github.com/ibizaca/cro-magnon
