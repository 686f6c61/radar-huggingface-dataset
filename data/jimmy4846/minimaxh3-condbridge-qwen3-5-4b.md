# Jimmy4846/MiniMaxH3-CondBridge-Qwen3.5-4B

## Resumen

CondBridge es un adaptador de 1,144 millones de parámetros desarrollado por el usuario Jimmy4846 que actúa como puente entre el modelo de texto Qwen3.5-4B y el espacio de inyección del codificador de texto de 33B que utiliza MiniMax-H3 para generar vídeo. El problema que resuelve es de coste computacional: MiniMax-H3 condiciona su DiT sobre embeddings producidos por un codificador de 33B con `condition_proj` y un `token_refiner` de dos capas, lo que hace inviable la inferencia local en equipos convencionales.

CondBridge destila esa interfaz completa en un adaptador de 1.14B que consume los identificadores del tokenizador de H3 y los estados ocultos de Qwen3.5-4B (2560 dimensiones) y devuelve una representación de forma `[1, S_T, 5376]` equivalente a la del profesor, que el DiT de H3 puede consumir directamente. Se distribuye como adaptador safetensors de 2,3 GB en el repositorio, con librería `adapter` y pipeline `text-to-video`, y está pensado para ejecutarse en ComfyUI mediante un nodo específico o integrarse en código con Transformers.

