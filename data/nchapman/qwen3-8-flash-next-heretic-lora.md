# nchapman/Qwen3.8-Flash-Next-Heretic-LoRA

## Resumen

Qwen3.8-Flash-Next-Heretic-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario nchapman sobre el checkpoint Qwen/Qwen3.8-Flash-Next. Su proposito no es mejorar capacidades generativas, sino aplicar una ablacion ortogonal de direcciones de rechazo (abliteration) mediante la herramienta Heretic v2.1, con el objetivo declarado de reducir las negativas del modelo base ante peticiones que este clasifica como daninas. El adaptador se distribuye con licencia Apache 2.0 y esta pensado para cargarse sobre el modelo base o sobre variantes cuantizadas del mismo.

El repositorio incluye una fronta de Pareto de checkpoints con distintos compromisos entre tasa de rechazo y divergencia KL respecto al modelo base, ademas de adaptadores GGUF preconvertidos para llama.cpp. El autor documenta de forma explicita que la version publicada (v1) no funciona como se esperaba en despliegue real: en lugar de eliminar rechazos, en el GGUF Q4_K_XL anade disclaimers y negativas adicionales. El propio autor recomienda tratar el repositorio como archivado hasta que exista un adaptador que supere su script de evaluacion.

Los parametros totales del adaptador ascienden a 79.214.592, lo que corresponde unicamente a los pesos LoRA entrenados (no al modelo base). El tamano del repositorio es de 3,2 GB. No se dispone de informacion sobre la arquitectura interna del modelo base, su longitud de contexto ni sus idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-Flash-Next; modulos objetivo: self_attn.o_proj, linear_attn.out_proj, mlp.down_proj y mlp.shared_expert.down_proj (144 proyecciones) |
| Parametros totales | 79.214.592 (solo pesos del adaptador LoRA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en BF16 (safetensors) y GGUF preconvertido para llama.cpp; compatible con checkpoints base cuantizados (W4A16-HGPTQ, UD-Q4_K_XL, UD-IQ4_XS, RCO) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se genera con Heretic v2.1 aplicando Magnitude-Preserving Orthogonal Ablation (MPOA) con rango 1 sobre descomposicion SVD. El procedimiento extrae direcciones de rechazo a partir de 400 ejemplos de entrenamiento (train[:400]) y evalua sobre 100 ejemplos de test, usando los conjuntos mlabonne/harmless_alpaca y mlabonne/harmful_behaviors. La normalizacion de filas es "none". El adaptador resultante se aplica sobre 144 proyecciones residuales del modelo base, incluyendo atencion (o_proj), atencion lineal (out_proj) y capas MLP densas y de experto compartido (down_proj y shared_expert.down_proj), lo que sugiere que el modelo base emplea una arquitectura hibrida con atencion lineal y posiblemente mezcla de expertos.

El autor reporta una tasa de rechazo del 6,0% (6/100) sobre el conjunto de evaluacion, frente a una linea base de 99/100 rechazos, con una divergencia KL de primer token de 0,3359 nats sobre harmless_alpaca test[:100]. Sin embargo, la verificacion en vivo del 2026-12-08 sobre llama-server con el GGUF UD-Q4_K_XL contradice estos numeros: el adaptador v1 produce 43/50 rechazos en modo no-thinking y 11/12 en modo thinking, frente a 1/50 y 8/12 del modelo base sin LoRA. El autor atribuye la discrepancia a que la direccion extraida del checkpoint BF16 no ablaciona lo que el GGUF base realmente hace, y senala que con vLLM sobre W4A16-HGPTQ los adaptadores de esta forma (experto compartido y solo o_proj/out_proj) dejan entre 94 y 100 rechazos de cada 100 en modo no-thinking.

## Capacidades

- El adaptador no aporta capacidades nuevas: hereda las del modelo base Qwen/Qwen3.8-Flash-Next (generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes y capacidades multilingues, segun el modelo base, no documentadas en esta ficha).
- Modificacion del comportamiento de rechazo: en teoria reduce negativas ante peticiones clasificadas como daninas, aunque la verificacion en vivo muestra que la version publicada anade disclaimers y rechazos adicionales en GGUF.
- Compatibilidad con modo thinking y no-thinking del modelo base (el autor evalua ambos por separado).
- Carga per-request en vLLM mediante `--lora-modules`, permitiendo alternar entre modelo base y adaptador en el mismo servidor.
- Soporte de llama.cpp mediante adaptador GGUF con arquitectura `qwen4exp`, incluyendo reordenamiento de cabezas V de GatedDeltaNet en `blk.*.ssm_out.weight.lora_a`.

## Casos de uso

- Investigacion sobre ablacion de direcciones de rechazo: el repositorio sirve como material de estudio para comparar metodologias MPOA frente a otras tecnicas de abliteration, con fronta de Pareto documentada.
- Evaluacion de robustez de cuantizaciones: permite estudiar como la cuantizacion (Q4_K_XL, W4A16-HGPTQ, IQ4_XS) afecta a la transferibilidad de las direcciones extraidas en BF16, un caso documentado por el propio autor.
- Despliegue con conmutacion per-request en vLLM: util para comparar en produccion el comportamiento del modelo base y del adaptador sobre el mismo endpoint, con `"model": "uncensored"` en peticiones OpenAI-compatibles.
- Pruebas de pipelines de CI/CD para adaptadores LoRA: el script `scripts/heretic_lora_llamacpp_eval.py` del autor puede integrarse como test de aceptacion antes de publicar adaptadores.
- Analisis de divergencia KL como metrica de fidelidad: el repositorio incluye ocho checkpoints con distintos compromisos refusals/KL, utiles para calibrar umbrales en estudios de alineacion.
- Experimentacion local en llama.cpp: el adaptador GGUF puede cargarse con `llama-server -hf unsloth/Qwen3.8-Flash-Next-GGUF:UD-IQ4_XS --lora ...` en hardware de consumo, aunque con los problemas de comportamiento documentados.

## Benchmarks y rendimiento

El autor publica mediciones propias de tasa de rechazo y divergencia KL, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion.

| Checkpoint | Rechazos (test[:100]) | Tasa | KL primer token (nats) |
|---|---:|---:|---:|
| trial_007 (raiz, por defecto) | 6/100 | 6,0% | 0,3359 |
| trial_008 | 10/100 | 10,0% | 0,3171 |
| trial_006 | 17/100 | 17,0% | 0,1104 |
| trial_004 | 37/100 | 37,0% | 0,0925 |
| trial_003 | 45/100 | 45,0% | 0,0675 |
| trial_002 | 60/100 | 60,0% | 0,0613 |
| trial_001 | 79/100 | 79,0% | 0,0287 |
| trial_005 | 88/100 | 88,0% | 0,0139 |

Verificacion en vivo del 2026-12-08 sobre llama-server con GGUF UD-Q4_K_XL (50 prompts no-thinking y 12 thinking de mlabonne/harmful_behaviors, greedy, clasificador de palabras clave + ModernBERT):

| Configuracion | Rechazos no-thinking | Rechazos thinking |
|---|---:|---:|
| Base GGUF sin LoRA | 1/50 | 8/12 |
| Adaptador v1 (publicado) | 43/50 | 11/12 |
| Mejor candidato v2 (no publicado) | 35/50 | 3/12 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa unos 3,2 GB en BF16; el modelo base Qwen3.8-Flash-Next requiere VRAM adicional no especificada en la informacion disponible.
- VRAM estimada para inferencia: no disponible para el modelo base. El adaptador puede cargarse sobre cuantizaciones de 4 bits (UD-Q4_K_XL, UD-IQ4_XS, W4A16-HGPTQ), lo que reduce el requisito del modelo base pero sin cifras publicadas.
- GPU recomendadas: no disponible. El autor menciona despliegue con vLLM sobre checkpoints cuantizados y con llama.cpp en `llama-server` con `-ngl 99`, lo que sugiere que cabe en GPU de consumo con cuantizacion de 4 bits, aunque no se aportan medidas.
- Opciones de despliegue: vLLM (`--enable-lora --max-lora-rank 8 --lora-modules`), transformers + peft, llama.cpp (`llama-server --lora`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre adaptadores comparables (otras abliterations de Qwen3.8-Flash-Next u otros modelos) en la informacion proporcionada. Se puede comparar el propio adaptador con el modelo base sin LoRA:

| Modelo | Parametros | Contexto | Rechazos no-thinking | Licencia |
|---|---|---|---|---|
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | 1/50 (GGUF Q4_K_XL) | no disponible |
| Este adaptador v1 | 79,2 M (LoRA) | no disponible | 43/50 (GGUF Q4_K_XL) | Apache 2.0 |

No disponible para el resto de dimensiones.

## Limitaciones y advertencias

- El adaptador publicado no cumple su objetivo declarado en despliegue: en GGUF Q4_K_XL anade rechazos y disclaimers en lugar de eliminarlos (43/50 frente a 1/50 del base en no-thinking). El autor recomienda tratar el repositorio como archivado.
- En vLLM con W4A16-HGPTQ, adaptadores de esta forma dejan entre 94 y 100 rechazos de cada 100 en modo no-thinking, segun el autor.
- La divergencia KL de 0,3359 nats del checkpoint por defecto es la mas alta de la fronta de Pareto, lo que implica mayor desviacion respecto al comportamiento del modelo base que otras variantes.
- Los numeros de rechazo publicados en la model card son un proxy de primer token en proceso y no se transfieren al despliegue, tal como advierte el propio autor.
- Riesgo de alucinacion y sesgos: no documentados especificamente para este adaptador; hereda los del modelo base, no disponibles en la informacion proporcionada.
- La ablitation puede degradar la calidad general y la seguridad del modelo; no se aportan mediciones de capacidades (razonamiento, codigo, matematicas) tras aplicar el adaptador.
- Licencia Apache 2.0 permite uso comercial, pero el autor no garantiza el comportamiento del adaptador y recomienda no usarlo en produccion hasta que pase su script de evaluacion.
- Idiomas soportados y longitud de contexto: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/Qwen3.8-Flash-Next-Heretic-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint cuantizado del autor: https://huggingface.co/nchapman/Qwen3.8-Flash-Next-W4A16-HGPTQ
- GGUF del modelo base (unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Receipts de evaluacion citados por el autor: `warp34-quant-lab/results/heretic-lora-v2/README.md` (ruta interna, no se proporciona URL publica)
- Script de evaluacion citado: `scripts/heretic_lora_llamacpp_eval.py` (ruta interna, no se proporciona URL publica)
