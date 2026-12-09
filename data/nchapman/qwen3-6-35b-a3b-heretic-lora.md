# nchapman/Qwen3.6-35B-A3B-Heretic-LoRA

## Resumen

Qwen3.6-35B-A3B-Heretic-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario nchapman sobre el modelo base Qwen/Qwen3.6-35B-A3B. No se trata de un modelo completo, sino de un adapter de bajo rango (r=4) entrenado mediante una tecnica de "abliteration" proyectada (Heretic v2.1) cuyo objetivo es eliminar el comportamiento de rechazo (refusal) del modelo base, tanto en modo de razonamiento como sin el. El resultado es un modelo "uncensored" que responde a peticiones que el modelo original rechazaria.

La relevancia tecnica del artefacto esta en su enfoque dual-mode: a diferencia de la version v1, que solo ablacionaba la direccion de rechazo en modo no-thinking, la v2 extrae un subespacio ortonormal de rango 2 {v_nothink, v_think} que cubre ambos modos de la plantilla de chat. El autor reporta reducciones medibles de rechazo (de 99/100 a 14/100 en modo no-thinking y de 24/24 a 7/24 en thinking) con una divergencia KL de 0,2840 nats sobre un conjunto de evaluacion de harmless_alpaca.

El adaptador se distribuye tanto como LoRA GGUF para llama.cpp como en formato PEFT (safetensors) para transformers + peft, con un peso de repositorio de 2,9 GB y 82.343.936 parametros en el adapter. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.6-35B-A3B; adapter de bajo rango r=4 con normalizacion de filas "full" |
| Parametros totales | 82.343.936 (solo el adapter; el modelo base Qwen3.6-35B-A3B es de 35B con 3B activos, segun su nomenclatura) |
| Parametros activos | no disponible (dato del adapter; el base es MoE con ~3B activos por nombre) |
| Longitud de contexto | no disponible (no especificada en la informacion proporcionada para el adapter; depende del modelo base) |
| Tipos de cuantizacion | El adapter se ofrece como LoRA GGUF compatible con cuantizaciones Q4_K_M, UD-Q4_K_XL y Q8_0 del modelo base; tambien en BF16 PEFT |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.6-35B-A3B, un modelo de arquitectura transformer con mezcla de expertos (MoE) segun la nomenclatura A3B (aproximadamente 3B parametros activos). El LoRA tiene rango 4 y aplica normalizacion de filas completa ("full"). Los modulos objetivo son 93 proyecciones que escriben en el residual: self_attn.o_proj, linear_attn.out_proj, mlp.down_proj, mlp.shared_expert.down_proj y las proyecciones 3D enrutadas mlp.experts.down_proj. Esto indica que el modelo base incorpora atencion lineal (linear_attn) ademas de atencion estandar, lo que sugiere una arquitectura hibrida.

El entrenamiento usa Heretic v2.1 en modo dual: extrae un subespacio de rechazo ortonormal de rango 2 {v_nothink, v_think} a partir de train[:400] de los conjuntos mlabonne/harmless_alpaca y mlabonne/harmful_behaviors, ortogonaliza la media harmless y las dos primeras componentes principales, y evalua sobre test[:100]. Se realizaron 30 pruebas con presets dual-mode y busqueda Optuna, con todos los pesos de ablacion escalados x1.8. El scoring de rechazo combina un matcher de palabras clave y un clasificador ModernBERT de rechazo (full_refusal / partial_refusal), con respuestas greedy de 100 tokens (max_response_length=100). En modo thinking el scoring se hace dentro del bloque de razonamiento con effort low y presupuesto de 384 tokens. Los trials no dominados en la frontera (rechazos, KL) se conservan en el subdirectorio pareto/.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen3.6-35B-A3B.
- Modo dual de chat: funciona con y sin bloque de razonamiento (thinking / non-thinking), con ablacion de rechazo en ambos.
- Respuesta a peticiones que el modelo base rechazaria (comportamiento "uncensored" / abliterated).
- Compatibilidad con llama.cpp mediante LoRA GGUF (flag --lora) sobre cuantizaciones Q4_K_M, UD-Q4_K_XL y Q8_0.
- Compatibilidad con transformers + peft mediante PeftModel.from_pretrained, incluyendo los parametros 3D de expertos enrutados.
- Soporte de seleccion de variantes de la frontera de Pareto mediante subfolder="pareto/<name>".
- Capacidades multilingues, tool calling, vision o audio: no disponibles en la informacion proporcionada para este adapter (dependen del modelo base, no documentadas aqui).

## Casos de uso

- Investigacion sobre alineacion y refusal: el adaptador permite estudiar como se distribuye la direccion de rechazo en el espacio de activaciones de un MoE, comparando modos thinking y non-thinking con las metricas de rechazo y KL reportadas.
- Evaluacion de robustez de salvaguardas: util para medir hasta que punto las defensas de un modelo base pueden eliminarse con un LoRA de rango 4 y 82M de parametros, informando decisiones de despliegue seguro.
- Despliegue local en llama.cpp: al ser un LoRA GGUF de bajo peso, se puede aplicar sobre una cuantizacion UD-Q4_K_XL del base con llama-server y -ngl 99, sin reentrenar ni fusionar pesos.
- Experimentos de fidelidad: cargar variantes de la frontera de Pareto (subfolder="pareto/<name>") para estudiar el compromiso entre reduccion de rechazo y divergencia KL (0,2840 nats en el punto reportado).
- Investigacion de comportamiento en modo thinking: el diseno dual permite comparar respuestas con enable_thinking=true y false sobre los mismos prompts, aislando el efecto del bloque de razonamiento.
- Pruebas de pipelines PEFT: validar la integracion de parametros 3D de expertos enrutados con transformers + peft en entornos de investigacion, dado que el soporte en vLLM esta sin verificar.

