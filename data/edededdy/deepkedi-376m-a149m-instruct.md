# edededdy/DeepKedi-376M-A149M-Instruct

## Resumen
DeepKedi-376M-A149M-Instruct es la version afinada para instrucciones de DeepKedi-376M-A149M-Base, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con Multi-Head Latent Attention (MLA) al estilo de DeepSeek-V3, entrenado desde cero por el autor edededdy dentro de la serie de investigacion DeepKedi (no afiliada a DeepSeek). Cuenta con 375,68 millones de parametros totales y 149,19 millones activos (124,02 millones activos sin embeddings), con dos capas densas SwiGLU iniciales seguidas de 16 capas MoE.

El modelo destaca por su entrenamiento completamente local, sin coste en la nube, en una GPU integrada AMD Radeon 890M: una fase de SFT empaquetado a 32K con un 7,5 % de repeticion de datos de preentrenamiento y una fase posterior de GRPO verificable (RLVR) en seis dominios con 2.400 rollouts. Su objetivo es demostrar que un Small Language Model (SLM) de apenas 149M parametros activos puede recibir post-entrenamiento serio sin sufrir regresiones en benchmarks y anadir capacidades de chat, trazas de razonamiento con etiquetas think y ejecucion verificada de tool calling en dos turnos.

Es relevante ahora como referencia tecnica reproducible para quienes investigan post-entrenamiento de bajo coste (SFT + RLVR con recompensas verificables), arquitecturas MoE compactas con MLA y despliegue de modelos pequenos en hardware consumer, incluido un demo en navegador via WebAssembly.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Multi-Head Latent Attention (MLA); 2 capas densas SwiGLU + 16 capas MoE |
| Parametros totales | 375.681.312 (375,68M) |
| Parametros activos | 149,19M (124,02M activos sin embeddings) |
| Longitud de contexto | no disponible (la fase SFT uso empaquetado a 32K, pero la ventana de contexto final no se especifica) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q5_0, Q4_0 (GGUF); pesos safetensors en bfloat16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo principal) y GGUF (repo dedicado) |

## Arquitectura y entrenamiento
El modelo hereda de DeepKedi-376M-A149M-Base una arquitectura inspirada en DeepSeek-V3: Multi-Head Latent Attention (MLA) combinada con DeepSeekMoE, estructurada en 2 capas densas SwiGLU de preludio y 16 capas MoE, con 375,68M parametros totales de los que se activan 149,19M por token. El preentrenamiento del modelo base proviene de un corpus que incluye FineWeb-Edu y CodeParrot Clean. La salud de expertos reportada tras el post-entrenamiento es de 0 de 160 expertos muertos, con una carga mediana de 1,226x y una peor capa de 1,866x.

El post-entrenamiento consta de dos etapas ejecutadas integramente en una AMD Radeon 890M (coste 0,00 USD en la nube): primero un SFT empaquetado a 32K con datasets como SmolTalk, Tulu-3 SFT Mixture, OpenCodeInstruct, GSM8K, Hermes Function Calling y MBPP, junto con un 7,5 % de repeticion de datos de preentrenamiento para mitigar el olvido catastrofico; despues un GRPO verificable de 100 pasos en seis dominios con 2.400 rollouts. El resultado es un incremento del indice Open SLM Intelligence (3-comp) de 24,78 a 24,87, una recompensa media en GRPO que pasa de 0,564 a 0,680, validez de formato del 90,0 % al 96,7 % y puntuacion de tarea del 42,9 % al 59,2 %, con un KL final de 0,0404.

## Capacidades
- Generacion de texto conversacional con plantilla de chat integrada (`apply_chat_template`) y soporte en `transformers` con `trust_remote_code=True`.
- Razonamiento estructurado mediante trazas delimitadas por etiquetas think.
- Tool calling / function calling en dos turnos, con llamadas verificadas al estilo de Hermes Function Calling y una calculadora integrada.
- Generacion de codigo en Python, incluyendo funciones y resolucion de tareas de programacion basicas (entrenado sobre OpenCodeInstruct y MBPP).
- Capacidades mathematicas basicas, aunque el propio autor recomienda delegar los calculos exactos a la herramienta de calculadora.
- Razonamiento de sentido comun e inferencia de opcion multiple a nivel de SLM (ARC, PIQA, HellaSwag, MMLU-Cloze).
- Multilingue: no soporta otros idiomas ademas del ingles.
- Modo instructivo con trazas de razonamiento y ejecucion de herramientas; sin capacidades de vision ni audio.

## Casos de uso
- Investigacion en post-entrenamiento de bajo coste: reproducir el pipeline SFT + GRPO verificable sobre un modelo de 149M activos para estudiar mitigacion de olvido catastrofico y RLVR, dado que todos los hiperparametros y las cifras estan documentados.
- Despliegue en navegador o entornos de borde: gracias a los GGUF Q4_0/Q5_0/Q8_0 y al demo WebAssembly, puede integrarse en aplicaciones web ligeras con inferencia local sin servidor.
- Asistente de chat educativo en ingles: gestionar conversaciones multi-turno de dominio general con trazas de razonamiento visibles, adecuado para prototipos sobre hardware de gama baja.
- Agente con herramientas para tareas simples: el soporte de tool calling en dos turnos permite construir flujos de dos pasos como consultar una funcion y devolver el resultado, ideales para demostraciones de agentes en portatil.
- Generacion asistida de codigo en Python para entornos sin GPU dedicada: con 9/9 en sondas de codigo Python en vivo y un Pass@1 de 17,07 % en HumanEval, sirve para autocompletar o explicar funciones sencillas en editores locales.
- Banco de pruebas para evaluacion de SLM: usar sus cifras publicadas (Open SLM Intelligence Index, ARC, PIQA, HellaSwag, MMLU-Cloze) como linea base reproducible en experimentos academicos de RLVR.
- Experimentacion con cuantizacion: comparar F32, F16, Q8_0, Q5_0 y Q4_0 sobre la misma arquitectura MoE con MLA para analizar el impacto de la cuantizacion en modelos pequenos.

