# jonpark0/SmolLM2-135M-Instruct-krafla

## Resumen

SmolLM2-135M-Instruct-krafla es una conversión cuantizada del modelo SmolLM2-135M-Instruct de Hugging Face, empaquetada en el formato propietario `.mlb` del runtime Krafla. Krafla es un motor de inferencia escrito en C11 sin dependencias, diseñado para ejecución exclusiva en CPU sobre x86-64 (desde SSE2 hasta AVX-512 VNNI) y ARM (desde ARMv7 NEON hasta i8mm y SVE). Este repositorio no introduce un modelo nuevo: reproduce los pesos originales en INT4 (Q4_0) e INT8 (Q8_0) junto con un tokenizador convertido al formato `.mlt`.

El interés de esta ficha es doble. Por un lado, documenta una ruta de despliegue alternativa para SmolLM2-135M-Instruct orientada a entornos sin GPU, con binarios ligeros y una API compatible con OpenAI. Por otro, sirve como referencia de las cifras reales de calidad y velocidad que cabe esperar al cuantizar un transformer de 135 millones de parámetros a 4 y 8 bits: perplejidad de 31,27 y 23,54 respectivamente sobre wikitext-2, y velocidades de decodificación de 414,3 y 247,5 tokens por segundo en un procesador EPYC con build AVX2 y 4 hilos.

