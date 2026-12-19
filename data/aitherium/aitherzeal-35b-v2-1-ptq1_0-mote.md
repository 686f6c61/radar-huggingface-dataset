# Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE

## Resumen

AitherZeal-35B-v2.1-PTQ1_0-MoTE es un checkpoint de generacion de texto de Aitherium derivado de Qwen/Qwen4-35B-A3B (Apache-2.0) mediante cuantizacion ternaria de solo post-entrenamiento (PTQ1_0, tipo 143) con compresion Hadamard-512 y seq_len=2048, seguida de 11 pasos de destilacion guiada por conocimiento (GKD) con rollout del estudiante y reverse-KL. El resultado es un Mixture-of-Ternary-Experts (MoTE) de 55.518.065.792 parametros totales en formato GGUF con un peso en disco de aproximadamente 1,75 bits por peso, lo que reduce el repositorio a 23,9 GB.

La propuesta del modelo es ofrecer razonamiento y conocimiento de alta puntuacion en un espacio de 8,81 GiB de GPU (21,93 GiB si se incluye PLE) para estaciones de trabajo locales. Segun la model card, alcanza 0,8894 en el benchmark interno AitherBench de 65 items con el reescalado de router EMNLP 2026 Eq. 4 (k=16) y 128,53 tok/s a batch=1 en una RTX 5090. Es un checkpoint de investigacion de base limpia, sin el LoRA SFT de la etapa 1B, pensado para apilar LoRA modulares y para servir como base de experimentos, no como el modelo de produccion principal de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Ternary-Experts (MoTE) derivada de Qwen/Qwen4-35B-A3B; cuantizacion ternaria PTQ1_0 (tipo 143) con Hadamard-512 |
| Parametros totales | 55.518.065.792 |
| Parametros activos | no disponible (el modelo base es A3B, pero la model card no detalla el reparto exacto del checkpoint) |
| Longitud de contexto | no disponible para este checkpoint (la model card remite a 1M de contexto en el modelo de produccion v2, no en v2.1) |
| Tipos de cuantizacion | PTQ1_0 ternario (aproximadamente 1,75 bpw); GGUF con imatrix |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B y aplica una cuantizacion ternaria de solo post-entrenamiento con Hadamard-512 y longitud de secuencia 2048, etiquetada como PTQ1_0 (tipo 143). Sobre esa base se ejecuta un proceso de QAT basado en divergencia KL (val_kl_fwd pasa de 1,4627 a 0,5816, una reduccion de 2,51x) y a continuacion 11 pasos de GKD on-policy con rollouts del estudiante y reverse-KL, con max_new_tokens=768 y un presupuesto de 65 minutos en 4x H100.

El checkpoint se describe como "clean-base": no incluye el LoRA SFT de la etapa 1B que si tiene la version v2, de modo que los LoRA modulares se pueden apilar sin conflictos. El rendimiento declarado depende del reescalado de router por peticion EMNLP 2026 Eq. 4 con k=16, implementado en awzeal-core v1.5.0. La model card tambien menciona soporte de decodificacion especulativa (tag speculative-decoding) y de un injerto de audio de etapa 1 con WhisperSmall-AudioProj (48,04 MiB) mas whisper-small-q8_0 (255,40 MiB).

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento explicito mediante etiquetas think.
- Razonamiento agentico de un bit: la model card reporta 9 de 15 dimensiones de AitherBench a 1,0000, incluidas knowledge, logic_traps y repl, y una mejora en search de 0,50 a 0,8333.
- Razonamiento multi-paso y resolución de trampas logicas segun la evaluacion interna de 65 items.
- Soporte de decodificacion especulativa (tag speculative-decoding) para acelerar la inferencia.
- Injerto de audio de etapa 1 con WhisperSmall-AudioProj y whisper-small-q8_0, con paridad CUDA declarada de 1,0000.
- Compatibilidad con el runtime awzeal-core (awzeal-d), que incluye el modo AWZEAL_LOOP_STEER para evitar bucles en modo think y proteccion de arrays JSON en modo estructurado.
- Tool calling: la model card no atribuye a v2.1 el 5/5 de OpenAI tool_calls que si declara el modelo v2 de produccion; no disponible como capacidad verificada para este checkpoint.

## Casos de uso

