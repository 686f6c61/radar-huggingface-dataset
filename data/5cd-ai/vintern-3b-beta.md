# 5CD-AI/Vintern-3B-beta

## Resumen

Vintern-3B-beta es un modelo multimodal de tipo vision-language desarrollado por 5CD-AI, un equipo vietnamita, especializado en tareas de comprension de imagenes y texto con un enfasis particular en el idioma vietnamita. El modelo combina el codificador visual InternViT-300M-448px de OpenGVLab con el modelo de lenguaje Qwen2.5-3B-Instruct, unidos mediante una capa MLP, siguiendo la arquitectura LLaVA/InternVL. Cuenta con aproximadamente 3.712 millones de parametros totales.

El modelo resuelve el problema de la falta de modelos multimodales de alta calidad para vietnamita, un idioma con escasa representacion en el ecosistema de modelos abiertos. Segun la model card, supera a GPT-4o y se acerca a Gemini 1.5 Pro en el benchmark MTVQA para vietnamita, con una puntuacion de 41,289 frente a los 39,6 y 38,9 de las variantes de GPT-4o, y los 41,3 de Gemini 1.5 Pro. Es relevante porque demuestra que un modelo de solo 3.000 millones de parametros puede competir con modelos propietarios mucho mayores en tareas especificas de un idioma concreto.

El modelo fue entrenado con mas de 10 millones de pares pregunta-respuesta, descripciones y datos en vietnamita, complementados con un 10% de datos en ingles y chino procedentes del dataset InternVL-Chat-V1-2-SFT-Data. Su licencia es restrictiva: Qwen Research License, con uso exclusivamente no comercial, y ademas esta sujeto a las condiciones de uso de la base de datos HANDS-VNOnDB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (InternViT-300M-448px + MLP + Qwen2.5-3B-Instruct) |
| Parametros totales | 3.712.637.952 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (vi), ingles (en), chino (zh) |
| Licencia | Qwen Research License (uso no comercial) + condiciones HANDS-VNOnDB |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Vintern-3B-beta sigue la arquitectura de los modelos InternVL: un codificador visual InternViT-300M-448px que procesa imagenes a 448x448 pixeles, cuyas representaciones se proyectan mediante una capa MLP al espacio de embeddings del modelo de lenguaje Qwen2.5-3B-Instruct. El equipo afirma haber reproducido con exito el proceso de entrenamiento de InternVL desde cero. El pipeline de Hugging Face es image-text-to-text y utiliza la clase InternVLChatModel con codigo personalizado (custom_code).

El entrenamiento se realizo con mas de 10 millones de pares de pregunta-respuesta, descripciones y datos en vietnamita, complementados con aproximadamente un 10% de datos en ingles y chino extraidos de OpenGVLab/InternVL-Chat-V1-2-SFT-Data. Parte de los datos de entrenamiento derivan de la base de datos HANDS-VNOnDB (Nakagawa Laboratory, Universidad de Agricultura y Tecnologia de Tokio), a traves de imagenes UIT-HWDB incluidas en Viet-Handwriting-gemini-VQA, un dataset que ya no esta disponible publicamente. No se detalla en la informacion proporcionada si se aplicaron tecnicas de RLHF o DPO, ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Generacion de texto e image-text-to-text: responde preguntas sobre imagenes y genera descripciones.
- Comprension de documentos: evaluado en DocVQA e InfoVQA.
- Razonamiento multimodal: evaluado en MMMU con 43,55 puntos.
- Conocimiento en vietnamita: evaluado en Zalo VMLU con 54,81 puntos.
- Capacidades multilingues limitadas a vietnamita, ingles y chino.
- Soporte de conversacion multi-turno mediante la interfaz `model.chat()`.
- Reconocimiento de texto manuscrito vietnamita: entrenado parcialmente con datos de HANDS-VNOnDB.
- No se menciona soporte de tool calling ni function calling en la informacion disponible.
- No se menciona modo thinking ni capacidades de audio.
- No se menciona soporte explicito de agentes o razonamiento multi-paso.

## Casos de uso

- Digitalizacion de documentos vietnamitas: el modelo puede extraer y comprender texto de imagenes de documentos gracias a su entrenamiento en DocVQA y su especializacion en vietnamita, siendo adecuado para pipelines de OCR semantico en administraciones o empresas vietnamitas.
- Reconocimiento de escritura manuscrita: entrenado con datos de HANDS-VNOnDB, puede transcribir y comprender texto manuscrito en vietnamita, util para archivos historicos o formularios escaneados.
- Atencion al cliente multimodal en vietnamita: puede gestionar conversaciones multi-turno en las que el usuario envia capturas de pantalla, fotos de productos o documentos, respondiendo en vietnamita con contexto visual.
- Educacion y tutoria: el modelo puede responder preguntas sobre imagenes de libros de texto, diagramas o ejercicios, con conocimiento curricular vietnamita (54,81 en VMLU), adecuado para plataformas educativas locales.
- Analisis de imagenes medicas o tecnicas con texto: puede describir y responder preguntas sobre imagenes que contengan anotaciones en vietnamita, ingles o chino, util en entornos clinicos o industriales donde se necesite interpretar etiquetas o informes.
- Investigacion en vision-language para idiomas de bajos recursos: el modelo sirve como base para fine-tuning en otras lenguas del sudeste asiatico, dado su tamano reducido (3B) y su arquitectura reproducible.
- Moderacion de contenido visual: puede clasificar y describir imagenes con texto en vietnamita para sistemas de moderacion, aunque su licencia no comercial limita su uso en produccion.

