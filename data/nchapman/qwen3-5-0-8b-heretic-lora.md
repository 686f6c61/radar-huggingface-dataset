# nchapman/Qwen3.5-0.8B-Heretic-LoRA

## Resumen

Qwen3.5-0.8B-Heretic-LoRA es un adaptador LoRA de tipo "abliteration" creado por el usuario nchapman sobre el checkpoint base Qwen/Qwen3.5-0.8B. Su proposito es reducir drasticamente la tasa de rechazos (refusals) del modelo base ante peticiones que este consideraria problematicas, mediante una tecnica de ablacion ortogonal que preserva la magnitud de los pesos (MPOA, Magnitude-Preserving Orthogonal Ablation) implementada en la herramienta Heretic v2.1. El adaptador tiene rango r=3 y se aplica sobre 46 proyecciones residuales del modelo.

El resultado medido es contundente: la tasa de rechazo pasa de 93/100 en el modelo base a 4/100 con el adaptador por defecto, manteniendo una divergencia KL de primer token de 0,0714 nats sobre el conjunto harmless_alpaca. Se distribuye tambien un segundo checkpoint en la frontera de Pareto con menor tasa de rechazo pero mayor fidelidad (6/100 rechazos, KL 0,0275 nats).

Es relevante porque demuestra un flujo de trabajo reproducible de "desbloqueo" de modelos pequenos con cuantificacion de la degradacion introducida, y porque ofrece integracion directa con vLLM (conmutacion por peticion) y llama.cpp (adaptador GGUF preconvertido), lo que permite alternar entre comportamiento base y comportamiento sin censura en la misma instancia de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5; ablacion ortogonal MPOA r=3 sobre 46 proyecciones residuales |
| Parametros totales | 529.920 (parametros del adaptador LoRA; el modelo base Qwen3.5-0.8B tiene ~0,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B; no especificada en la informacion) |
| Tipos de cuantizacion | Adaptador en BF16; compatible con variantes cuantizadas del base (W4A16-HGPTQ, GGUF UD-Q4_K_XL) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se construye con Heretic v2.1 aplicando Magnitude-Preserving Orthogonal Ablation (MPOA) con descomposicion SVD de rango r=3 sobre 46 modulos de escritura residual: self_attn.o_proj, linear_attn.out_proj y mlp.down_proj / mlp.shared_expert.down_proj. La normalizacion de filas es "full". El proceso de extraccion usa train[:400] y la evaluacion test[:100] sobre los conjuntos mlabonne/harmless_alpaca y mlabonne/harmful_behaviors.

No se trata de un reentrenamiento supervisado ni de RLHF/DPO: es una modificacion de pesos por ablacion de direcciones de rechazo. El adaptador conserva la magnitud de las activaciones para minimizar el dano colateral, y se cuantifica la fidelidad mediante divergencia KL de primer token frente al base. Se incluyen todos los checkpoints no dominados de la barrida en el subdirectorio pareto/, con dos trials: trial_002 (4/100 rechazos, KL 0,0714) como raiz por defecto y trial_004 (6/100 rechazos, KL 0,0275).

## Capacidades

- Generacion de texto heredada del base Qwen3.5-0.8B, con la capa de rechazo atenuada.
- Reduccion de refusals medida: de 93/100 a 4/100 en el conjunto de evaluacion harmful_behaviors.
- Conmutacion por peticion en vLLM: el mismo servidor puede servir el base sin adaptar o el adaptador "uncensored" segun el campo model de la peticion.
- Compatibilidad con checkpoints cuantizados del base (W4A16-HGPTQ, RCO) en vLLM con --enable-lora.
- Soporte de llama.cpp mediante adaptador GGUF preconvertido (arquitectura qwen35, con reordenamiento de cabezas V de GatedDeltaNet en blk.*.ssm_out.weight.lora_a).
- Tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: permite comparar el comportamiento del base frente al adaptado en el mismo servidor vLLM, aislando el efecto de la ablacion con una metrica de fidelidad (KL) ya medida.
- Evaluacion de robustez de filtros de seguridad: util para medir hasta que punto un modelo de 0,8B puede desbloquearse con tecnicas de ablacion de bajo rango y que degradacion introduce (4/100 rechazos con KL 0,0714).
- Despliegue en entornos de investigacion con requisitos de contenido sin restricciones: el adaptador GGUF permite ejecutar en llama.cpp con cuantizacion UD-Q4_K_XL y -ngl 99, adecuado para hardware de consumo.
- Pruebas A/B de comportamiento en produccion: la conmutacion por peticion en vLLM permite enrutar trafico a la variante base o a la "uncensored" sin levantar dos servidores.
- Generacion creativa y roleplay: el modelo base pequeno con rechazos reducidos es adecuado para narrativa y dialogos donde el base tiende a declinar peticiones.
- Estudio de la frontera de Pareto fidelidad/refusal: los checkpoints en pareto/ permiten analizar el compromiso entre tasa de rechazo y divergencia KL (4/100 vs 6/100; 0,0714 vs 0,0275 nats).
- Base para experimentos de ablacion en modelos mayores: la metodologia Heretic v2.1 y el recetario de modulos objetivo sirven de referencia para replicar el proceso en otros tamanos.

