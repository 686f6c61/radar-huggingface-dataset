# jonpark0/SmolLM2-360M-Instruct-isa-lm

## Resumen

SmolLM2-360M-Instruct-isa-lm es una conversión cuantizada del modelo SmolLM2-360M-Instruct de Hugging Face, publicada por el usuario jonpark0. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución de los pesos originales en formatos INT4 (Q4_0) e INT8 (Q8_0) empaquetados en el formato propietario `.mlb` del runtime Krafla, un motor de inferencia en C11 sin dependencias externas diseñado para ejecución exclusiva en CPU.

El objetivo de esta publicación es permitir la ejecución de un modelo de lenguaje de 360 millones de parámetros en hardware sin GPU, cubriendo arquitecturas x86-64 (desde SSE2 hasta AVX-512 VNNI) y ARM (desde ARMv7 NEON hasta i8mm y SVE). El modelo base SmolLM2-360M-Instruct es un transformer decoder-only con 8192 posiciones de contexto, orientado a generación de texto e instrucciones, y esta conversión preserva esa ventana de contexto en los ficheros resultantes.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue para un runtime concreto, con cero descargas y cero likes en el momento de la consulta, y con una model card que documenta exclusivamente el proceso de conversión y las métricas de velocidad y perplejidad del runtime, no las capacidades del modelo subyacente. La información sobre arquitectura, entrenamiento y benchmarks del modelo original no está incluida en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 360 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 posiciones registradas en los ficheros; el runtime usa 4096 por defecto salvo que se pase `--ctx N` |
| Tipos de cuantizacion | Q4_0 (4 bits por matriz, escalas f16 por bloque de 32 pesos, 4.5 bits/peso efectivos) y Q8_0 (8 bits por matriz, escalas f16 por bloque de 32 pesos, 8.5 bits/peso efectivos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (la del modelo original, copiada en el repositorio) |
| Formato de pesos | `.mlb` (formato propio de Krafla) y `tokenizer.mlt` para el tokenizador; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas internas del modelo original.

La contribución técnica de esta publicación es el proceso de conversión y cuantización. Los pesos se convierten desde los safetensors originales mediante las herramientas `convert.py` y `convert_tokenizer.py` de Krafla 0.9.1 (commit 767d005). La cuantización Q4_0 y Q8_0 mantiene una escala en formato f16 por cada bloque de 32 pesos, lo que resulta en 4.5 y 8.5 bits por peso respectivamente. El runtime Krafla está escrito en C11 sin dependencias y selecciona automáticamente la build más capaz soportada por la CPU (SSE2, AVX2, AVX-512 VNNI en x86-64; NEON, i8mm, SVE en ARM).

## Capacidades

- Generación de texto e instrucciones, heredadas del modelo base SmolLM2-360M-Instruct.
- Conversación multi-turno mediante el modo `--chat smollm` del runtime Krafla.
- Ejecución en CPU sin GPU, con soporte para x86-64 (SSE2 hasta AVX-512 VNNI) y ARM (ARMv7 NEON hasta i8mm y SVE).
- Servicio compatible con la API de OpenAI mediante `ml_server` en `http://127.0.0.1:8080/v1`.
- Gestión de contexto configurable: los ficheros registran 8192 posiciones y el runtime permite ajustar el tamaño de la caché KV con `--ctx N`.
- Capacidades de tool calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia en dispositivos sin GPU: el modelo Q4_0 ocupa 194 MiB y puede ejecutarse en portátiles, mini-PC o servidores sin acelerador mediante Krafla, lo que lo hace adecuado para entornos con restricciones de hardware.
- Despliegue en sistemas embebidos ARM: gracias al soporte de ARMv7 NEON, i8mm y SVE, el modelo puede integrarse en dispositivos ARM de gama baja para tareas de generación de texto acotadas.
- Servicio local con API compatible con OpenAI: `ml_server` expone el modelo en `/v1`, lo que permite sustituir un backend remoto por uno local en prototipos y herramientas que ya hablan el protocolo de OpenAI.
- Pruebas de integración y CI: al ser un binario sin dependencias y con ficheros de 194 MiB (Q4_0) o 367 MiB (Q8_0), es viable incluirlo en pipelines de pruebas que necesiten un modelo de lenguaje real sin infraestructura GPU.
- Asistentes conversacionales ligeros: el modo `--chat smollm` permite mantener conversaciones multi-turno con un contexto de hasta 4096 posiciones por defecto, suficiente para diálogos de soporte acotados.
- Evaluación comparativa de runtimes: las métricas publicadas (perplejidad en wikitext-2 y velocidad de prefill/decode) permiten usar estos ficheros como referencia para comparar Krafla con llama.cpp u otros motores en CPU.

## Benchmarks y rendimiento

Los datos publicados se refieren al runtime Krafla, medidos en un GitHub runner (AMD EPYC 9V74 de 80 núcleos, 4 hilos, build `avx2`). La perplejidad se mide en el conjunto de test de wikitext-2 con 4 fragmentos de 512 tokens; la velocidad con `ml_bench -n 128` (128 tokens de prompt y 128 tokens decodificados).

| Fichero | Pesos | Tamano | Perplejidad (wikitext-2) | Prefill (tok/s) | Decode (tok/s) |
|---|---|---:|---:|---:|---:|
| SmolLM2-360M-Instruct-Q4_0.mlb | Q4_0, todas las matrices 4 bits | 194 MiB | 22.15 | 570 | 142.9 |
| SmolLM2-360M-Instruct-Q8_0.mlb | Q8_0, todas las matrices 8 bits | 367 MiB | 17.45 | 341 | 77.6 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU.
- Memoria RAM: al menos el tamaño del fichero más la caché KV. El Q4_0 ocupa 194 MiB y el Q8_0 367 MiB; la caché KV crece con `--ctx N` (4096 posiciones por defecto, hasta 8192).
- CPU x86-64: soporte desde SSE2 hasta AVX-512 VNNI; la build más rápida se selecciona automáticamente.
- CPU ARM: soporte desde ARMv7 NEON hasta i8mm y SVE; también AArch64.
- GPU: no se utiliza GPU en ningún caso.
- Sistemas operativos: Linux x86-64, AArch64, ARMv7 y Windows x86-64 (según los releases de Krafla 0.9.1 o posterior).
- Despliegue: binarios `ml_run` (CLI) y `ml_server` (API compatible con OpenAI) del proyecto Krafla. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los valores de la tabla anterior (hasta 570 tok/s de prefill y 142.9 tok/s de decode en Q4_0 con 4 hilos en un EPYC 9V74) sirven como referencia; el rendimiento variará según la CPU y el número de hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-isa-lm (esta ficha) | 360 M | 8192 (4096 por defecto en runtime) | Q4_0, Q8_0 | Apache 2.0 | `.mlb` / Krafla (CPU) |
| SmolLM2-360M-Instruct (original) | 360 M | 8192 | safetensors en fp32/bf16 | Apache 2.0 | safetensors / transformers |
| SmolLM2-360M-Instruct en GGUF | 360 M | 8192 | Q4_0, Q8_0 y otras | Apache 2.0 | GGUF / llama.cpp (CPU) |

La comparación con alternativas de la misma categoría se limita al modelo base y a su variante GGUF, ya que la información proporcionada no incluye datos de rendimiento de terceros. No se dispone de benchmarks comparativos entre Krafla y llama.cpp en esta ficha, aunque la model card enlaza a una página de comparación en el repositorio del runtime.

## Limitaciones y advertencias

- Modelo de 360 millones de parámetros: su capacidad de razonamiento, conocimiento factual y coherencia en contextos largos es limitada en comparación con modelos de mayor tamaño; no es adecuado para tareas que requieran precisión factual alta.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en esta conversión.
- La model card no documenta sesgos conocidos, composición del dataset ni idiomas soportados; no es posible evaluar sesgos ni cobertura lingüística a partir de la información disponible.
- La cuantización Q4_0 degrada la perplejidad de forma notable (22.15 frente a 17.45 en Q8_0 sobre wikitext-2); para tareas sensibles a la calidad conviene usar Q8_0.
- El formato `.mlb` es propietario de Krafla: no es compatible con llama.cpp, transformers, vLLM ni otras herramientas estándar. El modelo solo se puede ejecutar con el runtime Krafla.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo original y debe verificarse cualquier restricción adicional del modelo base.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado en noviembre de 2026; no hay evidencia de uso en producción ni de validación por terceros.
- El contexto efectivo por defecto es de 4096 posiciones, la mitad del máximo registrado; usar las 8192 requiere pasar `--ctx 8192` y aumenta el consumo de memoria de la caché KV.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jonpark0/SmolLM2-360M-Instruct-isa-lm
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Runtime Krafla: https://github.com/JonPark0/krafla
- Releases de Krafla: https://github.com/JonPark0/krafla/releases
- Commit de conversión: https://github.com/JonPark0/krafla/commit/767d005e821ff916776f0bda540ebcd4a2f53152
- Guía de usuario de Krafla (formatos Q8/Q4): https://github.com/JonPark0/krafla/blob/main/docs/user-guide.md#q8-q4-or-mixed
- Comparación con llama.cpp: https://github.com/JonPark0/krafla/blob/main/docs/benchmarks.md
