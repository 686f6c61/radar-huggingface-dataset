# FINAL-Bench/Darwin-4B-Opus

## Resumen

Darwin-4B-Opus es un modelo de lenguaje y vision (image-text-to-text) publicado por FINAL-Bench, construido mediante la fusion de dos modelos derivados de la familia Gemma 4: `google/gemma-4-E4B-it` (denominado "Father") y `arsovskidev/Gemma-4-E4B-Claude-4.6-Opus-Reasoning-Distilled` (denominado "Mother"). El resultado es un modelo con arquitectura MoE de Gemma 4 (Gemma4ForConditionalGeneration), aproximadamente 4.000 millones de parametros activos y una ventana de contexto de 128.000 tokens, orientado a tareas de razonamiento con modo "thinking".

La propuesta tecnica diferencial es el motor de fusion "Darwin V6", que realiza un diagnostico a nivel de tensor (Model Diagnostic Scan) de ambos modelos progenitores antes de fusionarlos y asigna una proporcion de mezcla independiente a cada tensor, en lugar de aplicar un ratio uniforme como hacen herramientas convencionales tipo mergekit con DARE-TIES. Segun el autor, esto permite preservar mejor las capacidades especializadas del modelo "Mother" (destilacion de razonamiento de Claude Opus 4.6) sin degradar la base generalista del "Father".

Es relevante ahora porque ocupa el segmento de modelos pequenos con razonamiento explicito y contexto largo, pensado para despliegue en el borde, prototipado rapido y entornos con recursos limitados. La model card lo posiciona como el miembro mas pequeno de la familia Darwin Opus, con licencia Apache 2.0 y soporte multimodal heredado de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma4ForConditionalGeneration), image-text-to-text |
| Parametros totales | 7.996.156.490 (segun safetensors) |
| Parametros activos | aproximadamente 4B (denominado "Gemma 4 Expert 4B MoE"); no se detalla el reparto exacto por experto |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | no disponible (el repo principal es BF16; no se listan GGUF ni otras cuantizaciones para este modelo concreto) |
| Idiomas soportados | en, ko, ja, zh, multilingual (la model card menciona 140+ idiomas heredados de Gemma 4) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es el producto de una fusion de pesos entre dos modelos Gemma 4 Expert 4B. La arquitectura subyacente es la de Gemma 4, un transformer con mezcla de expertos (MoE) y envoltorio multimodal que permite entrada de imagen y texto. El contexto maximo es de 128.000 tokens y el modelo se distribuye en BF16 con un tamano de repositorio de 16 GB.

El proceso de construccion, segun el autor, consiste en un escaneo diagnostico de ambos progenitores a nivel de tensor (MDS) que perfila la activacion y especializacion de cada capa; el "Mother" muestra una concentracion fuerte de activacion en capas tardias para razonamiento y codigo, mientras que el "Father" es un generalista mas equilibrado. A partir de ese perfil, el motor Darwin V6 aplica operaciones directas de tensor en PyTorch (sin dependencia de mergekit) asignando un ratio independiente por tensor. No se documentan en la informacion disponible detalles sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO adicionales; la parte de razonamiento proviene de la destilacion ya presente en el modelo "Mother".

## Capacidades

- Generacion de texto conversacional y razonamiento con modo "thinking" (etiquetas think) heredado de la destilacion de Claude Opus 4.6.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de comprension visual ademas de lenguaje.
- Razonamiento cientifico y analitico reforzado por el progenitor destilado.
- Generacion y analisis de codigo, con activacion concentrada en capas tardias segun el diagnostico del autor.
- Capacidades multilingues: ingles, coreano, japones y chino declarados, con soporte mas amplio heredado de Gemma 4.
- Contexto largo de hasta 128.000 tokens para conversaciones multi-turno y documentos extensos.
- Soporte de tool calling y function calling: no documentado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modo thinking facilita cadenas de razonamiento, pero no se detalla integracion agentica.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: con aproximadamente 4B parametros activos y pesos BF16 de 16 GB, se puede levantar en una sola GPU de gama alta o en varias consumer para iterar sobre prompts y flujos sin coste de infraestructura elevado.
- Despliegue en el borde y entornos con recursos limitados: al ser el miembro mas pequeno de la familia Darwin Opus, encaja en estaciones de trabajo con una GPU de 24 GB o en servidores modestos, manteniendo contexto de 128K para documentos largos.
- Analisis de documentos con imagenes: gracias al pipeline image-text-to-text, se pueden procesar capturas, diagramas o formularios junto con texto en una misma ventana de contexto.
- Razonamiento cientifico y tecnico asistido: la destilacion de razonamiento del progenitor "Mother" lo hace adecuado para explicar conceptos, resolver problemas de fisica o matematicas de nivel intermedio y generar analisis estructurados.
- Generacion y revision de codigo en flujos de desarrollo: util para autocompletado, explicacion de fragmentos y refactorizacion en pipelines internos, aunque sin garantias documentadas de tool calling.
- Traduccion y atencion multilingue: con soporte declarado de ingles, coreano, japones y chino, sirve para internacionalizacion de contenidos y soporte a usuarios en esos idiomas.
- Experimentacion en investigacion de fusion de modelos: como ejemplo reproducible de la tecnica Darwin V6 (ratios por tensor), es un caso de estudio para quienes investigan model merging y destilacion de razonamiento.

