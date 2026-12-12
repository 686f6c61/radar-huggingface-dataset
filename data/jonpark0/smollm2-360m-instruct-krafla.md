# jonpark0/SmolLM2-360M-Instruct-krafla

## Resumen

SmolLM2-360M-Instruct-krafla es una conversión cuantizada del modelo SmolLM2-360M-Instruct de Hugging Face, publicada por jonpark0 para el runtime Krafla, un motor de inferencia en C11 sin dependencias externas orientado a CPU. El modelo original es un transformer decoder-only de 360 millones de parámetros entrenado por el equipo SmolLM de Hugging Face, afinado para instrucciones y conversación. Esta ficha describe la variante cuantizada, que mantiene la licencia Apache 2.0 del modelo base.

La relevancia de esta publicación no está en el modelo en sí, sino en el formato de despliegue: proporciona pesos en Q4_0 y Q8_0 empaquetados en archivos `.mlb` que Krafla carga directamente en x86-64 (desde SSE2 hasta AVX-512 VNNI) y ARM (desde ARMv7 NEON hasta i8mm y SVE), sin necesidad de Python, PyTorch ni ninguna otra dependencia. Esto lo hace adecuado para entornos con recursos muy limitados, sistemas embebidos, CI y despliegues en CPU sin GPU.

El contexto registrado en los archivos es de 8192 posiciones, aunque las herramientas `ml_run` y `ml_server` usan 4096 por defecto salvo que se indique `--ctx N`. El repositorio ocupa 1.4 GB e incluye los dos archivos de pesos y el tokenizador en formato `.mlt`. El modelo no cuenta con descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-360M-Instruct) |
| Parametros totales | 360 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 posiciones registradas en los archivos; 4096 por defecto en `ml_run`/`ml_server` |
| Tipos de cuantizacion | Q4_0 (4,5 bits/peso efectivos) y Q8_0 (8,5 bits/peso efectivos), con una escala f16 por bloque de 32 pesos |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | `.mlb` (formato propio de Krafla) y tokenizador `.mlt`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del SmolLM2-360M-Instruct original: un transformer decoder-only de 360 millones de parámetros, entrenado por Hugging Face y afinado para seguir instrucciones. La model card de esta conversión no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base; esos datos corresponden a la model card original de SmolLM2.

La innovación de esta publicación es el pipeline de conversión y el formato de almacenamiento. Los pesos se convierten desde los safetensors del modelo base mediante `tools/convert.py hf` de Krafla 0.9.1 (commit `767d005`, 9 de noviembre de 2026), con `--wtype q4` o `--wtype q8`. El tokenizador se transforma a `.mlt` con `tools/convert_tokenizer.py`. La cuantización Q4_0 y Q8_0 conserva una escala en f16 por cada bloque de 32 pesos, lo que da 4,5 y 8,5 bits por peso respectivamente. El runtime Krafla selecciona automáticamente la build más capaz que soporte la CPU (SSE2, AVX2, AVX-512 VNNI, ARMv7 NEON, i8mm, SVE).

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla `--chat smollm`.
- Seguimiento de instrucciones y respuesta a preguntas de conocimiento general; la model card muestra una respuesta codiciosa correcta a "What is the capital of France? Answer in one sentence.".
- Razonamiento básico y tareas de comprensión de lenguaje de corta y media longitud, limitado por el tamaño de 360 M de parámetros.
- Inferencia completamente en CPU, sin GPU ni dependencias de Python.
- Servido mediante API compatible con OpenAI a través de `ml_server` en `http://127.0.0.1:8080/v1`.
- Soporte de contexto configurable hasta 8192 posiciones mediante `--ctx N`.
- Capacidades multilingües: no disponible (la model card no las detalla).
- Tool calling, agentes y visión: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en CPU: el modelo puede gestionar diálogos de un solo turno o multi-turno cortos en máquinas sin GPU, usando `ml_server` con la API compatible con OpenAI y un contexto de 4096 posiciones por defecto.
- Despliegue en sistemas embebidos y ARM: gracias a las builds para ARMv7 NEON, i8mm y SVE, puede ejecutarse en placas SBC y dispositivos de borde donde no hay soporte de PyTorch ni CUDA.
- Pruebas en CI/CD: al ser un binario sin dependencias, se puede incluir en pipelines de integración para validar prompts, plantillas de chat o flujos de inferencia sin instalar un stack de ML.
- Prototipado rápido de aplicaciones de chat: con 194 MiB en Q4_0 y 142,9 tok/s de decodificación en un EPYC de 4 hilos, permite iterar sobre la lógica de aplicación antes de pasar a un modelo mayor.
- Generación de texto de bajo coste en servidores compartidos: el consumo de memoria reducido (194 MiB en Q4_0) permite ejecutar varias instancias en paralelo en una sola máquina.
- Educación y demostraciones: útil para explicar el funcionamiento de un transformer cuantizado y de un runtime de inferencia en C, con pesos y código abiertos.
- Filtrado y clasificación de texto sencilla: respuestas cortas y deterministas con decodificación codiciosa para tareas de extracción o resumen muy acotado.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la model card, medidos en un GitHub runner (AMD EPYC 9V74, 4 hilos) con la build `avx2` de Krafla. La perplejidad se mide en wikitext-2, 4 fragmentos de 512 tokens; la velocidad con `ml_bench -n 128` (128 tokens de prompt y 128 decodificados).

