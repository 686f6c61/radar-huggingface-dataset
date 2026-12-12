# jonpark0/Qwen2.5-1.5B-Instruct-isa-lm

## Resumen

Qwen2.5-1.5B-Instruct-isa-lm es una conversión cuantizada del modelo Qwen2.5-1.5B-Instruct de Alibaba Qwen, publicada por el desarrollador jonpark0 para el runtime Krafla, un motor de inferencia en C11 sin dependencias externas orientado a ejecución exclusiva en CPU. El repositorio no contiene pesos en formato estándar (safetensors o GGUF), sino ficheros propietarios con extensión `.mlb` que encapsulan los pesos cuantizados en INT4 (Q4_0) e INT8 (Q8_0), junto con un tokenizador en formato `.mlt`.

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only de 1.540 millones de parámetros con una ventana de contexto nativa de 32.768 tokens, entrenado por Alibaba para instrucciones, razonamiento y generación de texto multilingüe. Esta conversión preserva esa arquitectura y ese contexto, pero la relega a un runtime específico que aprovecha extensiones SIMD de CPU: SSE2, AVX2, AVX-512 VNNI en x86-64, y ARMv7 NEON, i8mm y SVE en ARM.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de una mejora sobre Qwen2.5, sino de un artefacto de despliegue para un motor concreto (Krafla 0.8.0 o superior). Su interés práctico reside en la posibilidad de ejecutar un modelo de 1.5B en CPU sin GPU, con huellas de 829 MiB (Q4_0), 1049 MiB (Q4_0 mixto) o 1565 MiB (Q8_0) y velocidades medidas de 20 a 146 tok/s según variante y fase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.540 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 posiciones registradas en los ficheros; 4096 por defecto en `ml_run`/`ml_server` salvo `--ctx N` |
| Tipos de cuantizacion | Q4_0 (4,5 bits/peso), Q4_0 mixto con `v,o,down` en Q8_0, Q8_0 (8,5 bits/peso); escalas f16 por bloque de 32 pesos |
| Idiomas soportados | No disponible en la información proporcionada (el modelo base Qwen2.5 es multilingüe, pero el repo no lo declara) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | `.mlb` propietario de Krafla; tokenizador `.mlt`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-1.5B-Instruct original: un transformer decoder-only denso con atención multi-cabeza, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE) para codificación posicional. Esta conversión no modifica la topología ni reentrena pesos: aplica cuantización de bloque sobre las matrices del modelo base. Q4_0 y Q8_0 almacenan una escala f16 por cada bloque de 32 pesos, lo que resulta en 4,5 y 8,5 bits efectivos por peso respectivamente. La variante mixta mantiene las matrices de proyección `v`, `o` y `down` en Q8_0 para preservar calidad en capas sensibles, a costa de 220 MiB adicionales.

No hay información en el repositorio sobre el dataset de entrenamiento del modelo base, número de tokens, ni si se aplicaron RLHF o DPO. Esos detalles pertenecen a la model card original de Qwen2.5, no a esta conversión. La innovación técnica destacable aquí no está en el modelo sino en el runtime: Krafla implementa kernels SIMD específicos por ISA (SSE2, AVX2, AVX-512 VNNI, NEON, i8mm, SVE) y selecciona en tiempo de ejecución el build más capaz que soporte la CPU anfitriona. El proceso de conversión se documenta con comandos reproducibles (`tools/convert.py` y `tools/convert_tokenizer.py`) sobre el commit `0b527a0` de Krafla 0.8.0.

## Capacidades

- Generación de texto e instrucciones en formato chat, con plantilla de conversación `qwen` integrada en `ml_run` y `ml_server`.
- Razonamiento y respuesta a preguntas de un solo turno (el ejemplo de la model card responde correctamente a "¿Cuál es la capital de Francia?" en una frase).
- Generación de código y matemáticas: capacidades heredadas del modelo base Qwen2.5-1.5B-Instruct, aunque no se documentan evaluaciones específicas en esta conversión.
- Servido mediante API compatible con OpenAI en `http://127.0.0.1:8080/v1` a través de `ml_server`.
- Ejecución exclusiva en CPU, sin dependencia de GPU ni de bibliotecas externas (runtime C11).
- Soporte de contexto configurable hasta 32.768 posiciones mediante `--ctx N`.
- No se documentan en el repositorio capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) para esta conversión concreta.

