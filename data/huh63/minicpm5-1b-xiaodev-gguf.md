# hUh63/MiniCPM5-1B-XiaoDev-GGUF

## Resumen

MiniCPM5-1B-XiaoDev-GGUF es un conjunto de cuantizaciones GGUF del modelo XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled, una destilación de razonamiento de 1.080 millones de parámetros construida sobre openbmb/MiniCPM5-1B. El autor del repositorio (hUh63) no entrena el modelo: se limita a convertir los pesos originales a formato GGUF y a generar matrices de importancia (imatrix) para mejorar la asignación de precisión por tensor durante la cuantización. La calidad final queda por tanto acotada por el checkpoint upstream, no por la cuantización.

El modelo es un transformer denso tipo LlamaForCausalLM con atención GQA (24 capas, hidden 1536, 16 cabezas de atención y 2 cabezas KV con head_dim 128), FFN SwiGLU de 4608 y vocabulario de 130.560 tokens con embeddings no atados. Declara una longitud de contexto nativa de 131.072 tokens, aunque el propio autor recomienda un uso práctico de 4k–8k en CPU. Soporta chino e inglés y usa formato de prompt ChatML con etiquetas think para el modo de razonamiento.

Su relevancia es doble: por un lado, es un ejemplo de destilación de cadenas de razonamiento (CoT) de modelos grandes hacia un modelo de 1B, con una mezcla ponderada 88/12 de dos fuentes de datos; por otro, el repositorio documenta de forma reproducible todo el pipeline de cuantización con llama.cpp, incluidas dos matrices de importancia y cinco variantes de cuantización entre 609 MiB y 798 MiB. Está publicado con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer denso, GQA) |
| Parametros totales | 1.080.632.832 (~1,08 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens nativos (uso práctico recomendado en CPU: 4k–8k) |
| Tipos de cuantizacion | Q4_K_M, Q4_K_M + imatrix, IQ4_XS + imatrix, Q5_K_M + imatrix, Q5_K_M mix por tensor |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint original en safetensors |

Detalles estructurales adicionales: 24 capas, hidden size 1536, 16 cabezas de atención, 2 cabezas KV, head_dim 128, FFN de 4608 con SwiGLU, vocabulario de 130.560 tokens con embeddings no atados. Tamaño del repo: 3,7 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer denso decoder-only con atención de consultas agrupadas (GQA), 24 capas y FFN SwiGLU. El modelo base upstream es openbmb/MiniCPM5-1B; sobre él, XiaoDev aplicó una destilación offline de dos ramas con una mezcla ponderada 88/12: cadenas de razonamiento (CoT) de Opus 4.7 con 8.124 muestras y CoT de HanReason Mosaic RDG con 6.384 muestras. El resultado es un modelo de 1B orientado a razonamiento en chino e inglés, con modo de pensamiento activado por defecto en la plantilla original mediante etiquetas think.

El repositorio de cuantización documenta con detalle el proceso: conversión del checkpoint safetensors (2.161.290.944 bytes, 219 tensores, 16,0 BPW) a F16 GGUF con convert_hf_to_gguf.py, generación de dos matrices de importancia con llama-imatrix y cuantización con llama-quantize. La matriz pequeña (imatrix.gguf) se calibró con 4,2 MB de texto (Wikipedia en chino 3,0 MB + WikiText-2 1,2 MB) y unos 77k tokens; la grande (imatrix_big.gguf) usó 9,06 MB incluyendo 11.374 muestras ChatML y fragmentos de tool_call y tool_response, unos 131k tokens, con --process-output y --parse-special activados. Esto importa porque token_embd y output suman cerca del 40 % de los parámetros de un modelo de 1B. No se documentan detalles sobre RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en chino e inglés con formato ChatML.
- Razonamiento multi-paso mediante modo de pensamiento (etiquetas think), activado por defecto en la plantilla original.
- Destilación orientada a cadenas de razonamiento (CoT) de modelos de mayor tamaño.
- Soporte de tool calling: la matriz de importancia grande incluye fragmentos de tool_call y tool_response, y la plantilla maneja esos marcadores.
- Plantilla alternativa chat_template_nothink.jinja para forzar enable_thinking=false.
- Contexto largo declarado de 131.072 tokens (limitado en la práctica en CPU).
- Capacidades de visión, audio o agentes autónomos: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional ligero en local: con 609–798 MiB de pesos, cabe en cualquier máquina y puede servir como chatbot de escritorio en chino o inglés con contexto de 4k–8k tokens.
- Razonamiento en dispositivos de bajos recursos: el modo de pensamiento permite resolver problemas de lógica o matemáticas sencillas en CPU, sin GPU, usando llama.cpp.
- Prototipado de pipelines de razonamiento destilado: útil para evaluar cómo se comporta una destilación CoT de 1B antes de escalar a modelos mayores.
- Integración en aplicaciones con tool calling: la plantilla ChatML y los marcadores de tool_call/tool_response permiten conectarlo a funciones externas en flujos de automatización.
- Generación de texto en entornos air-gapped: al ser GGUF y Apache-2.0, puede desplegarse íntegramente offline en sistemas sin acceso a red.
- Filtrado y clasificación de texto bilingüe zh/en: tareas de etiquetado, resumen corto o reescritura donde el coste por token importa más que la calidad puntera.
- Base para fine-tuning ligero o experimentación con cuantización: el repositorio incluye matrices de importancia reutilizables y checksums para reproducir el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos; solo documenta el proceso de cuantización y los tamaños de archivo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,6 GB (IQ4_XS) y ~0,8 GB (Q5_K_M mix) solo para los pesos; con overhead de contexto y KV cache, el consumo real es mayor.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 e incluso en iGPU con suficiente memoria compartida. Para contextos largos conviene una GPU con al menos 8 GB.
- Cabe en GPU consumer: sí, en prácticamente todas; también funciona en CPU pura (el autor validó carga y generación en CPU con 2 vCPU y AVX-512).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repo incluye endpoints_compatible.
- Latencia y throughput estimados: no disponibles de forma numérica; el autor reporta validación en CPU con 2 hilos, pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B-XiaoDev (este) | ~1,08 B | 131.072 | Apache-2.0 | GGUF | Destilación CoT zh/en, 5 cuantizaciones |
| openbmb/MiniCPM5-1B (base) | ~1,08 B | no disponible | no disponible | safetensors | Modelo base sin destilación de razonamiento |
| Modelos densos de ~1B (p. ej. Qwen2.5-1.5B, Llama-3.2-1B) | 1–1,5 B | 32k–128k | Apache-2.0 / Llama | GGUF, safetensors | Alternativas generalistas; comparación numérica no disponible |

La comparación cuantitativa con alternativas no está disponible porque no se han publicado benchmarks del modelo. La diferencia principal frente al base es la destilación de CoT y la disponibilidad de cuantizaciones GGUF listas para usar.

## Limitaciones y advertencias

- Modelo de 1B: la capacidad de razonamiento y el conocimiento factual están muy por debajo de modelos de 7B o superiores; riesgo alto de alucinación en preguntas abiertas.
- Solo chino e inglés; no hay soporte declarado para castellano ni otros idiomas.
- Contexto nativo de 131.072 tokens pero uso práctico recomendado de 4k–8k en CPU; más allá, el rendimiento y la calidad pueden degradarse.
- El repositorio solo contiene pesos convertidos: no se documentan datos de entrenamiento propios ni evaluación de sesgos.
- La plantilla original activa el modo de pensamiento por defecto, lo que puede aumentar la latencia y el consumo de tokens si no se desactiva.
- Licencia Apache-2.0 permite uso comercial, pero hereda las condiciones del modelo base y del upstream, que no se detallan completamente.
- El autor advierte de no mezclar archivos con y sin imatrix: aunque Q4_K_M y Q4_K_M-imatrix tengan el mismo tamaño, las decisiones de redondeo difieren.
- El checkpoint upstream incluye un special_tokens_map.json corrupto que rompe la conversión; hay que eliminarlo antes de convertir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hUh63/MiniCPM5-1B-XiaoDev-GGUF
- Modelo upstream (destilado): https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- llama.cpp: https://github.com/ggerganov/llama.cpp