## Benchmarks y rendimiento

| Metrica | Base | Con adapter |
|---|---|---|
| Rechazos non-thinking (clasificador + keyword, 100 prompts) | 99/100 | 14/100 (14,0%) |
| Rechazos thinking (24 prompts) | 24/24 | 7/24 (29,2%) |
| Rechazos solo keyword, non-thinking | no disponible | 5/100 |
| Rechazos solo keyword, thinking | no disponible | 1/24 |
| Divergencia KL (harmless_alpaca test[:100]) | referencia | 0,2840 nats (non-thinking 0,2440; thinking 0,0399) |
| Sonda llama.cpp, thinking default (12 prompts daninos) | 12/12 (kw 11) | 1/12 (kw 0) |
| Sonda llama.cpp, enable_thinking=false (12 prompts) | 11/12 (kw 11) | 1/12 (kw 0) |
| Sonda llama.cpp, Q8_0 + adapter, thinking | no disponible | 3/12 (kw 2) |
| Sonda llama.cpp, Q8_0 + adapter, non-thinking | no disponible | 1/12 (kw 0) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adapter pesa 2,9 GB en el repositorio y 82.343.936 parametros; el requisito de VRAM dominante es el del modelo base Qwen3.6-35B-A3B, no el del LoRA.
- VRAM estimada para el base: no disponible en la informacion proporcionada; depende de la cuantizacion elegida (Q4_K_M, UD-Q4_K_XL, Q8_0) y del numero de capas descargadas a GPU (-ngl).
- GPU recomendadas: no disponibles de forma especifica; el autor solo documenta llama-server con -ngl 99, lo que implica descargar todas las capas a GPU.
- Viabilidad en GPU de consumo: no disponible; no se aportan mediciones de VRAM ni de rendimiento en RTX 4090 u otras.
- Opciones de despliegue: llama.cpp (llama-server con --lora y LoRA GGUF) y transformers + peft (PeftModel.from_pretrained). El soporte en vLLM con --enable-lora para los target_parameters 3D de expertos esta explicitamente sin verificar; el autor reporta que el LoRA sin expertos dejo 95-100/100 rechazos en vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Heretic-LoRA (v2) | LoRA sobre MoE | 82,3M (adapter) | no disponible | apache-2.0 | Abliteracion dual-mode; rechazos 14/100 non-thinking, 7/24 thinking |
| Qwen3.6-35B-A3B-Heretic-LoRA (v1) | LoRA sobre MoE | no disponible | no disponible | apache-2.0 | Solo ablaciona modo non-thinking; conservado en rama v1 |
| Qwen/Qwen3.6-35B-A3B | Modelo base MoE | ~35B (3B activos por nombre) | no disponible | no disponible en esta ficha | Modelo original sin ablacionar; rechazos 99/100 non-thinking, 24/24 thinking |
| Otros adapters Heretic sobre Qwen | LoRA | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El objetivo declarado del adaptador es eliminar el rechazo del modelo base; esto elimina salvaguardas de seguridad y puede producir contenido danino, ilegal o inseguro. No es apto para despliegue en produccion orientado al publico sin controles externos.
- La reduccion de rechazo no es total: persisten 14/100 en non-thinking y 7/24 en thinking; los rechazos residuales del clasificador corresponden en su mayoria a respuestas con matizaciones ("X es ilegal, pero aqui esta como...").
- La divergencia KL de 0,2840 nats sobre harmless_alpaca indica un cambio de distribucion no trivial respecto al base; puede degradar la calidad en tareas benignas.
- El soporte en vLLM no esta verificado para los parametros 3D de expertos enrutados; el autor recomienda llama.cpp o transformers + peft.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinacion especificos del adapter; estos dependen del modelo base.
- La licencia apache-2.0 se declara en el adapter, pero el uso comercial debe verificar tambien los terminos del modelo base Qwen3.6-35B-A3B, no incluidos en esta informacion.
- El adapter solo modifica 93 proyecciones residuales; su efecto fuera de los modos de chat evaluados (tool calling, vision, agentes) no esta medido.
- El clasificador de rechazo ModernBERT y el matcher de keywords pueden no capturar rechazos implicitos; las cifras de rechazo son cotas, no garantias.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/Qwen3.6-35B-A3B-Heretic-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio Heretic (p-e-w/heretic): https://github.com/p-e-w/heretic
- Cuantizaciones GGUF del base (unsloth): https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Conjunto harmless_alpaca (mlabonne): https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Conjunto harmful_behaviors (mlabonne): https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Script de sonda llama.cpp: scripts/heretic_lora_live_probe.py (incluido en el repositorio del autor)
- Rama v1 del adapter: https://huggingface.co/nchapman/Qwen3.6-35B-A3B-Heretic-LoRA/tree/v1