## Casos de uso

- Despliegue en servidores sin GPU: el modelo corre en CPU x86-64 o ARM con 829 MiB en Q4_0, lo que permite instalarlo en instancias cloud de bajo coste o en hardware embebido con ARMv7/AArch64.
- Asistente de chat local en estaciones de trabajo: mediante `ml_server` se expone una API compatible con OpenAI que cualquier cliente existente puede consumir sin adaptadores.
- Prototipado offline y entornos air-gapped: al no requerir dependencias externas ni descargas en tiempo de ejecución, encaja en entornos con conectividad restringida donde se distribuyen binarios y pesos manualmente.
- Procesamiento por lotes de texto en CPU: con 146 tok/s de prefill y 36,4 tok/s de decode en Q4_0 sobre AMD EPYC de 4 hilos, es viable para tareas de resumen o clasificación de documentos de longitud moderada.
- Evaluación comparativa de runtimes: sirve como banco de pruebas para medir el rendimiento de Krafla frente a llama.cpp con el mismo modelo base, gracias a los datos de perplejidad y velocidad publicados.
- Educación y experimentación con cuantización: los tres ficheros (Q4_0, Q4_0 mixto, Q8_0) permiten estudiar el compromiso entre tamaño, perplejidad y velocidad en un mismo modelo, con perplejidades de 14,66, 13,64 y 12,71 respectivamente sobre wikitext-2.
- Integración en pipelines de CI/CD para pruebas de regresión de calidad: al fijar hashes SHA-256 y versiones de runtime, se puede automatizar la verificación de que una actualización de Krafla no degrada la salida del modelo.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de perplejidad y velocidad realizadas por el autor sobre un GitHub runner (AMD EPYC 9V74, 4 hilos, build AVX2 de Krafla). No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

| Fichero | Pesos | Tamano | Perplejidad (wikitext-2) | Prefill (tok/s) | Decode (tok/s) |
|---|---|---|---|---|---|
| Q4_0 | Q4_0 en todas las matrices | 829 MiB | 14,66 | 146 | 36,4 |
| Q4_0 mixto | Q4_0 con `v,o,down` en Q8_0 | 1049 MiB | 13,64 | 118 | 28,9 |
| Q8_0 | Q8_0 en todas las matrices | 1565 MiB | 12,71 | 78 | 20,4 |

La perplejidad se midió con `tools/perplexity.py --ctx 512 --chunks 4` y solo es comparable entre ficheros del mismo modelo. La velocidad se midió con `ml_bench -n 128` (128 tokens de prompt más 128 tokens decodificados). No se han publicado resultados de benchmarks en la información disponible para tareas de razonamiento, código o matemáticas.

## Requisitos de hardware

