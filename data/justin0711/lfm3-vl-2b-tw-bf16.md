# justin0711/LFM3-VL-2B-TW-BF16

## Resumen

LFM3-VL-2B-TW-BF16 es un ajuste fino por LoRA del modelo multimodal LiquidAI/LFM3-VL-2B, desarrollado por el usuario justin0711 y publicado en Hugging Face. Su objetivo es especializar el modelo base en chino tradicional con vocabulario y convenciones de Taiwan (zh-TW), reforzando la expresion en textos largos y el lexico local, sin renunciar a las capacidades de comprension visual (VQA) y de llamada a herramientas nativas del modelo original. Los pesos LoRA se han fusionado en un unico checkpoint BF16 de aproximadamente 3,84 GB.

El modelo conserva la arquitectura del LFM3-VL: un decodificador hibrido con convoluciones, atencion deslizante (sliding attention) y atencion completa, combinado con un codificador visual. Con 1.918.181.888 parametros (unos 1,92B), se posiciona como un modelo ligero orientado a despliegue en el borde. La longitud de contexto no se especifica en la informacion disponible; el entrenamiento se realizo con max_seq_len de 2048.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de especializacion linguistica regional sobre un modelo multimodal pequeno, con documentacion transparente de resultados y limitaciones. El propio autor advierte que, en pruebas internas de 4 preguntas legales, el ajuste fino rindio peor que el modelo base en cobertura de palabras clave (8,3 % frente a 20,8 %), por lo que su uso recomendado es como capa de comprension y estructura en sistemas con RAG o tool calling, no como fuente de hechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3VlForConditionalGeneration: decodificador hibrido (conv + sliding_attention + full_attention) con codificador visual |
| Parametros totales | 1.918.181.888 (~1,92B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max_seq_len de 2048) |
| Tipos de cuantizacion | no disponible (el repo publica pesos BF16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | zh (chino tradicional, zh-TW) y en (ingles) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | safetensors (model.safetensors, BF16, 3.836.417.920 bytes) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-VL-2B, cuyo decodificador combina capas convolucionales con atencion deslizante y atencion completa, mas un codificador visual y un proyector multimodal. El ajuste fino se aplico con LoRA (r=32, lora_alpha=32, lr=5e-5, warmup_ratio=0,08, max_seq_len=2048, 750 pasos) sobre todas las capas lineales del backbone linguistico y se fusiono despues en pesos BF16. La comparacion tensor a tensor con el modelo upstream muestra que 82 de los 132 tensores del codificador visual difieren, y tambien los pesos linear_1 y linear_2 del proyector, por lo que el lado visual no quedo completamente congelado; embed_tokens y las convoluciones depthwise permanecen identicos al modelo base.

El dataset de entrenamiento contiene 11.284 conversaciones validas con la plantilla chat_template oficial (10.884 de entrenamiento y 400 de evaluacion, sin fallos de validacion de plantilla). La composicion es: 5.200 ejemplos de chino tradicional cotidiano y razonamiento de alta logica (daily_tw, procedentes de Magpie-Qwen2-Pro-200K-Chinese y Chinese-DeepSeek-R1-Distill-data-110k-SFT, normalizados con OpenCC s2twp y tabla de terminos de Taiwan); 2.495 de derecho taiwanes (law, a partir de ipfs_taiwan_laws filtrado a 36 codigos nucleares); 2.364 de geografia natural de Taiwan y del mundo (geography, de wikipedia-zh-tw); 625 de tool calling y agentes multi-paso (tools_agent, con esquema XML tool_call nativo de LFM3); y 600 de replay de VQA (vision, con ocrvqa, chartqa, docvqa y textvqa de the_cauldron). No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en chino tradicional con lexico de Taiwan e ingles.
- Razonamiento de alta logica y respuestas estructuradas de mayor longitud (media de 285,2 caracteres frente a 244,8 del base en la evaluacion interna).
- Comprension de imagenes y respuesta a preguntas visuales (VQA): OCR, graficos, documentos e imagenes con texto.
- Llamada a herramientas y function calling mediante el esquema XML tool_call nativo de LFM3.
- Trazas de agente multi-paso con encadenamiento de dos herramientas (por ejemplo, consulta de clima mas busqueda de articulos legales, o conversion de divisas mas calculo).
- Capacidad de modo thinking controlable mediante el parametro enable_thinking de la plantilla de chat (etiquetas think).
- Capacidades multilingues limitadas a zh y en; no se declaran otros idiomas.

## Casos de uso

- Atencion al cliente en chino tradicional: el modelo gestiona conversaciones multi-turno con registro local de Taiwan y puede integrarse en un backend que aporte la informacion factual mediante RAG, evitando depender de la memoria parametrica.
- Asistente legal con recuperacion documental: dado que el modelo alucina detalles de articulos, el patron adecuado es recuperar los textos legales con un buscador y usar el modelo para resumir, estructurar y explicar en lenguaje llano; el autor lo recomienda explicitamente como capa de comprension y sintesis.
- Extraccion y resumen de documentos escaneados: con sus capacidades de OCR y docvqa, puede procesar facturas, formularios o contratos en chino tradicional y devolver campos estructurados.
- Agente de consultas transaccionales: mediante tool calling puede encadenar APIs de horarios de tren (alta velocidad y ferrocarril de Taiwan), tipos de cambio o calculos financieros, devolviendo respuestas resumidas al usuario.
- Analisis de graficos e informes: chartqa permite interpretar graficos en informes empresariales y responder preguntas sobre tendencias o cifras concretas.
- Prototipado en el borde: con ~1,92B parametros en BF16 y 3,84 GB de pesos, es viable en GPUs de consumo y en entornos con recursos limitados para demos y pruebas de concepto.
- Moderacion y clasificacion de contenido en zh-TW: puede etiquetar y resumir textos con vocabulario regional, siempre con supervision humana por el riesgo de sesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor incluye una evaluacion interna muy pequena (17 preguntas, una muestra por pregunta, temperature=0,1, top_k=50, repetition_penalty=1,1, max_new_tokens=256) que el propio autor califica de no rigurosa:

| Metrica | Base | v2 (este modelo) |
|---|---:|---:|
| Cobertura de palabras clave en derecho taiwanes (4 preguntas) | 20,8 % | 8,3 % |
| Cobertura de palabras clave en geografia (4 preguntas) | 14,6 % | 20,8 % |
| Longitud media de respuesta en chino tradicional (caracteres) | 244,8 | 285,2 |
| Tasa de contaminacion por caracteres simplificados (menor es mejor) | 2,075 % | 5,733 % |
| Prueba automatica de tool calling (3 preguntas) | 2/3 | 2/3 |
| Prueba visual (3 preguntas) | respuestas equivalentes | respuestas equivalentes |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 6 y 8 GB para inferencia comoda con contexto moderado.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en servidor; RTX 4090, RTX 4080, RTX 3090 o RTX 4070 Ti para estaciones de trabajo.
- GPU de consumo: cabe en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 3070); con 6 GB puede requerir cuantizacion, que no se distribuye en el repo.
- Opciones de despliegue: transformers con trust_remote_code=True (el modelo requiere codigo personalizado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF limita el uso en llama.cpp/Ollama sin conversion propia.
- Compatibilidad: con transformers >= 5.27 es necesario un wrapper de compatibilidad para mapear cache a past_key_values, o bien usar use_cache=False; de lo contrario se producen bucles de repeticion en generacion multi-paso.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-TW-BF16 (este) | ~1,92B | no disponible | zh-TW, en | LFM Open License v1.0 | Ajuste LoRA fusionado en BF16, vision y tool calling |
| LiquidAI/LFM3-VL-2B (base) | ~1,92B | no disponible | zh, en | LFM Open License v1.0 | Modelo upstream sin especializacion regional |
| Alternativas multimodales ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Alucinacion factual severa en conocimiento parametrico: en la prueba legal interna el modelo respondio "mas de cincuenta anos" a la edad de mayoria en el Codigo Civil, y situo el rio Zhuoshui en California; no debe usarse como fuente de hechos sin RAG o herramientas.
- El ajuste fino no mejoro el conocimiento legal y en la prueba de 4 preguntas empeoro la cobertura de palabras clave respecto al base (8,3 % frente a 20,8 %).
- Contaminacion por caracteres simplificados y vocabulario de China continental, heredada de los datasets de destilacion chinos; la metrica del autor puede sobreestimar el fenomeno por diferencias ortograficas (por ejemplo, tai como variante), pero los caracteres simplificados aparecen de forma visible en las salidas.
- Limitacion de contexto: no se especifica la ventana nativa; el entrenamiento uso 2048 tokens, por lo que contextos mas largos pueden degradar la calidad.
- Idiomas limitados a zh y en; no se garantiza un rendimiento adecuado en castellano ni en otras lenguas.
- Restricciones de licencia: LFM Open License v1.0 incluye limitaciones comerciales para entidades con ingresos anuales superiores a 10 millones de dolares; es necesario revisar el texto completo antes de un uso comercial.
- Requiere trust_remote_code y un wrapper de compatibilidad con transformers recientes; sin ello, la generacion multi-paso entra en bucles de repeticion.
- Riesgo de sesgo por el corpus de origen (Wikipedia, datasets de destilacion y leyes de Taiwan); el autor declara que las salidas no representan posiciones politicas de los mantenedores.
- Evaluacion interna con 17 preguntas y una sola muestra por pregunta: no es una base solida para decisiones de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/justin0711/LFM3-VL-2B-TW-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia LFM Open License v1.0: https://huggingface.co/justin0711/LFM3-VL-2B-TW-BF16/blob/main/LICENSE
- Dataset Magpie-Qwen2-Pro-200K-Chinese: https://huggingface.co/datasets/Magpie-Align/Magpie-Qwen2-Pro-200K-Chinese
- Dataset Chinese-DeepSeek-R1-Distill-data-110k-SFT: https://huggingface.co/datasets/Congliu/Chinese-DeepSeek-R1-Distill-data-110k-SFT
- Dataset ipfs_taiwan_laws: https://huggingface.co/datasets/endomorphosis/ipfs_taiwan_laws
- Dataset wikipedia-zh-tw: https://huggingface.co/datasets/yuhuanstudio/wikipedia-zh-tw
- Dataset glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset the_cauldron: https://huggingface.co/datasets/HuggingFaceM4/the_cauldron
