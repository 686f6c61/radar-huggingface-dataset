# JRamirez-UAB/Ornith-1.5-35B-A3B-EXL3-3.00bpw-24GB

## Resumen

Ornith-1.5-35B-A3B-EXL3-3.00bpw-24GB es una cuantización EXL3 no oficial del modelo ornith-ai/Ornith-1.5-35B-A3B, un MoE de 35B parámetros con 3B activos orientado a agentes. La publica el usuario JRamirez-UAB como checkpoint comunitario, no como release del equipo original de Ornith. El objetivo declarado es encajar el modelo completo con contexto de 262.144 tokens en una única RTX 3090 de 24 GB, sirviendo a varios usuarios simultáneos mediante vLLM con caché KV en INT4.

La cuantización aplica 3,00 bits por peso en los expertos enrutados, 4 bits en atención, atención lineal y expertos compartidos, 6 bits en el `lm_head` y en la torre de visión, y 4 bits en la cabeza MTP, además de embeddings de tokens en INT4. El resultado son 14,82 GB de pesos que, combinados con una caché KV INT4, dejan espacio para un pool de 1,54 M de tokens en la misma tarjeta.

Es relevante para quien necesite desplegar un agente de administración de sistemas Linux con tool calling, en castellano e inglés, sobre hardware de consumo Ampere, priorizando concurrencia (varios agentes en una GPU) frente a la fidelidad máxima respecto al modelo BF16. Requiere una pila de software específica (vLLM 0.31.0 + exllamav3 1.6.5 + vllm-quantpack 0.1.3); no carga con un `pip install vllm` estándar, Transformers ni SGLang.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), con atención lineal, torre de visión y cabeza MTP; cuantización EXL3 |
| Parámetros totales | 7.528.325.120 según safetensors del repo (la nomenclatura del modelo indica 35B-A3B; discrepancia no aclarada en la información disponible) |
| Parámetros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | EXL3: 3,00 bpw en expertos enrutados, 4 bits en atención/atención lineal/expertos compartidos, 6 bits en `lm_head` y torre de visión, 4 bits en cabeza MTP, embeddings de tokens INT4; caché KV INT4 (`int4_per_token_head`) |
| Idiomas soportados | es, en |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (EXL3, 14,82 GB en dos shards) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 3B de parámetros activos sobre 35B totales, con atención lineal, torre de visión para entrada image-text-to-text y una cabeza MTP (multi-token prediction) para decodificación especulativa. Esta ficha describe la cuantización, no el entrenamiento original: no se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

La cuantización se generó con exllamav3 1.6.5 usando calibración que incluye trazas de agente escritas por el propio modelo BF16 sobre prompts de sysadmin del autor, en castellano. La divergencia KL frente a BF16 es de 0,0332 en una traza de agente opencode propia y 0,0366 en la traza pública de turboderp (frente a 0,0145 y 0,0168 del checkpoint EXL3 4.00 bpw del mismo autor). El checkpoint incluye `quantization_config.json` con el registro por tensor, pero no los datos de calibración ni la referencia BF16.

## Capacidades

- Generación de texto conversacional multi-turno en castellano e inglés.
- Razonamiento y ejecución de tareas de agente con tool calling (function calling) verificado con la petición real de opencode.
- Comprensión de imágenes (pipeline image-text-to-text, torre de visión cuantizada a 6 bits).
- Recuperación en contexto largo: agujas a 64k, 128k y 255k tokens.
- Decodificación especulativa mediante cabeza MTP (modo un usuario, MTP 3).
- Soporte multi-usuario con caché KV INT4 y `--max-num-seqs 16`.
- Tareas de programación y administración de sistemas Linux (bash, sysadmin).
- Modo de razonamiento con etiquetas think (heredado del modelo base, según tags del ecosistema Qwen).

## Casos de uso

