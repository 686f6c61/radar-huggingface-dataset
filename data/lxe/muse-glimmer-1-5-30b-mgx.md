# lxe/Muse-Glimmer-1.5-30B-mgx

## Resumen
Muse-Glimmer-1.5-30B-mgx es un repositorio de checkpoints cuantizados en formato propietario `.mgx` del modelo de lenguaje Muse-Glimmer-1.5-30B, desarrollado originalmente por Meta (meta-models). El autor del repositorio, lxe, empaqueta los pesos oficiales QAD INT4 de Meta en un contenedor optimizado para su motor de inferencia `mgx`, escrito en Rust y CUDA, orientado a GPUs de consumo como la RTX 3090.

El pack incluye dos ficheros: el modelo objetivo (52 capas, W4A8 con esquema `FRAC_Q4_G256`) y un drafter especulativo DFlash-2 de 5 capas con bloque 16, que permite decodificacion especulativa con verificacion exacta de la distribucion (Zero Entropy Speculation). Con un contexto de 131.072 tokens, el conjunto completo ocupa unos 9,13 GB en GPU0 y 7,33 GB en GPU1, lo que hace viable servir un modelo de 30B en dos RTX 3090 con limite de 230 W y sin NVLink ni NCCL.

El modelo resulta relevante para desarrolladores que quieran desplegar un LLM de 30B en hardware de consumo con latencias medidas de 204 a 285 tok/s en decodificacion especulativa y prefill de 1.313 tok/s, manteniendo una paridad de logits de 0,0003 frente a la referencia PyTorch W4A8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas (modelo objetivo) + drafter especulativo DFlash-2 de 5 capas con bloque 16 |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | W4A8 (`FRAC_Q4_G256`), QAD INT4; el modelo base tambien tiene variantes W4A16 y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos upstream); el motor `mgx` es MIT |
| Formato de pesos | `.mgx` (contenedor mmap alineado a 64B con config y tokenizer embebidos) |

## Arquitectura y entrenamiento
El modelo base es un transformer de 52 capas con 30.000 millones de parametros. El repositorio no entrena un modelo nuevo, sino que repaqueta los checkpoints oficiales QAD INT4 de Meta en el formato `.mgx`, con pesos RMSNorm pre-desplazados y sin perdida de precision: la paridad de logits frente a la referencia PyTorch W4A8 es de 0,0003 (16,8838 frente a 16,8835) en las 52 capas.

La innovacion tecnica principal es el sistema de decodificacion especulativa DFlash-2 con `DFlashGroupedConv` y un `CandidateSelector` en BF16 sin perdida. El modo por defecto, Zero Entropy Speculation (`--spec-mode ze`), garantiza que la distribucion generada sea 100% identica a la del modelo objetivo a temperatura 1,0. Existe tambien un modo opcional `mze` (monotone verification). En la ruta de computo SM86 se usa MMA INT8 nativo (284 TOPS) y la instruccion `__dp4a`.

## Capacidades
- Generacion de texto autoregresiva con contexto de 131.072 tokens.
- Decodificacion especulativa exacta con el drafter DFlash-2 integrado (hasta 8,80 tok/step medidos en modo `ze`).
- Ejecucion de tareas de codigo: el autor reporta 4/4 tareas ejecutables (`planner_dp`, `repair_sse`, `frame_meter`, `ledger_csv`) resueltas con 202-228 tok/s en modo `ze` y 225-358,8 tok/s en modo `mze`.
- Edicion en vivo con `--burst-edit` (edicion incremental de codigo o artefactos durante la generacion).
- Servidor compatible con API de OpenAI y Anthropic, con WebUI embebida en `/`.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso
- Servicio de generacion de texto en hardware de consumo: el modelo cabe en dos RTX 3090 (9,13 GB + 7,33 GB) con contexto de 131.072 tokens, lo que permite ofrecer un LLM de 30B en estaciones de trabajo sin GPUs de datacenter.
- Generacion y edicion de codigo asistida: las tareas de codigo reportadas por el autor (planificacion DP, reparacion de SSE, medidores de frames, CSV contable) demuestran uso en pipelines de generacion de codigo ejecutable con edicion incremental (`--burst-edit`).
- Iteracion rapida sobre prompts largos: el prefill de 1.313 tok/s con `pp=512` y TP=2 permite procesar documentos extensos en menos de 0,4 s por bloque de 512 tokens.
- Despliegue con API compatible: el servidor `mgx serve` expone endpoints OpenAI y Anthropic, lo que facilita integrarlo en aplicaciones existentes sin reescribir clientes.
- Prototipado de decodificacion especulativa: el repositorio sirve como referencia reproducible (script `quant/pack_mgx.py`) para empaquetar checkpoints QAD INT4 y medir Zero Entropy Speculation en GPUs SM86.
- Investigacion sobre cuantizacion W4A8: las tablas de KL, Top-1 y perplejidad frente al profesor BF16 permiten evaluar el impacto de la cuantizacion en tareas multidisciplinares.
- Inferencia con limite de potencia: el perfil de 230 W por GPU y la ausencia de NVLink/NCCL lo hacen adecuado para entornos con restricciones termicas o electricas.

