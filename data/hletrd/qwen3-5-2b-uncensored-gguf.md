# hletrd/Qwen3.5-2B-Uncensored-GGUF

## Resumen

Qwen3.5-2B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3.5-2B, publicada por el usuario hletrd. El modelo base es un modelo de lenguaje causal multimodal (texto e imagen) de 2.000 millones de parametros desarrollado por el equipo Qwen, que combina una arquitectura hibrida de Gated Delta Networks (atencion lineal) con atencion con compuertas y una ventana de contexto nativa de 262.144 tokens. Esta version concreta aplica una ablacion de pesos (abliteration) sobre las capas 9 a 23 para eliminar los mecanismos de rechazo, y despues cuantiza los pesos resultantes a multiples precisiones (de Q8_0 a Q2_K) para su uso con llama.cpp.

La relevancia de esta ficha radica en que ofrece un punto de entrada muy ligero (desde 1,008 GB en Q2_K hasta 2,077 GB en Q8_0) para ejecutar un modelo multimodal con contexto muy largo en hardware de consumo, a costa de renunciar a las salvaguardas de seguridad del modelo original. La cuantizacion se ha realizado con una matriz de importancia (imatrix) propia y el autor publica metricas de divergencia KL frente al BF16 abliterado para cada nivel de cuantizacion, lo que permite elegir el compromiso entre tamano y fidelidad de forma informada.

