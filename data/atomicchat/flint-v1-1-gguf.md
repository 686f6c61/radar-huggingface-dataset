# AtomicChat/Flint-v1.1-GGUF

## Resumen

Flint v1.1 es un modelo de lenguaje de tipo texto, especializado en código y conversación, desarrollado originalmente por RecursiveSI y distribuido en formato GGUF por AtomicChat. Se trata de un modelo con arquitectura de mezcla de expertos (MoE) que activa aproximadamente 2.500 millones de parámetros de un total de 39.785 millones por token, lo que lo sitúa en la categoría de modelos de gran tamaño con inferencia eficiente.

La versión aquí documentada es la cuantización GGUF realizada por AtomicChat, pensada para ejecución local y offline mediante llama.cpp y aplicaciones compatibles como Atomic Chat. AtomicChat ha generado varias presets de cuantización (F4, Q4_K_M, Q5_K_M, Q6-Mixed y Q8_0) con el objetivo de ofrecer un equilibrio entre tamaño en disco, fidelidad respecto a los pesos BF16 originales y velocidad de generación.

El modelo resulta relevante para desarrolladores que necesitan un modelo de código de casi 40.000 millones de parámetros ejecutable en una sola GPU de 40-48 GB, con cuantizaciones que caben en tarjetas profesionales y con métricas de divergencia (KL y top-1) publicadas frente a alternativas de Unsloth. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; texto únicamente |
| Parámetros totales | 39.785.287.456 (~39,8 mil millones) |
| Parámetros activos | ~2.500 millones por token |
| Longitud de contexto | No disponible (el ejemplo de ejecución usa 4.096 tokens) |
| Tipos de cuantización | F4, Q4_K_M, Q5_K_M, Q6-Mixed, Q8_0 (GGUF) |
| Idiomas soportados | No disponible (el conjunto de evaluación general es multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 |

## Arquitectura y entrenamiento

Flint v1.1 emplea una arquitectura de mezcla de expertos (MoE) en la que, por cada token, se activan aproximadamente 2.500 millones de parámetros de un total de 39.785 millones. Esta configuración permite mantener una capacidad de representación propia de un modelo de casi 40.000 millones de parámetros mientras el coste computacional por token se aproxima al de un modelo mucho más pequeño. El modelo es exclusivamente de texto y está orientado a tareas de código y conversación.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card de la cuantización tampoco especifica innovaciones arquitectónicas adicionales más allá de la propia estructura MoE. El proceso de cuantización de AtomicChat sí incorpora una innovación relevante: la preset F4 utiliza una matriz de importancia (importance matrix, imatrix) recogida sobre los pesos BF16 originales de v1.1, lo que reduce la divergencia respecto al modelo de referencia en comparación con cuantizaciones estándar.

## Capacidades

- Generación de texto y conversación multi-turno.
- Generación y asistencia en código (el modelo se describe como "text-only coding model").
- Razonamiento y respuesta a instrucciones en formato conversacional.
- Inferencia local y offline mediante llama.cpp y aplicaciones compatibles.
- Compatibilidad con plantillas de chat vía `--jinja` en llama-server.
- Soporte multilingüe parcial: el conjunto de evaluación general empleado por AtomicChat es multilingüe, aunque no se enumeran los idiomas soportados.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y completar código dentro de un IDE o editor con integración a llama.cpp, sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Revisión y refactorización de código: gracias a su orientación a código y a una ventana de contexto de al menos 4.096 tokens, puede analizar fragmentos de código y proponer mejoras o detectar errores.
- Chat técnico conversacional: su naturaleza conversacional permite usarlo como asistente para resolver dudas de desarrollo, explicar APIs o interpretar mensajes de error en sesiones multi-turno.
- Generación de documentación técnica: puede redactar docstrings, comentarios y documentación a partir de código fuente, integrable en pipelines de documentación.
- Despliegue en estaciones de trabajo con GPU única: al caber en una A100 de 40 GB o una RTX A6000 de 48 GB con las presets F4, Q6-Mixed o Q8_0, es viable para equipos de desarrollo con hardware profesional.
- Prototipado y evaluación de modelos MoE: sirve como banco de pruebas para medir el impacto de distintas cuantizaciones (KL, top-1, throughput) en cargas de código y texto general, dado que AtomicChat publica estas métricas.
- Ejecución en portátiles o equipos con menos VRAM: mediante offload parcial a CPU en llama.cpp, es posible ejecutar las cuantizaciones más pequeñas (Q4_K_M, F4) con menor rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. AtomicChat publica métricas de fidelidad de cuantización y velocidad de generación frente a BF16 y frente a cuantizaciones de Unsloth, medidas en A100 40 GB y RTX A6000 48 GB con contexto de 4.096 tokens.

| Build | GB en disco | KL general | Top-1 general | KL código | Top-1 código | Generación (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| AtomicChat F4 | 24,51 | 0,546 | 82,86 % | 1,300 | 71,89 % | 124,7 |
| Unsloth UD-Q4_K_XL | 25,11 | 0,579 | 82,81 % | 1,394 | 71,34 % | 127,8 |
| AtomicChat Q6-Mixed | 37,15 | 0,437 | 86,06 % | 1,102 | 75,50 % | 121,7 |
| Unsloth UD-Q6_K_XL | 36,37 | 0,440 | 85,94 % | 1,119 | 75,40 % | 122,6 |
| AtomicChat Q8_0 | 42,35 | 0,428 | 86,41 % | 1,072 | 76,18 % | 119,6 |
| Unsloth Q8_0 | 42,35 | 0,428 | 86,41 % | 1,072 | 76,18 % | 120,0 |

Piloto adicional en A100-SXM4 40 GB (bloques de 4.096 tokens, prompt de 512 tokens):

| Archivo | GB en disco | KLD neutral | KLD código | Prompt tok/s | Generación tok/s |
|---|---:|---:|---:|---:|---:|
| AtomicChat F4 | 24,51 | 0,617 | 1,034 | 3.053 | 113,7 |
| Unsloth UD-Q4_K_XL | 25,11 | 0,649 | 1,102 | 3.013 | 115,7 |
| ggml-org Q4_K_M | 23,39 | 0,796 | 1,267 | 3.040 | 116,5 |

## Requisitos de hardware

- VRAM estimada: F4 ~24,5 GB; Q4_K_M ~24,2 GB; Q5_K_M ~28,3 GB; Q6-Mixed ~37,2 GB; Q8_0 ~42,4 GB en disco (hay que añadir memoria para la caché KV y buffers de cómputo).
- GPU recomendadas: A100 de 40 GB (F4 ejecutado íntegramente en una sola tarjeta) y RTX A6000 de 48 GB (F4, Q6-Mixed y Q8_0). La referencia BF16 se midió en cuatro RTX A6000 de 48 GB.
- GPU de consumo: no se documenta ejecución completa en tarjetas consumer; para GPUs con menos VRAM es posible el offload parcial a CPU en llama.cpp, con la consiguiente pérdida de rendimiento.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja`), aplicaciones compatibles como Atomic Chat; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: generación de ~119,6 a ~124,7 tok/s en A6000 según preset; en A100-SXM4 40 GB, ~113,7 tok/s de generación y ~3.053 tok/s de prompt con F4.
- Parámetros de muestreo recomendados por el autor: `--temp 1.0 --top-p 0.95 --top-k 20` con contexto de 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Flint v1.1 (AtomicChat F4) | 39,8 B totales / ~2,5 B activos | No disponible | Apache 2.0 | GGUF | Menor KL que Unsloth UD-Q4_K_XL con 0,60 GB menos |
| Flint v1.1 (Unsloth UD-Q4_K_XL) | 39,8 B totales / ~2,5 B activos | No disponible | Apache 2.0 | GGUF | Alternativa de cuantización del mismo modelo base; 25,11 GB |
| ggml-org Q4_K_M (Flint v1.1) | 39,8 B totales / ~2,5 B activos | No disponible | Apache 2.0 | GGUF | Cuantización estándar; mayor KL (0,796) en el piloto de A100 |

No se dispone de información sobre otros modelos comparables de distinto origen en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de texto: no soporta visión, audio ni otras modalidades.
- No se documentan capacidades de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se especifican los idiomas soportados; el rendimiento fuera del inglés o de los idiomas del conjunto de evaluación es incierto.
- La longitud máxima de contexto no está publicada; el ejemplo de ejecución usa 4.096 tokens y contextos mayores requieren más memoria para la caché KV.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- No se han publicado datos sobre sesgos del modelo.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) presentaron peor divergencia que las de Unsloth en la primera calibración y no se incluyeron en la publicación final; las presets publicadas van de Q4_K_M en adelante.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base RecursiveSI/flint-v1.1 por si añade restricciones adicionales.
- El rendimiento medido corresponde a A100 y A6000; en GPUs consumer con offload parcial la latencia aumentará de forma significativa.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/AtomicChat/Flint-v1.1-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Atomic Chat: https://atomic.chat/
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter) de AtomicChat: https://x.com/atomic_chat_hq
- Archivo F4: https://huggingface.co/AtomicChat/Flint-v1.1-GGUF/resolve/main/Flint-v1.1-F4.gguf
- Archivo Q4_K_M: https://huggingface.co/AtomicChat/Flint-v1.1-GGUF/resolve/main/Flint-v1.1-Q4_K_M.gguf
- Archivo Q5_K_M: https://huggingface.co/AtomicChat/Flint-v1.1-GGUF/resolve/main/Flint-v1.1-Q5_K_M.gguf
- Archivo Q6-Mixed: https://huggingface.co/AtomicChat/Flint-v1.1-GGUF/resolve/main/Flint-v1.1-Q6-Mixed.gguf
- Archivo Q8_0: https://huggingface.co/AtomicChat/Flint-v1.1-GGUF/resolve/main/Flint-v1.1-Q8_0.gguf
