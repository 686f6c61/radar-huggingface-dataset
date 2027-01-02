# AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4

## Resumen

KTS-Bilge-9B-Reasoning-NVFP4 es la version cuantizada en NVFP4 de AlperKTS/KTS-Bilge-9B-Reasoning (v3 Apex), un modelo de lenguaje de 9.000 millones de parametros orientado a razonamiento y conversacion en turco e ingles. Lo desarrolla AlperKTS como modelo comunitario independiente construido sobre BILGEM-AI/Bilge-9B-base de TUBITAK BILGEM, y no constituye una publicacion oficial de dicha institucion. Su proposito es ofrecer inferencia de un modelo de razonamiento ajustado al turco con un consumo de memoria reducido.

La cuantizacion NVFP4 empaqueta los pesos en FP4 E2M1 con escalas FP8 E4M3 por grupos de 16 elementos, calibrada con 256 ejemplos en turco e ingles mediante imatrix_mse, y mantiene en BF16 las capas lm_head y embed_tokens. El resultado son 6,31 GiB repartidos en dos shards safetensors, frente a los pesos BF16 del modelo base, y unos 40.960 tokens de contexto en el modelo de origen. Esta pensado para GPUs NVIDIA Blackwell (RTX 5080, RTX 5090 y B200, arquitecturas SM100 y SM120) con vLLM o TensorRT-LLM.