## Benchmarks y rendimiento

Calidad de cuantizacion frente al profesor BF16 (368 tokens multidominio):

| Checkpoint | Precision | KL(BF16 \|\| q) | Top-1 Match | Perplejidad (ΔPPL) | Ruta SM86 |
|---|---|---:|---:|---:|---|
| BF16 oficial | BF16 | 0,00000 | 100,00% | 3,3597 (ref) | No cabe en 2x3090 (56 GB) |
| Meta QAD INT4 (`mgx`) | W4A8 (`FRAC_Q4_G256`) | 0,08861 | 91,55% | 3,2675 (-0,0922) | MMA INT8 SM86 (284 TOPS) + `__dp4a` |
| Meta QAD INT4 | W4A16 (`FRAC_Q4_G256`) | 0,07247 | 92,37% | 3,3229 (-0,0367) | MMA FP16 (142 TFLOPS) |
| Meta QAD NVFP4 | E2M1 + E4M3 (bs=16) | 0,04046 | 94,55% | 3,4706 (+0,1109) | Solo dequant software en SM86 |

Rendimiento medido (2x RTX 3090, limite 230 W, `ctx=131072`):

| Metrica | Valor |
|---|---|
| VRAM (ctx=131072 + DFlash-2) | 9,13 GB GPU0 / 7,33 GB GPU1 |
| Prefill (`pp=512`, TP=2) | 389,9 ms (1.313 tok/s) |
| Decode denso `M=1` | 15,06 ms |
| Verify `M=16` | 25,49 ms |
| Throughput `--spec-mode ze` | 204,0 tok/s (Turn 1), 285,3 tok/s (Turn 2), 202-228 tok/s en 4 tareas de codigo |
| Throughput `--spec-mode mze` | 234,2 tok/s (Turn 1), 265,0 tok/s (Turn 2), 225-358,8 tok/s en 4 tareas de codigo |
| Tokens por paso | 6,17-8,80 (`ze`), 6,7-10,3 (`mze`) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 9,13 GB en GPU0 y 7,33 GB en GPU1 con contexto de 131.072 tokens y drafter DFlash-2; el repositorio completo ocupa 18,2 GB.
- GPU recomendadas: 2x RTX 3090 (arquitectura SM86, 24 GB cada una) con limite de 230 W, sin NVLink ni NCCL. El autor no documenta otras configuraciones.
- No cabe en una unica GPU de consumo: el modelo BF16 oficial ocupa 56 GB y la variante INT4 empaquetada requiere reparto TP=2.
- Opciones de despliegue: motor `mgx` (Rust + CUDA, `sm_86`), con servidor `mgx serve` que expone API OpenAI y Anthropic y WebUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill 389,9 ms (`pp=512`), decode denso 15,06 ms, verify 25,49 ms, throughput de 204 a 358,8 tok/s segun modo de especulacion y tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-mgx (este) | 30B | 131.072 | W4A8 `FRAC_Q4_G256` | Apache-2.0 | Hugging Face, motor `mgx` |
| Muse-Glimmer-1.5-30B (oficial BF16) | 30B | no disponible | BF16 | Apache-2.0 | Hugging Face, 56 GB |
| Muse-Glimmer-1.5-30B-INT4 (oficial) | 30B | no disponible | QAD INT4 | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-INT4-assistant | no disponible (drafter 5 capas) | no disponible | QAD INT4 | Apache-2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- El formato `.mgx` es propietario del motor `mgx`; no es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- El motor requiere compilacion especifica para SM86 (`CUDA_ARCHS=86`); no se documenta soporte para otras arquitecturas de GPU.
- La cuantizacion W4A8 reduce el Top-1 Match al 91,55% frente al BF16, con KL de 0,08861; la variante NVFP4 logra mejor KL (0,04046) pero no tiene ruta nativa en SM86.
- El modelo solo se ha validado en configuracion TP=2 sobre 2x RTX 3090 con limite de 230 W; el rendimiento en otras topologias no esta documentado.
- No se especifican idiomas soportados, sesgos conocidos ni riesgos de alucinacion en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- La licencia Apache-2.0 de los pesos upstream permite uso comercial, pero el motor `mgx` es MIT y su madurez en produccion no esta documentada.
- El modo `mze` es una verificacion monotona opcional que no garantiza la misma exactitud distribucional que `ze`.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/lxe/Muse-Glimmer-1.5-30B-mgx
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint INT4 oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Motor `mgx`: https://github.com/lxe/mgx
- Script de empaquetado: https://github.com/lxe/mgx/blob/main/quant/pack_mgx.py