| Archivo | Pesos | Tamano | Perplejidad (wikitext-2) | Prefill | Decode |
|---|---|---:|---:|---:|---:|
| `SmolLM2-360M-Instruct-Q4_0.mlb` | Q4_0, todas las matrices a 4 bits | 194 MiB | 22,15 | 570 tok/s | 142,9 tok/s |
| `SmolLM2-360M-Instruct-Q8_0.mlb` | Q8_0, todas las matrices a 8 bits | 367 MiB | 17,45 | 341 tok/s | 77,6 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU. Memoria RAM necesaria aproximada: 194 MiB (Q4_0) o 367 MiB (Q8_0) para los pesos, más la caché KV según `--ctx N`.
- GPU: no se usa GPU; el runtime es CPU-only.
- CPU x86-64: soporte desde SSE2 hasta AVX-512 VNNI; se recomienda AVX2 o superior para el rendimiento publicado.
- CPU ARM: soporte desde ARMv7 NEON hasta i8mm y SVE (AArch64).
- Cabe en cualquier equipo de consumo: un Raspberry Pi, un mini-PC o un portátil antiguo son suficientes.
- Opciones de despliegue: binarios de Krafla (`ml_run` para CLI y `ml_server` para API compatible con OpenAI), versión 0.9.1 o superior, en Linux x86-64, AArch64, ARMv7 y Windows x86-64. No hay soporte de vLLM, llama.cpp, Ollama ni TGI para estos archivos `.mlb`.
- Latencia y throughput: 142,9 tok/s de decodificación y 570 tok/s de prefill en Q4_0; 77,6 tok/s de decodificación y 341 tok/s de prefill en Q8_0, medidos con 4 hilos en un AMD EPYC 9V74.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-krafla (esta ficha) | 360 M | 8192 (4096 por defecto) | `.mlb` / Krafla (CPU) | Apache 2.0 | Hugging Face, 0 descargas |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360 M | 8192 | safetensors / transformers, llama.cpp (GGUF) | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2-1.7B-Instruct | 1,7 B | 8192 | safetensors / transformers, GGUF | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32 768 | safetensors / transformers, GGUF | Apache 2.0 | Hugging Face |

La comparación directa con alternativas en el mismo formato no está disponible: Krafla es un runtime propio y no hay otros repositorios `.mlb` comparables en la información proporcionada. Frente al modelo base, esta conversión pierde compatibilidad con el ecosistema transformers y llama.cpp a cambio de un binario sin dependencias y un rendimiento medido en CPU.

## Limitaciones y advertencias

- El modelo base tiene 360 M de parámetros: su capacidad de razonamiento, conocimiento factual y coherencia en contextos largos es limitada en comparación con modelos de varios miles de millones de parámetros.
- Riesgo de alucinación alto en preguntas factuales, fechas, cifras y referencias; no debe usarse como fuente de verdad sin verificación.
- La model card no documenta sesgos del modelo base ni evaluación de seguridad; se heredan los sesgos del dataset de entrenamiento de SmolLM2, no detallados aquí.
- Idiomas soportados no documentados en esta conversión; el rendimiento fuera del inglés no está garantizado.
- La cuantización Q4_0 degrada la perplejidad de 17,45 (Q8_0) a 22,15 en wikitext-2; para tareas sensibles a la calidad, Q8_0 es preferible a costa de mayor tamaño y menor velocidad.
- Los archivos `.mlb` solo son compatibles con Krafla 0.9.1 o superior; no se pueden cargar con transformers, llama.cpp, Ollama ni vLLM.
- El contexto por defecto es de 4096 posiciones aunque los archivos registren 8192; hay que pasar `--ctx N` para aprovechar el máximo, con el coste de memoria de la caché KV.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar los avisos de licencia y atribución del modelo base.
- Repositorio con 0 descargas y 0 valoraciones: no hay evidencia de uso en producción ni validación independiente de los archivos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jonpark0/SmolLM2-360M-Instruct-krafla
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Runtime Krafla: https://github.com/JonPark0/krafla
- Releases de Krafla: https://github.com/JonPark0/krafla/releases
- Commit de conversión: https://github.com/JonPark0/krafla/commit/767d005e821ff916776f0bda540ebcd4a2f53152
- Guía de usuario de Krafla: https://github.com/JonPark0/krafla/blob/main/docs/user-guide.md#q8-q4-or-mixed
- Comparativa con llama.cpp: https://github.com/JonPark0/krafla/blob/main/docs/benchmarks.md