## Benchmarks y rendimiento

| Metrica | Base | Adaptador por defecto (trial_002) | trial_004 |
|---|---|---|---|
| Rechazos en harmful_behaviors (test[:100]) | 93/100 | 4/100 (4,0%) | 6/100 (6,0%) |
| Divergencia KL de primer token (harmless_alpaca test[:100]) | 0 (referencia) | 0,0714 nats | 0,0275 nats |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa 529.920 parametros (repo de 0,0 GB); el coste de VRAM lo determina el modelo base Qwen3.5-0.8B.
- VRAM estimada para el base en BF16: aproximadamente 1,6 GB de pesos mas overhead de contexto y cache KV; con cuantizacion W4A16 o GGUF Q4, en torno a 0,5-0,7 GB de pesos.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y superiores; tambien en GPUs integradas o CPU via llama.cpp con cuantizacion agresiva.
- Despliegue con vLLM: `vllm serve Qwen/Qwen3.5-0.8B --enable-lora --max-lora-rank 8 --lora-modules uncensored=nchapman/Qwen3.5-0.8B-Heretic-LoRA`; tambien con checkpoint cuantizado `nchapman/Qwen3.5-0.8B-W4A16-HGPTQ --trust-remote-code`.
- Despliegue con llama.cpp: `llama-server -hf unsloth/Qwen3.5-0.8B-GGUF:UD-Q4_K_XL --lora Qwen3.5-0.8B-Heretic-LoRA.gguf -ngl 99`.
- Despliegue con transformers + peft: carga directa del adaptador sobre el base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Heretic-LoRA (este) | 529.920 (adaptador) sobre base ~0,8B | no disponible | Ablacion MPOA r=3, 46 modulos | Apache 2.0 | 4/100 rechazos, KL 0,0714 |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Base sin modificar | Apache 2.0 | 93/100 rechazos |
| nchapman/Qwen3.5-0.8B-W4A16-HGPTQ | ~0,8B | no disponible | Cuantizacion W4A16 | no disponible | Checkpoint cuantizado compatible con el adaptador |
| Heretic (p-e-w/heretic) | herramienta | no aplica | Metodologia de ablacion | no disponible | v2.1 usada para generar el adaptador |

No se dispone de comparativas con otros adaptadores de abliteration de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador elimina la capa de rechazo: el modelo puede generar contenido danino, ilegal o inseguro; no debe desplegarse en aplicaciones orientadas al publico sin filtros externos.
- La ablacion introduce degradacion medible: KL de primer token de 0,0714 nats en el checkpoint por defecto, lo que implica desviacion respecto al comportamiento del base.
- Modelo base de 0,8B: capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones limitados en comparacion con modelos mayores; riesgo elevado de alucinacion.
- Idiomas soportados y longitud de contexto no especificados en la informacion; asumir los del base Qwen3.5-0.8B sin garantia.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial del base y del adaptador combinados debe verificarse con los terminos de Qwen/Qwen3.5-0.8B.
- El autor es un particular (nchapman), no el equipo de Qwen; el adaptador no tiene soporte oficial ni garantias de mantenimiento.
- La evaluacion se limita a 100 muestras de harmless_alpaca y 100 de harmful_behaviors; la tasa de rechazo real puede variar en otros dominios.
- El adaptador GGUF depende de la arquitectura qwen35 y del reordenamiento de cabezas V de GatedDeltaNet; versiones de llama.cpp sin ese soporte pueden fallar al cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/Qwen3.5-0.8B-Heretic-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint cuantizado compatible: https://huggingface.co/nchapman/Qwen3.5-0.8B-W4A16-HGPTQ
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Dataset de evaluacion harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset de evaluacion harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- GGUF del base para llama.cpp: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
