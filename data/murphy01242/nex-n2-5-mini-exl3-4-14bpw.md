# murphy01242/Nex-N2.5-mini-EXL3-4.14bpw

## Resumen

Nex-N2.5-mini-EXL3-4.14bpw es una cuantizacion comunitaria en formato EXL3 (ExLlamaV3) del modelo multimodal nex-agi/Nex-N2.5-mini, un MoE agentico de tipo Qwen3_5MoeForConditionalGeneration. La cuantizacion la publica el usuario murphy01242 y aplica una estrategia de precision mixta con proteccion de capas de frontera, pensada para preservar la precision en JSON estructurado, tool calling y grounding visual. El objetivo declarado es conseguir latencias de primer token (TTFT) por debajo de 105 ms y bucles de accion JSON de baja latencia en una sola GPU de 24 GB.

El modelo base es un MoE multimodal con vision (pipeline image-text-to-text) y capacidades agenticas, orientado a tool calling y razonamiento multi-paso. La cuantizacion ocupa 19,1 GiB de VRAM en contexto de 16K, con un tiempo de carga de aproximadamente 10,6 segundos, lo que la hace apta para despliegue local en hardware consumer de gama alta o en estaciones como DGX Spark / GB10.

La relevancia actual reside en que ofrece un equilibrio poco habitual entre tamano (9.783 millones de parametros en safetensors), capacidades multimodales y latencia muy baja, con licencia Apache-2.0 heredada del modelo base, lo que facilita su uso comercial y su integracion en pipelines de agentes con requisitos de latencia estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (Qwen3_5MoeForConditionalGeneration), con GatedDeltaNet linear_attn, self_attn completo y shared experts |
| Parametros totales | 9.783.460.864 (9,78 mil millones, segun safetensors) |
| Parametros activos | no disponible (el modelo base se describe como 35B-A3B, pero el dato de activos no se confirma en la informacion de esta ficha) |
| Longitud de contexto | 16K recomendado en la configuracion de ejemplo (max_num_tokens=16384); contexto maximo nativo no disponible |
| Tipos de cuantizacion | EXL3 con precision mixta: 8 bpw en capas frontera (0, 1, 38, 39) para linear/self attention y shared experts; 5 bpw en routed experts frontera; 6 bpw en interior (GatedDeltaNet, self_attn, shared experts); 4 bpw en routed experts interiores; lm_head y vision encoder a 6 bpw; embeddings, norms y routers en BF16 nativo. Media: 4,14 bpw |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (ExLlamaV3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con un diseno hibrido que combina capas de atencion lineal GatedDeltaNet con capas de atencion completa (self_attn) y expertos compartidos (shared experts) junto con expertos enrutados (routed experts). Esta estructura es la habitual en la familia Qwen3.5 MoE y busca reducir el coste computacional manteniendo capacidad de razonamiento. El modelo incluye un encoder de vision que permite entrada image-text-to-text.

La cuantizacion EXL3 aplica trellis mul1 con out_scales automaticos y una estrategia de proteccion de capas de frontera: las capas iniciales y finales (0, 1, 38, 39) se mantienen a mayor precision (8 bpw en atencion y shared experts, 5 bpw en routed experts), mientras que el tronco interior baja a 6 bpw en atencion y shared experts y 4 bpw en routed experts. Los embeddings, normas y routers se conservan en BF16 nativo, y el lm_head y el encoder de vision se mantienen a 6 bpw. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso en ingles y chino.
- Generacion de codigo, con pruebas especificas en Python y scripting Lua.
- Tool calling y function calling, con latencias medidas en pruebas de dispatch de herramientas.
- Bucles de accion JSON estructurados, optimizados por la cuantizacion para preservar la precision del formato.
- Capacidades agenticas de horizonte corto (single-turn JSON / tool dispatch).
- Vision y grounding visual mediante pipeline image-text-to-text.
- Capacidades multilingues limitadas a en y zh segun la model card.
- Compatibilidad con decodificacion especulativa mediante un drafter companero (Nex-N2.5-mini-DSpark-EXL3-4bpw), que acelera la decodificacion hasta 1,56x en media y 2,62x en bucles JSON estructurados.
- Planificacion en chino (prueba especifica de Chinese Planning).

## Casos de uso

- Agentes de automatizacion local con bucles de accion JSON: el modelo mantiene TTFT de 79-105 ms y decodifica a 54,8 tok/s en bucles JSON estructurados, lo que permite ciclos percepcion-accion casi en tiempo real en una sola GPU de 24 GB.
- Tool calling en asistentes de escritorio o IDE: con 64,9 tok/s en pruebas de tool calling y soporte de function calling, puede gestionar la seleccion y ejecucion de herramientas en flujos interactivos.
- Generacion de codigo en pipelines de CI/CD: la prueba de Python Code Generation a 63,1 tok/s (85,1 tok/s con drafter) lo hace viable para autocompletado y generacion de scripts en entornos de desarrollo.
- Automatizacion de scripting (Lua): util para entornos de juego o sistemas embebidos que generan comandos Lua, con 64,1 tok/s medidos.
- Grounding visual y descripcion de imagenes: el encoder de vision a 6 bpw permite tareas image-text-to-text como inspeccion visual, extraccion de informacion de capturas o asistencia en entornos graficos.
- Planificacion bilingue en chino e ingles: adecuado para agentes que operan en mercados o equipos con ambos idiomas, con pruebas especificas de planificacion en chino a 63,0 tok/s.
- Despliegue en estaciones DGX Spark / GB10: el footprint de 19,1 GiB y la carga en 10,6 s permiten ejecutar el modelo de forma persistente en hardware de borde con requisitos de latencia estrictos.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de latencia y throughput realizadas por el autor de la cuantizacion en una unica NVIDIA GB10 con contexto de 16K, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks academicos en la informacion disponible.

| Metrica | Sin drafter | Con drafter (DSpark-EXL3-4bpw) |
|---|---:|---:|
| TTFT en caliente | 79,0-105,3 ms | 114,7-135,1 ms |
| Media de decodificacion (5 tareas) | 62,8 tok/s (15,9 ms/tok) | 97,8 tok/s (10,2 ms/tok, 1,56x) |
| Bucle JSON estructurado | 54,8 tok/s (18,2 ms/tok) | 143,8 tok/s (6,95 ms/tok, 2,62x) |
| Tool calling | 64,9 tok/s (15,4 ms/tok) | 133,6 tok/s (7,49 ms/tok, 2,06x) |
| Scripting Lua | 64,1 tok/s (15,6 ms/tok) | 91,8 tok/s (10,9 ms/tok, 1,43x) |
| Generacion de codigo Python | 63,1 tok/s (15,8 ms/tok) | 85,1 tok/s (11,8 ms/tok, 1,35x) |
| Planificacion en chino | 63,0 tok/s (15,9 ms/tok) | 82,6 tok/s (12,1 ms/tok, 1,31x) |
| VRAM / tiempo de carga | 19,1 GiB (19.583 MB) / 10,6 s | ~19,5 GiB (+368 MiB) |

| Prueba de accion corta (sin drafter) | Tokens de salida | TTFT (ms) | Latencia extremo a extremo |
|---|---:|---:|---:|
| JSON corto (serve_soup) | 6 | 79,0 | 158,9 ms |
| JSON bilingue + comando Lua | 29 | 97,3 | 488,6 ms (59,4 tok/s) |
| JSON multilinea + script Lua | 67 | 94,8 | 983,3 ms (68,1 tok/s) |

## Requisitos de hardware

- VRAM estimada: 19,1 GiB en contexto de 16K con batch 1; aproximadamente 19,5 GiB si se anade el drafter (+368 MiB).
- GPU recomendadas: NVIDIA GB10 (hardware de referencia de las mediciones), DGX Spark; cualquier GPU con 24 GB o mas de VRAM (RTX 4090, RTX 3090, A5000, L4 24GB, A100, H100).
- Cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) segun el footprint medido; en GPUs de 16 GB no cabria a esta cuantizacion.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del formato EXL3); no hay indicacion de soporte GGUF, llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput: TTFT de 79,0-105,3 ms en caliente; decodificacion de 62,8 tok/s de media sin drafter y 97,8 tok/s con drafter; bucles JSON de hasta 143,8 tok/s con drafter. Tiempo de carga de 10,6 s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks academicos del modelo base ni de alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Nex-N2.5-mini-EXL3-4.14bpw (esta ficha) | 9,78B (safetensors) | 16K recomendado | Apache-2.0 | EXL3 / ExLlamaV3 |
| nex-agi/Nex-N2.5-mini (base) | no disponible en esta ficha | no disponible | Apache-2.0 | safetensors (original) |
| Nex-N2.5-mini-DSpark-EXL3-4bpw (drafter) | no disponible | no disponible | Apache-2.0 | EXL3 / ExLlamaV3 |

