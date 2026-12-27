# nabshah/Nemotron-Labs-Cascade-3-30B-A3B-MLX-RWF-10.5G

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-RWF-10.5G es una cuantización de precisión mixta en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario nabshah (no por NVIDIA) en Hugging Face el 21 de diciembre de 2026. Su objetivo es que el modelo base, de 31.586 mil millones de parámetros totales y 3,5 mil millones activos, se ejecute íntegramente en memoria unificada de Macs con 16 GB de RAM sin usar bifurcaciones personalizadas de mlx-lm.

El modelo base combina capas Mamba-2 (state-space), una mezcla de expertos de 128 expertos y 6 capas de atención GQA, una arquitectura híbrida orientada a razonamiento, generación de código, tool calling y uso agéntico. La cuantización reduce los pesos a 10,68 GiB (el repositorio ocupa 11,5 GB), con grupos afines de 64 y pesos de expertos en 2 o 3 bits según calibración, manteniendo mayor precisión en state-space, atención, expertos compartidos, routers, embeddings y cabeza de salida.

Su relevancia radica en hacer viable un modelo agéntico de más de 30B en hardware Apple Silicon de gama básica: el autor verificó 56,26 tokens/s de decodificación y 129,44 tokens/s de prefill en un M1 Pro de 16 GB, con picos de 11,82 GiB de memoria Metal. La licencia es openmdw-1.1 y el autor lo publica con 143 descargas y sin likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Mamba-2 (state-space) + MoE de 128 expertos + 6 capas de atención GQA (tag `nemotron_h`) |
| Parámetros totales | 31.586 M (31,58B) |
| Parámetros activos | 3,5B |
| Longitud de contexto | Hasta 256K verificados con decodificación sin OOM; 384K agotó la memoria en un Mac de 16 GB |
| Tipos de cuantización | MLX affine de 4 bits con grupos de 64; expertos en 2 o 3 bits según calibración; KV cache FP16 o 4 bits (`kv_bits=4, group=64`) |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento

La arquitecura del modelo base es un transformer híbrido que alterna capas de state-space Mamba-2, que mantienen estados de complejidad O(1) y por tanto no crecen con la longitud del contexto, con atención con query agrupadas (GQA) de 6 capas y una capa MoE de 128 expertos con 3,5B parámetros activos. Esta combinación explica que el modelo pueda procesar contextos muy largos (se verificaron pasadas de passkey a 16K y 32K y decodificación a 64K, 128K y 256K). Las dimensiones de los expertos (2.688 y 1.856) son divisibles por 64, lo que permite la cuantización affine con grupos de 64 sin padding adicional.

No se dispone de información en la model card sobre la composición del dataset de entrenamiento, el número de tokens procesados, si hubo RLHF, DPO o un post-entrenamiento específico de razonamiento, ni sobre el procedimiento de calibración empleado para decidir qué expertos se quedan en 2 o 3 bits. La cuantización mantiene en mayor precisión las capas de estado, atención, expertos compartidos, routers, embeddings y cabeza de salida. El modelo base se identifica como nvidia/Nemotron-Labs-Cascade-3-30B-A3B, pero esta ficha solo cubre la versión cuantizada publicada por nabshah.

## Capacidades

- Generación de texto en inglés y, presumiblemente, multilingüe, aunque el autor no documenta los idiomas soportados.
- Razonamiento matemático y resolución de problemas STEM (GSM8K, MATH-500, AIME 2024 evalúan esta capacidad).
- Generación y depuración de código: HumanEval completo y LiveCodeBench v6.
- Tool calling y function calling: los tags y la evaluación con Terminal-Bench 2.1 (Harbor) confirman soporte para flujos agénticos con hasta 40 turnos.
- Razonamiento multi-paso y agentes: se han ejecutado tareas de ingeniería como `fix-git`, `git-leak-recovery` y `pypi-server`.
- Manejo de contextos largos: passkey a 16K y 32K con recuperación exacta al 100 %; decodificación sin OOM hasta 256K.
- Capacidades especiales documentadas: no dispone de visión, audio ni modo de pensamiento explícito (etiquetas think) documentado en la model card.

## Casos de uso

