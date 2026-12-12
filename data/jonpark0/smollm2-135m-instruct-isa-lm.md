# jonpark0/SmolLM2-135M-Instruct-isa-lm

## Resumen

Esta ficha describe una conversión cuantizada del modelo SmolLM2-135M-Instruct, publicada por el usuario jonpark0 (JonPark0 en GitHub) para su uso con Krafla, un runtime de inferencia en C11 sin dependencias externas orientado a CPU. No se trata de un modelo nuevo, sino de una redistribución del modelo original de Hugging Face (HuggingFaceTB) en dos formatos propietarios (`.mlb`) con cuantización INT4 y INT8, junto con un tokenizador binario (`.mlt`). El objetivo es permitir la ejecución de un modelo de lenguaje de 135 millones de parámetros en hardware sin GPU, desde equipos x86-64 con SSE2 hasta ARM con NEON, i8mm o SVE.

El modelo base, SmolLM2-135M-Instruct, es un transformer decoder-only de 135M de parámetros con una ventana de contexto de 8192 posiciones, entrenado por Hugging Face y afinado para seguir instrucciones. La relevancia de esta conversión radica en su enfoque en el despliegue en el borde (edge) y en entornos con recursos muy limitados: el archivo Q4_0 ocupa 72 MiB y el Q8_0 136 MiB, lo que permite su ejecución en dispositivos con poca memoria y sin aceleración por GPU.

El interés técnico está en la combinación de cuantización por bloques de 32 pesos con escalas en f16 (4,5 y 8,5 bits por peso efectivos), el soporte multiarquitectura del runtime (SSE2, AVX2, AVX-512 VNNI, ARMv7 NEON, i8mm, SVE) y la inclusión de un servidor compatible con la API de OpenAI. La licencia Apache 2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-135M-Instruct) |
| Parametros totales | 135 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 posiciones (registradas en los archivos); 4096 por defecto en `ml_run` y `ml_server` |
| Tipos de cuantizacion | Q4_0 (4,5 bits/peso) y Q8_0 (8,5 bits/peso), con una escala f16 por bloque de 32 pesos |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlb` (formato propietario de Krafla); tokenizador en `.mlt` |
| Tamano de los archivos | Q4_0: 72 MiB; Q8_0: 136 MiB; tokenizer: 1138 KiB |
| Tamano del repositorio | 0,5 GB |
| Runtime | Krafla 0.9.1 o superior (Linux x86-64, AArch64, ARMv7; Windows x86-64) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base SmolLM2-135M-Instruct, un transformer decoder-only de 135M de parámetros. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card de esta conversión no documenta el proceso de entrenamiento del modelo base, sino únicamente el proceso de conversión y cuantización.

La innovación técnica de esta publicación no reside en la arquitectura del modelo, sino en el pipeline de conversión y en el runtime de destino. La cuantización Q4_0 y Q8_0 emplea una escala f16 por cada bloque de 32 pesos, lo que resulta en 4,5 y 8,5 bits por peso respectivamente. La conversión se realizó con las herramientas `convert_tokenizer.py` y `convert.py` de Krafla 0.9.1 (commit 767d005), partiendo de los safetensors del modelo original. El runtime Krafla está escrito en C11 sin dependencias y selecciona automáticamente la build más capaz que soporte la CPU (desde SSE2 hasta AVX-512 VNNI en x86-64, y desde ARMv7 NEON hasta i8mm y SVE en ARM).

## Capacidades

- Generación de texto conversacional: el modelo está afinado para instrucciones y responde a peticiones de una sola vuelta, como se muestra en el ejemplo de la model card ("The capital of France is Paris.").
- Razonamiento básico y respuesta a preguntas: limitado por el tamaño de 135M de parámetros.
- Generación de código y matemáticas: capacidad muy limitada por la escala del modelo; no se documentan resultados específicos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo base no está orientado a este uso.
- Capacidades multilingües: no documentadas en esta conversión; dependen del modelo base.
- Capacidades especiales: no se documentan modos de razonamiento extendido, visión ni audio.
- Plantilla de chat: se invoca con `--chat smollm` en el runtime Krafla.
- Servidor compatible con la API de OpenAI mediante `ml_server`, expuesto en `http://127.0.0.1:8080/v1`.

## Casos de uso

- Inferencia en el borde sin GPU: el archivo Q4_0 de 72 MiB cabe en dispositivos con memoria muy limitada (Raspberry Pi, routers, sistemas embebidos ARMv7 o AArch64) y se ejecuta con Krafla sobre NEON o SVE, sin dependencias externas.
- Asistentes conversacionales ligeros en local: con `ml_server` y la API compatible con OpenAI, se puede integrar en aplicaciones de escritorio o utilidades CLI que necesiten un chatbot sin conexión a internet.
- Clasificación y extracción de texto simple: tareas de etiquetado, resumen muy corto o reformulación de frases en pipelines por lotes donde el coste por token debe ser mínimo.
- Prototipado y pruebas de pipelines de inferencia: útil para validar integraciones con la API de OpenAI antes de migrar a modelos mayores, con un coste computacional despreciable.
- Educación y demostraciones: permite mostrar el funcionamiento de un LLM cuantizado en hardware de bajo consumo, con velocidades medidas de 414,3 tok/s en decodificación (Q4_0) en un AMD EPYC 9V45 con 4 hilos.
- Despliegue en entornos air-gapped: al ser un runtime sin dependencias y un modelo de 72 MiB, se puede distribuir en un único binario y dos archivos para sistemas aislados.
- Generación de texto de baja latencia en CPU: con 2141 tok/s de prefill y 414,3 tok/s de decodificación en Q4_0, es adecuado para respuestas cortas en aplicaciones interactivas donde la latencia importa más que la calidad.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de perplejidad y velocidad medidas por el autor en un GitHub runner (AMD EPYC 9V45, 4 hilos, build `avx2` de Krafla):

