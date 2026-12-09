# maternion/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es una publicación de cuantizaciones GGUF del modelo Nanbeige4.3-3B (BF16), desarrollado originalmente por Nanbeige y cuantizado por el usuario maternion. El modelo base es un transformer denso con arquitectura "looped": 22 capas físicas con `num_loops=2`, lo que da 44 capas lógicas que comparten pesos. Resuelve el problema de ejecutar un modelo de 3B parámetros en entornos de inferencia locales mediante llama.cpp, con cuantizaciones de alta precisión (8,95 a 6,50 bits por peso).

La relevancia de esta publicación es metodológica: introduce el método "dynq" (cuantización dinámica), que selecciona el tipo GGML por tensor en lugar de aplicar un preset uniforme, usando un modelo de daño por aislamiento medido, suelos mínimos por tensor y presupuestos de bytes explícitos. La idea es que el error de cuantización se inyecta dos veces por forward pass debido al bucle de pesos compartidos, lo que exige un tratamiento más cuidadoso que en un transformer convencional.

Actualmente la publicación está en estado de trabajo en curso: los ficheros `.gguf` y las gráficas KLD están pendientes de subida, aunque las mediciones del protocolo local ya están documentadas. La licencia es Apache 2.0 y los idiomas soportados son inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con bucle de pesos (22 capas físicas, num_loops=2, 44 capas lógicas) |
| Parámetros totales | 4.169.662.464 (~4,17B) |
| Parámetros activos | No aplica (modelo denso, sin expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_K_XL-8.95 (8,953 bpw), Q6_K_XL-7.01 (7,006 bpw), Q6_K-6.50 (6,501 bpw); cuantización dinámica por tensor |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso con una innovación estructural: el bucle de pesos. Tiene 22 capas físicas que se ejecutan dos veces (`num_loops=2`), generando 44 capas lógicas que comparten los mismos pesos. Las dimensiones son hidden 3072, 48 cabezas de query y 8 de key/value de 128 dimensiones cada una, intermediate 10752 y vocabulario de 166.144 tokens con embeddings y cabeza de salida no atados (untied). No hay expertos (no es MoE).

La publicación no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). La información disponible se centra exclusivamente en la metodología de cuantización. El método dynq atribuye el daño de cuantización mediante sondas de aislamiento (bf16 en todo excepto un tensor en q8_0), en lugar de usar un proxy de error en el espacio de pesos. En este modelo concreto, las capas L0 y L1 concentran el 53 % del daño de Q8_0, y las proyecciones de atención q/k/v (2 % de los parámetros) concentran el 54 %. El score ponderado por imatrix no ordena correctamente el daño a 8 bits, por lo que se usan tablas de precios medidas por nivel. La validación se hace con ejecuciones KLD emparejadas sobre 100 fragmentos de 512 tokens del split de test de wikitext-2, con llama.cpp sin modificar.

## Capacidades

- Generación de texto conversacional, según el pipeline declarado (`text-generation`, tag `conversational`).
- Soporte bilingüe inglés-chino.
- Orientado a despliegue en dispositivo y edge (tags `on-device`, `edge-ai`).
- Compatible con llama.cpp y su ecosistema de herramientas estándar.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.
- No se documentan capacidades específicas de código o matemáticas.

## Casos de uso

- Asistente conversacional local en dispositivos de borde: el modelo, con ~4,17B parámetros y cuantizaciones de 6,5 a 9 bits por peso, puede ejecutarse en hardware consumer mediante llama.cpp, lo que lo hace adecuado para asistentes de escritorio o integrados en aplicaciones sin conexión.
- Prototipado de aplicaciones bilingües inglés-chino: al soportar ambos idiomas, sirve para demos y validaciones de producto en mercados que requieran las dos lenguas antes de invertir en modelos mayores.
- Evaluación de técnicas de cuantización: la publicación documenta un protocolo KLD reproducible (wikitext-2, 100 fragmentos, referencia BF16 propia), útil para investigadores que quieran replicar o comparar metodologías de cuantización dinámica.
- Inferencia en CPU o GPU de gama baja: las cuantizaciones Q6 y Q8 con llama.cpp permiten desplegar el modelo en equipos sin aceleradores de datacenter, con presupuestos de bytes explícitos y verificados.
- Investigación sobre arquitecturas con bucle de pesos: el modelo base es un caso de estudio para analizar cómo el bucle de pesos afecta a la propagación del error de cuantización (el error se inyecta dos veces por forward).
- Base para fine-tuning ligero en dominios concretos: al ser Apache 2.0 y estar disponible en GGUF, puede servir como punto de partida para adaptaciones con LoRA o para experimentos de destilación en entornos con recursos limitados.