Es relevante ahora porque el ecosistema turco de modelos abiertos de razonamiento sigue siendo reducido y porque las cuantizaciones NVFP4 permiten desplegar modelos de 9B en hardware Blackwell de consumo con una fidelidad numerica superior a la de las cuantizaciones de 4 bits genericas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), decodificacion causal con modo de razonamiento opcional |
| Parametros totales | 9.000 millones (segun denomnacion del modelo; no disponible el desglose verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens en el modelo base BF16; el ejemplo de vLLM recomienda --max-model-len 16384 |
| Tipos de cuantizacion | NVFP4 (nvfp4-pack-quantized): pesos FP4 E2M1 con escalas FP8 E4M3, group_size=16; lm_head y embed_tokens en BF16. Existen tambien variantes BF16, FP8, GGUF, MLX 8-bit y MLX 4-bit |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other") |
| Formato de pesos | safetensors (2 shards de 4 bits, 6,31 GiB totales); otras variantes en GGUF y MLX |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3 y se presenta como un transformer denso de 9.000 millones de parametros con soporte de decodificacion causal y de un modo de razonamiento opcional que se activa mediante el parametro chat_template_kwargs con enable_thinking en valor True o False. El modelo base declara 40.960 tokens de contexto; la cuantizacion no altera la arquitectura, solo el formato numerico de los pesos y de las escalas de cuantizacion.

El proceso de cuantizacion NVFP4 se realizo sobre la version BF16 (v3 Apex) con 256 ejemplos de calibracion en turco e ingles y el algoritmo imatrix_mse, conservando lm_head y embed_tokens en BF16 para mitigar la degradacion en la capa de salida. La model card documenta el conjunto de entrenamiento del modelo base, compuesto por datasets turcos de SFT, razonamiento, tool calling, ciberseguridad y matemticas: MarulAI/Marul-SFT-TR, serhatkagans/turkish-chat-sft-v4, barandinho/turkish-reasoning-distilled-sft, bugrabilge/Bilge-Turkish-CoT-50K, AlicanKiraz0/Turkce-Atlas-Instruct, ytu-ce-cosmos/gsm8k_tr, ituperceptron/turkish-tool-calling, bilalabic/turkish-tool-calling, Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1, erenfazlioglu/turkish-instruct-reasoning-dpo-3.4m, yusufbaykaloglu/helpsteer3-tr, barandinho/DAPO-Math-14k-Turkish y barandinho/turkish-mcq-rlvr. La presencia de datasets DPO, DAPO y RLVR indica fases de optimizacion por preferencias y de refuerzo con recompensas verificables; no se indica el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con calidad especialmente ajustada al turco.
- Modo de razonamiento opcional, activable o desactivable por peticion con enable_thinking. La model card menciona que el bloque de razonamiento va delimitado por etiquetas think.
- Razonamiento matematico y aritmetico de varios pasos, reforzado por datos de GSM8K en turco, DAPO-Math y RLVR de preguntas de opcion multiple.
- Function calling y tool calling mediante el parametro tools, con llamadas devueltas en el modo de etiquetas tool_call; vLLM lo sirve con los parsers qwen3 y hermes.
- Soporte de agentes y razonamiento multipaso, habilitado por el modo de pensamiento y por el soporte de herramientas.
- Conocimiento de seguridad informatica: los datasets de instrucciones de ciberseguridad suponen cobertura de tareas de analisis defensivo y explicacion de conceptos.
- Cumplimiento de instrucciones conversacionales, medido en IFEval-TR.
- Comprension lectora multilingue mediante Belebele-TR.

## Casos de uso

- Atencion al cliente automatica en turco: el modelo puede mantener conversaciones multiturno con un contexto de hasta 40.960 tokens, suficiente para incluir el historial completo de una incidencia y la documentacion asociada, y responde en el idioma del usuario sin traductores intermedios.
- Tutor de matematicas en turco: gracias al modo de razonamiento y a los datos de GSM8K-TR y DAPO-Math, el modelo puede desglosar problemas de varios pasos y mostrar el razonamiento antes de la respuesta final, util para plataformas educativas en centros turcofonos.
- Automatizacion de tareas con function calling: con el parametro tools y el parser hermes de vLLM, el modelo puede invocar APIs internas (calendario, bases de datos, sistemas de tickets) y encadenar llamadas dentro de un agent workflow.
- Procesamiento de documentacion juridica o administrativa turca: la ventana de contexto larga permite analizar contratos o normativas extensas y responder preguntas puntuales sobre clausulas concretas.
- Analisis defensivo de seguridad informatica: la model card documenta entrenamiento en datasets de ciberseguridad (Trendyol y Fenrir v2.1), lo que permite generar explicaciones de vulnerabilidades, resumenes de logs y recomendaciones de configuracion para equipos de operaciones.
- Evaluacion libre de tokens en GPUs Blackwell de consumo: con 6,31 GiB de pesos, un investigador puede desplegar el modelo en una RTX 5080 o RTX 5090 con vLLM o TensorRT-LLM y ejecutar experimentos de razonamiento en turco sin acceso a centro de datos.
- Generacion de codigo asistida con explicaciones en turco: util para integraciones de IDE orientadas a desarrolladores turcos, con capacidad de razonamiento previo antes de emitir el codigo.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo base BF16 (AlperKTS/KTS-Bilge-9B-Reasoning, v3 Apex), no a la version NVFP4. El protocolo ipekbayrak/bilge-benchmark-audit emplea lm-eval y vLLM, greedy (temperature=0.0), repetition_penalty=1.0 y modo de razonamiento desactivado.

| Test | Metrica / ajuste | v3 Apex (BF16) |
|---|---|---:|
| HellaSwag-TR | acc_norm (0-shot) | 64,74 % |
| TurkishMMLU | 0-shot / 5-shot | 41,44 % / 48,44 % |
| Belebele-TR | 0-shot | 74,22 % |
| PIQA-TR | acc_norm (0-shot) | 73,07 % |
| ARC-TR | MC / acc_norm (0-shot) | 71,16 % / 46,50 % |
| GSM8K-TR | 5-shot base (strict / flex) | 59,67 % / 60,05 % |
| IFEval-TR | prompt / inst (strict) | 40,29 % / 50,57 % |

La model card anuncia ademas una segunda tabla de resultados del modelo BF16 con modo de razonamiento activo, medida con vLLM, seed=42 y repetition_penalty=1.0 sobre los conjuntos completos, pero los valores no aparecen en la informacion proporcionada. No se han publicado resultados propios de la version NVFP4 ni comparativas con modelos externos.

## Requisitos de hardware

- VRAM estimada: los pesos NVFP4 ocupan 6,31 GiB. Con el contexto a 16.384 tokens y una cache KV en BF16 el consumo total se situa en el rango de 10-16 GiB, dependiendo del numero de secuencias concurrentes; no se ha publicado una medicion oficial de VRAM pico.
- GPU objetivo declaradas: NVIDIA Blackwell, es decir RTX 5080, RTX 5090 y B200 (SM100 y SM120). El formato NVFP4 requiere hardware Blackwell para ejecutarse de forma nativa.
- GPU de consumo: cabe en RTX 5080 (16 GB) y RTX 5090 (32 GB). No es ejecutable en GPUs Ampere o Ada en formato NVFP4 nativo; para esas placas el autor publica variantes BF16, FP8 y GGUF.
- Opciones de despliegue: vLLM con --reasoning-parser qwen3, --enable-auto-tool-choice y --tool-call-parser hermes; TensorRT-LLM con trtllm-serve y --backend pytorch; tambien cuenta con variantes GGUF para llama.cpp/Ollama y variantes MLX 8-bit/4-bit para Apple Silicon. El modelo esta etiquetado como compatible con endpoints y text-generation-inference.
- Latencia y throughput: no disponibles. No se han publicado cifras oficiales para la version NVFP4.
- Ajustes de generacion recomendados: repetition_penalty=1.0 en todos los modos (valores superiores degradan los sufijos turcos y el bloque de razonamiento); con el razonamiento activado, presence_penalty=0.5, temperature=0.6, top_p=0.95 y top_k=20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato NVFP4 |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Reasoning-NVFP4 | 9.000 M | 40.960 | tr, en | bilge-community-1.0 | Si |
| AlperKTS/KTS-Bilge-9B-Reasoning (BF16) | 9.000 M | 40.960 | tr, en | bilge-community-1.0 | No (mismo modelo sin cuantizar) |
| AlperKTS/KTS-Bilge-9B-Reasoning (FP8, GGUF, MLX) | 9.000 M | 40.960 | tr, en | bilge-community-1.0 | No (otras cuantizaciones) |
| BILGEM-AI/Bilge-9B-base | 9.000 M | no disponible | no disponible | no disponible | No (modelo base) |

No se dispone de datos de benchmarks ni de comparativas publicadas frente a modelos externos de la misma categoria, por lo que no es posible establecer una comparativa de rendimiento con alternativas turcas o multilingues. Tampoco se dispone de informacion sobre el rendimiento de la variante NVFP4 frente a la BF16, que seria la referencia natural para evaluar la perdida por cuantizacion.

## Limitaciones y advertencias

- Alucinacion: como cualquier modelo generativo de 9.000 millones de parametros, puede producir afirmaciones inexactas con seguridad. El modo de razonamiento mejora la coherencia, pero no elimina el riesgo.
- Rendimiento solo en turco e ingles: no hay soporte declarado para otros idiomas, y el uso en castellano no esta respaldado por los datos de entrenamiento.
- Sesgo por composicion del dataset: el entrenamiento proviene de datasets comunitarios turcos de SFT, razonamiento y ciberseguridad, con una distribucion no auditada; pueden aparecer sesgos culturales o de dominio.
- Licencia: bilge-community-1.0 no es una licencia permisiva estandar; es necesario revisar LICENSE antes de cualquier uso comercial o redistribucion. La model card aclara que es un modelo comunitario construido sobre Bilge-9B-base y no una publicacion oficial de TUBITAK BILGEM.
- Dependencia de hardware: el formato NVFP4 exige GPUs NVIDIA Blackwell (SM100/SM120). En GPUs anteriores hay que recurrir a las variantes BF16, FP8 o GGUF, con mayor consumo de memoria.
- Como no se han publicado resultados de benchmark de la propia version NVFP4, la fidelidad de la cuantizacion frente al modelo BF16 no esta verificada de forma publica.
- Punto critico de configuracion: con repetition_penalty mayor que 1.0 se han observado degradaciones en los sufijos turcos y en el bloque de razonamiento; el parametro debe fijarse en 1.0.
- Contexto efectivo: aunque el modelo base declara 40.960 tokens, los ejemplos oficiales de despliegue limitan max-model-len a 16.384; no hay medicion publicada de rendimiento a contextos largos.
- No se han publicado mediciones de latencia ni de throughput, lo que dificulta estimar costes en produccion.

## Enlaces

- Modelo NVFP4: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- Modelo base BF16 (v3 Apex): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Variante GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Variante FP8: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Variante MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Modelo base de BILGEM: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Cuaderno Colab de ejemplo: https://colab.research.google.com/gist/alperktt/73b535507abbc667cf8b9df4f0523bbf/KTS_Bilge_9B_Reasoning_Colab.ipynb
- Repositorio de auditoria de benchmarks: https://github.com/ipekbayrak/bilge-benchmark-audit
