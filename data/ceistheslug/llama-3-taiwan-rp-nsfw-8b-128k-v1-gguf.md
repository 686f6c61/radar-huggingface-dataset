# Ceistheslug/Llama-3-Taiwan-RP-NSFW-8B-128k-v1-GGUF

## Resumen

Llama-3-Taiwan-RP-NSFW-8B-128k-v1 es un ajuste fino (fine-tuning) del modelo yentinglin/Llama-3-Taiwan-8B-Instruct-128k, desarrollado por el usuario Ceistheslug, orientado a roleplay conversacional en chino tradicional de Taiwan con contexto largo y contenido para adultos. El modelo parte de la arquitectura Llama 3 de Meta (8.030 millones de parametros) y hereda la ventana de contexto extendida de 131.072 tokens del modelo base taiwanes, que a su vez aplica tecnicas de extension de RoPE sobre Llama 3.

El problema que aborda es la falta de modelos de roleplay que mantengan un chino tradicional genuino de Taiwan sin contaminacion de chino simplificado, algo frecuente en fusiones de pesos y en ajustes derivados de corpus continentales. Para ello, el autor entrena mediante QLoRA de 4 bits sobre un corpus de 9.086 conversaciones multirroldo (unos 34 millones de tokens) compuesto en un 81,4% por datos nativos en chino tradicional y un 18,6% por dialogos NSFW traducidos y localizados desde japones e ingles.

Es relevante ahora por su combinacion poco habitual de tres factores: contexto nativo de 128K tokens preservado tras el ajuste, un sesgo deliberado hacia el chino tradicional de Taiwan y un enfasis en narrativa natural con baja tasa de rechazos. Se distribuye unicamente en formato GGUF con cinco niveles de cuantizacion, pensado para inferencia local en llama.cpp, LM Studio y SillyTavern. El repositorio ocupa 41,9 GB y no registra descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), ajuste QLoRA sobre modelo base |
| Parametros totales | 8.030.277.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (max_position_embeddings = 131072, rope.freq_base = 15296098.0) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Chino tradicional de Taiwan (zh); el modelo base incluye capacidades bilingues chino-ingles, pero el ajuste esta especializado en zh-TW |
| Licencia | Llama 3 Community License (Meta) |
| Formato de pesos | GGUF (unico formato publicado) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3 con 8.030 millones de parametros, construido sobre yentinglin/Llama-3-Taiwan-8B-Instruct-128k, una variante taiwanesa del Llama 3 8B que extiende el contexto hasta 131.072 tokens mediante ajuste del parametro rope.freq_base. El ajuste se realizo con Unsloth en configuracion QLoRA de 4 bits: rango r=16, lora_alpha=32, adaptadores aplicados a todas las capas lineales (q, k, v, o, gate, up, down_proj), precision bf16 y optimizador adamw_8bit. Posteriormente los adaptadores se fusionaron de forma no destructiva sobre los pesos BF16 originales en CPU mediante merge_and_unload, verificando que los parametros RoPE de 128K se conservaban intactos.

El corpus de entrenamiento consta de 9.086 conversaciones multirroldo, aproximadamente 34 millones de tokens, con una mediana de 3.824 tokens por conversacion y un maximo de 8.192 tokens (todas las muestras caben en ese limite). La composicion final es un 81,4% de datos nativos en chino tradicional (5.794 segmentos de silicon-based-girlfriend-dataset, 800 de role-play-chinese y 800 de Traditional_Chinese_roleplay_chat_Dataset) y un 18,6% de dialogos NSFW localizados desde japones e ingles (1.692 segmentos de tres datasets de Aratako y sinhal). El preprocesado incluyo conversion OpenCC s2twp a taiwanes, sustitucion de lexico continental, filtrado de rechazos, bucles, fugas de prompt y pseudonimos sin traducir, y deduplicacion cruzada entre datasets. El entrenamiento fue de una sola epoca (568 pasos, batch efectivo de 16, LR coseno de 1,5e-4) con loss calculada solo sobre las respuestas del asistente (train_on_responses_only), alcanzando una loss final de 1,065. No se aplico abliteration ni tecnicas de eliminacion de rechazos; la baja tasa de rechazo se atribuye al propio corpus.

