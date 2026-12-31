# nabshah/Nemotron-Labs-Cascade-3-30B-A3B-MLX-10.5G

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-10.5G es una cuantizacion mixta en precision mixta para Apple Silicon (formato MLX) del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, un modelo MoE hibrido de 31,58B parametros totales con 3,5B activos que combina capas Mamba-2 con atencion GQA de 6 capas y 128 expertos. La ficha corresponde al repositorio publicado por el usuario nabshah, orientado a ejecutar el modelo completamente residente en memoria unificada de 16 GB en Macs con chip Apple M1 Pro o superior.

El checkpoint pesa 10,68 GiB y alcanza un pico de 11,82 GiB de memoria Metal en un M1 Pro de 16 GB con mlx-lm estandar, sin forks. La relevancia actual radica en que permite ejecutar un modelo de razonamiento, codigo y tool calling de clase 30B en hardware de consumo Apple, con velocidades medidas de 56,26 tokens/s en generacion y 129,44 tokens/s en prefill.

La cuantizacion asigna 2 o 3 bits a los pesos de los expertos segun calibracion, manteniendo mayor precision en capas de estado, atencion, expertos compartidos, routers, embeddings y cabeza de salida. El modelo base esta publicado bajo licencia openmdw-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + MoE de 128 expertos + atencion GQA de 6 capas (tipo nemotron_h) |
| Parametros totales | 31,58B |
| Parametros activos | 3,5B |
| Longitud de contexto | Hasta 256K verificado en decodificacion; 384K agota memoria en 16 GB; 1M requiere 24 GB+ o ajustar wired_limit |
| Tipos de cuantizacion | MLX affine con grupos de 64; 2 o 3 bits en expertos, mayor precision en SSM, atencion, routers, embeddings y cabeza; KV cache FP16 o 4-bit (kv_bits=4, group=64) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiqueta license: other) |
| Formato de pesos | safetensors (MLX), tamano de repo 11,5 GB |
| Libreria | mlx-lm (stock, sin forks) |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |
| Descargas / likes | 188 / 0 |
| Fecha de creacion | 2026-12-21 |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido que sustituye parte de las capas de atencion por capas Mamba-2 (state space model con estados O(1)), combinadas con 6 capas de atencion GQA y una capa MoE de 128 expertos con 3,5B parametros activos sobre 31,58B totales. Esta mezcla reduce el coste de atencion en contextos largos: las capas Mamba-2 mantienen estado constante independientemente de la longitud, y solo las 6 capas GQA requieren KV cache que crece con el contexto. Por eso el modelo puede sostener 256K tokens con KV en 4 bits dentro de 16 GB de memoria unificada.

La cuantizacion MLX de este repositorio usa grupos affine de 64 (las dimensiones de experto 2.688 y 1.856 son divisibles por 64) y asigna 2 o 3 bits a los pesos de expertos segun calibracion, preservando mayor precision en capas SSM, atencion, expertos compartidos, routers, embeddings y cabeza de salida. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con modo de razonamiento y presupuesto de tokens configurable (las pruebas usan presupuestos de 8K a 64K tokens).
- Generacion de codigo: HumanEval completo 150/164 (91,46%) y LiveCodeBench v6 estratificado 24/30 (80,00%) tras reintentos con presupuesto ampliado.
- Matematicas: GSM8K-50 46/50 (92,00%), MATH-500 estratificado 38/50 (76,00%), AIME 2024 16/30 (53,33%).
- Tool calling y function calling, orientado a flujos agenticos y coding agentico (etiquetas del repo: agentic-coding, tool-calling).
- Razonamiento con etiquetas think y presupuesto de razonamiento controlado.
- Contexto largo con recuperacion tipo passkey verificada a 16K y 32K tokens (100% exacto) y decodificacion sin OOM a 64K, 128K y 256K.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Asistente de codigo en local para desarrolladores en Mac: el modelo resuelve problemas de HumanEval y LiveCodeBench con tool calling, por lo que puede integrarse en editores y terminales con mlx-lm como backend y sin salida a la nube.
- Agente de terminal y tareas de sistema: la evaluacion en Harbor Terminal-Bench 2.1 resuelve tareas como fix-git, git-leak-recovery y pypi-server, adecuado para agentes que ejecutan comandos y reparan repositorios.
- Razonamiento matematico y STEM en portatil: con GSM8K 92% y MATH-500 76% en un M1 Pro de 16 GB, sirve para asistencia de estudio, resolucion de problemas y verificacion de calculos sin GPU dedicada.
- Analisis de documentos largos: la ventana verificada de 16K a 32K con passkey exacto y decodificacion sin OOM hasta 256K permite resumir contratos, informes o bases de codigo extensas en un portatil.
- Prototipado de agentes multi-paso: el presupuesto de razonamiento configurable (8K a 64K) y el soporte de tool calling permiten construir pipelines de investigacion con reintentos controlados.
- Atencion al cliente o chat multi-turno en local: la arquitectura hibrida Mamba-2 mantiene el coste de contexto estable, util para conversaciones largas en entornos con requisitos de privacidad.
- Evaluacion de modelos en investigación: al ser una cuantizacion reproducible con mlx-lm estandar, sirve para comparar precision frente a IQ4_XS y otras cuantizaciones en hardware Apple.