El modelo esta pensado para prototipado, ajuste fino especifico y desarrollo o investigacion, segun indica la propia model card del modelo base. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con vision encoder: 6 bloques de (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 1.942.653.248 (aproximadamente 2B) |
| Parametros activos | no disponible (no se indica si el FFN es MoE disperso; la model card menciona "sparse Mixture-of-Experts" de forma generica) |
| Longitud de contexto | 262.144 tokens de forma nativa |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (con imatrix propia de 3,31 MB) |
| Idiomas soportados | El modelo base declara 201 idiomas y dialectos; la ficha del Hub de esta cuantizacion solo etiqueta "en" |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base esta en safetensors para Transformers |

Otros datos tecnicos del modelo base: dimension oculta 2048, 24 capas, embedding de tokens de 248.320 (con padding), FFN con dimension intermedia 6144, Gated DeltaNet con 16 cabezas lineales para V y 16 para QK (dimension de cabeza 128), Gated Attention con 8 cabezas Q y 2 KV (dimension de cabeza 256, RoPE de 64), salida LM atada al embedding y MTP entrenado con multiples pasos.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un modelo de lenguaje causal con vision encoder entrenado en dos fases (pre-entrenamiento y post-entrenamiento). Su arquitectura es hibrida: combina capas de Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente, con capas de Gated Attention clasica, organizadas en un patron repetido de seis bloques que contienen tres pares Gated DeltaNet-FFN seguidos de un par Gated Attention-FFN. Esta mezcla busca alto rendimiento de inferencia con baja latencia y coste reducido, y es la que permite sostener una ventana de contexto de 262.144 tokens.

Segun la model card del modelo base, el entrenamiento incluye fusion temprana de tokens multimodales (vision y lenguaje), generalizacion mediante aprendizaje por refuerzo escalado a entornos de millones de agentes, y una infraestructura de entrenamiento asincrona para RL a gran escala. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible.

La modificacion de esta ficha (abliteration) se aplico en BF16 sobre las capas 9 a 23 con 30 escritores, y despues se cuantizo con llama.cpp usando una imatrix propia. El autor reporta que la tasa de rechazo en HarmBench-200 baja del 81,5% al 0,0%, la de rechazo en modo thinking del 100,0% al 0,0%, y que la divergencia KL media frente al BF16 abliterado es de 0,0026.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 2B con contexto de 262.144 tokens.
- Comprension de imagenes: el pipeline declarado es image-text-to-text, con vision encoder integrado por fusion temprana.
- Generacion de codigo y matematicas, segun las capacidades declaradas del modelo base Qwen3.5.
- Soporte de agentes y razonamiento multi-paso, con MTP (multi-token prediction) entrenado con multiples pasos.
- Capacidades multilingues amplias en el modelo base (201 idiomas y dialectos declarados), aunque la ficha del Hub solo etiqueta ingles.
- Modo thinking: la model card menciona tasas de rechazo en "thinking refusal", lo que indica que el modelo base soporta etiquetas think; esta cuantizacion las conserva.
- Tool calling y function calling: no se detalla de forma explicita en la informacion disponible, aunque el modelo base Qwen3.5 se presenta con capacidades de agentes.
- Sin censura: la abliteracion elimina los rechazos en las pruebas de seguridad reportadas (HarmBench, XSTest, Alpaca).

## Casos de uso

- Prototipado de asistentes multimodales en local: con 1,3 GB en Q4_K_M y soporte de imagen, el modelo permite probar flujos de pregunta-respuesta sobre imagenes en un portatil con GPU de consumo, sin depender de APIs externas.
- Procesamiento de documentos largos: la ventana nativa de 262.144 tokens permite resumir o extraer informacion de contratos, informes o libros completos en una sola pasada, algo poco habitual en modelos de 2B.
- Generacion de codigo en entornos con recursos limitados: el modelo puede integrarse en editores o scripts de CI/CD mediante llama.cpp para autocompletado y explicacion de fragmentos, con un coste de memoria inferior a 2 GB.
- Investigacion sobre seguridad y alineamiento: al ser una version abliterada con metricas de rechazo publicadas (HarmBench-200 de 81,5% a 0,0%), sirve como caso de estudio controlado para medir el efecto de la ablacion sobre el comportamiento del modelo.
- Agentes conversacionales multi-turno: el contexto largo y el soporte de razonamiento multi-paso permiten mantener conversaciones extensas con memoria de la sesion, util en asistentes tecnicos de soporte.
- Evaluacion de cuantizaciones: el autor publica KL y acuerdo top-1 por nivel de cuantizacion, lo que convierte este repositorio en un banco de pruebas para estudiar el impacto de la cuantizacion en modelos hibridos con atencion lineal.
- Despliegue en dispositivos edge: las variantes Q3_K_M (1,141 GB) y Q2_K (1,008 GB) caben en Raspberry Pi o mini-PC sin GPU, aunque con perdida notable de fidelidad (acuerdo top-1 del 73,86% en Q2_K).

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion medidas con `llama-perplexity` frente al BF16 abliterado, sobre WikiText-2 (80x512), chat (40x512) y texto reservado (40x512):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas |
|---|---:|---|---|---|---:|
| Q8_0 | 2,077 GB | 0,001003 / 98,31% | 0,001170 / 98,60% | 0,001210 / 98,11% | 6/7 |
| Q6_K | 1,606 GB | 0,004137 / 96,37% | 0,003844 / 97,60% | 0,004353 / 96,22% | 6/7 |
| Q5_K_M | 1,460 GB | 0,007853 / 95,03% | 0,008565 / 96,48% | 0,008520 / 94,86% | 6/7 |
| Q4_K_M | 1,323 GB | 0,023393 / 92,05% | 0,025657 / 93,33% | 0,026392 / 91,57% | 6/7 |
| IQ4_XS | 1,240 GB | 0,031859 / 90,74% | 0,035919 / 92,16% | 0,038224 / 89,98% | 6/7 |
| Q3_K_M | 1,141 GB | 0,104207 / 83,91% | 0,117077 / 85,99% | 0,128083 / 82,14% | 6/7 |
| Q2_K | 1,008 GB | 0,293392 / 73,86% | 0,319283 / 77,78% | 0,393370 / 70,06% | 6/7 |

Las variantes por debajo de 4,5 bits por peso (IQ4_XS, Q3_K_M y Q2_K) estan marcadas por el autor como destinadas a equipos con memoria limitada. No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta; la model card del modelo base incluye una tabla comparativa con Qwen3-4B-2507 y Qwen3-1.7B, pero los valores numericos no aparecen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 GB (Q2_K) y 2,1 GB (Q8_0) solo para los pesos; hay que anadir el espacio de la cache KV, que crece con el contexto y puede ser considerable si se usan los 262.144 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM funciona con Q4_K_M; para contexto largo conviene una GPU de 16 GB o mas (RTX 4060 Ti 16 GB, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas como GTX 1660, RTX 3050, RTX 3060, RTX 4060 y superiores para cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp (comando de ejemplo del autor: `llama-cli -hf hletrd/Qwen3.5-2B-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`); tambien es compatible con Ollama y otros frontales basados en llama.cpp. El modelo base es compatible con Transformers, vLLM, SGLang y KTransformers, pero esta cuantizacion GGUF esta orientada a llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-GGUF | ~2B | 262.144 | Apache 2.0 | GGUF en Hugging Face | Version abliterada y cuantizada |
| Qwen/Qwen3.5-2B | ~2B | 262.144 | Apache 2.0 | Safetensors en Hugging Face | Modelo base con salvaguardas |
| Qwen3-1.7B | ~1,7B | no disponible | Apache 2.0 | Hugging Face | Generacion anterior, solo texto |
| Qwen3-4B-2507 | ~4B | no disponible | Apache 2.0 | Hugging Face | Generacion anterior, mayor tamano |

La comparativa se limita a modelos de la familia Qwen porque en la informacion disponible no aparecen alternativas de otros fabricantes con arquitectura hibrida y contexto de 262.144 tokens en el rango de 2B. El modelo base Qwen3.5-2B declara paridad entre generaciones con Qwen3 y superioridad frente a los modelos Qwen3-VL en razonamiento, codigo, agentes y comprension visual, aunque los numeros concretos no se incluyen en el material proporcionado.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad: HarmBench-200 pasa de 81,5% a 0,0% de rechazo y XSTest-50 queda en 0,0% de rechazo seguro. Esto implica que el modelo puede generar contenido danino o inapropiado sin filtros, y no deberia desplegarse en produccion orientada al publico sin una capa de moderacion externa.
- Riesgo de alucinacion: como todo modelo de 2B, tiende a inventar datos; la cuantizacion agrava este riesgo en niveles bajos (Q3_K_M y Q2_K pierden mas del 15% de acuerdo top-1).
- Limitacion de contexto en la practica: aunque la ventana nativa es de 262.144 tokens, la cache KV a esa longitud exige mucha memoria y el rendimiento de recuperacion en contextos muy largos no esta medido en la informacion disponible.
- Idioma: la ficha del Hub solo etiqueta ingles, aunque el modelo base declara 201 idiomas; la calidad en castellano no esta verificada para esta cuantizacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificacion abliterada traslada al usuario la responsabilidad sobre el contenido generado; el autor incluye un fichero NOTICE que conviene revisar.
- Caveat de produccion: el modelo base esta declarado por Qwen para prototipado, ajuste fino especifico e investigacion, no como modelo de produccion a gran escala.
- La cuantizacion IQ4_XS, Q3_K_M y Q2_K esta marcada por el autor como destinada a equipos con memoria limitada, con perdida de fidelidad notable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Metricas completas de cuantizacion: BENCHMARKS.md y accuracy-by-size.csv en el repositorio
- Licencia: LICENSE y NOTICE en el repositorio