## Capacidades

- Generacion de texto conversacional multirroldo en chino tradicional de Taiwan, con registro narrativo y de roleplay.
- Roleplay de personaje sostenido en conversaciones largas, con coherencia de persona a lo largo de decenas de miles de tokens gracias al contexto de 128K.
- Contenido NSFW e intimidad ficticia para adultos, con menor tasa de rechazo que el modelo base segun el autor.
- Narrativa larga y descripcion de escenas con enfasis en estilo natural y baja tendencia al sermon o la moralizacion.
- Capacidades heredadas del modelo base Llama-3-Taiwan-8B-Instruct-128k: comprension lectora y generacion en chino, y presumiblemente razonamiento e instrucciones generales, aunque el ajuste no las refuerza.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Roleplay conversacional local en SillyTavern: el modelo esta disenado para conectarse via API Chat Completions de LM Studio (http://localhost:1234/v1) y mantener personajes coherentes en sesiones largas, con la plantilla Llama-3-Instruct integrada.
- Ficcion interactiva y escritura colaborativa en chino tradicional: el sesgo hacia narrativa natural y la baja moralizacion lo hacen adecuado para generar escenas largas sin cortes ni advertencias constantes.
- Prototipado de videojuegos narrativos o novelas visuales en taiwanes: un estudio pequeno puede desplegarlo con llama.cpp y una GPU de 12 GB para generar dialogos de personaje en tiempo real.
- Investigacion sobre localizacion linguistica: util para estudiar como un ajuste con OpenCC s2twp y sustitucion de lexico afecta al registro y a la coherencia del chino tradicional frente al simplificado.
- Evaluacion de tecnicas QLoRA y de preservacion de contexto largo: el modelo documenta con detalle hiperparametros, composicion del dataset y verificacion de RoPE, lo que lo convierte en un caso de estudio reproducible para experimentos de ajuste eficiente.
- Generacion de contenido para adultos en entornos controlados: con la advertencia explicita de uso exclusivo por adultos y para ficcion legal, puede emplearse en plataformas de entretenimiento conversacional que requieran chino tradicional.
- Fine-tuning posterior o destilacion: al publicarse en GGUF y derivar de un modelo abierto con licencia Llama 3, sirve como punto de partida para ajustes adicionales en dominios narrativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento (loss final de 1,065 tras 568 pasos y una epoca) y no incluye evaluaciones en MMLU, HumanEval, GSM8K ni suites de roleplay.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB para Q4_K_M, 5,5-6 GB para Q5_K_M, 6,5-7 GB para Q6_K, 8,5-9 GB para Q8_0 y unos 16 GB para F16, sin contar la cache KV.
- Cache KV: con contexto de 8.192 a 32.768 tokens y KV cache en Q8_0, el consumo adicional puede oscilar entre 1 y 4 GB segun la longitud efectiva; el autor recomienda ajustar la longitud de contexto a la VRAM disponible.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 para cuantizaciones Q6_K o Q8_0 con contexto medio; A100 o H100 solo tienen sentido para contextos cercanos a 128K o para servir varias instancias.
- Cabe en GPU de consumo: si, desde 6-8 GB con Q4_K_M o Q5_K_M, y con holgura para contexto largo en tarjetas de 12 GB o mas usando Q6_K.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (importando el GGUF) y SillyTavern como frontend; el autor menciona compatibilidad con endpoints estilo OpenAI (endpoints_compatible).
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo ni de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-3-Taiwan-RP-NSFW-8B-128k-v1 (este) | 8,03 B | 131.072 | Roleplay zh-TW + NSFW | Llama 3 | GGUF |
| yentinglin/Llama-3-Taiwan-8B-Instruct-128k (base) | 8,03 B | 131.072 | Instrucciones generales zh-TW | Llama 3 | safetensors |
| Llama 3 8B Instruct (Meta) | 8,03 B | 8.192 | Instrucciones generales multilingue | Llama 3 | safetensors, GGUF |
| Modelos RP en chino simplificado de 7-8B (familia Qwen o Yi) | 7-8 B | variable, habitualmente 8K-32K | Roleplay zh-CN | variable | safetensors, GGUF |

La comparativa con modelos de roleplay en chino simplificado es cualitativa: no hay benchmarks publicados que permitan comparar rendimiento de forma objetiva. La ventaja diferencial de este modelo frente al base es la especializacion en roleplay y la reduccion de rechazos; frente a Llama 3 8B Instruct, el contexto 16 veces mayor y el sesgo linguistico hacia Taiwan; y frente a alternativas en chino simplificado, la ausencia de contaminacion de lexico continental, aunque a costa de un corpus de entrenamiento mucho menor.

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta entrenado con material para adultos y no debe usarse con menores ni para generar contenido ilegal; la model card restringe su uso a ficcion legal por adultos.
- Sesgos conocidos: el corpus esta dominado por un unico dataset (63,8% de silicon-based-girlfriend-dataset), lo que puede sesgar estilos, tipos de personaje y dinamicas hacia los patrones de esa fuente.
- Riesgo de alucinacion: como todo modelo de 8B, puede inventar hechos, nombres y detalles; en roleplay esto es tolerable, pero no debe usarse como fuente factual.
- Limitaciones de idioma: el ajuste esta especializado en chino tradicional de Taiwan; el rendimiento en chino simplificado, castellano u otros idiomas no esta documentado y probablemente sea inferior al del modelo base.
- Contexto: aunque la ventana nativa es de 131.072 tokens, el entrenamiento solo cubrio hasta 8.192 tokens por muestra, por lo que la calidad mas alla de ese umbral no esta garantizada.
- Licencia: hereda la Llama 3 Community License, que impone obligaciones (atribucion, nombrado del modelo, restricciones de uso y umbral de 700 millones de usuarios mensuales para licencia adicional); conviene revisarla antes de un uso comercial.
- Madurez: se trata de una version v1 con cero descargas y cero valoraciones en el momento de la ficha, sin benchmarks ni validacion externa; el repositorio de 41,9 GB incluye todas las cuantizaciones, lo que complica la descarga selectiva.
- Formato: solo se publica GGUF; no hay safetensors ni adaptadores LoRA separados, lo que limita el reentrenamiento directo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ceistheslug/Llama-3-Taiwan-RP-NSFW-8B-128k-v1-GGUF
- Modelo base: https://huggingface.co/yentinglin/Llama-3-Taiwan-8B-Instruct-128k
- Dataset RX5950XT/silicon-based-girlfriend-dataset: https://huggingface.co/datasets/RX5950XT/silicon-based-girlfriend-dataset
- Dataset Johnson8187/role-play-chinese: https://huggingface.co/datasets/Johnson8187/role-play-chinese
- Dataset Tarklanse/Traditional_Chinese_roleplay_chat_Dataset: https://huggingface.co/datasets/Tarklanse/Traditional_Chinese_roleplay_chat_Dataset
- Dataset Aratako/Synthetic-Japanese-Roleplay-NSFW-Claude-4.5s-3.5k-formatted: https://huggingface.co/datasets/Aratako/Synthetic-Japanese-Roleplay-NSFW-Claude-4.5s-3.5k-formatted
- Dataset sinhal/Charcard-Roleplay-ShareGPT-NSFW: https://huggingface.co/datasets/sinhal/Charcard-Roleplay-ShareGPT-NSFW
- Dataset Aratako/Synthetic-Japanese-Roleplay-NSFW-Claude-3.5s-15.3k-formatted: https://huggingface.co/datasets/Aratako/Synthetic-Japanese-Roleplay-NSFW-Claude-3.5s-15.3k-formatted
