# abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw

## Resumen

NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw es un drafter de decodificacion especulativa del tipo DFlash2, publicado por abliter8-ai como derivado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. No es un modelo de generacion autonomo: es un modelo auxiliar de 5 capas y 921,7 M de parametros (81 tensores, 1,84 GB en BF16) que propone bloques de tokens candidatos que el modelo objetivo verifica de forma 100 % sin perdida.

Su relevancia practica radica en que acelera la inferencia del modelo objetivo sin alterar la distribucion de salida: la verificacion greedy y el rechazo especulativo son exactos bajo la configuracion de muestreo recomendada del modelo objetivo (temperature=1.0, top_p=1.0, min_p=0.005). Soporta tanto cadena lineal DFlash2 como Tree-DFlash2, una expansion de arbol best-first con un CandidateSelector entrenado que no requiere pasadas adicionales.

La variante EXL3-8bpw esta cuantizada a 8 bits con el formato EXL3, lo que reduce el peso del drafter respecto a los 1,84 GB del checkpoint BF16 original. El repositorio ocupa 1,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (transformer de 5 capas con atencion hibrida deslizante/completa y conv) |
| Parametros totales | 921.720.064 (921,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante de 4096 en 4 capas; 1 capa de atencion completa (contexto maximo no disponible) |
| Tipos de cuantizacion | EXL3 a 8 bpw (esta variante); BF16 en el checkpoint original |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors (81 tensores en el checkpoint BF16) |

Parametros arquitectonicos adicionales del checkpoint: hidden_size 3072, intermediate_size 12288 (MLP con SiLU gated), 24 cabezas de atencion, 8 cabezas KV, head_dim 128, block_size 16, mask_token_id 999, conv_kernel_size 4, conv_group_size 16, selector_rank 256, selector_top_k 32, target_layer_ids [0, 10, 19, 29, 39] con tap_mode "block_readout", vocab_size y draft_vocab_size de 262144 (reutiliza los pesos lm_head del objetivo, sin atar).

## Arquitectura y entrenamiento

El modelo es un drafter de difusion de bloques DFlash2 de 5 capas en BF16. Cuatro de sus capas usan atencion de ventana deslizante de 4096 sin RoPE (no_rope_layers: [4]) y una capa usa atencion completa. Incluye una capa convolucional con kernel 4 y grupo 16, y un modulo CandidateSelector de puntuacion bilineal de bajo rango (rank 256, top_k 32) que permite la expansion de arbol Tree-DFlash2 sin pasadas extra. El drafter lee las activaciones del modelo objetivo en las capas 0, 10, 19, 29 y 39 mediante readout exacto post-bloque.

El entrenamiento fue on-policy sobre 84.987 conversaciones BOS=1 (46,28 M de tokens unicos, de los cuales 35,98 M fueron generados directamente por NemoChonk-Nano-95B-A7B-Preview, con un 60 % greedy y un 40 % con temperature=1.0 y min_p=0.005). La mezcla estratificada fue: ficcion creativa 29,2 %, ensayos y explicaciones tecnicas 28,5 %, razonamiento/thinking 24,4 %, codigo 13,5 % y tool calling 4,4 %. La programacion cubrio 250,08 M de tokens vistos en 28.712 pasos, con LR coseno de 6e-4 a 3e-5, destilacion KL y regularizacion de norma residual (rMax = 3111), junto con entrenamiento pairwise conjunto del CandidateSelector.

En validacion estratificada retenida (160 conversaciones) se obtuvo val_kl0 = 0,979 nats, precisiones por slot s0..s4 de 68,2 % / 50,2 % / 39,8 % / 32,8 % / 27,6 %, y una aceptacion media de 3,31 tokens por ronda (pico de 3,34; prosa creativa 2,36, ensayos 2,38, thinking 3,46, codigo 4,14, tool calling 4,47).

## Capacidades

- Decodificacion especulativa de bloques con verificacion 100 % sin perdida (greedy exacto y rechazo especulativo exacto bajo temperature=1.0, top_p=1.0, min_p=0.005).
- DFlash2 en cadena lineal y Tree-DFlash2 (expansion de arbol best-first con CandidateSelector entrenado, sin pasadas extra).
- Reutilizacion del vocabulario del modelo objetivo (262.144 tokens) mediante lm_head no atado.
- Aceptacion especialmente alta en tool calling y codigo (4,47 y 4,14 tokens/ronda en validacion interna).
- No genera texto de forma autonoma: requiere siempre el modelo objetivo NemoChonk-Nano-95B-A7B-Preview.
- Capacidades multilingues: no disponible.
- Vision, audio y modo thinking propio: no disponibles (el drafter solo acelera; el comportamiento de thinking depende del modelo objetivo).

## Casos de uso

- Servicio de inferencia de alto rendimiento con el modelo objetivo: desplegar el drafter junto a NemoChonk-Nano-95B-A7B-Preview en TensorFold (`tensorfold-native serve --drafter`) para elevar el throughput de 98,5 a 150,2 tok/s de media en el conjunto de 11 prompts medido por el autor, con verificacion sin perdida.
- Generacion estocastica de prosa: con temperature=1.0 y min_p=0.005 el drafter alcanza 343,4 tok/s frente a 98,8 tok/s sin borradores (aceptacion de 7,00 tokens/ronda), adecuado para chatbots de cara al publico donde la latencia percibida es critica.
- Pipelines de tool calling y agentes: en la carga paralela de tool calling se midieron 322,7 tok/s (6,75 tokens/ronda de aceptacion), lo que reduce la latencia de llamadas encadenadas a funciones en agentes multi-paso.
- Generacion de codigo en produccion: en Python y SQL se midieron 173,7 y 168,4 tok/s respectivamente (aceptacion 3,00 y 2,87 tokens/ronda), util para asistentes de codigo integrados en IDE o CI/CD que necesitan respuestas rapidas sobre el modelo objetivo.
- Razonamiento y matematicas: en la carga de thinking (math_combo) se alcanzaron 148,3-154,9 tok/s con aceptacion de 2,45-2,58 tokens/ronda, apropiado para tareas de razonamiento largo donde cada token adicional penaliza la latencia.
- Despliegue en Apple Silicon: el autor reporta mediciones con TensorFold Metal 4.1 (LBF11 bit-exacto, MXFP4 nativo y Tree-DFlash2) en un M5 Ultra, lo que permite servir el modelo objetivo en estaciones de trabajo Mac con aceleracion por GPU integrada.
- Evaluacion comparativa de estrategias de decodificacion: el drafter permite medir el impacto de Tree-DFlash2 frente a MTP adaptativo y decodificacion plana sobre el mismo modelo objetivo, con resultados reproducibles por dominio.

## Benchmarks y rendimiento

Longitud de aceptacion en evaluacion dual-mode de 18 prompts no vistos, 128 tokens, block_size=16:

| Dominio | Greedy (T=0) | Muestreo Mistral 5 (T=1.0, min_p=0.005) |
|---|---:|---:|
| Prosa directa (3 prompts) | 1,99 tok/rd | 1,91 tok/rd |
| Prosa dificil no vista (6 prompts) | 2,07 tok/rd | 1,86 tok/rd |
| Thinking / razonamiento (3 prompts) | 2,63 tok/rd | 2,46 tok/rd |
| Codigo (3 prompts: Python, Rust, SQL) | 2,98 tok/rd | 2,66 tok/rd |
| Tool calling (3 prompts) | 3,66 tok/rd | 3,74 tok/rd |
| Media global (18 prompts) | 2,57 tok/rd | 2,42 tok/rd |

Velocidad extremo a extremo en Apple M5 Ultra (TensorFold Metal 4.1, LBF11 bit-exacto + MXFP4 nativo + Tree-DFlash2, servido por HTTP compatible con OpenAI, borrador de 2,75 ms por pasada y arbol 8x4):

| Carga | Sin borradores | Tree-MTP adaptativo | Tree-DFlash2 (8x4) | Aceptacion (tok/rd) |
|---|---:|---:|---:|---:|
| Prosa greedy no vista (media 5 prompts) | 100,7 tok/s | 123,1 tok/s | 140,6 tok/s (hasta 166,5) | 2,23 |
| Prosa estocastica (T=1.0, min_p=0.005) | 98,8 tok/s | 224,9 tok/s | 343,4 tok/s | 7,00 |
| Thinking (math_combo) | 100,8 tok/s | 145,5 tok/s | 148,3-154,9 tok/s | 2,45-2,58 |
| Codigo Python (python_lru) | 99,1 tok/s | 167,4 tok/s | 173,7 tok/s | 3,00 |
| SQL (sql_window) | 96,1 tok/s | 137,3 tok/s | 168,4 tok/s | 2,87 |
| Tool calling paralelo (weather_flights) | 82,3 tok/s | 206,7 tok/s | 322,7 tok/s (322,0 en cache) | 6,75 |
| Media global (11 prompts) | 98,5 tok/s | 130,9 tok/s | 150,2 tok/s | 2,46 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son mediciones de aceptacion y velocidad del drafter, no de calidad del modelo objetivo.

## Requisitos de hardware

- VRAM estimada para el drafter: 1,84 GB en BF16 (checkpoint original); la variante EXL3 a 8 bpw ocupa aproximadamente 1,1 GB segun el tamano del repositorio. A esto hay que sumar la memoria del modelo objetivo NemoChonk-Nano-95B-A7B-Preview, que no se detalla en la informacion disponible.
- GPU recomendadas: no disponible de forma explicita; el autor reporta mediciones en Apple M5 Ultra con TensorFold Metal 4.1. Los tags incluyen apple-silicon, cuda y vulkan, lo que indica soporte previsto en esas tres plataformas.
- GPU de consumo: el drafter por si solo cabe en cualquier GPU consumer con mas de 2 GB de VRAM, pero el requisito real lo marca el modelo objetivo, cuyos requisitos no se especifican.
- Opciones de despliegue: TensorFold (`tensorfold-native serve` con `--drafter`, `--context 262144`, `--prompt-cache-gib 16`, puerto 18655). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: borrador de 2,75 ms por pasada con shortlist BF16 de 64K; throughput de 150,2 tok/s de media en el conjunto de 11 prompts en M5 Ultra, con picos de 343,4 tok/s en prosa estocastica.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La comparativa interna del autor se limita a tres estrategias de decodificacion sobre el mismo modelo objetivo (sin borradores, Tree-MTP adaptativo y Tree-DFlash2), cuyas cifras figuran en la seccion de benchmarks.

| Estrategia | Throughput medio (11 prompts) | Aceptacion media |
|---|---:|---:|
| Sin borradores (`--no-drafts`) | 98,5 tok/s | no aplica |
| Tree-MTP adaptativo | 130,9 tok/s | no disponible |
| Tree-DFlash2 (8x4) | 150,2 tok/s | 2,46 tok/rd |

## Limitaciones y advertencias

- El modelo no es autonomo: solo funciona como drafter del modelo objetivo mistralai/NemoChonk-Nano-95B-A7B-Preview. No puede generar texto por si solo ni sustituir al modelo base.
- La garantia de verificacion 100 % sin perdida depende de usar la configuracion de muestreo recomendada (temperature=1.0, top_p=1.0, min_p=0.005) o greedy exacto; otros esquemas de muestreo pueden degradar la tasa de aceptacion.
- La aceptacion cae en prosa creativa y ensayos (2,36 y 2,38 tokens/ronda en validacion interna; 1,86-2,07 en prompts no vistos), por lo que la aceleracion es menor en dominios narrativos que en codigo o tool calling.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y no es una licencia permisiva estandar; es necesario revisar LICENSE.md antes de cualquier uso comercial o redistribucion.
- El modelo es un derivado entrenado sobre salidas del modelo objetivo, por lo que hereda las limitaciones, sesgos y riesgos de alucinacion del modelo base.
- No hay informacion sobre idiomas soportados ni sobre el comportamiento multilingue del drafter.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card esta truncada en la seccion de licencia y atribucion; se trata de un artefacto reciente y poco validado por la comunidad.
- El alcance del recuento de parametros no esta verificado por la plataforma; el tamano del repo (1,1 GB) corresponde a la variante cuantizada EXL3 y no debe usarse para inferir el tamano del modelo objetivo.
- Los benchmarks publicados miden velocidad y aceptacion, no calidad de generacion; no hay datos de MMLU, HumanEval ni GSM8K para este drafter.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Modelo objetivo: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw/blob/main/LICENSE.md
- Checksums SHA-256 de model.safetensors: 7c0a4ac72bc969c3dcef2f78ad68e23997580f71423c361c5f7cb50af8c071e1
- Checksums SHA-256 de config.json: 2e7da728c699d63ec70df78eb96647f78b66127209450f143bbd6351e3669045