Su relevancia radica en que permite sustituir de extremo a extremo al codificador de 33B por un estudiante de 4B más un adaptador de 1,14B, reduciendo de forma drástica los requisitos de memoria. El proyecto se presenta como asistido por DeepSeek-V4-Flash 0731 y el código de entrenamiento está pendiente de publicación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador cross-attention con resampler de 32 cabezas y token_refiner de 2 bloques sobre Qwen3.5-4B |
| Parametros totales | 1,144B (adaptador); modelo base MiniMax-H3 (33B de codificador de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Bf16 (entrenado y publicado en bf16); no se documentan cuantizaciones GGUF/INT8 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (`condbridge.safetensors`); repositorio de 2,3 GB |

## Arquitectura y entrenamiento

El adaptador `H3Adapter` se compone de cuatro módulos: `source_projection` (13,8M parámetros) proyecta los estados ocultos del estudiante de 2560 a 5376 dimensiones para usarlos como claves y valores; `query_embedding` (40,3M) transforma los identificadores de H3 (vocabulario de 151.936 entradas, embedding de 256 más proyección) en consultas de 5376; `cross_attention` (319M) es un resampler de 32 cabezas con QK-norm y puerta tanh; y `token_refiner` (751M) replica la estructura del profesor con dos bloques pre-norm y una RMSNorm final. El flujo es `kv = source_proj(student)`, `x = cross_attn(query_embed(h3_ids), kv)`, `token_refiner(x)`, de modo que la salida comparte espacio con las embeddings post-refiner del profesor y el DiT la consume sin transformación adicional.

El entrenamiento se realizó en dos fases sobre una GPU de 32 GB en bf16 con 10.027 prompts únicos (de 10.032 generados por combinaciones cartesianas de un pool de 9 habilidades: sujetos, acciones, escenas, cámara, iluminación, estilos, etc.), deduplicados en el espacio de características y agrupados por longitud en cubos corto, medio y largo. Cada muestra incluye los ids del tokenizador de H3, los estados ocultos de Qwen3.5-4B y el objetivo del profesor. La primera fase (4 horas, 18.874 pasos) entrenó el cuerpo del adaptador con el refiner congelado y alcanzó una similitud coseno de 0,8856; la segunda (1,5 horas, 4.135 pasos) ajustó todos los parámetros con el refiner a un learning rate 0,1× y llegó a 0,9229. Se usó el optimizador Muon para pesos 2D y AdamW8bit para pesos 1D, con planificación WSD, weight decay 0,02 y una función de pérdida compuesta (huber 1,0, coseno 0,8, InfoNCE 0,05, sp 0,1, magnitud 0,1, estadística 0,0002) con rampa curricular en los términos contrastivos. La escala se gestiona mediante alineación RMS de la norma objetivo.

## Capacidades

- Codificación de texto condicionada para generación de vídeo: transforma prompts en inglés o chino en embeddings listos para el DiT de MiniMax-H3.
- Sustitución del codificador de texto de 33B por un estudiante de 4B más el adaptador de 1,14B, con salida en el mismo espacio de 5376 dimensiones.
- Compatibilidad con Qwen3.5-4B base y con ajustes finos y cuantizaciones del mismo, según el autor, incluyendo versiones sin censura.
- Integración en ComfyUI mediante el nodo `MiniMaxH3AdapterLoader` del repositorio ComfyUI-MiniMaxH3-Adapter, que expone el adaptador como CLIP con tipado pato y se conecta al nodo oficial `MiniMaxH3ImageToVideo`.
- Uso programático con Transformers y safetensors, cargando el adaptador en bf16 y obteniendo embeddings con forma `[1, S_T, 5376]`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio; la función del adaptador es exclusivamente la codificación de texto para H3.

## Casos de uso

- Generación de vídeo local con MiniMax-H3 en máquinas de consumo: el adaptador permite codificar prompts con Qwen3.5-4B en lugar del codificador de 33B, reduciendo la memoria necesaria para ejecutar el pipeline text-to-video completo en una GPU de 24-32 GB.
- Integración en ComfyUI para flujos de trabajo de creación audiovisual: el nodo `MiniMaxH3AdapterLoader` conecta el adaptador al nodo oficial de H3 y expone el resultado como CLIP, de modo que cualquier flujo ComfyUI que espere una entrada de texto puede alimentarse sin cambios adicionales.
- Experimentación en investigación sobre destilación de interfaces: los datos publicados (coseno 0,9229, MSE 0,8162 y ratio de norma 1,013 en 1.002 prompts de validación) sirven de referencia para reproducir o mejorar técnicas de alineación de espacios de embeddings.
- Prototipado de prompts en inglés y chino: el adaptador soporta ambos idiomas y permite iterar sobre descripciones de escena, cámara, iluminación y estilo sin depender de un codificador de gran tamaño.
- Evaluación de estudiantes alternativos: el autor indica que el adaptador funciona con Qwen3.5-4B base, ajustes finos y cuantizaciones, lo que permite comparar distintas variantes del estudiante sobre el mismo pipeline de generación de vídeo.
- Flujos de generación de vídeo condicionada por imagen: al conectarse al nodo `MiniMaxH3ImageToVideo`, el adaptador sirve como entrada de texto en pipelines image-to-video donde la imagen fija la composición y el prompt controla movimiento y estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta únicamente métricas de fidelidad de destilación sobre 1.002 prompts de validación disjuntos del entrenamiento:

| Metrica | Valor |
|---|---|
| Coseno a nivel de token | 0,9229 |
| MSE | 0,8162 |
| Ratio de norma (predicción/objetivo) | 1,013 |

## Requisitos de hardware

- VRAM para el adaptador: 1,144B parámetros en bf16 equivalen a unos 2,3 GB de pesos; el repositorio ocupa 2,3 GB.
- VRAM adicional del estudiante: Qwen3.5-4B en bf16 requiere aproximadamente 8 GB, más overhead de activaciones; el total del pipeline de codificación ronda los 10-12 GB, muy por debajo del codificador de 33B que sustituye.
- GPU de entrenamiento: el autor entrenó las dos fases en una GPU de 32 GB en bf16, duración total de 5,5 horas.
- GPU recomendadas para inferencia: cualquier GPU con 12 GB o más de VRAM es suficiente para el adaptador más Qwen3.5-4B en bf16; el DiT de MiniMax-H3 añade requisitos propios no documentados en la ficha.
- Cabe en GPU de consumo: sí, en tarjetas de 12-24 GB como RTX 3060 12 GB, RTX 4070 Ti, RTX 4090 o superiores, siempre que el DiT de H3 también quepa.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-MiniMaxH3-Adapter; uso programático con Transformers y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores comparables que destilen el espacio de inyección de un codificador de texto de 33B a un estudiante de 4B para un modelo de generación de vídeo concreto. La alternativa directa es usar el codificador oficial de 33B de MiniMax-H3, con un coste de memoria aproximadamente ocho veces mayor que el estudiante más el adaptador.

## Limitaciones y advertencias

- La fidelidad de la destilación está acotada por el estudiante Qwen3.5-4B: los prompts cinematográficos largos o con múltiples planos pueden divergir del profesor de 33B.
- El entrenamiento se realizó sobre combinaciones generadas con plantillas de 9 habilidades, no sobre distribuciones de captions reales, por lo que puede generalizar peor fuera de ese dominio.
- La licencia no está indicada en la información disponible, por lo que no se puede confirmar el uso comercial ni las condiciones de redistribución; el autor remite a los términos de servicio de MiniMax-H3.
- El modelo está destinado a investigación y uso local según el propio autor.
- El código de entrenamiento no está publicado ("to be released soon"), lo que dificulta reproducir los resultados.
- El adaptador depende de la compatibilidad exacta con el tokenizador de MiniMax-H3 y con la estructura del DiT; cambios en el pipeline oficial de H3 podrían invalidar la salida.
- Riesgo de alucinación no evaluado de forma independiente: las métricas publicadas miden fidelidad al espacio del profesor, no calidad final del vídeo generado.
- Soporte lingüístico limitado a inglés y chino; no se documentan otros idiomas.
- La longitud de contexto máxima no está especificada, aunque el entrenamiento usó agrupación por longitudes corta, media y larga sin detallar los umbrales.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Jimmy4846/MiniMaxH3-CondBridge-Qwen3.5-4B
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Estudiante recomendado por el autor: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Estudiante oficial: https://huggingface.co/Qwen/Qwen3.5-4B
- Nodo de ComfyUI mencionado: ComfyUI-MiniMaxH3-Adapter (no se proporciona URL directa en la información disponible)
