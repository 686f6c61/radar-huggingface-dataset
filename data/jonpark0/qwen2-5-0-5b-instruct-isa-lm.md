# jonpark0/Qwen2.5-0.5B-Instruct-isa-lm

## Resumen

Qwen2.5-0.5B-Instruct-isa-lm es una conversión cuantizada del modelo Qwen2.5-0.5B-Instruct de Alibaba Qwen, publicada por el desarrollador jonpark0 para su uso con Krafla, un runtime de inferencia en C11 sin dependencias externas orientado exclusivamente a CPU. El repositorio no contiene pesos en formato safetensors ni GGUF, sino ficheros propietarios `.mlb` con cuantizaciones INT4 e INT8 (Q4_0, Q4_0 mixta y Q8_0) junto con un tokenizador en formato `.mlt`. El propósito es permitir ejecutar un modelo conversacional de 0,5 mil millones de parámetros en hardware x86-64 (desde SSE2 hasta AVX-512 VNNI) y ARM (desde ARMv7 NEON hasta i8mm y SVE) sin GPU ni librerías de terceros.

El modelo base, Qwen2.5-0.5B-Instruct, es un transformer decoder-only denso de la familia Qwen2.5, ajustado con instrucciones y con una ventana de contexto nativa de 32.768 posiciones. Esta conversión preserva esa longitud de contexto en los metadatos y permite servir el modelo mediante una API compatible con OpenAI a través de la herramienta `ml_server`. El interés práctico radica en la combinación de tamaño reducido (265 MiB en Q4_0) y despliegue en CPU pura, lo que lo hace adecuado para entornos con recursos muy limitados, pruebas locales y sistemas embebidos de gama alta.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantización de un modelo pequeño ya existente, no de un modelo nuevo. No hay datos publicados sobre idiomas soportados, benchmarks estándar ni detalles del entrenamiento original más allá de lo que aporta la model card. La licencia Apache 2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5 mil millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 posiciones registradas; por defecto 4.096 en `ml_run`/`ml_server` salvo `--ctx N` |
| Tipos de cuantizacion | Q4_0 (4,5 bits/peso), Q4_0 mixta con `emb,v,o,down` en Q8_0, Q8_0 (8,5 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlb` (formato propietario de Krafla); tokenizador en `.mlt` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de Qwen2.5 con 0,5 mil millones de parámetros, ajustado con instrucciones. La model card de esta conversión no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card original de Qwen2.5-0.5B-Instruct y no se reproducen aquí.

La innovación técnica de este repositorio es el formato de cuantización y el runtime. Los pesos se almacenan en Q4_0 o Q8_0 con una escala f16 por bloque de 32 pesos, lo que resulta en 4,5 y 8,5 bits por peso respectivamente. La variante mixta mantiene en Q8_0 las matrices de embedding (`emb`), proyección de valor (`v`), proyección de salida (`o`) y proyección descendente del MLP (`down`), mientras el resto queda en Q4_0. La conversión se realizó con Krafla 0.8.0 (commit `0b527a0`) el 3 de noviembre de 2026 a partir de los safetensors del modelo original. El runtime implementa kernels específicos por ISA (SSE2, AVX2, AVX-512 VNNI, ARMv7 NEON, i8mm, SVE) y selecciona automáticamente la build más capaz que soporte la CPU.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste de instrucciones del modelo base.
- Razonamiento básico y respuesta a preguntas simples; el ejemplo de la model card responde correctamente a "What is the capital of France?".
- Soporte de chat mediante la plantilla `--chat qwen` integrada en el runtime.
- Servido con API compatible con OpenAI (`/v1`) a través de `ml_server`.
- Ejecución en CPU sin dependencias externas, con selección automática de kernels por ISA.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Pruebas locales de pipelines de generación de texto: al ocupar 265 MiB en Q4_0, el modelo se puede descargar y ejecutar en un portátil sin GPU para validar integraciones antes de pasar a modelos mayores.
- Servicio de chat ligero en entornos sin GPU: `ml_server` expone una API compatible con OpenAI en `http://127.0.0.1:8080/v1`, lo que permite conectarlo a clientes existentes sin adaptadores.
- Despliegue en sistemas embebidos ARM de gama alta: la compatibilidad con ARMv7 NEON, i8mm y SVE permite ejecutar el modelo en placas ARM sin acelerador dedicado.
- Clasificación y extracción de información en lotes pequeños: con 4.096 posiciones de contexto por defecto y un throughput de decodificación de 155 tok/s en Q4_0 (medido en AMD EPYC 9V45 con 4 hilos), es viable procesar documentos cortos en CPU.
- Generación de respuestas en asistentes de bajo consumo: el tamaño reducido y la naturaleza sin dependencias facilitan empaquetar el binario y los pesos en una imagen mínima de contenedor.
- Evaluación comparativa de cuantizaciones: los tres ficheros publicados (Q4_0, Q4_0 mixta y Q8_0) permiten medir el compromiso entre tamaño, perplejidad y velocidad en el mismo hardware antes de elegir una variante para producción.

## Benchmarks y rendimiento

La model card incluye métricas de perplejidad en wikitext-2 (4 fragmentos de 512 tokens) y velocidad de prefill y decodificación medidas con `ml_bench -n 128` en un runner de GitHub con AMD EPYC 9V45 de 96 núcleos usando 4 hilos y la build `avx2`.

| Fichero | Pesos | Tamano | Perplejidad | Prefill (tok/s) | Decode (tok/s) |
|---|---|---|---|---|---|
| Q4_0 | Q4_0 en todas las matrices | 265 MiB | 21,73 | 744 | 155,1 |
| Q4_0 mixta | Q4_0 con `emb,v,o,down` en Q8_0 | 391 MiB | 20,00 | 623 | 109,1 |
| Q8_0 | Q8_0 en todas las matrices | 501 MiB | 19,04 | 469 | 82,5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU.
- RAM estimada: en torno a 265 MiB de pesos para Q4_0, 391 MiB para la mixta y 501 MiB para Q8_0, más la caché KV según `--ctx N` y el overhead del runtime.
- CPU x86-64: desde SSE2 hasta AVX-512 VNNI; el binario selecciona la build más capaz disponible.
- CPU ARM: ARMv7 NEON, AArch64, i8mm y SVE.
- Sistemas operativos soportados por Krafla 0.8.0 o superior: Linux x86-64, AArch64, ARMv7 y Windows x86-64.
- GPU: no se utiliza; no hay soporte CUDA ni ROCm en la información disponible.
- Opciones de despliegue: `ml_run` para CLI y `ml_server` para API compatible con OpenAI. No hay soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Throughput de referencia: 155,1 tok/s de decodificación y 744 tok/s de prefill en Q4_0 sobre AMD EPYC 9V45 con 4 hilos (build `avx2`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-isa-lm (esta ficha) | 0,5 B | 32.768 (4.096 por defecto) | `.mlb` (Krafla) | Apache 2.0 | Solo CPU, sin dependencias, 265-501 MiB |
| Qwen2.5-0.5B-Instruct (original) | 0,5 B | 32.768 | safetensors | Apache 2.0 | Requiere framework de inferencia (PyTorch, etc.) |
| Qwen2.5-0.5B-Instruct en GGUF (llama.cpp) | 0,5 B | 32.768 | GGUF | Apache 2.0 | Ecosistema más amplio, soporte en Ollama y llama.cpp |

No se dispone de datos de rendimiento comparativo entre esta conversión y las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 0,5 mil millones de parámetros: capacidad de razonamiento y conocimiento factual muy limitada en comparación con modelos de mayor tamaño; riesgo alto de alucinación en preguntas abiertas.
- La perplejidad en wikitext-2 de la variante Q4_0 (21,73) es notablemente superior a la de Q8_0 (19,04), lo que indica una degradación medible de la calidad por la cuantización agresiva.
- No hay información publicada sobre sesgos, composición del dataset de entrenamiento ni evaluación de seguridad en esta conversión.
- Idiomas soportados no disponibles; no se debe asumir multilingüismo sin verificación.
- El formato `.mlb` es propietario de Krafla; no es portable a otros runtimes sin reconversión desde el modelo original.
- El contexto por defecto es de 4.096 posiciones aunque el modelo registre 32.768; usar contextos mayores requiere `--ctx N` y aumenta el consumo de RAM para la caché KV.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo original y conviene revisar la model card de Qwen2.5-0.5B-Instruct para condiciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni garantías de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jonpark0/Qwen2.5-0.5B-Instruct-isa-lm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Runtime Krafla: https://github.com/JonPark0/krafla
- Releases de Krafla: https://github.com/JonPark0/krafla/releases
- Guía de usuario de Krafla: https://github.com/JonPark0/krafla/blob/main/docs/user-guide.md
- Comparativa con llama.cpp: https://github.com/JonPark0/krafla/blob/main/docs/benchmarks.md
- Commit de conversión: https://github.com/JonPark0/krafla/commit/0b527a04aebd4234ed3c2197bfbb0248a1628ac7
