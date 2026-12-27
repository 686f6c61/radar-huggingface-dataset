# nabshah/Nemotron-Labs-Cascade-3-30B-A3B-MLX-10.5G

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B MLX-10.5G es una cuantizacion mixta en precision mixta para Apple Silicon, publicada por el usuario nabshah, del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B. Se distribuye en formato MLX (safetensors) para su uso con mlx-lm y esta disenada para ejecutarse integramente en la memoria unificada de un Mac de 16 GB, con un peso de 10,68 GiB y un pico de asignacion Metal de 11,82 GiB verificado en un Apple M1 Pro de 16 GB.

El modelo base es un hibrido Mamba-2 con atencion GQA de 6 capas y una mezcla de expertos de 128 expertos, con 31,58B parametros totales y 3,5B activos. La cuantizacion emplea grupos afines de 64 en MLX, con 2 o 3 bits para los pesos de los expertos segun calibracion, y mantiene mayor precision en las capas de espacio de estados, atencion, expertos compartidos, routers, embeddings y cabeza de salida.

Su relevancia radica en que permite ejecutar un modelo de razonamiento y codigo agentico de 31B en un portatil Apple de 16 GB sin bifurcaciones personalizadas de mlx-lm, con velocidades medidas de 56,26 tokens/s en generacion y 129,44 tokens/s en prefill.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + MoE de 128 expertos + atencion GQA de 6 capas (nemotron_h) |
| Parametros totales | 31,58B (modelo base) |
| Parametros activos | 3,5B (modelo base) |
| Longitud de contexto | Hasta 256K verificados con decodificacion sin OOM; 384K agota memoria en 16 GB; hasta 1M con KV de 4 bits en Mac de 24 GB+ |
| Tipos de cuantizacion | MLX afin con grupos de 64; 2 o 3 bits en pesos de expertos; precision superior en SSM, atencion, routers, embeddings y cabeza de salida; KV en FP16 o 4 bits |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | MLX safetensors (11,5 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo base combina capas Mamba-2, con estados de complejidad O(1), y 6 capas de atencion GQA, lo que permite manejar contextos largos con un coste de cache KV reducido. La mezcla de expertos contiene 128 expertos con 3,5B parametros activos de 31,58B totales, lo que reduce el coste computacional por token frente a un modelo denso equivalente.

La cuantizacion de este checkpoint asigna 2 o 3 bits a los pesos de los expertos en funcion de una calibracion, aprovechando que las dimensiones de experto 2.688 y 1.856 son divisibles por 64. Las capas de espacio de estados, atencion, expertos compartidos, routers, embeddings y cabeza de salida conservan mayor precision. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Codigo: 150/164 en HumanEval y 24/30 en una muestra estratificada de LiveCodeBench v6 con protocolo de reintentos.
- Matematicas: 46/50 en GSM8K, 38/50 en MATH-500 y 16/30 en AIME 2024.
- Razonamiento STEM: 43/60 en MMLU-Pro STEM.
- Soporte de tool calling y function calling (segun las etiquetas del modelo).
- Programacion agentica y tareas de terminal (Terminal-Bench 2.1: 3/8 resueltos en el protocolo indicado).
- Recuperacion de informacion en contexto largo: passkey retrieval exacto a 16K y 32K tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en portatil: el modelo puede generar y completar codigo en un Mac de 16 GB con mlx-lm, con 56 tokens/s de generacion, adecuado para autocompletado y refactorizacion sin conexion.
- Razonamiento matematico y STEM en el dispositivo: con 92% en GSM8K y 76% en MATH-500, sirve para resolver problemas paso a paso en entornos sin acceso a la nube.
- Agentes de terminal y automatizacion de tareas: soporta tool calling y puede usarse en flujos agenticos como los evaluados en Terminal-Bench (resolucion de tareas como fix-git o pypi-server).
- Procesamiento de documentos largos: con passkey retrieval verificado a 32K y decodificacion sin OOM a 256K, puede resumir o consultar documentos extensos con KV en 4 bits.
- Chat de atencion al cliente en local: el modelo mantiene conversaciones multi-turno con contexto largo sin enviar datos a terceros.
- Prototipado y evaluacion de modelos MoE en Apple Silicon: como referencia para desarrolladores que quieran medir rendimiento de arquitecturas hibridas Mamba-2 + MoE en hardware de consumo.

## Benchmarks y rendimiento

| Benchmark | Presupuesto 8k/16k | Presupuesto 32K | Resultado final 64K | Truncados restantes | Precision en completados |
|---|---:|---:|---:|---:|---:|
| GSM8K-50 | 46/50 (92,00%) | — | 46/50 (92,00%) | 2/50 | 46/48 (95,8%) |
| HumanEval (n=164) | 144/164 (87,80%) | 150/164 (91,46%) | 150/164 (91,46%) | 0/164 | 150/164 (91,5%) |
| LiveCodeBench v6 (n=30) | 16/30 (53,33%) | 20/30 (66,67%) | 24/30 (80,00%) | 4/30 | 24/26 (92,3%) |
| MATH-500 (n=50) | 35/50 (70,00%) | 38/50 (76,00%) | 38/50 (76,00%) | 1/50 | 38/49 (77,6%) |
| MMLU-Pro STEM (n=60) | 35/60 (58,33%) | 42/60 (70,00%) | 43/60 (71,67%) | 2/60 | 43/58 (74,1%) |
| AIME 2024 (n=30) | 8/30 (26,67%) | 13/30 (43,33%) | 16/30 (53,33%) | 12/30 | 16/18 (88,9%) |
| Suite de 334 problemas | 238/334 (71,26%) | 263/334 (78,74%) | 271/334 (81,14%) | 19/334 | 271/315 (86,0%) |
| Terminal-Bench 2.1 (n=8) | 3/8 (37,5%) | — | 3/8 (37,5%) | 4 timeouts | — |

Presupuesto de razonamiento fijo (145 preguntas identicas):

| Muestra | MLX (10,68 GiB) | IQ4_XS (16,96 GiB) |
|---|---:|---:|
| HumanEval | 35/40 | 36/40 |
| MMLU-Pro STEM | 30/40 | 29/40 |
| LiveCodeBench v6 | 7/20 | 9/20 |
| MATH-500 | 19/30 | 25/30 |
| AIME 2024 | 2/15 | 4/15 |
| Total | 93/145 (64,14%) | 103/145 (71,03%) |

Metricas de latencia y contexto en M1 Pro de 16 GB: 129,44 tok/s de prefill y 56,26 tok/s de generacion; 54,32 tok/s medianos en GSM8K; 36,56 tok/s a 64K con KV FP16; 21,90 tok/s a 128K con KV de 4 bits; 14,26 tok/s a 256K con KV de 4 bits.

## Requisitos de hardware

- Peso del checkpoint: 10,68 GiB; pico de asignacion Metal de 11,82 GiB verificado en M1 Pro de 16 GB.
- Cabe en Mac de 16 GB Apple Silicon con limites por defecto (el limite de GPU por defecto es 11,84 GiB).
- Contextos de 384K a 1M requieren elevar iogpu.wired_limit_mb a 13500-14000 en un Mac de 16 GB o usar un Mac de 24 GB o superior; el KV de 4 bits a 1M ocupa unos 1,6 GiB.
- Despliegue: mlx-lm 0.32.2 en stock, sin bifurcaciones personalizadas.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible para este formato MLX.
- Throughput medido: 56,26 tok/s de generacion y 129,44 tok/s de prefill en M1 Pro de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B MLX-10.5G (este) | 31,58B totales / 3,5B activos | Hasta 256K verificados | openmdw-1.1 | MLX safetensors | 150/164 HumanEval; 93/145 en presupuesto fijo |
| Mismo modelo en IQ4_XS | 31,58B totales / 3,5B activos | No disponible | openmdw-1.1 | GGUF | 103/145 en presupuesto fijo; 16,96 GiB |
| Modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 31,58B totales / 3,5B activos | No disponible | No disponible en esta informacion | No disponible | No disponible en esta informacion |

## Limitaciones y advertencias

- La cuantizacion en 2 o 3 bits de los pesos de expertos degrada el rendimiento frente a IQ4_XS (64,14% frente a 71,03% en el conjunto de presupuesto fijo, con mayores diferencias en MATH-500 y AIME).
- El protocolo de evaluacion con reintentos a 32K y 64K infla los resultados parciales; 19 de 334 respuestas no completaron con el limite de salida.
- Las pruebas de contexto largo mas alla de 32K son sondas de decodificacion sin medicion de precision de recuperacion ni throughput sostenido; 384K agota la memoria en 16 GB.
- Riesgo de alucinacion: no se han publicado tasas; la ausencia de datos multilingues impide garantizar calidad fuera del ingles.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; las condiciones completas no estan detalladas en la informacion proporcionada.
- Las etiquetas del modelo indican soporte de tool calling y razonamiento agentico, pero no se documenta la tasa de exito en tareas multi-turno fuera de los benchmarks indicados.

## Enlaces

- Modelo: https://huggingface.co/nabshah/Nemotron-Labs-Cascade-3-30B-A3B-MLX-10.5G
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia: https://openmdw.ai/license/1-1/
