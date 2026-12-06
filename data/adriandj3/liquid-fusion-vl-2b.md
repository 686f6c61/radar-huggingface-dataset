# adriandj3/Liquid-Fusion-VL-2B

## Resumen

Liquid-Fusion-VL-2B es un modelo de visión-lenguaje (VLM) de aproximadamente 1.918 millones de parámetros publicado por el desarrollador independiente adriandj3 (Adrian Ciprian Iancu). Se trata de una fusión de dos modelos de Liquid AI: el modelo de texto LFM3-1.7B y el modelo de visión LFM3-VL-2B. El objetivo es resolver un problema clásico de los modelos pequeños: los VLM compactos suelen perder capacidades de texto, mientras que los modelos de texto pequeños no procesan imágenes. La fusión se "reparó" mediante destilación con ambos modelos padre como profesores, de modo que el resultado conserva competencias de ambos.

El modelo está orientado a despliegue en dispositivo (on-device) y en el borde (edge), con un tamaño que le permite ejecutarse a más de 100 tokens por segundo en una GPU consumer antigua como la GTX 1080. Incorpora capacidades de tool calling, agentes GUI, grounding de pantalla, razonamiento multimodal y decodificación especulativa mediante un draft propio de 446M (DSpark). Es relevante ahora porque demuestra que un modelo de 2B puede competir en benchmarks de su clase con resultados destacados en invocación de funciones, instrucciones estrictas y localización de elementos en pantalla.

La versión publicada es la v1 (primera release de reparación); el autor anuncia una v2 en camino. La licencia es lfm1.0 (etiquetada como "other"), lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fusión de LFM3-1.7B y LFM3-VL-2B), tipo lfm3_vl |
| Parametros totales | 1.918.181.888 (≈1,92B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 y GGUF hasta Q4_K_M (según model card); incluye proyector de visión |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión (model merge) de dos modelos de la familia LFM3 de Liquid AI: el modelo de texto LFM3-1.7B y el modelo de visión LFM3-VL-2B. La arquitectura subyacente es un transformer multimodal con pipeline image-text-to-text, que integra un codificador visual y un proyector de visión junto con el decodificador de lenguaje. La model card indica que la fusión se reparó mediante destilación con los dos modelos padre como profesores, incluyendo destilación on-policy y de conocimiento (on-policy distillation, knowledge distillation), de forma que el modelo fusionado recupera las capacidades de ambos progenitores.

El autor menciona además la publicación de un draft de decodificación especulativa propio, Liquid-Fusion-VL-2B-DSpark, de 446M parámetros, entrenado sobre las respuestas del propio modelo. Según la model card, el modelo acepta el 24,2% de sus conjeturas, un 24% más que el draft de LFM3-1.7B, manteniendo que cada token de la respuesta final es generado por el modelo principal. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text): descripción, respuesta a preguntas visuales y razonamiento visual.
- Matemáticas visuales y razonamiento sobre diagramas (MathVista).
- Tool calling y function calling, incluida la invocación de herramientas en paralelo (BFCL V4).
- Capacidades de agente GUI y computer use: localización de elementos en pantalla (ScreenSpot-v2), orientado a automatización de escritorio y web.
- Comprensión de vídeo (Video-MME, LVBench, MotionBench, MMVU).
- Seguimiento de instrucciones estrictas (IFEval, IFBench).
- Generación de código y resolución de problemas de programación (LiveCodeBench).
- Soporte multilingüe en 17 idiomas, incluido el español.
- Modo de razonamiento (tag reasoning) según los tags de la model card.
- Compatible con decodificación especulativa mediante el draft DSpark.

## Casos de uso

- Agentes de automatización de escritorio: el modelo puede localizar botones, campos y elementos de interfaz en capturas de pantalla (92,4 en ScreenSpot-v2), lo que permite construir agentes que rellenan formularios o navegan aplicaciones por instrucción en lenguaje natural.
- Asistente de atención al cliente multimodal: puede gestionar conversaciones multi-turno y, además, interpretar capturas o imágenes que envíe el usuario (por ejemplo, una factura o un error en pantalla) para dar una respuesta contextualizada.
- Automatización de pipelines con tool calling: con 67,1 en BFCL V4 y buen rendimiento en llamadas paralelas, es adecuado para orquestar APIs y funciones en flujos de trabajo de CI/CD o back-office donde se encadenan varias herramientas.
- Extracción de información de documentos e imágenes: lectura de tablas, gráficos y formularios escaneados para poblar bases de datos o generar resúmenes estructurados, aprovechando sus capacidades image-text-to-text.
- Asistente educativo de matemáticas y ciencias: resolución de problemas visuales (82,8 en MathVista) explicando el razonamiento paso a paso sobre figuras y diagramas.
- Despliegue en dispositivo y edge: al ser un modelo de 2B con cuantización GGUF hasta Q4_K_M, puede ejecutarse en portátiles y equipos con GPU consumer para asistentes locales sin conexión, con latencia baja (más de 100 tokens/s en una GTX 1080 según el autor).
- Moderación y análisis de vídeo: clasificación y descripción de contenido audiovisual en tareas de vigilancia o catalogación, gracias a sus resultados en Video-MME y MotionBench.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (self-reported, no verificados):