## Benchmarks y rendimiento

| Benchmark | Darwin-4B-Opus | Condicion |
|---|---|---|
| ARC-Challenge | 82,92 % | loglikelihood, zero-shot |

El autor advierte que la arquitectura Gemma 4 tiene compatibilidad limitada con el metodo de loglikelihood de lm-eval debido a su envoltorio multimodal, y que solo la evaluacion generativa produce resultados validos para modelos basados en Gemma 4. La evaluacion extendida con Majority Voting esta anunciada pero no publicada en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas para contexto largo.
- GPU recomendadas: A100 40/80 GB, H100 para servicio concurrente; RTX 4090 (24 GB) para uso individual en BF16 con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 (24 GB) y previsiblemente en GPUs de 16 GB solo con cuantizacion, que no esta documentada para este modelo.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible, y al no haber GGUF oficial para esta variante, llama.cpp requeriria conversion propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Darwin-4B-Opus | ~8B totales, ~4B activos (MoE) | 128K | Apache 2.0 | Fusion Darwin V6, multimodal, ARC-Challenge 82,92 % |
| google/gemma-4-E4B-it | ~8B totales, ~4B activos (MoE) | 128K | Gemma (terminos propios) | Progenitor generalista, multimodal |
| arsovskidev/Gemma-4-E4B-Claude-4.6-Opus-Reasoning-Distilled | ~8B totales, ~4B activos (MoE) | 128K | no disponible | Progenitor con destilacion de razonamiento de Claude Opus 4.6 |
| Darwin-9B-Opus (misma familia) | mayor que 4B | no disponible | Apache 2.0 (presumible) | Version superior de la familia, segun enlaces de la model card |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El unico benchmark publicado es ARC-Challenge en zero-shot con loglikelihood; no hay evidencia publica sobre MMLU, codigo, matematicas ni evaluacion generativa completa.
- La evaluacion de modelos Gemma 4 con lm-eval es problematica por el envoltorio multimodal; los resultados pueden no ser directamente comparables con los de otros modelos.
- Riesgo de alucinacion inherente a un modelo de ~4B activos: la destilacion de razonamiento no elimina la tendencia a inventar hechos en dominios especializados.
- Sesgos: no documentados por el autor; al heredar datos de Gemma 4, arrastra los sesgos de ese corpus, no auditados en esta ficha.
- Cobertura idiomatica declarada limitada a en, ko, ja, zh y "multilingual"; el rendimiento real en castellano no esta verificado.
- No hay cuantizaciones oficiales (GGUF, AWQ, GPTQ) para esta variante, lo que limita el despliegue en hardware consumer de menos de 16 GB.
- Soporte de tool calling, agentes y function calling no documentado: no debe asumirse en produccion sin validacion propia.
- Aunque la licencia es Apache 2.0, la procedencia de los pesos (Gemma 4 y un modelo destilado de Claude) puede plantear dudas sobre la cadena de licencias; conviene revisar los terminos de los modelos base antes de uso comercial.
- Modelo con 86 descargas y 34 likes en el momento de la consulta: comunidad pequena, sin validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-4B-Opus
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base destilado: https://huggingface.co/arsovskidev/Gemma-4-E4B-Claude-4.6-Opus-Reasoning-Distilled
- Darwin-4B-David (Gen2): https://huggingface.co/FINAL-Bench/Darwin-4B-David
- Darwin-4B-Genesis (Gen3): https://huggingface.co/FINAL-Bench/Darwin-4B-Genesis
- Darwin-9B-Opus: https://huggingface.co/FINAL-Bench/Darwin-9B-Opus
- Demo Darwin-9B-Opus: https://huggingface.co/spaces/FINAL-Bench/Darwin-9B-Opus
- Darwin-31B-Opus: https://huggingface.co/FINAL-Bench/Darwin-31B-Opus
- Demo Darwin-31B-Opus: https://huggingface.co/spaces/FINAL-Bench/Darwin-31B-Opus
- Darwin-35B-A3B-Opus: https://huggingface.co/FINAL-Bench/Darwin-35B-A3B-Opus
- Demo Darwin-35B-A3B-Opus: https://huggingface.co/spaces/FINAL-Bench/Darwin-35B-A3B-Opus
- GGUF Q8 oficial: https://huggingface.co/FINAL-Bench/Darwin-35B-A3B-Opus-Q8-GGUF
- GGUF de bartowski: https://huggingface.co/bartowski/FINAL-Bench_Darwin-35B-A3B-Opus-GGUF
- Leaderboard FINAL Bench: https://huggingface.co/spaces/FINAL-Bench/Leaderboard
- Leaderboard ALL Bench: https://huggingface.co/spaces/FINAL-Bench/all-bench-leaderboard
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- POCKET Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Paper referenciado (arxiv:2311.03099): https://arxiv.org/abs/2311.03099
- Paper referenciado (arxiv:2605.14386): https://arxiv.org/abs/2605.14386
