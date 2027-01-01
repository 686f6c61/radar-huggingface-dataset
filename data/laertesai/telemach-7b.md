# LaertesAI/Telemach-7B

## Resumen

Telemach-7B es un modelo de generacion de codigo de 7.615.616.512 parametros desarrollado por LaertesAI, obtenido mediante ajuste fino (finetune) sobre Qwen/Qwen2.5-Coder-7B-Instruct y post-entrenado con refuerzo por retroalimentacion verificable de ejecucion (GRPO / RLVR). Su objetivo es generar codigo limpio que pase tests dentro de flujos de trabajo locales, tanto en el arnes Penelope del propio autor como en agentes de codigo de terceros (Cline, Roo Code, Continue.dev, OpenCode).

Se distribuye en safetensors en bfloat16 (15.2 GB) con licencia Apache 2.0, e incluye versiones GGUF cuantizadas (Q4_K_M, Q5_K_M, Q6_K, Q8_0) en un repositorio separado, lo que permite ejecutarlo en GPUs de consumo de 6-8 GB de VRAM. El modelo esta etiquetado para ingles y aleman, y declara como principal innovacion el uso de RL con senal de ejecucion verificable en lugar de simple ajuste supervisado.

Su relevancia actual radica en que, segun los datos declarados por el autor y medidos en 4-bit NF4 sobre una sola GPU de consumo, alcanza 83.5% pass@1 en HumanEval+ y 70.4% en MBPP+, cifras proximas a las de Qwen2.5-Coder-7B-Instruct en BF16 (84.1% y 71.7% respectivamente) y por encima de modelos de mayor tamano como Codestral-22B-v0.1 (63.3% / 67.9%) o DeepSeek-Coder-V2-Lite-Instruct (64.6% / 67.3%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, finetune de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa --ctx-size 16384) |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q6_K, Q8_0; evaluado en 4-bit NF4 |
| Idiomas soportados | en, de |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16, 15.2 GB); GGUF en repositorio separado |

## Arquitectura y entrenamiento

Telemach-7B parte de Qwen/Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de aproximadamente 7.6 mil millones de parametros, y aplica un post-entrenamiento con aprendizaje por refuerzo usando retroalimentacion verificable de ejecucion (GRPO / RLVR). El autor describe el proceso como orientado a obtener codigo limpio que pase tests, con recompensas derivadas de la ejecucion real de pruebas sobre las soluciones generadas, en lugar de depender unicamente de preferencias humanas. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset de RL ni hiperparametros del proceso GRPO.

Como innovacion destacable, la model card enfatiza la integracion con el arnes Penelope (implementado en Rust), donde compuertas deterministas de compilacion y tests unitarios validan cada cambio generado. Los pesos publicados en el repositorio principal son pesos fusionados sin cuantizar en bfloat16; las versiones cuantizadas se ofrecen por separado en LaertesAI/Telemach-7B-GGUF. No se mencionan mecanismos adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo en varios lenguajes mediante la base Qwen2.5-Coder, con enfasis en codigo verificable que pase tests.
- Razonamiento y resolucion de problemas de programacion en estilo chat conversacional.
- Soporte de agentes de codigo e integracion con arneses externos: tags y documentacion citan Cline, Roo Code, Continue.dev y OpenCode.
- Uso orientado a flujos de trabajo con herramienta externa (agent-harness) y seguimiento de instrucciones de edicion/chat/apply en Continue.dev.
- Multilingue limitado a ingles y aleman segun las etiquetas del repositorio.
- Despliegue en entornos locales: GGUF para Ollama y LM Studio, y servido con vLLM o llama.cpp.

## Casos de uso

- Autocompletado y edicion asistida en IDE: el modelo se integra via Ollama o llama-server en extensiones como Continue.dev, Cline o Roo Code para tareas de chat, edicion y aplicacion de cambios, aprovechando su rendimiento en HumanEval/MBPP para sugerir funciones completas con tests.
- Generacion de tests unitarios en pipelines CI/CD: al haberse entrenado con recompensa de ejecucion, es adecuado para producir codigo que pase suites de tests, verificable dentro de compuertas automaticas como las de Penelope.
- Agentes de codigo de multiples pasos: su etiquetado como coding-agent y agent-harness permite usarlo como cerebro local en ciclos de planificacion, edicion y verificacion con herramientas de desarrollo (shell, compilador, tests).
- Desarrollo con privacidad local: el despliegue en Ollama (Q4_K_M ~4.7 GB) permite ejecutar un asistente de codigo en portatiles o workstations con GPU de 6-8 GB sin enviar codigo a servicios en la nube.
- Migracion y refactorizacion asistida: la base Qwen2.5-Coder-7B-Instruct soporta instrucciones de edicion, de modo que el modelo puede aplicarse a reescritura de funciones o adaptacion entre APIs con verificacion posterior mediante tests.
- Formacion y evaluacion de pipelines de RL aplicada: al emplear GRPO/RLVR, sirve como caso practico para investigadores que estudian recompensas por ejecucion y comparan el efecto de la cuantizacion 4-bit en la calidad del codigo generado.
- Generacion de esqueletos de funciones y scripts de automatizacion local: para tareas de scripting en entornos de desarrollo, su coste de despliegue reducido y su licencia permisiva facilitan integrarlo en herramientas internas.