| Benchmark | Tarea | Metrica | Valor |
|---|---|---|---|
| BFCL V4 (non-live, live, multi-turn; sin contexto largo) | Tool calling | accuracy | 67,1 |
| IFBench | Instrucciones estrictas | accuracy | 62,3 |
| IFEval | Instrucciones | accuracy | 93,2 |
| GPQA Diamond | Razonamiento científico | accuracy | 49,5 |
| LiveCodeBench v6 (150 problemas) | Código | pass@1 | 46,7 |
| MathVista testmini | Matemáticas visuales | accuracy | 82,8 |
| MMMU val | Razonamiento multimodal | accuracy | 55,4 |
| ScreenSpot-v2 (desktop y web, 656 casos) | Grounding GUI | accuracy | 92,4 |
| Video-MME (sin subtítulos) | Comprensión de vídeo | accuracy | 61,9 |
| LVBench | Vídeo de contexto largo | accuracy | 41,1 |
| MotionBench dev | Movimiento en vídeo | accuracy | 63,5 |
| MMVU val (preguntas abiertas juzgadas por Claude Haiku) | Razonamiento en vídeo | accuracy | 52,0 |

La model card afirma que el modelo obtiene 5 primeros puestos, 4 segundos y 1 tercero en los 10 benchmarks de su clase (2B de visión), y que frente a modelos de hasta 4B sigue siendo primero en tool calling, clic en escritorio y web e instrucciones estrictas, con 6 podios de 10. También declara 89,5 en llamadas paralelas frente a 15,5 del modelo padre LFM3-VL-2B, y 96,1 en clic en escritorio (ScreenSpot-v2 desktop). No se dispone de los resultados completos de los modelos comparados en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización Q4_K_M, el modelo de ~1,92B ocupa aproximadamente 1,2-1,5 GB de pesos, más el proyector de visión y el contexto; en BF16 requiere unos 4 GB. El draft DSpark de 446M añade un consumo adicional pequeño si se usa decodificación especulativa.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) puede ejecutarlo con holgura; el autor indica más de 100 tokens/s en una GTX 1080 de 8 años. Para despliegue en servidor, A100 o H100 no son necesarias por tamaño, pero ofrecerían mayor throughput por batch.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con 6 GB o más de VRAM, e incluso en iGPU o CPU con cuantización Q4.
- Opciones de despliegue: llama.cpp (archivos GGUF incluidos), transformers (safetensors), Ollama y servidores compatibles con la API de OpenAI (endpoints_compatible). vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: más de 100 tokens/s en GTX 1080 según el autor; el resto de cifras no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling (BFCL V4) | Grounding GUI (ScreenSpot-v2) | Licencia |
|---|---|---|---|---|---|
| Liquid-Fusion-VL-2B | ~1,92B | no disponible | 67,1 | 92,4 | lfm1.0 |
| LFM3-VL-2B (padre) | ~2B | no disponible | no disponible (15,5 en llamadas paralelas) | no disponible | lfm1.0 |
| LFM3-1.7B (padre) | ~1,7B | no disponible | no disponible | no aplica (solo texto) | lfm1.0 |

La model card menciona comparaciones con otros modelos de la clase 2B de visión y con modelos de hasta 4B, pero no se detallan sus nombres ni resultados completos en la información disponible. Tampoco se dispone de datos verificados de alternativas como Qwen2.5-VL-3B o SmolVLM para esta comparativa.

## Limitaciones y advertencias

- Los benchmarks son autodeclarados por el autor y no han sido verificados de forma independiente.
- Es una versión v1 de una fusión reparada; el autor anuncia una v2, por lo que pueden existir regresiones o comportamientos inestables en tareas no evaluadas.
- Riesgo de alucinación inherente a los modelos de ~2B, especialmente en razonamiento científico (GPQA 49,5) y vídeo de contexto largo (LVBench 41,1).
- La longitud de contexto no está documentada, lo que dificulta planificar casos de uso con entradas largas.
- La licencia lfm1.0 ("other") puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- El modelo deriva de LFM3 de Liquid AI, por lo que hereda los sesgos y limitaciones de sus datos de entrenamiento, no documentados en detalle.
- El soporte multilingüe está declarado para 17 idiomas, pero no se aportan métricas por idioma; el rendimiento en español no está cuantificado.
- La decodificación especulativa requiere descargar y configurar el draft DSpark por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adriandj3/Liquid-Fusion-VL-2B
- Draft de decodificación especulativa: https://huggingface.co/adriandj3/Liquid-Fusion-VL-2B-DSpark
- Modelo base de texto: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base de visión: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Perfil de LinkedIn del autor: https://www.linkedin.com/in/adrian-ciprian-iancu-a2a477391
- GitHub del autor: https://github.com/ArtyomITA
- Perfil de Hugging Face del autor: https://huggingface.co/adriandj3