- VRAM: no aplica, el modelo está diseñado para inferencia exclusiva en CPU. La memoria RAM necesaria equivale aproximadamente al tamaño del fichero más el KV cache: unos 829 MiB (Q4_0), 1049 MiB (Q4_0 mixto) o 1565 MiB (Q8_0), más el espacio del KV cache según `--ctx N`.
- CPU recomendadas: x86-64 con AVX2 como mínimo práctico; AVX-512 VNNI para máximo rendimiento en Intel/AMD modernos. En ARM, AArch64 con NEON; i8mm y SVE aportan aceleración adicional.
- GPU: no se utiliza GPU en ningún caso; el runtime es CPU-only.
- Cabe en cualquier equipo consumer: portátiles, mini-PC, Raspberry Pi (ARMv7/AArch64) y contenedores con 2 GB de RAM.
- Opciones de despliegue: exclusivamente Krafla 0.8.0 o superior (`ml_run` para CLI, `ml_server` para API OpenAI). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con estos ficheros `.mlb`.
- Latencia y throughput: medidos en AMD EPYC 9V74 con 4 hilos y build AVX2: 146 tok/s prefill y 36,4 tok/s decode en Q4_0; 78 y 20,4 tok/s en Q8_0. El rendimiento en otras CPUs variará según las extensiones SIMD disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-isa-lm (esta ficha) | 1,5B | 32.768 | `.mlb` (Q4_0/Q8_0) | Apache 2.0 | Krafla (CPU) |
| Qwen/Qwen2.5-1.5B-Instruct (original) | 1,5B | 32.768 | safetensors (bf16) | Apache 2.0 | Transformers, vLLM, TGI |
| Versiones GGUF de Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | GGUF (Q4_K_M, Q8_0, etc.) | Apache 2.0 | llama.cpp, Ollama |
| Llama 3.2 1B Instruct | 1,24B | 128.000 | safetensors, GGUF | Llama 3.2 Community License | Transformers, llama.cpp, vLLM |

La diferencia clave frente a las alternativas es el formato y el runtime: esta conversión solo es utilizable con Krafla, mientras que el original y las versiones GGUF tienen ecosistemas mucho más amplios. En rendimiento, no hay datos comparativos publicados en la información disponible; solo se puede afirmar que la perplejidad en wikitext-2 es de 14,66 (Q4_0), 13,64 (Q4_0 mixto) y 12,71 (Q8_0) para este modelo.

## Limitaciones y advertencias

- Formato propietario: los ficheros `.mlb` solo funcionan con Krafla 0.8.0 o superior; no son compatibles con llama.cpp, Ollama, vLLM, TGI ni Transformers. Migrar a otro runtime exige reconvertir desde el modelo base.
- Ecosistema muy reducido: 0 descargas y 0 likes en el momento de la ficha; el proyecto depende de un único mantenedor y de un runtime joven, con riesgo de abandono o cambios incompatibles.
- Idiomas no declarados: el repositorio no especifica qué lenguas soporta la conversión, aunque el modelo base Qwen2.5 es multilingüe. No se puede asumir cobertura de castellano sin verificación empírica.
- Riesgo de alucinación: inherente a un modelo de 1,5B parámetros; la cuantización Q4_0 eleva la perplejidad a 14,66 frente a 12,71 en Q8_0, lo que puede aumentar errores en tareas sensibles.
- Contexto efectivo limitado por defecto: `ml_run` y `ml_server` usan 4096 posiciones salvo que se pase `--ctx N`; usar el máximo de 32.768 incrementa el KV cache y reduce el throughput.
- Sin datos de benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, por lo que no se puede comparar objetivamente con alternativas en calidad de razonamiento o código.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de la licencia del modelo base Qwen2.5 y de las dependencias del runtime Krafla.
- Sin soporte documentado de tool calling, agentes o modo de razonamiento extendido: no es adecuado para pipelines agénticos sin trabajo adicional de prompting.
- Fecha de creación futura (2026-11-01) en los metadatos de Hugging Face: conviene tratar las fechas con cautela y verificar la integridad de los ficheros mediante los hashes SHA-256 publicados en `SHA256SUMS`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jonpark0/Qwen2.5-1.5B-Instruct-isa-lm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Runtime Krafla: https://github.com/JonPark0/krafla
- Releases de Krafla: https://github.com/JonPark0/krafla/releases
- Guía de usuario de Krafla (formatos Q8/Q4/mixto): https://github.com/JonPark0/krafla/blob/main/docs/user-guide.md#q8-q4-or-mixed
- Comparativa con llama.cpp: https://github.com/JonPark0/krafla/blob/main/docs/benchmarks.md
- Commit de conversión: https://github.com/JonPark0/krafla/commit/0b527a04aebd4234ed3c2197bfbb0248a1628ac7