## Benchmarks y rendimiento

Los resultados declarados por el autor corresponden a evaluacion en 4-bit NF4 sobre una GPU de consumo, en las suites completas de EvalPlus:

| Benchmark | pass@1 | Tareas resueltas | Notas |
|---|---:|---:|---|
| HumanEval (164) | 87.8% | 144 / 164 | 84.1% raw; preambulo oficial `from typing` preservado |
| HumanEval+ (164) | 83.5% | 137 / 164 | 79.9% raw |
| MBPP (378) | 81.0% | 306 / 378 | greedy pass@1 |
| MBPP+ (378) | 70.4% | 266 / 378 | greedy pass@1 |

Comparativa de clase, segun la propia model card (referencias de EvalPlus):

| Modelo | Parametros | Precision de evaluacion | HumanEval+ | MBPP+ |
|---|---:|---|---:|---:|
| Telemach-7B | 7B | 4-bit NF4 | 83.5% (79.9% raw) | 70.4% |
| DeepSeek-Coder-V2-Lite-Instruct | 16B MoE | BF16 | 64.6% | 67.3% |
| Codestral-22B-v0.1 | 22B | BF16 | 63.3% | 67.9% |
| Llama-3.1-8B-Instruct | 8B | BF16 | ~63.4% | ~56-58% |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | BF16 (sin cuantizar) | 84.1% | 71.7% |

Advertencia del propio autor: los numeros de Telemach-7B se midieron en 4-bit NF4, mientras que las referencias de Qwen se dieron en BF16; la comparacion a igual precision (BF16 con vLLM) esta pendiente de publicacion.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~4.7 GB; Q6_K ~6.3 GB; Q8_0 ~8.1 GB; pesos completos bfloat16 15.2 GB.
- GPU recomendadas: el autor menciona que Q4_K_M cabe en GPUs de 6-8 GB; pesos bfloat16 requieren GPU de clase数据中心 (A100, H100) o varias GPU de consumo para servido con vLLM.
- GPU de consumo: si cabe en 6-8 GB (por ejemplo, RTX 3060 12 GB sobra, RTX 4060 Ti 8 GB con Q4_K_M justo); GPUs de 24 GB (RTX 4090) pueden servirlo en bfloat16 con margen limitado.
- Opciones de despliegue: Ollama (`ollama run hf.co/LaertesAI/Telemach-7B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), llama-server (`--ctx-size 16384`), LM Studio, vLLM (`vllm serve LaertesAI/Telemach-7B --dtype bfloat16`) y transformers.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | MBPP+ | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Telemach-7B | 7.6B | no disponible | 83.5% (4-bit NF4) | 70.4% (4-bit NF4) | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen2.5-Coder-7B-Instruct | 7.6B (aprox.) | no disponible en la informacion | 84.1% (BF16) | 71.7% (BF16) | Apache 2.0 | Hugging Face |
| Codestral-22B-v0.1 | 22B | no disponible en la informacion | 63.3% (BF16) | 67.9% (BF16) | licencia Mistral no comercial en la version v0.1 | Hugging Face |
| DeepSeek-Coder-V2-Lite-Instruct | 16B MoE | no disponible en la informacion | 64.6% (BF16) | 67.3% (BF16) | licencia especifica de DeepSeek | Hugging Face |

Nota: los datos de Qwen2.5-Coder-7B-Instruct, Codestral-22B-v0.1 y DeepSeek-Coder-V2-Lite-Instruct provienen de la tabla comparativa de la propia model card de Telemach-7B.

## Limitaciones y advertencias

- Los benchmarks declarados se han medido en 4-bit NF4, no en BF16; la model card reconoce que la comparacion directa a igual precision esta pendiente, por lo que los numeros no son estrictamente homogeneos con las referencias de BF16.
- El modelo es un finetune de Qwen2.5-Coder-7B-Instruct: hereda sus sesgos, sus limitaciones de conocimiento y su propension a alucinar APIs o librerias poco frecuentes.
- El soporte de idiomas naturales se limita a ingles y aleman segun las etiquetas del repositorio; el comportamiento en castellano no esta documentado.
- La licencia Apache 2.0 permite uso comercial, con las obligaciones habituales de aviso de licencia y atribucion.
- No se documenta la longitud de contexto soportada oficialmente; el ejemplo de llama-server usa 16384 tokens, pero no consta como especificacion oficial.
- No se han publicado hiperparametros de entrenamiento (dataset de RL, recompensas concretas, volumen de tokens), lo que dificulta reproducir el proceso.
- El arnes Penelope y las compuertas de tests son componentes externos (Rust) que la model card menciona, pero no se garantiza que el modelo se comporte igual fuera de ese arnes.
- La cuantizacion 4-bit puede degradar levemente la calidad del codigo generado frente a BF16; la magnitud de esa degradacion no esta cuantificada.

## Enlaces

- Hugging Face (pesos bfloat16): https://huggingface.co/LaertesAI/Telemach-7B
- Hugging Face (GGUF cuantizados): https://huggingface.co/LaertesAI/Telemach-7B-GGUF
- Demonstracion en Space (Nostos-0.6B Tool Calling, WASM Arena): https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo
- Repositorio del arnes Penelope (Rust): https://github.com/LaertesAI/Penelope
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