No se dispone de datos de rendimiento comparables con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion es una publicacion comunitaria independiente; no esta validada oficialmente por nex-agi.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La cuantizacion a 4 bpw en routed experts puede degradar tareas de razonamiento profundo o generacion creativa larga; las mediciones del autor se centran en latencia y tareas cortas de accion, no en calidad de respuesta extensa.
- No hay benchmarks academicos publicados (MMLU, HumanEval, GSM8K) para esta cuantizacion ni para el modelo base en la informacion disponible, por lo que no se puede verificar la perdida de calidad frente al original.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas de tool calling y JSON estructurado conviene validar el esquema de salida en produccion.
- El contexto recomendado en la configuracion de ejemplo es 16K; superarlo puede aumentar el consumo de VRAM por encima de los 19,1 GiB medidos.
- Dependencia exclusiva de ExLlamaV3: no hay soporte documentado para llama.cpp, Ollama, vLLM o TGI, lo que limita las opciones de despliegue.
- Las cifras de latencia y throughput proceden de una unica GPU (NVIDIA GB10) y de pruebas del autor; no son extrapolables directamente a otro hardware.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base nex-agi/Nex-N2.5-mini por si anaden restricciones adicionales.

## Enlaces

- Cuantizacion en Hugging Face: https://huggingface.co/murphy01242/Nex-N2.5-mini-EXL3-4.14bpw
- Modelo base: https://huggingface.co/nex-agi/Nex-N2.5-mini
- Drafter companero: https://huggingface.co/murphy01242/Nex-N2.5-mini-DSpark-EXL3-4bpw