- Asistente de programación local en un Mac de 16 GB: con HumanEval en 150/164 (91,46 %) y LiveCodeBench v6 en 24/30, el modelo puede resolver ejercicios de código y sugerir parches sin depender de la nube ni de GPUs dedicadas.
- Agente autónomo de línea de comandos: la evaluación en Harbor Terminal-Bench 2.1 (3/8 con `max_turns=40`) demuestra que puede operar en entornos de shell para resolver tareas de Git y de paquetes Python, útil como agente base en un Mac portátil.
- Procesamiento de documentos extensos sin fragmentación agresiva: los passkey a 16K y 32K y la decodificación hasta 256K permiten preguntas sobre informes o codebases dentro de una única ventana, útil en análisis de repositorios o contratos.
- Atención al cliente con contexto largo: la ventana de contexto de hasta 256K y la arquitectura híbrida con estados O(1) permiten mantener conversaciones multi-turno prolongadas sin re-computar el prefill completo, con coste de memoria creciente solo en las 6 capas GQA.
- Tutor de resolución de problemas STEM: con 46/50 en GSM8K, 38/50 en MATH-500 y 16/30 en AIME 2024 (con presupuesto de 64K tokens y temperatura 1.0), puede usarse como tutor paso a paso para estudiantes de primaria, secundaria y olimpiadas matemáticas.
- Pipeline de razonamiento con reintentos: el protocolo de evaluaciones del autor (reintentar preguntas truncadas con 32K y 64K tokens) muestra que el modelo puede integrarse en un sistema que ajusta el presupuesto de salida según la dificultad, aumentando la tasa de acierto de 71,26 % a 81,14 % en su suite de 334 preguntas.
- Despliegue en laboratorios sin GPU: al ocupar 10,68 GiB de pesos y 11,82 GiB de pico Metal, permite a investigadores con un MacBook de 16 GB experimentar con un MoE de 30B y razonamiento multi-paso sin infraestructura de servidor.

## Benchmarks y rendimiento

Datos extraídos de la model card en un M1 Pro de 16 GB con `mlx-lm 0.32.2` y sin ajustes de `sysctl`. Los resultados STEM y de código corresponden a una ejecución inicial con 8K/16K tokens de salida y reintentos a 32K y 64K tokens en las respuestas truncadas (protocolo documentado como "retry protocol").

| Benchmark / sonda | Resultado | Tokens/s | RAM Metal pico |
|---|---:|---:|---:|
| Throughput estándar (pp512 / tg128) | 10,68 GiB de pesos | 129,44 pp / 56,26 tg | 11,82 GiB |
| GSM8K-50 (n=50) | 46/50 (92,0 %) | 54,32 tg | 11,38 GiB |
| HumanEval (n=164) | 150/164 (91,46 %) | no disponible | no disponible |
| LiveCodeBench v6 (n=30) | 24/30 (80,0 %) | no disponible | no disponible |
| MATH-500 (n=50) | 38/50 (76,0 %) | no disponible | no disponible |
| MMLU-Pro STEM (n=60) | 43/60 (71,67 %) | no disponible | no disponible |
| AIME 2024 (n=30) | 16/30 (53,33 %) | no disponible | no disponible |
| Suite completa (n=334) | 271/334 (81,14 %) | no disponible | no disponible |
| Harbor Terminal-Bench 2.1 (n=8) | 3/8 (37,5 %), 4 timeouts | no disponible | no disponible |
| Passkey @ 16K | PASS, 100 % exacto | 126,2 pp / 53,7 tg | 11,10 GiB |
| Passkey @ 32K | PASS, 100 % exacto | 125,7 pp / 52,2 tg | 11,19 GiB |
| Decode @ 64K (FP16 KV) | Sin OOM | 36,56 | 11,24 GiB |
| Decode @ 128K (KV 4 bits) | Sin OOM | 21,90 | 11,10 GiB |
| Decode @ 256K (KV 4 bits) | Sin OOM | 14,26 | 11,38 GiB |
| Probe @ 384K | Out of memory | no disponible | no disponible |

Comparación interna con presupuesto de razonamiento fijo en 145 preguntas emparejadas:

| Muestra | MLX (10,68 GiB) | IQ4_XS (16,96 GiB) |
|---|---:|---:|
| HumanEval | 35/40 | 36/40 |
| MMLU-Pro STEM | 30/40 | 29/40 |
| LiveCodeBench v6 | 7/20 | 9/20 |
| MATH-500 | 19/30 | 25/30 |
| AIME 2024 | 2/15 | 4/15 |
| Total (145) | 93/145 (64,14 %) | 103/145 (71,03 %) |

No hay comparativa de benchmarks contra modelos de otras familias en la información disponible.

## Requisitos de hardware