| Archivo | Pesos | Tamano | Perplejidad (wikitext-2, 4 chunks de 512 tokens) | Prefill (tok/s) | Decode (tok/s) |
|---|---|---|---|---|---|
| Q4_0 | 4 bits por matriz | 72 MiB | 31,27 | 2141 | 414,3 |
| Q8_0 | 8 bits por matriz | 136 MiB | 23,54 | 1497 | 247,5 |

La perplejidad se midió con `tools/perplexity.py --ctx 512 --chunks 4` y solo es comparable entre archivos del mismo modelo. Las velocidades provienen de `ml_bench -n 128` (128 tokens de prompt y 128 tokens decodificados). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia es exclusivamente en CPU. El uso de memoria RAM es aproximadamente el tamaño del archivo más la caché KV: unos 72 MiB para Q4_0 y 136 MiB para Q8_0, más la caché correspondiente a la ventana de contexto configurada (4096 posiciones por defecto).
- GPU recomendadas: no aplica; Krafla es un runtime CPU-only.
- CPU compatibles: x86-64 con SSE2, AVX2 o AVX-512 VNNI; ARMv7 con NEON; AArch64 con NEON, i8mm o SVE.
- ¿Cabe en hardware de consumo? Sí, en cualquier CPU moderna de escritorio o portátil, e incluso en placas SBC ARM.
- Opciones de despliegue: Krafla (`ml_run` para CLI y `ml_server` para servidor con API OpenAI). No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos archivos `.mlb`.
- Latencia y throughput: medidos en un AMD EPYC 9V45 con 4 hilos y build `avx2`: 2141 tok/s de prefill y 414,3 tok/s de decodificación en Q4_0; 1497 tok/s y 247,5 tok/s en Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct (original) | 135M | 8192 | safetensors, transformers | Apache 2.0 | Hugging Face |
| Esta conversión (Q4_0 / Q8_0) | 135M | 8192 (4096 por defecto) | `.mlb`, Krafla (CPU) | Apache 2.0 | Hugging Face, 0 descargas |
| SmolLM2-360M-Instruct | 360M | 8192 | safetensors, transformers | Apache 2.0 | Hugging Face |

La comparación más directa es con el modelo original en safetensors, que requiere PyTorch y una GPU o CPU con mayor sobrecarga de software. Frente a SmolLM2-360M-Instruct, esta conversión ofrece menor calidad pero un tamaño de archivo mucho menor (72 MiB frente a cientos de MiB) y un runtime sin dependencias. No se dispone de datos de benchmarks comparativos entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Calidad limitada por el tamaño: con 135M de parámetros, el modelo tiene una capacidad de razonamiento, conocimiento factual y generación de código muy restringida; es propenso a errores y a respuestas superficiales.
- Riesgo de alucinación: elevado en preguntas factuales fuera de dominios simples, como es habitual en modelos de esta escala.
- Idiomas: no se documentan los idiomas soportados en esta conversión; deben verificarse contra la model card del modelo base.
- Contexto efectivo: aunque los archivos registran 8192 posiciones, `ml_run` y `ml_server` usan 4096 por defecto salvo que se pase `--ctx N`; un contexto mayor incrementa el uso de memoria de la caché KV.
- Formato propietario: los archivos `.mlb` y `.mlt` solo son utilizables con Krafla; no son compatibles con llama.cpp, transformers, vLLM ni Ollama.
- Madurez del ecosistema: el repositorio tiene 0 descargas y 0 likes, y el runtime Krafla es un proyecto joven (versión 0.9.1); no hay evidencia de uso en producción.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al modelo original de Hugging Face.
- Sin datos de sesgos: no se documentan evaluaciones de sesgo o toxicidad en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jonpark0/SmolLM2-135M-Instruct-isa-lm
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Runtime Krafla (GitHub): https://github.com/JonPark0/krafla
- Releases de Krafla: https://github.com/JonPark0/krafla/releases
- Commit de conversión: https://github.com/JonPark0/krafla/commit/767d005e821ff916776f0bda540ebcd4a2f53152
- Guía de usuario de Krafla: https://github.com/JonPark0/krafla/blob/main/docs/user-guide.md
- Comparativa con llama.cpp: https://github.com/JonPark0/krafla/blob/main/docs/benchmarks.md
