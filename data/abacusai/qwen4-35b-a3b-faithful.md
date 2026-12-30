# abacusai/Qwen4-35B-A3B-Faithful

## Resumen

Qwen4-35B-A3B-Faithful es una variante modificada del modelo MoE `Qwen/Qwen4-35B-A3B` publicada por Abacus.AI con el objetivo específico de reducir la tasa de alucinación en tareas de resumen. La modificación se denomina DIAL (Dynamic Inference-Time Activation Levels) y consiste en un conjunto de niveles de activación curados (21 MB) ya fusionados directamente en los pesos del modelo, por lo que se usa exactamente igual que el modelo base sin necesidad de cargar adaptadores ni de añadir instrucciones al prompt.

Arquitectura Qwen4 MoE con 35B de parámetros totales y 3B activos (56.823.261.843 parámetros en los pesos completos según los metadatos del Hub), bf16 de 113,7 GB y licencia Apache 2.0. La mejora principal: la tasa de alucinación HHEM-2.1-Open sobre el conjunto público de Vectara (1.006 documentos) pasa del 5,49 % del modelo base al 0,60 %, manteniendo sin cambios medibles el rendimiento general en MMLU-Pro, TriviaQA e IFEval.

Es relevante ahora porque demuestra una técnica de intervención en pesos (rescalado de 80 tensores `down_proj` de expertos en las 40 capas decodificadoras) que corrige un fallo concreto del modelo sin reentrenamiento ni coste adicional en inferencia, algo directamente aplicable a pipelines de resumen documental donde la fidelidad a la fuente es un requisito de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parametros totales | 56.823.261.843 (etiqueta del modelo: 35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | 32.768 tokens (configuración de ejemplo en la model card); máximo no disponible |
| Tipos de cuantizacion | bf16, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos completos) y GGUF (repositorio separado) |

## Arquitectura y entrenamiento

