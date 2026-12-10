# fraQtl/Qwen3.5-4B-Hi-Fi-GGUF

## Resumen

Qwen3.5-4B Hi-Fi GGUF es una cuantización de 4 bits del modelo Qwen3.5-4B desarrollada por el usuario fraQtl y publicada en Hugging Face. No se trata de un modelo nuevo, sino de un build GGUF de 2,73 GB que busca acercarse más al modelo original en bf16 que las cuantizaciones Q4_K_M de referencia, manteniéndose dentro del mismo presupuesto de bytes. El modelo base Qwen3.5-4B, desarrollado por el equipo Qwen de Alibaba, tiene 4.205.751.296 parámetros y licencia Apache 2.0.

La relevancia de este build reside en su metodología: aplica redondeo GPTQ ponderado por Hessiano dentro de los bloques K de llama.cpp y reasigna 8 tensores críticos a Q5_K sin superar el tamaño de un Q4_K_M convencional. El resultado es un fichero que, según el autor, reduce la divergencia KL respecto al original un 22,7 % en tareas de instrucciones y tool calling, y un 17,3 % en conocimiento y razonamiento, en comparación con el Q4_K_M más descargado de unsloth.

Está pensado para inferencia en dispositivo (on-device) y ejecución con llama.cpp estándar, sin runtime personalizado. Es un modelo de texto, sin capacidades multimodales declaradas, y su repo incluye únicamente un fichero GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B; detalles de arquitectura del base no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K con 8 tensores elevados a Q5_K (build único publicado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo: cuantiza el Qwen3.5-4B original. El proceso descrito en la model card consta de dos pasos. Primero, aplica redondeo GPTQ ponderado por Hessiano (Frantar et al., 2022) dentro de los bloques Q4_K, Q5_K y Q6_K propios de llama.cpp, usando las escalas y mínimos de llama-quantize junto con estadísticas y una importance matrix (imatrix) derivadas de un corpus de calibración. Segundo, mide el coste de compresión de cada tensor y mueve los 8 tensores más costosos a Q5_K, permaneciendo dentro del presupuesto de bytes de un Q4_K_M.

Según el autor, el redondeo GPTQ sobre todos los tensores K aporta una mejora de −20,7 % en KL de tarea y −13,5 % en KL general frente a Q4_K_M; la elevación de los 8 tensores a Q5_K añade hasta −22,7 % y −17,3 % respectivamente. El corpus de calibración, la importance matrix y la tabla de coste por tensor no se publican.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Seguimiento de instrucciones y tool calling, evaluados en el protocolo KL del autor.
- Razonamiento y conocimiento general, evaluados vía KL general.
- Razonamiento matemático: el autor reporta resultados en GSM8K (226/250).
- Modo thinking: la model card indica que las evaluaciones se hicieron con thinking off, lo que implica que el modelo base soporta etiquetas think.
- Ejecución en llama.cpp estándar (probado con b12079).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multimodales, de audio o de visión: no disponibles (modelo de texto).
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente conversacional en dispositivo: el fichero de 2,73 GB cabe en memoria de portátiles y mini-PC, y permite conversaciones multi-turno sin conexión usando llama.cpp.
- Tool calling en agentes locales: el build está optimizado específicamente para instrucciones y tool calling (KL de tarea 0,01817), lo que lo hace adecuado para orquestadores de herramientas en entornos sin GPU dedicada.
- Generación de código asistida en IDE: con 4B parámetros y cuantización Q4_K, se puede integrar en extensiones de editor que ejecuten llama.cpp en local.
- Resolución de problemas matemáticos de nivel escolar: los 226/250 en GSM8K lo sitúan como opción para tutores automáticos o verificación de ejercicios.
- Prototipado rápido de pipelines RAG: al ser compatible con endpoints y con llama.cpp, se puede desplegar como servidor local para pruebas de recuperación aumentada.
- Despliegue en NPU de Snapdragon: el autor remite a una variante específica (Qwen3.5-4B-NPU-GGUF) para este escenario, lo que indica una línea de trabajo orientada a móviles y dispositivos embebidos.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de técnicas de redondeo avanzado frente a cuantizaciones estándar.

## Benchmarks y rendimiento

| Benchmark | Q4_K_M (unsloth) | Hi-Fi Q4_K (este repo) |
|---|---|---|
| GSM8K (/250) | 227 | 226 |
| IFEval (/250) | 194 | 193 |
| KL tarea (instrucciones + tool calling) | 0,02351 | 0,01817 |
| KL general (conocimiento + razonamiento) | 0,01472 | 0,01217 |
| Tamaño (bytes) | 2.740.937.888 | 2.732.070.048 |

El autor indica que las diferencias en GSM8K e IFEval no son significativas (p = 1,00; preguntas acertadas solo por un fichero: 8 y 9 en GSM8K, 15 y 16 en IFEval). La ventaja real está en la KL, no en la precisión de tareas. El modelo original en bf16 no se evaluó en estas 500 preguntas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para el fichero GGUF más overhead de contexto; con ventanas de contexto largas, prever 4-6 GB.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque el modelo está pensado para inferencia en dispositivo.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más; también en CPU y en NPU Snapdragon (variante específica).
- Opciones de despliegue: llama.cpp (probado con b12079), llama-cli, servidores compatibles con endpoints; Ollama y vLLM no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | IFEval | Licencia | Formato |
|---|---|---|---|---|---|---|
| Hi-Fi Q4_K (este repo) | 4,2B | No disponible | 226/250 | 193/250 | Apache 2.0 | GGUF |
| Q4_K_M (unsloth) | 4,2B | No disponible | 227/250 | 194/250 | Apache 2.0 | GGUF |
| Q4_K_S (unsloth) | 4,2B | No disponible | No disponible | No disponible | Apache 2.0 | GGUF |
| IQ4_NL (unsloth) | 4,2B | No disponible | No disponible | No disponible | Apache 2.0 | GGUF |

La comparativa se limita a las cuantizaciones del mismo modelo base medidas por el autor; no se han publicado comparaciones con otros modelos de 4B en la información disponible.

## Limitaciones y advertencias

- La KL mide cercanía al modelo original, no precisión en tareas; el propio autor lo advierte.
- Las métricas se obtuvieron sobre 144 ventanas de un único build; no hay validación externa.
- En GSM8K, este fichero alcanzó el límite de 768 tokens de respuesta en 11 preguntas frente a 6 del Q4_K_M, lo que indica respuestas más largas con la misma puntuación.
- Solo se comparó con los ficheros de unsloth; otros builds de la comunidad no se midieron.
- El corpus de calibración, la importance matrix y la tabla de coste por tensor no se publican, lo que limita la reproducibilidad.
- Es un modelo de texto; no soporta visión ni audio.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en conocimiento factual.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las limitaciones y sesgos del modelo base Qwen3.5-4B.
- El repo tiene 278 descargas y 0 likes en el momento de la consulta; es un build reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/fraQtl/Qwen3.5-4B-Hi-Fi-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante NPU: https://huggingface.co/fraQtl/Qwen3.5-4B-NPU-GGUF
- GGUFs de referencia: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Paper de GPTQ (Frantar et al., 2022): no disponible en la información proporcionada
- Repositorio llama.cpp: no disponible en la información proporcionada