## Benchmarks y rendimiento

Los datos disponibles son mediciones KLD del protocolo local de cuantización, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Clase | bpw | Tamaño (bytes) | KLD | Top-1 |
|---|---:|---:|---:|---:|
| Q8_K_XL-8.95 | 8,953 | 4.666.293.056 | 0,009273 | 96,26 % |
| Q6_K_XL-7.01 | 7,006 | 3.651.599.168 | 0,026457 | 93,85 % |
| Q6_K-6.50 | 6,501 | 3.388.402.496 | 0,030919 | 93,06 % |

El control BF16 contra su propia referencia da un KLD máximo de 0,000065 y top-1 del 100,000 %, con un suelo de ruido de ±6e-5. La clase Q8_K_XL-8.95 alcanza un KLD un 55 % inferior al Q8_0 estándar (0,020695). No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,7 GB para la clase Q8_K_XL-8.95, 3,7 GB para Q6_K_XL-7.01 y 3,4 GB para Q6_K-6.50 (tamaños de fichero exactos; la VRAM real depende del contexto y de los buffers de llama.cpp).
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cabría en GPUs consumer con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) y en aceleradores de datacenter (A100, H100) sin problema de memoria.
- Cabe en GPU consumer: sí, en cualquier GPU con 6-8 GB de VRAM para las clases publicadas.
- Opciones de despliegue: llama.cpp (runtime de referencia del protocolo, con flags `-fa auto -t 6 -ngl 99 -dev Vulkan1`), y por compatibilidad GGUF, herramientas derivadas como Ollama o servidores basados en llama.cpp. No se documenta soporte de vLLM ni TGI para estos ficheros.
- Latencia y throughput: no disponibles. El protocolo de medición usa backend Vulkan con 6 hilos, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Nanbeige4.3-3B (este, GGUF) | ~4,17B | No disponible | Apache 2.0 | GGUF | Transformer con bucle de pesos, bilingüe en/zh |
| Qwen2.5-3B | ~3,1B | 32.768 tokens (versión base) | Apache 2.0 (mayoría de tamaños) | Safetensors, GGUF | Referencia común en el segmento 3B; contexto y ecosistema más documentados |
| Llama-3.2-3B | ~3,2B | 128.000 tokens | Llama 3.2 Community License | Safetensors, GGUF | Contexto largo y amplia adopción; licencia con restricciones para >700M usuarios |
| Phi-3.5-mini | ~3,8B | 128.000 tokens | MIT | Safetensors, GGUF | Orientado a razonamiento y código; licencia permisiva |

La comparación de rendimiento en tareas no está disponible para este modelo, por lo que no se puede establecer una jerarquía cuantitativa frente a las alternativas. La ventaja diferencial de esta publicación es la metodología de cuantización documentada y verificable, no un rendimiento superior demostrado.

## Limitaciones y advertencias

- Publicación incompleta: los ficheros `.gguf` y las gráficas KLD están pendientes de subida en el momento de la información disponible; las cifras proceden del protocolo local del autor, no de ficheros publicados.
- Solo se publican tres clases de alta precisión (6,5-9 bpw); no hay niveles de bits bajos (Q4, Q3, IQ2) disponibles todavía, lo que limita el despliegue en hardware muy restringido.
- Idiomas limitados a inglés y chino; no se documenta rendimiento en castellano ni en otras lenguas.
- No se documentan capacidades de tool calling, agentes, visión o audio; no debe asumirse su disponibilidad en producción.
- Riesgo de alucinación inherente a modelos de 3-4B parámetros; no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no documentados en la información disponible.
- Longitud de contexto no especificada; debe determinarse empíricamente antes de usar en aplicaciones de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente debe verificarse por separado (la información indica Apache 2.0 también para el base, aunque no se detalla su procedencia de datos).
- El bucle de pesos duplica la inyección de error de cuantización por forward, lo que hace que las cuantizaciones de bits bajos sean más sensibles que en un transformer convencional; las clases publicadas están diseñadas para mitigarlo, pero no hay clases de bits bajos validadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/maternion/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio dynq de referencia (MiniCPM5-15B-A2.5B-GGUF): https://huggingface.co/maternion/MiniCPM5-15B-A2.5B-GGUF
- Dataset de evaluación: https://huggingface.co/datasets/Salesforce/wikitext
- llama.cpp: no se proporciona enlace en la información disponible.
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada.