## Benchmarks y rendimiento

| Benchmark | InternVL2-2B | MiniCPM-V 2.0 | Qwen2-VL-2B | Vintern-3B-beta |
|---|---|---|---|---|
| MMMU val | 36,3 | 38,2 | 41,1 | 43,55 |
| DocVQA test | 86,9 | no disponible | 90,1 | 80,47 |
| InfoVQA test | 58,9 | no disponible | no disponible | no disponible |

En el benchmark MTVQA para vietnamita, Vintern-3B-beta obtiene 41,289 puntos, situandose por delante de GPT-4o (39,6 y 38,9 en sus variantes) y Gemini-1.5-Flash (38,9), y solo por detras de Gemini-1.5-Pro (41,3). Supera ampliamente a Qwen-VL-Max-0809 (36,9), GLM-4v-9B (26,6), InternVL2-Llama3-76B (26,7), InternVL2-40B (21,2) y Pixtral-12B (19,7).

En el benchmark Zalo VMLU, el modelo alcanza 54,81 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 3.712 millones de parametros, en precision FP16 requiere aproximadamente 7,4 GB de VRAM solo para los pesos, mas el overhead del codificador visual y las activaciones. En cuantizacion de 8 bits podria reducirse a unos 4 GB, y en 4 bits a unos 2,5 GB, aunque no se proporcionan recetas oficiales de cuantizacion.
- GPU recomendadas: A100, H100 o L40S para inferencia en FP16 con throughput alto. Una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para FP16 en una sola GPU.
- Cabe en GPUs de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8 GB si se aplica cuantizacion, aunque no se ofrecen pesos GGUF oficiales.
- Opciones de despliegue: transformers con `trust_remote_code=True` es el metodo documentado. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMMU val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vintern-3B-beta | 3,7B | no disponible | 43,55 | Qwen Research (no comercial) | Hugging Face |
| Qwen2-VL-2B-Instruct | 2B | no disponible | 41,1 | Apache 2.0 (segun modelo base) | Hugging Face |
| InternVL2-2B | 2B | no disponible | 36,3 | MIT (segun modelo original) | Hugging Face |
| MiniCPM-V 2.0 | 2,8B | no disponible | 38,2 | no disponible | Hugging Face |

Vintern-3B-beta lidera en MMMU entre los modelos de su rango de tamano, pero su licencia no comercial es una desventaja significativa frente a alternativas como Qwen2-VL-2B o InternVL2-2B, que permiten uso comercial. En DocVQA, sin embargo, Qwen2-VL-2B (90,1) supera a Vintern-3B-beta (80,47).

## Limitaciones y advertencias

- Licencia restrictiva: Qwen Research License, uso exclusivamente no comercial desde noviembre de 2026. Ademas, esta sujeto a las condiciones de uso de HANDS-VNOnDB, que tambien prohiben el uso comercial.
- Sesgos geograficos y linguisticos: el entrenamiento esta fuertemente sesgado hacia vietnamita (mas del 90% de los datos), lo que puede degradar el rendimiento en otros idiomas distintos del vietnamita, el ingles y el chino.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar descripciones o respuestas incorrectas sobre imagenes, especialmente en dominios no representados en el entrenamiento.
- Limitaciones de contexto: no se especifica la longitud de contexto, lo que impide evaluar su idoneidad para documentos largos o conversaciones extensas.
- Dependencia de datos de entrenamiento con restricciones: parte de los datos provienen de HANDS-VNOnDB, cuyas condiciones de uso limitan la redistribucion y el uso comercial.
- Sin soporte documentado de tool calling ni function calling, lo que limita su integracion en pipelines agenticos.
- No se ofrecen pesos cuantizados oficiales (GGUF, AWQ, GPTQ), lo que dificulta el despliegue en entornos con recursos limitados.
- El modelo esta marcado como "beta", lo que sugiere que puede haber inestabilidades o cambios futuros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/5CD-AI/Vintern-3B-beta
- Modelo base de lenguaje: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Codificador visual: https://huggingface.co/OpenGVLab/InternViT-300M-448px
- Dataset de entrenamiento SFT: https://huggingface.co/datasets/OpenGVLab/InternVL-Chat-V1-2-SFT-Data
- Benchmark MTVQA: https://github.com/bytedance/MTVQA/tree/main
- Leaderboard Open VLM: https://huggingface.co/spaces/opencompass/open_vlm_leaderboard
- Condiciones de uso de HANDS-VNOnDB: https://zenodo.org/records/23864366
- Paper de referencia (arXiv:2408.12480): https://arxiv.org/abs/2408.12480