El modelo es una modificación del base `Qwen/Qwen4-35B-A3B` (revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`). Según el aviso de archivos modificados de Apache 2.0 sección 4b, se rescalaron 80 tensores: las matrices `experts.down_proj` y `shared_expert.down_proj` de las 40 capas decodificadoras. El resto de tensores son idénticos al base, y el tokenizador, la plantilla de chat, el procesador, la configuración y los archivos de código no han cambiado. No se trata de un ajuste fino ni de un adaptador LoRA: es una intervención de pesos a partir de un archivo DIAL de 21 MB que modula niveles de activación para hacer que los resúmenes permanezcan anclados al documento fuente y no introduzcan hechos externos ni cifras, nombres o causas inventadas.

No se dispone de detalles sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), ya que la información proporcionada no los incluye. El modelo es multimodal: el repositorio GGUF incluye un proyector `mmproj` que permite procesar imágenes, y dispone de cabezas de predicción multi-token (MTP) publicadas como modelos draft para decodificación especulativa.

## Capacidades

- Generación de texto y resumen extractivo anclado a la fuente, con tasa de alucinación HHEM del 0,60 %.
- Razonamiento y conocimiento general con rendimiento sin cambios medibles respecto al base en MMLU-Pro, TriviaQA e IFEval.
- Modo de pensamiento (etiquetas think) soportado por el base, aunque las mediciones se realizaron con el modo pensamiento desactivado (`enable_thinking: false`).
- Capacidades multimodales a través del proyector GGUF incluido en el repositorio de cuantizaciones.
- Decodificación especulativa mediante cabezas MTP publicadas en Q4_K_M y Q8_0.
- Capacidades multilingües: no disponible.
- Tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Resumen de informes financieros y regulatorios: el modelo genera resúmenes fieles al documento sin introducir cifras ni nombres inventados, gracias a la reducción de la tasa de alucinación del 5,49 % al 0,60 %, lo que resulta crítico en documentos donde un dato erróneo tiene consecuencias legales.
- Resumen de historiales clínicos o informes médicos: la garantía de que el resumen no añada causas o diagnósticos ausentes de la fuente lo hace adecuado para resúmenes asistidos revisados por profesionales.
- Pipelines de resumen de noticias o artículos largos: la medición sobre 500 artículos largos propios muestra una tasa HHEM del 0,22 % frente al 4,24 % del base, con una tasa de respuesta del 100 % (frente al 99,5 %).
- Generación de actas y resúmenes de reuniones a partir de transcripciones: la decodificación con temperatura 0 y pensamiento desactivado produce salidas deterministas reproducibles y ancladas a la transcripción.
- Indexación y resumen automatizado de documentación técnica: el modelo puede procesarse con vLLM u Ollama y servir resúmenes para motores de búsqueda o RAG, donde las alucinaciones contaminan el índice.
- Evaluación comparativa de técnicas de fidelidad: el repositorio GGUF del base a las mismas cuantizaciones permite ejecutar comparaciones lado a lado del efecto del DIAL en un entorno de investigación.
- Despliegue en GPU de consumo: con la cuantización IQ4_XS se estiman 19,5 GiB de memoria GPU a 32K de contexto, lo que permite usar el modelo en GPU de 24 GB para resumen de documentos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto público de 1.006 documentos de Vectara, prompt actual de Vectara, decodificación greedy y pensamiento desactivado:

| Metrica | Modelo base | Con DIAL | Cambio |
|---|---:|---:|---:|
| Tasa de alucinacion HHEM-2.1-Open (menor es mejor) | 5,49 % | 0,60 % | -4,90 puntos |
| Resumenes con error real, juez 1 (menor es mejor) | 29,8 % | 5,3 % | -24,6 puntos |
| Resumenes con error real, juez 2 (menor es mejor) | 19,0 % | 4,9 % | -14,1 puntos |
| Tasa HHEM sobre 500 articulos largos propios (menor es mejor) | 4,24 % | 0,22 % | -4,02 puntos |
| Tasa de respuesta | 99,5 % | 100 % | +0,5 puntos |

En generalidad (MMLU-Pro, TriviaQA, IFEval) el autor declara que no hay cambios medibles respecto al base, sin publicar cifras concretas. Todos los resultados son ejecuciones propias del autor, no entradas de leaderboard. HHEM-2.1-Open se evalúa con umbral 0,5. Los jueces 1 y 2 son dos jueces de IA independientes que no conocían qué modelo había generado cada resumen.

## Requisitos de hardware

- VRAM para inferencia según cuantización (a 32K de contexto, datos del autor):

| Archivo | Cuantizacion | Tamano | Memoria GPU a 32K |
|---|---|---:|---:|
| `Qwen4-35B-A3B-Faithful-IQ4_XS.gguf` | IQ4_XS | 31,02 GB | 19,5 GiB |
| `Qwen4-35B-A3B-Faithful-Q4_K_M.gguf` | Q4_K_M | 36,01 GB | 21,8 GiB |
| `Qwen4-35B-A3B-Faithful-Q5_K_M.gguf` | Q5_K_M | 40,84 GB | 25,0 GiB |
| `Qwen4-35B-A3B-Faithful-Q6_K.gguf` | Q6_K | 51,01 GB | 28,5 GiB |
| `Qwen4-35B-A3B-Faithful-Q8_0.gguf` | Q8_0 | 59,40 GB | 36,2 GiB |

- Pesos completos en bf16: 113,7 GB, por lo que requiere una GPU de clase A100/H100 de 80 GB o reparto multi-GPU mediante vLLM.
- Con IQ4_XS (19,5 GiB) o Q4_K_M (21,8 GiB) entra en GPU de consumo de 24 GB como la RTX 4090, siempre que el resto del sistema no consuma memoria de GPU.
- Extras GGUF opcionales: `imatrix.gguf` (0,39 GB), proyector multimodal F16 (0,90 GB) y cabezas MTP draft en Q4_K_M (1,29 GB) y Q8_0 (2,02 GB).
- Opciones de despliegue documentadas por el autor: vLLM (imagen `vllm/vllm-openai:qwen4` con `--trust-remote-code` y `--reasoning-parser qwen4`), llama.cpp (`llama-server` con `--jinja`), Ollama (`hf.co/abacusai/Qwen4-35B-A3B-Faithful-GGUF:Q4_K_M`) y LM Studio.
- Latencia y throughput estimados: no disponibles. Las cabezas MTP permiten acelerar la decodificación mediante `-md`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad HHEM (Vectara) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Faithful | 56,8B totales / 3B activos | 32.768 (ejemplo) | 0,60 % | Apache 2.0 | safetensors, GGUF |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales / 3B activos | 32.768 (ejemplo) | 5,49 % | Apache 2.0 | safetensors |
| abacusai/Qwen4-35B-A3B-GGUF | 35B-A3B | igual que base | 4,24 % en artículos largos | Apache 2.0 | GGUF |

No se dispone de datos de otros modelos de la misma categoría (MoE de ~35B con enfoque en fidelidad) en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de mejora provienen exclusivamente de ejecuciones del propio autor, con pensamiento desactivado y decodificación greedy; con otros parámetros de muestreo o con el modo pensamiento activado el comportamiento del DIAL no está medido.
- Los benchmarks de generalidad (MMLU-Pro, TriviaQA, IFEval) se presentan solo como "sin cambios medibles", sin cifras publicadas.
- Idiomas soportados no disponibles; la model card no documenta comportamiento multilingüe.
- La longitud máxima de contexto no está confirmada; 32.768 es el valor usado en los ejemplos de despliegue.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El tokenizador es código personalizado, por lo que se requiere `--trust-remote-code` en vLLM; esto implica ejecutar código del repositorio y debe revisarse en entornos de producción.
- Licencia Apache 2.0 con aviso de archivos modificados: en virtud de la sección 4b debe conservarse el NOTICE; el modelo no está respaldado por Alibaba ni por el equipo Qwen.
- Con la única cifra de uso disponible (52 descargas, 0 likes) la adopción pública es aún mínima, por lo que conviene validar la calidad en casos propios antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/Qwen4-35B-A3B-Faithful
- Cuantizaciones GGUF: https://huggingface.co/abacusai/Qwen4-35B-A3B-Faithful-GGUF
- GGUF del modelo base para comparación: https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página del autor: https://abacus.ai
- Perfil del autor en Hugging Face: https://huggingface.co/abacusai