El modelo base, SmolLM2-135M-Instruct, es un transformer decoder-only pequeño con 8192 posiciones de contexto, entrenado por Hugging Face para tareas de generación de texto y conversación con instrucciones. Esta conversión conserva esa ventana de contexto, aunque el runtime aplica 4096 posiciones por defecto salvo que se ajuste el tamaño de la caché KV con el flag `--ctx`. La licencia Apache 2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-135M-Instruct) |
| Parametros totales | 135 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 posiciones registradas en los ficheros; 4096 por defecto en `ml_run` y `ml_server` |
| Tipos de cuantizacion | Q4_0 (INT4, 4,5 bits por peso) y Q8_0 (INT8, 8,5 bits por peso), con escalas f16 por bloque de 32 pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlb` (formato propio de Krafla); tokenizador en `.mlt` |
| Tamano de los ficheros | Q4_0: 72 MiB; Q8_0: 136 MiB; tokenizador: 1138 KiB |
| Tamano del repositorio | 0,5 GB |
| Runtime | Krafla 0.9.1 o superior (C11, sin dependencias) |
| Plataformas | Linux x86-64, AArch64 y ARMv7; Windows x86-64 |
| Extensiones SIMD | SSE2, AVX2, AVX-512 VNNI, ARMv7 NEON, i8mm, SVE |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parámetros. Esta conversión no reentrena ni modifica la arquitectura: toma los tensores en safetensors del modelo original y los recodifica en dos variantes de cuantización por bloques. En Q4_0 cada matriz se almacena a 4 bits con una escala f16 compartida por cada bloque de 32 pesos, lo que resulta en 4,5 bits efectivos por peso; en Q8_0 el esquema es idéntico pero a 8 bits, con 8,5 bits efectivos por peso. El tokenizador se convierte desde `tokenizer.json` a un fichero `.mlt` mediante `tools/convert_tokenizer.py`.

La conversión se realizó con Krafla 0.9.1 (commit `767d005`) el 9 de noviembre de 2026, usando los comandos `tools/convert.py hf` con `--wtype q4` y `--wtype q8`. No hay información en la documentación proporcionada sobre el dataset de entrenamiento original, el número de tokens vistos, ni sobre si el modelo base pasó por RLHF o DPO; esos detalles corresponden a la model card de HuggingFaceTB/SmolLM2-135M-Instruct, no incluida aquí. La innovación técnica relevante de este repositorio no está en el modelo sino en el runtime: un motor C11 sin dependencias que selecciona en tiempo de ejecución la build SIMD más capaz soportada por la CPU y expone un servidor con API compatible con OpenAI.

## Capacidades

- Generación de texto autoregresiva en modo chat y en modo completion, con plantilla de chat `smollm` integrada en el runtime.
- Conversación de un solo turno y multi-turno dentro de la ventana de contexto configurada (hasta 8192 posiciones si se ajusta la caché KV).
- Respuesta a preguntas factuales sencillas; la model card documenta la respuesta correcta a "What is the capital of France?" en modo greedy.
- Inferencia exclusiva en CPU, sin necesidad de GPU ni de bibliotecas de aceleración externas.
- Servidor HTTP con API compatible con OpenAI en `/v1`, lo que permite sustituir backends en clientes existentes.
- Ejecución multi-hilo configurable mediante el flag `-t` (4 hilos en las mediciones publicadas).
- Control del tamaño de la caché KV mediante `--ctx N`, lo que permite trade-off entre memoria y longitud de contexto.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Despliegue en dispositivos sin GPU: el fichero Q4_0 ocupa 72 MiB y el runtime es un binario C11 sin dependencias, por lo que el modelo cabe en sistemas embebidos con Linux ARMv7 o AArch64 y en contenedores mínimos sin CUDA.
- Prototipado local de aplicaciones de chat: `ml_server` expone una API compatible con OpenAI en `http://127.0.0.1:8080/v1`, lo que permite apuntar clientes y SDK existentes al runtime sin cambiar código de aplicación.
- Pruebas de integración en CI: al no requerir GPU ni dependencias, el binario y los pesos se pueden incluir en pipelines de integración continua para validar flujos de generación de texto de extremo a extremo con un coste de recursos mínimo.
- Generación de texto de bajo coste en el borde: tareas de resumen corto, clasificación con plantilla o respuestas plantilladas donde la latencia importa más que la profundidad de razonamiento, aprovechando los 414,3 tok/s de decodificación del Q4_0 en AVX2.
- Evaluación comparativa de cuantizaciones: el par Q4_0/Q8_0 con perplejidades medidas (31,27 frente a 23,54 en wikitext-2) sirve para calibrar la pérdida de calidad aceptable en un despliegue concreto antes de elegir variante.
- Servicio de completado en entornos air-gapped: al ser un binario único con pesos locales y sin llamadas de red, encaja en redes aisladas donde no se pueden instalar frameworks de inferencia con dependencias transitivas.
- Experimentación educativa sobre inferencia en CPU: el repositorio y el runtime permiten estudiar el efecto de las extensiones SIMD (SSE2, AVX2, AVX-512 VNNI, NEON, SVE) sobre el throughput real de un transformer pequeño.

## Benchmarks y rendimiento

Las únicas métricas publicadas son las de la model card, medidas en un GitHub runner con AMD EPYC 9V45 de 96 núcleos, 4 hilos y build AVX2 de Krafla. La perplejidad se calcula sobre el test de wikitext-2 con 4 fragmentos de 512 tokens; la velocidad proviene de `ml_bench -n 128` (128 tokens de prompt y 128 tokens decodificados).