## Benchmarks y rendimiento

Resultados medidos en Apple M1 Pro de 16 GB con mlx-lm 0.32.2 y sin ajustes de sysctl:

| Benchmark / prueba | Protocolo | Resultado | Velocidad | Pico Metal RAM |
|---|---|---:|---:|---:|
| Throughput estandar | pp512 / tg128 | 10,68 GiB de pesos | 129,44 pp / 56,26 tg tok/s | 11,82 GiB |
| GSM8K-50 | test[0:50], temp 1.0, top_p 0.95, max 8192 | 46/50 (92,0%) | 54,32 tok/s mediana | 11,38 GiB |
| Passkey 16K | KV FP16, needle al 50% | PASS (100% exacto) | 126,2 pp / 53,7 tg tok/s | 11,10 GiB |
| Passkey 32K | KV FP16, needle al 50% | PASS (100% exacto) | 125,7 pp / 52,2 tg tok/s | 11,19 GiB |
| Decode probe 64K | KV FP16 | Sin OOM | 36,56 tok/s | 11,24 GiB |
| Decode probe 128K | KV 4-bit | Sin OOM | 21,90 tok/s | 11,10 GiB |
| Decode probe 256K | KV 4-bit | Sin OOM | 14,26 tok/s | 11,38 GiB |

Resultados STEM y codigo con reintentos (presupuesto 8K/16K, luego 32K y 64K):

| Benchmark | Presupuesto 8K/16K | 32K | 64K final | Truncados restantes | Precision en completados |
|---|---:|---:|---:|---:|---:|
| GSM8K-50 | 46/50 (92,00%) | — | 46/50 (92,00%) | 2/50 | 46/48 (95,8%) |
| HumanEval (n=164) | 144/164 (87,80%) | 150/164 (91,46%) | 150/164 (91,46%) | 0/164 | 150/164 (91,5%) |
| LiveCodeBench v6 (n=30) | 16/30 (53,33%) | 20/30 (66,67%) | 24/30 (80,00%) | 4/30 | 24/26 (92,3%) |
| MATH-500 (n=50) | 35/50 (70,00%) | 38/50 (76,00%) | 38/50 (76,00%) | 1/50 | 38/49 (77,6%) |
| MMLU-Pro STEM (n=60) | 35/60 (58,33%) | 42/60 (70,00%) | 43/60 (71,67%) | 2/60 | 43/58 (74,1%) |
| AIME 2024 (n=30) | 8/30 (26,67%) | 13/30 (43,33%) | 16/30 (53,33%) | 12/30 | 16/18 (88,9%) |
| Suite total 334 | 238/334 (71,26%) | 263/334 (78,74%) | 271/334 (81,14%) | 19/334 | 271/315 (86,0%) |
| Harbor Terminal-Bench 2.1 | 3/8 (37,5%, max_turns=40) | — | 3/8 (37,5%) | 4 timeouts | Resuelve fix-git, git-leak-recovery, pypi-server |

Comparacion con presupuesto de razonamiento fijo (145 preguntas identicas):