- Evaluacion de razonamiento en local: usar el checkpoint como banco de pruebas reproducible de razonamiento ternario en una unica RTX 5090, con el reescalado de router k=16 y el runtime awzeal-core para comparar trayectorias frente a versiones cuantizadas en 4 o 8 bits.
- Investigacion sobre cuantizacion ternaria: servir de referencia para estudiar el efecto de PTQ1_0 con Hadamard-512 y GKD on-policy, ya que la model card publica la evolucion de val_kl_fwd (1,4627 a 0,5816) y permite replicar el pipeline.
- Apilado de LoRA modulares: al no incluir el LoRA SFT de la etapa 1B, el checkpoint es adecuado para entrenar y combinar adaptadores especificos de dominio sin interferencias del ajuste previo.
- Prototipado de agentes con modo think: con AWZEAL_LOOP_STEER=1 el runtime elimina los bucles en las cinco canarias de la puerta greedy y en modo think explicito (0/5 loops, 138,7-145,4 tok/s a batch=1), lo que lo hace util para experimentos de razonamiento multi-paso en local.
- Experimentos de audio multimodal: el injerto WhisperSmall-AudioProj de etapa 1 permite probar entrada de audio en un modelo de texto ternario sin salir de un presupuesto de memoria de estacion de trabajo.
- Generacion de codigo y tareas de conocimiento en ingles: las dimensiones knowledge, logic_traps y repl a 1,0000 en AitherBench lo hacen apto para tareas de pregunta-respuesta tecnica y resolucion de problemas estructurados en entornos sin conexion.
- Recoleccion de trayectorias para destilacion: AWZEAL_LOOP_STEER_LOG permite capturar trayectorias de razonamiento para alimentar el entrenamiento GKD de la version v2.2.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| AitherBench (65 items) | 0,8894 | k=16, Eq. 4, comparable: True |
| AitherBench, dimensiones a 1,0000 | 9 de 15 (knowledge, logic_traps, repl, entre otras) | k=16, Eq. 4 |
| AitherBench, search | 0,50 a 0,8333 | k=16, Eq. 4 |
| Puerta greedy de 5 canarias (max_tokens=8192) | 4/5 bucles con pesos crudos; 0/5 con AWZEAL_LOOP_STEER=1 | RTX 5090, batch=1 |
| Throughput | 128,53 tok/s (k=16); 142,71 tok/s (k=8); 138,7-145,4 tok/s con loop steer | RTX 5090, batch=1 |
| val_kl_fwd tras PTQ1_0 | 1,4627 a 0,5816 (2,51x) | seq_len=2048, Hadamard-512 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8,81 GiB de GPU para el cuerpo del modelo; 21,93 GiB si se carga con PLE. El repositorio completo ocupa 23,9 GB en disco.
- GPU recomendadas: RTX 5090 para el rendimiento declarado (128-145 tok/s a batch=1); el entrenamiento de cuantizacion se hizo en 4x H100. La model card menciona tambien ejecucion en DGX Spark (aarch64).
- Cabe en GPU de consumo: si, en RTX 5090 con 32 GB; el peso de 8,81 GiB deja margen para cache KV y el injerto de audio.
- Opciones de despliegue: runtime awzeal-core (awzeal-d) con soporte de loop steer, modo estructurado y logs de trayectorias; el formato GGUF permite usar llama.cpp y Ollama, aunque la model card solo documenta awzeal-d.
- Latencia y throughput: 128,53 tok/s a batch=1 con k=16, 142,71 tok/s con k=8 y 138,7-145,4 tok/s con AWZEAL_LOOP_STEER=1 en RTX 5090; TTFT no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B-v2.1-PTQ1_0-MoTE | 55,5B totales, MoTE ternario | no disponible | 0,8894 en AitherBench (65 items, k=16) | Apache-2.0 | GGUF en Hugging Face |
| AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE | 55,5B totales, MoTE ternario | 1M | 0,8735 en AitherBench, 24/24 a 1M, 148-179 tok/s en RTX 5090 | Apache-2.0 | GGUF en Hugging Face |
| AitherZeal-35B-v2-PTQ1_0-MoTE | 55,5B totales, MoTE ternario | 1M | no disponible | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a la familia Aither y al modelo base, porque la informacion disponible no incluye otros modelos ternarios de tamano equivalente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no se han publicado metricas de factualidad; el benchmark interno AitherBench no sustituye a evaluaciones externas.
- Bucles en modo think: con pesos crudos y loop_steer desactivado, la puerta greedy de 5 canarias entra en bucle en 4 de 5 casos mas alla del token 1.536; es necesario activar AWZEAL_LOOP_STEER=1 en awzeal-d para uso interactivo.
- Contexto: la longitud de contexto de este checkpoint no esta documentada; el contexto de 1M corresponde al modelo v2 de produccion, no a v2.1.
- Idioma: solo ingles; no hay soporte multilingue declarado.
- Tool calling: no verificado para este checkpoint; la model card atribuye el 5/5 de OpenAI tool_calls al modelo v2 de produccion.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen4-35B-A3B, por lo que conviene revisar tambien las condiciones del modelo base.
- Cuantizacion ternaria: la perdida de precision de 1,75 bpw puede degradar tareas fuera de las dimensiones evaluadas en AitherBench; no hay benchmarks estandar publicados para cuantificar el impacto.
- Dependencia del runtime: el rendimiento declarado (0,8894 y 128-145 tok/s) se obtiene con awzeal-core v1.5.0 y el reescalado de router k=16; otros runtimes GGUF pueden no reproducir esas cifras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo de produccion v2: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Orchestrator v2: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- AitherBits-4B-v3-Omni: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- AitherBits-4B-v2-PTQ1_0: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Aither-AudioProj-v3-WhisperSmall: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Repositorio awzeal-core: https://github.com/Aitherium/awzeal-core
- Release awzeal-core v1.5.0: https://github.com/Aitherium/awzeal-core/releases/tag/v1.5.0
- Release awzeal-core v1.4.0: https://github.com/Aitherium/awzeal-core/releases/tag/v1.4.0
- Commit d8c11aec (reescalado de router Eq. 4): https://github.com/Aitherium/awzeal-core/commit/d8c11aecc99daa1a9fdd99ebb0d2eb1fc79d6490
- Commit cba53c30 (loop steer): https://github.com/Aitherium/awzeal-core/commit/cba53c30a7882b94773730af4c63f62d8da46e5a
- Issue aitherkvcache#2: https://github.com/Aitherium/aitherkvcache/issues/2
- Aither Model Forge: https://app.aitherium.com/forge/models