| Fichero | Pesos | Tamano | Perplejidad (wikitext-2) | Prefill (tok/s) | Decode (tok/s) |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct-Q4_0.mlb | Q4_0, todas las matrices a 4 bits | 72 MiB | 31,27 | 2141 | 414,3 |
| SmolLM2-135M-Instruct-Q8_0.mlb | Q8_0, todas las matrices a 8 bits | 136 MiB | 23,54 | 1497 | 247,5 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La perplejidad solo es comparable entre ficheros del mismo modelo, según advierte el autor.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU. La memoria RAM necesaria ronda los 72 MiB de pesos para Q4_0 y 136 MiB para Q8_0, más la caché KV correspondiente al contexto configurado.
- GPU: no se utiliza ninguna. El runtime no soporta aceleración por GPU según la información disponible.
- CPU x86-64: se recomienda AVX2 como mínimo práctico; AVX-512 VNNI ofrece el mejor rendimiento en servidores. SSE2 funciona como línea base.
- CPU ARM: ARMv7 NEON, AArch64, i8mm y SVE están soportados por el runtime.
- Cabe en cualquier CPU de consumo moderna: el modelo completo ocupa menos de 150 MiB en disco y se ejecuta en un solo proceso con hilos configurables.
- Despliegue: binarios `ml_run` (CLI) y `ml_server` (API OpenAI) de las releases de Krafla 0.9.1 o superior para Linux x86-64, AArch64, ARMv7 y Windows x86-64. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con estos ficheros `.mlb`.
- Throughput de referencia: 414,3 tok/s de decodificación y 2141 tok/s de prefill con Q4_0 en EPYC 9V45 con 4 hilos y AVX2; 247,5 tok/s de decodificación con Q8_0 en el mismo entorno.
- Latencia: no se publican medidas de latencia por petición; puede estimarse a partir del throughput de decodificación para secuencias de longitud conocida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct-krafla (Q4_0) | 135 M | 8192 (4096 por defecto) | `.mlb` / Krafla (CPU) | Apache 2.0 | Hugging Face, 0 descargas |
| SmolLM2-135M-Instruct (original) | 135 M | 8192 | safetensors / transformers, llama.cpp, etc. | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2-135M-Instruct en GGUF (Q4_0) | 135 M | 8192 | GGUF / llama.cpp (CPU y GPU) | Apache 2.0 | Disponible en el ecosistema llama.cpp |

La comparación relevante es frente al modelo base y a su versión GGUF: mismos pesos y misma licencia, con diferencias en el runtime, el formato y el ecosistema de herramientas. No se dispone de datos de benchmarks de calidad para comparar rendimiento entre estas variantes más allá de la perplejidad publicada.

## Limitaciones y advertencias

- Modelo de 135 millones de parámetros: la capacidad de razonamiento, matemáticas y código es muy limitada en comparación con modelos de mayor tamano; no es adecuado para tareas que requieran precisión factual o lógica compleja.
- Riesgo elevado de alucinación en preguntas factuales fuera de dominios muy comunes; la model card solo documenta un ejemplo trivial correcto.
- La perplejidad en Q4_0 (31,27) es notablemente peor que en Q8_0 (23,54) sobre wikitext-2, lo que indica una pérdida de calidad medible al bajar a 4 bits; conviene validar la tarea concreta antes de elegir Q4_0.
- Idiomas soportados no documentados en este repositorio; el comportamiento multilingüe depende del modelo base y no está verificado aquí.
- El contexto por defecto es de 4096 posiciones aunque los ficheros registren 8192; usar la ventana completa requiere pasar `--ctx N` y consume más memoria para la caché KV.
- El formato `.mlb` es propietario del runtime Krafla: no es portable a llama.cpp, transformers ni otras herramientas sin reconversión desde el modelo base.
- Dependencia de una versión concreta del runtime (Krafla 0.9.1 o superior); versiones anteriores no cargarán estos ficheros.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación por terceros.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las limitaciones del modelo base, incluidos los sesgos de su dataset de entrenamiento, no documentados en esta información.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jonpark0/SmolLM2-135M-Instruct-krafla
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Runtime Krafla (GitHub): https://github.com/JonPark0/krafla
- Releases de Krafla: https://github.com/JonPark0/krafla/releases
- Guía de usuario de Krafla (formatos Q8/Q4): https://github.com/JonPark0/krafla/blob/main/docs/user-guide.md#q8-q4-or-mixed
- Comparativa con llama.cpp: https://github.com/JonPark0/krafla/blob/main/docs/benchmarks.md
- Commit de conversión: https://github.com/JonPark0/krafla/commit/767d005e821ff916776f0bda540ebcd4a2f53152
