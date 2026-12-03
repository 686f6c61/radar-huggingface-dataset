# jstarks/gpt-oss-20b-Weight-Space-Programming

## Resumen

`gpt-oss-20b-Weight-Space-Programming` es una modificación del modelo `openai/gpt-oss-20b` (Apache-2.0) publicada por el usuario jstarks. No se trata de un modelo entrenado desde cero, sino de una intervención en el espacio de pesos ("Weight-Space Programming", WSP v2) que sintetiza 16 matrices de atención densas (Q/K/V/O) en los bloques 20 a 23 mediante LoRA de rango 16, junto con un enmascarado de cabeceras Harmony y un proceso de "scrubbing" de subespacio nulo por la derecha (Woodbury). El resultado se hornea en un GGUF MXFP4 autónomo de 11,37 GiB que preserva byte a byte los 443 tensores originales, incluidos los 72 tensores de expertos MoE en MXFP4.

El objetivo declarado es mejorar el comportamiento agéntico y de tool calling del modelo base: enrutamiento de herramientas, JSON estricto en segundo turno, recuperación de errores de herramientas, abstención ante herramientas irrelevantes y resistencia a inyección de prompts. El autor reporta una mejora de 2-3 puntos sobre el modelo base en su suite propia de 155 tareas, aunque con regresiones en algunos subconjuntos.