## Benchmarks y rendimiento

| Benchmark | Base (25B) | Instruct | Delta |
|---|---:|---:|---:|
| Open SLM Intelligence Index (3-comp) | 24,78 | 24,87 | +0,09 |
| Open SLM II (con AM3-proxy) | 25,53 | 25,44 | -0,09 |
| ARC-Challenge (norm / raw, 1.172) | 28,33 % / 26,37 % | 29,01 % / 25,68 % | +0,68 % |
| PIQA (norm / raw, 1.838) | 66,05 % / 66,10 % | 66,38 % / 65,56 % | +0,33 % |
| HellaSwag (norm / raw, 10.042) | 39,69 % / 33,61 % | 39,92 % / 33,52 % | +0,23 % |
| ARC-Easy (norm / raw, 2.376) | 55,64 % / 60,27 % | 53,91 % / 59,55 % | -1,73 % / -0,72 % |
| MMLU-Cloze (57 subj, 14.042 Q) | no disponible | 29,93 % (STEM 28,67 %, Bio/Med 31,95 %, Humanities 27,65 %) | -0,12 % frente a Base |
| HumanEval OpenAI (Pass@1 greedy) | no disponible | 17,07 % (28/164) | no disponible |
| GRPO verificable (60 prompts held-out) | recompensa 0,564 | recompensa 0,680; formato 96,7 %; tarea 59,2 % | +0,116 / +6,7 % / +16,3 % |

Ademas, el autor reporta 9/9 (100 %) en sondas de codigo Python en vivo, KO final de GRPO de 0,0404 y 0/160 expertos muertos.

## Requisitos de hardware
- VRAM estimada para inferencia: con 375,68M parametros totales, en F16/bfloat16 los pesos ocupan aproximadamente 0,75 GB; en Q8_0 unos 0,4 GB; en Q4_0 unos 0,2 GB, a lo que hay que sumar la cache KV.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3090/4090, incluso modelos de 8 GB) sobradamente; el propio autor lo entreno en una AMD Radeon 890M integrada, por lo que el modelo cabe en iGPU de portatil.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con mas de 1 GB de VRAM y en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (pesos safetensors), llama.cpp, LM Studio, Ollama y WAsm en navegador mediante los GGUF de `edededdy/DeepKedi-376M-A149M-Instruct-GGUF`. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepKedi-376M-A149M-Instruct | 375,68M totales / 149,19M activos | no disponible | Open SLM II 24,87; HumanEval 17,07 %; ARC-C 29,01 % | Apache 2.0 | Hugging Face + GGUF + demo WASM |
| DeepKedi-376M-A149M-Base | 375,68M totales / 149,19M activos | no disponible | Open SLM II 24,78; ARC-C 28,33 % | Apache 2.0 | Hugging Face |
| Llama-2-7B | 7B | 4K | HumanEval 12,8 % (citado por el autor) | Llama 2 Community | Hugging Face |
| DeepSeek-V3 | 671B totales / 37B activos | 128K | no aplica como comparable directo de tamano | DeepSeek License | Hugging Face |

La comparativa mas directa es con su propio modelo base, al que el Instruct supera ligeramente en el indice compuesto y en ARC-Challenge, PIQA y HellaSwag. Frente a modelos densos como Llama-2-7B, el autor destaca que este SLM de 149M activos mantiene un Pass@1 superior en HumanEval pese a ser mucho mas pequeno, aunque con un contexto no especificado y solo en ingles. No hay datos publicados frente a otros SLM MoE comparables.

## Limitaciones y advertencias
- Riesgo de alucinacion en hechos poco conocidos y en aritmetica mental de multiples pasos; el autor recomienda delegar los calculos exactos a la herramienta de calculadora integrada.
- Solo soporta ingles; no se ha entrenado ni evaluado en castellano ni otros idiomas.
- Longitud de contexto final no documentada: no se puede asumir una ventana de 32K solo porque la fase SFT usara empaquetado a 32K.
- Rendimiento de codigo modesto (Pass@1 de 17,07 % en HumanEval) y de razonamiento bajo en terminos absolutos (ARC-Challenge 29,01 %, MMLU-Cloze 29,93 %): es un modelo educativo e investigador, no un modelo de produccion para tareas criticas.
- Licencia Apache 2.0: permite uso comercial sin restriccion de atribucion estricta, pero el modelo no esta afiliado a DeepSeek y proviene de un autor individual sin garantias de soporte.
- Requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar el codigo antes de desplegarlo en entornos seguros.
- Sujeto a sesgos heredados de los datasets de entrenamiento (FineWeb-Edu, SmolTalk, Tulu-3, etc.) y sin filtrado documentado especifico.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/edededdy/DeepKedi-376M-A149M-Instruct
- Modelo base: https://huggingface.co/edededdy/DeepKedi-376M-A149M-Base
- Repositorio GGUF: https://huggingface.co/edededdy/DeepKedi-376M-A149M-Instruct-GGUF
- Demo en navegador (Space): https://huggingface.co/spaces/edededdy/DeepKedi-cyber-deck
- Repositorio GitHub del proyecto: https://github.com/EdmundMartin/DeepKedi
