# jonpark0/TinyLlama-1.1B-Chat-v1.0-isa-lm

## Resumen

TinyLlama-1.1B-Chat-v1.0-isa-lm es una conversión cuantizada del modelo TinyLlama-1.1B-Chat-v1.0 de TinyLlama, publicada por jonpark0 en formato propietario `.mlb` para Krafla, un runtime de inferencia en C11 sin dependencias orientado exclusivamente a CPU. No se trata de un modelo nuevo ni de un reentrenamiento: los pesos son los originales de TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de 1.100 millones de parámetros con 2.048 posiciones de contexto, convertidos a INT4 e INT8.

El interés de esta ficha no reside en el modelo base, ampliamente conocido, sino en el empaquetado: ofrece tres variantes (Q4_0 puro, Q4_0 mixto con las matrices `v`, `o` y `down` en Q8_0, y Q8_0 completo) con métricas de perplejidad y velocidad medidas sobre un runner concreto, además de hashes SHA-256 verificables. Esto permite desplegar el modelo en entornos sin GPU, sin Python y sin las dependencias habituales de llama.cpp, usando únicamente binarios nativos para x86-64 (SSE2 hasta AVX-512 VNNI) y ARM (NEON hasta i8mm y SVE).

Es relevante para escenarios de edge computing, sistemas embebidos, CI/CD y servidores sin acelerador, donde el objetivo es servir un chatbot pequeño con la API de OpenAI en localhost. El repositorio tiene 4,0 GB y, en el momento de la consulta, cero descargas y cero likes, por lo que debe considerarse un artefacto de nicho vinculado al proyecto Krafla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de TinyLlama-1.1B-Chat-v1.0); runtime Krafla en C11 |
| Parametros totales | 1.100 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 posiciones |
| Tipos de cuantizacion | Q4_0 (4,5 bits/peso), Q4_0 mixto con `v,o,down` en Q8_0, Q8_0 (8,5 bits/peso) |
| Idiomas soportados | No disponible (el modelo base es mayoritariamente ingles; la model card no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlb` (formato propio de Krafla); tokenizer en `.mlt` |

## Arquitectura y entrenamiento

La arquitectura es la del TinyLlama-1.1B-Chat-v1.0 original: un transformer decoder-only con atención causal completa, 22 capas, dimensión oculta de 2.048, 32 cabezas de atención, RoPE y activación SwiGLU, entrenado por el equipo de TinyLlama sobre aproximadamente 3 billones de tokens y posteriormente alineado con SFT y DPO para el modo chat. Esta ficha no aporta entrenamiento nuevo: la conversión se realizó con Krafla 0.9.1 (commit `767d005`) el 9 de noviembre de 2026 a partir de los safetensors del modelo base, mediante las herramientas `convert_tokenizer.py` y `convert.py`.

La innovación técnica está en el formato de cuantización y en el runtime. Q4_0 y Q8_0 usan una escala f16 por bloque de 32 pesos, lo que resulta en 4,5 y 8,5 bits por peso respectivamente. La variante mixta mantiene las proyecciones de valor, salida y feed-forward descendente en Q8_0 para reducir la pérdida de calidad, a costa de un mayor tamaño. Krafla compila variantes específicas por ISA (SSE2, AVX2, AVX-512 VNNI, ARMv7 NEON, i8mm, SVE) y selecciona en tiempo de ejecución la más capaz que soporte la CPU, sin dependencias externas. El tokenizer se convierte a un formato binario propio (`.mlt`) y el chat se formatea con la plantilla Zephyr mediante el flag `--chat zephyr`.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con plantilla de chat Zephyr.
- Razonamiento básico y respuesta a preguntas factuales sencillas (el ejemplo de la model card responde correctamente a la capital de Francia).
- Generación de código y matemáticas a nivel básico, limitado por el tamaño del modelo base.
- Servido mediante API compatible con OpenAI (`/v1`) a través de `ml_server`, lo que permite integrarlo con clientes existentes.
- Ejecución en CPU pura, sin GPU ni Python, en Linux x86-64, AArch64, ARMv7 y Windows x86-64.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Chatbot local en estaciones de trabajo sin GPU: el binario `ml_run` con el fichero Q4_0 (590 MiB) permite conversar con el modelo usando 4 hilos y sin instalar Python ni CUDA, adecuado para entornos corporativos restringidos.
- Servicio de inferencia en contenedores ligeros: `ml_server` expone la API de OpenAI en `http://127.0.0.1:8080/v1`, de modo que aplicaciones ya construidas contra esa interfaz pueden apuntar al servidor sin cambios de código.
- Edge computing y dispositivos ARM: las builds para ARMv7 NEON, AArch64, i8mm y SVE permiten desplegar el modelo en placas y sistemas embebidos con Linux, donde otras pilas de inferencia no están disponibles.
- Pruebas de integración en CI/CD: al ser un binario sin dependencias, se puede incluir en pipelines para validar respuestas del modelo o como generador de texto determinista en tests de extremo a extremo.
- Evaluación comparativa de cuantizaciones: las tres variantes con perplejidad medida sobre wikitext-2 (10,56 / 10,36 / 10,31) permiten estudiar el compromiso entre tamaño, calidad y velocidad en un mismo hardware.
- Prototipado de asistentes de bajo coste: para demos y pruebas de concepto donde no se requiere la calidad de un modelo grande, el Q4_0 ofrece 52,4 tok/s de decodificación en un AMD EPYC de 4 hilos, suficiente para interacción en tiempo real.
- Distribución de artefactos verificables: los hashes SHA-256 publicados en `SHA256SUMS` permiten auditar la integridad de los pesos en despliegues regulados.

## Benchmarks y rendimiento

Los únicos datos publicados son de perplejidad y velocidad, medidos en un GitHub runner con AMD EPYC 9V74 de 80 núcleos usando 4 hilos y la build `avx2` de Krafla. La perplejidad se calcula sobre el test de wikitext-2 con 4 fragmentos de 512 tokens; la velocidad con `ml_bench -n 128` (128 tokens de prompt y 128 decodificados). No hay resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

| Fichero | Pesos | Tamano | Perplejidad | Prefill (tok/s) | Decode (tok/s) |
|---|---|---:|---:|---:|---:|
| Q4_0 | 4 bits en todas las matrices | 590 MiB | 10,56 | 192 | 52,4 |
| Q4_0 mixto | Q4_0 con `v,o,down` en Q8_0 | 761 MiB | 10,36 | 157 | 44,8 |
| Q8_0 | 8 bits en todas las matrices | 1115 MiB | 10,31 | 117 | 31,8 |

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU. El consumo de RAM ronda el tamaño del fichero más el estado de activaciones y KV cache para 2.048 posiciones.
- RAM estimada: aproximadamente 0,6 GB para Q4_0, 0,8 GB para Q4_0 mixto y 1,1 GB para Q8_0, más overhead del runtime.
- CPU: x86-64 con SSE2 como mínimo y AVX2 o AVX-512 VNNI recomendados; ARMv7 con NEON, AArch64, i8mm y SVE soportados. Se recomienda un mínimo de 4 hilos para acercarse a las cifras publicadas.
- GPU: no se usa ninguna; no hay soporte CUDA, ROCm ni Metal documentado.
- Despliegue: binarios `ml_run` y `ml_server` de las releases de Krafla 0.9.1 o superior. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento de referencia: 192 tok/s de prefill y 52,4 tok/s de decode con Q4_0 en un EPYC 9V74 con 4 hilos; en CPUs de consumo y portátiles las cifras serán previsiblemente inferiores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| TinyLlama-1.1B-Chat-v1.0-isa-lm (esta ficha) | 1,1 B | 2.048 | `.mlb` / Krafla (CPU) | Apache 2.0 | Hugging Face, 0 descargas |
| TinyLlama-1.1B-Chat-v1.0 (original) | 1,1 B | 2.048 | safetensors / transformers, vLLM, llama.cpp | Apache 2.0 | Hugging Face, ampliamente usado |
| TinyLlama-1.1B-Chat en GGUF (comunidad) | 1,1 B | 2.048 | GGUF / llama.cpp, Ollama | Apache 2.0 | Hugging Face, múltiples repositorios |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 | safetensors, GGUF / transformers, vLLM, llama.cpp | Apache 2.0 | Hugging Face |

La comparación de rendimiento entre estas alternativas no está disponible en la información proporcionada; solo se dispone de la perplejidad interna de las tres variantes de esta ficha, que no es comparable entre modelos distintos.

## Limitaciones y advertencias

- El modelo base es de 1.100 millones de parámetros: la calidad de razonamiento, matemáticas y código es limitada y propensa a errores en tareas complejas.
- Riesgo elevado de alucinación en preguntas factuales fuera del dominio común, inherente al tamaño del modelo.
- Contexto máximo de 2.048 posiciones, insuficiente para documentos largos o conversaciones extensas.
- Idiomas: la model card no declara idiomas soportados; el modelo base está entrenado mayoritariamente en inglés y su rendimiento en castellano no está verificado.
- El formato `.mlb` es propietario de Krafla y no es compatible con llama.cpp, transformers, vLLM ni otras pilas; migrar requiere reconvertir desde los safetensors originales.
- Dependencia de un proyecto de nicho: el repositorio tiene cero descargas y cero likes, y el runtime Krafla está mantenido por un único autor; el soporte a largo plazo no está garantizado.
- Las cifras de velocidad y perplejidad provienen de un único entorno (EPYC 9V74, 4 hilos, build AVX2) y no deben extrapolarse sin medir en el hardware objetivo.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero conviene conservar los avisos de atribución correspondientes.
- No se documentan salvaguardas adicionales, filtros de seguridad ni evaluaciones de sesgo para esta conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonpark0/TinyLlama-1.1B-Chat-v1.0-isa-lm
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Repositorio de Krafla: https://github.com/JonPark0/krafla
- Releases de Krafla: https://github.com/JonPark0/krafla/releases
- Guía de usuario de Krafla (formatos Q8, Q4 y mixto): https://github.com/JonPark0/krafla/blob/main/docs/user-guide.md#q8-q4-or-mixed
- Comparativa con llama.cpp: https://github.com/JonPark0/krafla/blob/main/docs/benchmarks.md
- Commit de conversión: https://github.com/JonPark0/krafla/commit/767d005e821ff916776f0bda540ebcd4a2f53152