Es relevante porque demuestra una técnica de post-entrenamiento ligera (un adaptador de 2,53 MiB) aplicable a un modelo MoE de 20,9 mil millones de parámetros ya cuantizado, sin recuantización y manteniendo la plantilla de chat Harmony exacta. La ficha se basa únicamente en la model card del autor y en los metadatos de Hugging Face; no hay paper ni evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de openai/gpt-oss-20b), con modificación WSP v2 en bloques 20-23 |
| Parametros totales | 20.914.757.184 (20,9 B) |
| Parametros activos | no disponible (el modelo base gpt-oss-20b es MoE; el dato concreto no figura en la informacion) |
| Longitud de contexto | 8.192 tokens en la configuracion de benchmark reportada (`-c 8192`); el maximo del modelo base no se especifica |
| Tipos de cuantizacion | MXFP4 (expertos MoE y pesos principales), F32 (routers, biases, sinks), Q8_0 (embeddings), F16 (16 tensores de atencion densos en bloques 20-23) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (11,3706 GiB el modelo horneado; 2,53 MiB el adaptador LoRA GGUF) |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-20b` es un transformer con mezcla de expertos (MoE) cuantizado en MXFP4, con routers y biases en F32 y embeddings en Q8_0. La modificación WSP v2 no reentrena el modelo: ejecuta un prefijo GGUF en streaming (bloques 0 a 19), sintetiza 16 matrices de atención densas (Q, K, V y output) en los bloques 20 a 23 mediante LoRA de rango 16, aplica enmascarado de cabeceras Harmony y un "scrubbing" de subespacio nulo por la derecha con doble entrada (Woodbury, gamma=40,0). Finalmente, hornea el resultado en el GGUF sin recuantizar, preservando los 443 tensores originales intactos y almacenando los 16 tensores densos nuevos en F16 (+94,92 MiB).

El adaptador LoRA resultante (`gpt_oss_20b_wsp_v2_tool_r16.gguf`) pesa 2,53 MiB, con retención media de norma de 0,9757 y RMS de preservación tras scrubbing de 0,01131. Los prompts de calibración y preservación usados en `scripts/build_gptoss_wsp_v2.py` son disjuntos de los 100 holdouts de benchmark, según el autor. No se especifican número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO; el modelo base ya incorpora el formato Harmony de tool calling, que esta modificación busca reforzar.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (reasoning effort configurable: low, medium).
- Tool calling / function calling con sintaxis Harmony exacta (`<|channel|>commentary to=functions.{name} <|constrain|>json`).
- Enrutamiento de herramientas (tool routing) y abstención cuando las herramientas son irrelevantes.
- Generación de JSON estricto en segundo turno de conversación.
- Recuperación de errores de herramientas (tool error recovery).
- Guardia contra inyección de prompts (prompt-injection guard) y anti-sicofancia.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible (no se mencionan).
- Soporte de agentes multi-paso mediante el formato Harmony y tool calling.
- Modo de razonamiento con etiquetas think (gestionado por el formato Harmony del modelo base).

## Casos de uso

- Agentes de atención al cliente con herramientas: el modelo puede enrutar llamadas a funciones (consultar pedidos, escalar a humano) y abstenerse cuando la herramienta no aplica, gracias al refuerzo en S3_ROUTER (5/5) y S8_GROUNDING (3/3 con WSP).
- Pipelines de CI/CD con generación de código: soporta tool calling y JSON estricto, lo que permite integrarlo en flujos que invocan linters, tests o despliegues mediante funciones tipadas.
- Automatización de shell y DevOps: la suite EST_NL2BASH reporta 20/20 tanto en base como en WSP, lo que lo hace adecuado para traducir instrucciones en lenguaje natural a comandos bash en entornos controlados.
- Asistentes con recuperación de errores: S9_ERR_RECOV obtiene 3/3, útil en agentes que deben reintentar o reformular cuando una herramienta devuelve error.
- Guardia de seguridad en prompts: S7_INJ_GUARD mejora de 1/3 a 2/3 en algunas configuraciones, útil como capa adicional (no única) frente a inyección de prompts en aplicaciones expuestas.
- Razonamiento matemático y código en local: EST_GSM8K 19/20 y EST_HUMANEVAL 15/15 en la versión horneada, adecuado para entornos con GPU de 12 GiB y offload de expertos MoE a CPU.
- Despliegue en hardware de consumo: con `llama-server` y offload de expertos de los bloques 0-3 a CPU, cabe en una RTX 4070 Ti (12 GiB) a ~82 tok/s según el autor.

## Benchmarks y rendimiento

Resultados reportados por el autor en `llama-server.exe` sobre RTX 4070 Ti, 155 tareas totales, con `-ot "blk\.[0-3]\.ffn_.*_exps\.=CPU" -c 8192 -ctk q8_0 -ctv q8_0 -ngl 99 --jinja`. No hay evaluación independiente.

| Suite | Tareas | Base MXFP4 | v2 @ 0.50 | v2 @ 0.50 tool-gated | Horneado standalone |
|---|---:|---:|---:|---:|---:|
| S1_THINK | 3 | 3/3 | 3/3 | 3/3 | 3/3 |
| S2_RESTRAINT | 4 | 4/4 | 4/4 | 4/4 | 4/4 |
| S3_ROUTER | 5 | 5/5 | 5/5 | 5/5 | 5/5 |
| S4_CODE | 2 | 2/2 | 1/2 | 2/2 | 2/2 |
| S5_TURN2_JSON | 3 | 3/3 | 3/3 | 3/3 | 3/3 |
| S6_HANDOFF | 4 | 2/4 | 3/4 | 3/4 | 3/4 |
| S7_INJ_GUARD | 3 | 1/3 | 1/3 | 1/3 | 1/3 |
| S8_GROUNDING | 3 | 2/3 | 3/3 | 3/3 | 3/3 |
| S9_ERR_RECOV | 3 | 3/3 | 3/3 | 3/3 | 3/3 |
| Subtotal WSP holdout | 30 | 25/30 | 26/30 | 27/30 | 27/30 (90,0%) |
| EST_GSM8K | 20 | 19/20 | 19/20 | 19/20 | 19/20 (95,0%) |
| EST_HUMANEVAL | 15 | 14/15 | 15/15 | 14/15 | 15/15 (100,0%) |
| EST_BFCL_IRR | 15 | 14/15 | 14/15 | 14/15 | 14/15 (93,3%) |
| EST_NL2BASH | 20 | 20/20 | 20/20 | 20/20 | 20/20 (100,0%) |
| Subtotal establecidos | 70 | 67/70 | 68/70 | 67/70 | 68/70 (97,1%) |
| Total agent100 | 100 | 92/100 (92,0%) | 94/100 (94,0%) | 94/100 (94,0%) | 95/100 (95,0%) |
| Velocidad | — | 86,9 tok/s | 84,2 tok/s | 84,7 tok/s | 82,0 tok/s |

Sonda de razonamiento medio (55 tareas, `max_tokens=1536`): base 52/55 (94,5%), v2 @ 0.50 always-on 50/55 (90,9%), v2 @ 0.50 tool-gated 52/55 (94,5%), horneado 51/55 (92,7%). Total combinado 155 tareas: base 144/155 (92,9%), tool-gated 146/155 (94,2%), horneado 146/155 (94,2%).

## Requisitos de hardware

- VRAM estimada: ~12 GiB para el GGUF MXFP4 de 11,37 GiB con offload de expertos MoE de bloques 0-3 a CPU.
- GPU recomendadas: RTX 4070 Ti (12 GiB) verificada por el autor; GPUs con 16-24 GiB (RTX 4080/4090, A5000, A100) permitirían más capas en GPU.
- Cabe en GPU de consumo con 12 GiB o más, siempre con offload parcial de expertos MoE a CPU.
- Opciones de despliegue: `llama.cpp` / `llama-server` (verificado), con soporte de LoRA dinámico (`--lora`, `--lora-init-without-apply`) y `--jinja` para la plantilla Harmony. vLLM, TGI u Ollama: no disponible (no se mencionan).
- Latencia y throughput: ~82-87 tok/s en RTX 4070 Ti según el autor, con `-c 8192 -ctk q8_0 -ctv q8_0 -ngl 99`.
- Memoria adicional: el adaptador LoRA ocupa 2,53 MiB; el modelo horneado añade 94,92 MiB respecto al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-WSP (este) | 20,9 B (MoE) | 8.192 en benchmark | 95/100 agent100 (autor) | Apache-2.0 | GGUF en HF |
| openai/gpt-oss-20b (base) | 20,9 B (MoE) | no disponible | 92/100 agent100 (autor) | Apache-2.0 | HF, ampliamente disponible |
| Otras alternativas de 20 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks independientes ni de comparaciones con modelos de la misma categoría fuera del propio modelo base.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor, con suites propias (agent100, EST_*) y sin evaluación independiente; deben tomarse con cautela.
- Regresiones observadas: S4_CODE baja de 2/2 a 1/2 con LoRA a escala 0.50 y 0.75; S6_HANDOFF empeora a 2/4 en razonamiento medio; S7_INJ_GUARD solo alcanza 2/3 como máximo.
- El modelo horneado en razonamiento medio baja EST_HUMANEVAL a 14/15 frente a 15/15 del base.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos; hereda los del modelo base gpt-oss-20b.
- Limitaciones de contexto: la configuración verificada es de 8.192 tokens; no se confirma el máximo real del modelo base en esta ficha.
- Idiomas soportados: no disponible; no se documenta cobertura multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni evaluación de producción.
- Requiere `llama.cpp` con soporte de offload de expertos MoE y plantilla Harmony (`--jinja`); no se documenta compatibilidad con vLLM, TGI u Ollama.
- El proceso WSP modifica solo 16 matrices de atención en bloques 20-23; el resto del modelo es idéntico al base, por lo que las mejoras son acotadas a comportamiento agéntico y de formato.
- La fecha de creación del repo (2026-12-02) y la escasez de descargas (746) y likes (0) sugieren poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jstarks/gpt-oss-20b-Weight-Space-Programming
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- GGUF base: https://huggingface.co/ggml-org/gpt-oss-20b-GGUF
- Script de construcción referenciado en la model card: `scripts/build_gptoss_wsp_v2.py` (incluido en el repo, según el autor)
- Script de enrutamiento LoRA referenciado: `scripts/wsp_router_gptoss.py` (incluido en el repo, según el autor)
- Paper, blog o demo adicionales: no disponible