| Muestra | MLX (10,68 GiB) | IQ4_XS (16,96 GiB) |
|---|---:|---:|
| HumanEval | 35/40 | 36/40 |
| MMLU-Pro STEM | 30/40 | 29/40 |
| LiveCodeBench v6 | 7/20 | 9/20 |
| MATH-500 | 19/30 | 25/30 |
| AIME 2024 | 2/15 | 4/15 |
| Total | 93/145 (64,14%) | 103/145 (71,03%) |

## Requisitos de hardware

- VRAM/memoria unificada: 10,68 GiB de pesos y 11,82 GiB de pico Metal en inferencia; contexto de 16K a 32K con KV FP16 cabe en 16 GB; 64K a 256K con KV 4-bit cabe en 16 GB con 11,1 a 11,4 GiB de pico.
- GPU recomendadas: Apple Silicon con 16 GB o mas (verificado en M1 Pro de 16 GB). Para contextos de 384K a 1M se recomienda Mac de 24 GB+ o elevar iogpu.wired_limit_mb a 13500-14000 en 16 GB.
- Consumer GPU: no aplica a GPU NVIDIA/AMD; el checkpoint es MLX nativo para Apple Silicon. El modelo base cuenta con otras cuantizaciones (por ejemplo IQ4_XS de 16,96 GiB) para otros backends.
- Opciones de despliegue: mlx-lm estandar (sin forks), con prefill_step_size configurable y KV cache FP16 o 4-bit (kv_bits=4, group=64).
- Latencia y throughput: 129,44 tok/s de prefill y 56,26 tok/s de generacion en M1 Pro de 16 GB; decodificacion a 64K 36,56 tok/s, a 128K 21,90 tok/s y a 256K 14,26 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B MLX-10.5G (este) | 31,58B totales / 3,5B activos | 256K verificado en decodificacion | HumanEval 91,46%, GSM8K 92%, suite 334 81,14% | openmdw-1.1 | Hugging Face, MLX |
| Nemotron-Labs-Cascade-3-30B-A3B IQ4_XS | 31,58B totales / 3,5B activos | no disponible | 103/145 en suite pareada frente a 93/145 del MLX | openmdw-1.1 | Hugging Face, 16,96 GiB |
| Modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 31,58B totales / 3,5B activos | no disponible | no disponible | openmdw-1.1 | Hugging Face |

El checkpoint MLX sacrifica precision frente a IQ4_XS (93/145 frente a 103/145 en la suite pareada) a cambio de reducir el peso de 16,96 GiB a 10,68 GiB, lo que permite ejecutarlo en Macs de 16 GB.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad; el modelo usa modo de razonamiento con presupuesto de tokens y puede truncar respuestas si el presupuesto es insuficiente (19/334 truncados en la suite final).
- Contexto: las pruebas de passkey a 16K y 32K son un unico acierto cada una; las pruebas de 64K a 256K miden 32 pasos de decodificacion con cache poblada y no establecen precision de recuperacion ni throughput sostenido. La prueba de 384K agota memoria en 16 GB.
- Rendimiento dependiente del presupuesto: AIME 2024 pasa de 26,67% con 8K/16K a 53,33% con 64K; resultados con presupuestos cortos subestiman capacidades.
- Licencia openmdw-1.1: revisar los terminos en https://openmdw.ai/license/1-1/ antes de uso comercial; la etiqueta de Hugging Face es license: other.
- Hardware: solo Apple Silicon con mlx-lm; no es desplegable en GPU NVIDIA/AMD sin convertir o usar el modelo base en otro formato.
- Protocolo de benchmarks: los resultados STEM y de codigo usan reintentos con presupuestos crecientes (hasta 64K) y no son directamente comparables con evaluaciones de un solo intento.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue fuera del ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nabshah/Nemotron-Labs-Cascade-3-30B-A3B-MLX-10.5G
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Resultados de benchmark M1 (128 tokens): ./results/m1_bench_10.5g.json (relativo al repositorio)
- Resultados de contexto largo: ./results/m1_long_context_10.5g.json (relativo al repositorio)
- Resultados STEM y codigo con reintentos: ./results/uncapped_stem_code_10.5g.json y ./results/uncapped_stem_code_10.5g_64k.json (relativos al repositorio)
- Resultados pareados con presupuesto fijo: ./results/paired_stem_145.json (relativo al repositorio)