- Agente de administración de sistemas Linux en producción: el modelo ejecuta comandos reales con tool calling y mantiene contexto de hasta 262k tokens, adecuado para sesiones largas de diagnóstico en servidores. El autor reporta 28/32 tareas de sysadmin con 16 agentes concurrentes.
- Asistente de terminal integrado en opencode: se sirve por vLLM con API compatible con endpoints y responde en castellano, lo que permite integrarlo en flujos de trabajo de un departamento de TI universitario.
- Servidor compartido para varios desarrolladores: con un pool KV de 1,54 M tokens y 6 sesiones concurrentes de 236k medidas, una sola RTX 3090 puede atender a un equipo pequeño sin preemption.
- Análisis de capturas de pantalla o diagramas de infraestructura: la torre de visión permite adjuntar imágenes a la conversación (15/15 en las pruebas del autor) para interpretar salidas de terminal o paneles de monitorización.
- Generación y revisión de código en pipelines: 36/36 en tareas de programación según el autor, con tool calling para invocar linters o ejecutar tests.
- Recuperación sobre documentación extensa: las pruebas de needle a 255k tokens (9/9) lo hacen apto para consultar manuales técnicos o runbooks largos en una sola ventana.
- Despliegue en laboratorio con hardware de consumo: cabe en una RTX 3090 de 24 GB, lo que permite prototipar agentes sin GPUs de datacenter.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| KL divergencia vs BF16 (traza opencode propia) | 0,0332 | EXL3 3.00 bpw |
| KL divergencia vs BF16 (traza pública turboderp) | 0,0366 | EXL3 3.00 bpw |
| Tool calls con petición real de opencode | 59/60 y 28/30 | 3 casos × 20 y batería |
| Tareas de agente | 27/30 (10/10, 9/10, 8/10) | ejecución real de comandos |
| Tareas de programación | 36/36 (12/12 × 3) | — |
| Agentes concurrentes 4 / 8 / 16 | 7/8, 16/16, 28/32 tareas | texto, sin MTP |
| Needle a 64k / 128k / 255k | 9/9, 9/9, 9/9 | 9 hechos neutros |
| Bucles en respuestas largas en castellano | 0/30 | temperatura 0,6 / 0,8 / 1,0 |
| Decode 1 / 2 / 4 / 8 peticiones | 93,7 / 142,6 / 240,9 / 379,3 tok/s | sin MTP |
| Decode un usuario con visión y MTP 3 | 148–156 tok/s | una petición |
| Visión | 15/15 | un usuario, MTP 3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos: 14,82 GB en safetensors, más overhead de runtime; no cabe en GPUs de 16 GB.
- VRAM recomendada: 24 GB (RTX 3090 probada, Ampere, límite de potencia 350 W, driver 595.84).
- Cabe en GPU de consumo: RTX 3090 de 24 GB; no se han probado otras tarjetas.
- Caché KV INT4: pool de 1.543.326 tokens en modo multi-usuario (texto, sin MTP) y 1.191.261 tokens en modo un usuario con visión y MTP 3.
- Despliegue: exclusivamente vLLM 0.31.0 + exllamav3 1.6.5 + vllm-quantpack 0.1.3, con `--max-model-len 262144` y `--kv-cache-dtype int4_per_token_head`. No compatible con `pip install vllm` estándar, Transformers ni SGLang.
- Throughput medido: 93,7 tok/s con una petición y 379,3 tok/s con ocho (sin MTP); 148–156 tok/s con un usuario, visión y MTP 3.
- En el pico de 6 sesiones concurrentes de 236k tokens quedaban 372 MiB libres.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KV / concurrencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (EXL3 3.00 bpw) | 35B totales / 3B activos | 262.144 | INT4, 1,54 M tokens, 6 sesiones de 236k | MIT | Hugging Face, comunidad |
| Ornith-1.5-35B-A3B-EXL3-4.00bpw-24GB | 35B / 3B activos | 262.144 con visión | FP8, 287.575 tokens, 2 sesiones | MIT | Hugging Face, mismo autor |
| Ornith-1.5-35B-A3B (BF16) | 35B / 3B activos | 262.144 | depende del runtime | MIT | Hugging Face, oficial |

Frente al checkpoint de 4,00 bpw, este sacrifica fidelidad (KL 0,033 frente a 0,015) a cambio de 4,1 GB menos de pesos y mucha más caché KV para concurrencia. Frente al BF16, la ventaja es el despliegue en 24 GB; no hay datos de benchmarks comparativos estándar en la información disponible.

## Limitaciones y advertencias

- Cuantización no oficial: no es un release del equipo de Ornith; los resultados son del autor y solo se ha probado una configuración concreta (RTX 3090, vLLM 0.31.0, exllamav3 1.6.5, vllm-quantpack 0.1.3).
- Mayor divergencia respecto a BF16 que el checkpoint de 4,00 bpw (KL 0,033 frente a 0,015); puede degradar en dominios o idiomas distintos del caso evaluado.
- Las evaluaciones se centran en sysadmin Linux con opencode y en castellano; el rendimiento en otras tareas o idiomas puede diferir.
- Riesgo de alucinación inherente al modelo base; no hay evaluación de sesgos en la información disponible.
- Idiomas soportados declarados: solo es y en.
- Requiere plugins y versiones fijas de software; un `pip install vllm` estándar no carga el checkpoint.
- Discrepancia entre el nombre comercial (35B-A3B) y el recuento de safetensors (7.528.325.120 parámetros); conviene verificar antes de dimensionar el despliegue.
- Licencia MIT permite uso comercial, pero al ser una cuantización comunitaria conviene validar los términos del modelo base.
- No incluye datos de calibración ni referencia BF16 en el repo, lo que limita la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/JRamirez-UAB/Ornith-1.5-35B-A3B-EXL3-3.00bpw-24GB
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Checkpoint EXL3 4.00 bpw del mismo autor: https://huggingface.co/JRamirez-UAB/Ornith-1.5-35B-A3B-EXL3-4.00bpw-24GB
- exllamav3: https://github.com/turboderp-org/exllamav3
- Paper referenciado (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