- VRAM/unified memory: 10,68 GiB de pesos y 11,82 GiB de pico de RAM Metal tras el prefill de 512 tokens en un M1 Pro de 16 GB.
- GPU o SoC recomendados: Apple Silicon con 16 GB de memoria unificada (verificado en M1 Pro); para contextos de 384K a 1M se recomienda un Mac de 24 GB o más, que con KV en 4 bits ocupa aproximadamente 1,6 GiB a 1M tokens.
- ¿Cabe en GPU de consumo? No aplica: el formato MLX está pensado para Apple Silicon. En el hardware del autor (16 GB M1 Pro) cabe con margen estrecho; no hay datos sobre GPUs NVIDIA o AMD.
- Rendimiento medido: 129,44 tokens/s de prefill y 56,26 tokens/s de decodificación en un M1 Pro con 16 GB; a 256K de contexto, la decodificación baja a 14,26 tokens/s.
- Opciones de despliegue: `mlx-lm 0.32.2` sin bifurcaciones; no se mencionan vLLM, llama.cpp, Ollama ni TGI. En contextos superiores a 384K en un Mac de 16 GB hace falta subir `iogpu.wired_limit_mb` a 13500–14000.
- Latencia: el autor no publica TTFT; los datos de prefill a 512 tokens (129,44 tokens/s) permiten estimar en torno a 4 s para ese tamaño, sin que sea un dato oficial.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-RWF-10.5G | 31,58B total / 3,5B activos | 256K verificados | 81,14 % en suite de 334 combinada; 56,26 tg tok/s en M1 Pro | openmdw-1.1 | Hugging Face (nabshah) |
| Nemotron-Labs-Cascade-3-30B-A3B (base) | 31,58B total / 3,5B activos | No disponible | No disponible en la información consultada | No disponible | Hugging Face (nvidia) |
| IQ4_XS (cuantización alternativa referenciada en la model card) | Mismo modelo base | No disponible | 103/145 (71,03 %) en 145 preguntas emparejadas | No disponible | No disponible |
| GSM8K-50 / LiveCodeBench v6 en M1 Pro | — | — | 92,0 % y 80,0 % en la versión MLX | — | — |

No hay otras alternativas documentadas en la búsqueda web asociada a esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card. Al ser una cuantización, pueden amplificarse sesgos del modelo base, pero no hay evaluación disponible.
- Riesgo de alucinación: elevado en preguntas abiertas; la suite de 334 preguntas registra 19 respuestas truncadas antes de reintentos y la precisión sobre respuestas completadas es 86,0 %, por debajo del resultado bruto del 81,14 % en cuanto a fiabilidad en producción.
- Longitud de contexto: 256K verificados con decodificación sin OOM, pero los tests de 128K y 256K solo miden 32 pasos de decodificación y no establecen precisión de recuperación ni throughput sostenido. El probe a 384K agotó la memoria en un Mac de 16 GB.
- Idiomas: no se declara lista de idiomas; el modelo base está orientado a inglés y no hay validación multilingüe en la model card.
- Licencia: openmdw-1.1, con condiciones adicionales para uso comercial que deben consultarse en el enlace de licencia; no es una licencia permisiva estándar tipo Apache 2.0 y conviene revisar los términos antes de uso en producción.
- Autores: la cuantización la publica un usuario individual (nabshah), no NVIDIA; el modelo base sí es de NVIDIA. No hay garantías de mantenimiento ni de actualizaciones.
- Cuantización mixta: 2 o 3 bits en expertos implican pérdida de precisión medible frente a IQ4_XS (64,14 % frente a 71,03 % en el emparejamiento de 145 preguntas), aunque con 6,28 GiB menos de memoria.
- Protocolo de evaluación: los benchmarks STEM y de código usan reintentos y temperatura 1.0, por lo que los números no son directamente comparables con evaluaciones cerradas de un solo intento.
- Hardware específico: los resultados se midieron en un M1 Pro con 16 GB y `mlx-lm 0.32.2`; no hay datos para otros chips de Apple Silicon ni para GPUs de NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/nabshah/Nemotron-Labs-Cascade-3-30B-A3B-MLX-RWF-10.5G
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Resultados en el repositorio:
  - ./results/m1_bench_10.5g.json
  - ./results/m1_long_context_10.5g.json
  - ./results/uncapped_stem_code_10.5g.json
  - ./results/uncapped_stem_code_10.5g_64k.json
  - ./results/paired_stem_145.json
  - ./results/paired_vs_iq4xs_10.5g.json
- No se han encontrado papers, blogs, repos ni demos adicionales en la búsqueda web asociada.
