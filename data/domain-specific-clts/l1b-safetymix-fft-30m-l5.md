# domain-specific-clts/l1b-safetymix-fft-30m-l5

## Resumen

l1b-safetymix-fft-30m-l5 es un cross-layer transcoder (CLT) entrenado sobre el modelo base Llama-3.2-1B, desarrollado por el usuario domain-specific-clts. No es un modelo generativo en el sentido habitual: es una herramienta de interpretabilidad mecanicista que aproxima las activaciones internas de Llama-3.2-1B mediante un diccionario disperso de 16 capas por 32.768 características con activación JumpReLU, decodificadores entre capas y lectura en `hook_resid_mid` con escritura en `hook_mlp_out`.

El modelo parte del CLT público `mntss/clt-llama-3.2-1b-524k` y se afina a continuación (full fine-tune en fp32) sobre el dominio "safetymix", una mezcla de conjuntos de datos de seguridad (wildjailbreak, wildguardmix, PKU-SafeRLHF) combinada con datos generales (fineweb-edu, lmsys-chat-1m, WildChat-1M). El entrenamiento consume 29.982.720 tokens en una época con ventanas de 64 tokens y un coeficiente de dispersión L0 de 5.

Su relevancia radica en que permite construir grafos de atribución y analizar qué circuitos internos de Llama-3.2-1B se activan ante prompts relacionados con seguridad, con métricas de fidelidad de reemplazo superiores al CLT base (EV medio 0,7527 frente a 0,6905; KL 1,3973 frente a 2,0887).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-layer transcoder (CLT) sobre Llama-3.2-1B: 16 capas x 32.768 características, activación JumpReLU, decodificadores entre capas; lee `hook_resid_mid` y escribe `hook_mlp_out` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de entrenamiento de 64 tokens) |
| Tipos de cuantizacion | no disponible; pesos en bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | formato circuit-tracer (pesos en bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transcoder entre capas: en lugar de entrenar SAEs independientes por capa, aprende un diccionario compartido de 32.768 características por capa (16 capas) con decodificadores que pueden escribir en capas distintas, lo que permite rastrear cómo la información fluye entre capas dentro de Llama-3.2-1B. La activación es JumpReLU con umbrales aprendidos (`log_threshold`), y el modelo se integra en el flujo del transformer leyendo la activación residual intermedia (`hook_resid_mid`) y sustituyendo la salida de la MLP (`hook_mlp_out`).

El entrenamiento es un full fine-tune en fp32 de todos los parámetros entrenables (`W_enc`, `b_enc`, `log_threshold`, `W_dec`, `b_dec`) partiendo de `mntss/clt-llama-3.2-1b-524k`, con learning rate 2e-05, coeficiente de dispersión L0 de 5 y 29.982.720 tokens en una época. La mezcla de datos es: wildjailbreak 31,8 %, wildguardmix 25,4 %, PKU-SafeRLHF 19,0 %, fineweb-edu 15,0 %, lmsys-chat-1m 5,9 % y WildChat-1M 2,9 %, muestreada como documentos completos aleatorios. El entrenamiento se realizó con CLT-Forge en ventanas de 64 tokens.

## Capacidades

- Aproximación dispersa de las activaciones internas de Llama-3.2-1B para análisis de interpretabilidad.
- Construcción de grafos de atribución sobre prompts (evaluado con 200 prompts en la model card).
- Sustitución del modelo original (replacement model) para medir fidelidad de la aproximación mediante KL y top-1 frente a la distribución del modelo base.
- Especialización en el dominio de seguridad: detección y análisis de circuitos activados ante prompts de jailbreak y contenido dañino.
- Evaluación de fidelidad de reemplazo de salida (output replacement score) y de grafo (graph replacement score).
- No es un modelo de generación de texto: no se le debe usar para chat, código ni tareas generativas directas.
- Soporte de tool calling, agentes, visión o audio: no disponible.

## Casos de uso

- Auditoría de seguridad de Llama-3.2-1B: usar el CLT para construir grafos de atribución sobre prompts de jailbreak y localizar qué características y capas contribuyen a la respuesta, aprovechando su especialización en el dominio safetymix.
- Investigación en interpretabilidad mecanicista: analizar cómo se representa la información en el residual stream de Llama-3.2-1B sustituyendo la MLP por el transcoder y comparando la distribución de siguiente token con la del modelo original.
- Detección de circuitos de rechazo: identificar las características que se activan cuando el modelo se niega a responder ante contenido dañino, gracias a la mezcla de wildguardmix y PKU-SafeRLHF en el entrenamiento.
- Estudio de transferencia entre dominios: comparar este CLT afinado en safetymix con el CLT base `mntss/clt-llama-3.2-1b-524k` para medir cuánto cambia la representación interna al especializarse en seguridad.
- Validación de fidelidad de transcoders: usar las métricas de KL, top-1 y replacement score para evaluar si un CLT es fiable antes de emplearlo en pipelines de atribución, dado que este modelo reporta mejoras medibles frente al baseline.
- Análisis de flujos entre capas: aprovechar los decodificadores entre capas para rastrear cómo una característica de una capa temprana influye en capas posteriores, algo que los SAE por capa no permiten.

## Benchmarks y rendimiento

Evaluación sobre safetymix/val (2.048 documentos retenidos). "baseline" es el CLT base `mntss/clt-llama-3.2-1b-524k`. L0 es la suma sobre capas; EV es varianza explicada; KL y top-1 comparan la distribución de siguiente token con el CLT insertado; las puntuaciones de grafo provienen de grafos de atribución de 200 prompts.

| CLT | L0 sum | EV mean ↑ | KL ↓ | top-1 ↑ | output repl. score ↑ | graph repl. score ↑ | paired diff vs baseline | graph compl. ↑ |
|---|---|---|---|---|---|---|---|---|
| baseline | 294 | 0,6905 | 2,0887 | 0,3666 | 0,8281 | 0,7122 | - | 0,9125 |
| SS30L5 | 265 | 0,7527 | 1,3973 | 0,4742 | 0,8824 | 0,7886 | +0,0764 ± 0,0026 (187 / 200 ahead) | 0,9379 |

## Requisitos de hardware

- Tamaño del repositorio: 20,4 GB (pesos en bfloat16 del transcoder).
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repo, se requiere al menos ~21 GB de VRAM para cargar los pesos completos en bfloat16, además de la memoria de Llama-3.2-1B (~2,5 GB en bf16).
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño de los pesos, GPUs con 24 GB o más (RTX 4090, A6000) o de centro de datos (A100, H100) son las candidatas razonables.
- No cabe en GPUs de consumo de 8-16 GB sin cuantización, y no se documentan formatos cuantizados.
- Opciones de despliegue: la librería indicada es `circuit-tracer` (clase `ReplacementModel.from_pretrained`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Capas x características | Dominio de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| l1b-safetymix-fft-30m-l5 | CLT | Llama-3.2-1B | 16 x 32.768 | safetymix (seguridad + general) | no disponible | Hugging Face |
| mntss/clt-llama-3.2-1b-524k | CLT | Llama-3.2-1B | 16 x 32.768 (según la model card) | general (no especificado) | no disponible | Hugging Face |
| Llama-3.2-1B | LLM generativo | - | - | general | Llama 3.2 Community License | Hugging Face / Meta |

El CLT base y este modelo comparten arquitectura y tamaño de diccionario; la diferencia está en el afinado sobre safetymix, que mejora EV, KL, top-1 y las puntuaciones de reemplazo de salida y de grafo. Frente a Llama-3.2-1B, el CLT no es un modelo generativo sino una herramienta de análisis.

## Limitaciones y advertencias

- No es un modelo de generación: no debe usarse para chat, código, matemáticas ni tareas generativas.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no están documentados; la mezcla de entrenamiento es predominantemente en inglés.
- El entrenamiento usa ventanas de 64 tokens, lo que puede limitar la fidelidad del análisis en contextos largos.
- La evaluación se limita a 2.048 documentos retenidos y 200 prompts para grafos de atribución; no hay benchmarks estándar (MMLU, HumanEval, GSM8K).
- Riesgo de sesgo heredado de los datasets de seguridad y de Llama-3.2-1B; no se documentan análisis de sesgo.
- El modelo está especializado en el dominio safetymix, por lo que su fidelidad fuera de ese dominio puede degradarse respecto al CLT base.
- El repo ocupa 20,4 GB, lo que exige hardware con VRAM significativa y no se ofrecen cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/domain-specific-clts/l1b-safetymix-fft-30m-l5
- Modelo base CLT: https://huggingface.co/mntss/clt-llama-3.2-1b-524k
- Modelo Llama-3.2-1B: https://huggingface.co/meta-llama/Llama-3.2-1B
