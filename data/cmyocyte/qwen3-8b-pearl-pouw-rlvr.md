# cmyocyte/Qwen3-8B-Pearl-PoUW-RLVR

## Resumen
Qwen3-8B-Pearl-PoUW-RLVR es un adaptador LoRA de tipo PEFT (r=32, alpha=64, 504 tensores) entrenado sobre el modelo base Qwen/Qwen3-8B (revision fijada b968826d9c46dd6066d109eabc6255188de91218) por el usuario cmyocyte. El adaptador se ha afinado mediante 60 pasos de GRPO/RLVR orientados a razonamiento matematico, empleando un pool de entrenamiento sin contaminacion compuesto por 7.473 problemas de GSM8K y 7.496 de MATH (14.969 prompts en total, con 0 solapamiento verificado frente a los conjuntos de test).

El modelo forma parte de un experimento de "proof-of-useful-work" (PoUW) en la red Pearl TestNet2 (V4), en el que se asocian 9 bloques on-chain verificados en CPU con el entrenamiento del adaptador. El repositorio incluye los logs de entrenamiento y evaluacion, ademas de una atestacion PIP-11 firmada con BIP-340 Schnorr. Su relevancia es mas experimental que practica: documenta un flujo completo de RLVR sobre un modelo de 8B y demuestra un mecanismo de verificacion reproducible de bloques PoUW vinculados a pesos de un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-8B (transformer decoder-only) |
| Parametros totales | No disponible (adaptador de 349.243.752 bytes; el modelo base Qwen3-8B tiene ~8.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT 0.22.0) |

## Arquitectura y entrenamiento
El adaptador es un LoRA estandar de HuggingFace PEFT con r=32, lora_alpha=64 y lora_dropout=0.0, aplicado sobre los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj del modelo base Qwen3-8B. El fichero adapter_model.safetensors contiene 504 claves limpias y no incluye claves Pearl (has_pearl_keys: false), lo que indica que el adaptador es un PEFT convencional y que los bloques Pearl son un registro externo de verificacion, no parte de los pesos.

El entrenamiento consistio en 60 pasos de GRPO/RLVR con K=18 rollouts por prompt, una duracion total de 23,9 minutos, 0 eventos NaN/Inf, recompensa media de rollout de 0,8128, recompensa maxima por paso de 0,9906 y KL media de 0,02104. El pool de entrenamiento combino 7.473 problemas de GSM8K train y 7.496 de MATH train (14.969 prompts), con verificacion programatica de 0 solapamiento frente a los 1.819 problemas de test. Ademas, se minaron 9 bloques Pearl TestNet2 V4 en una NVIDIA RTX PRO 6000 Blackwell, de los cuales 5 son de retropropagacion (::bwd_T) y 4 de paso forward (::fwd), todos verificados en CPU contra los shards safetensors del modelo base y el manifest del pool (SHA-256 21930be829d962a889f3f1ad618ce3e382506fb319c947ec8a83b93fa0ea8e2d).

## Capacidades
- Generacion de texto y razonamiento matematico (GSM8K, MATH) con evaluacion en modo greedy y sin modo thinking (enable_thinking=False).
- Razonamiento paso a paso en problemas aritmeticos y algebraicos de nivel escolar y preuniversitario.
- Salida con formato controlado (format compliance del 79,60% en MATH-500 y 99,77% en GSM8K tras el ajuste).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales: el adaptador esta vinculado a bloques PoUW verificables en cadena mediante Pearl TestNet2 V4 y una atestacion PIP-11 con firma BIP-340 Schnorr.

## Casos de uso
- Investigacion en RLVR y GRPO: el repositorio incluye logs completos (grpo_train_log.json, eval_v0.json, eval_final.json, phase_a_done.json) que permiten reproducir y auditar el pipeline de refuerzo con recompensa verificable sobre un modelo de 8B.
- Experimentos de proof-of-useful-work: los 9 bloques Pearl TestNet2 V4 asociados al entrenamiento sirven como caso de estudio para estudiar como vincular computo de entrenamiento a registros on-chain verificables en CPU.
- Evaluacion de contaminacion de datos: el flujo de verificacion programatica de solapamiento (post_overlap = 0) entre train y test es reutilizable como plantilla para auditar otros adaptadores de matematicas.
- Ajuste fino eficiente en recursos limitados: al ser un LoRA de 349 MB sobre Qwen3-8B, permite desplegar el modelo base y aplicar el adaptador sin duplicar los pesos completos, util en entornos con VRAM restringida.
- Razonamiento matematico de nivel escolar y preuniversitario: el adaptador mantiene el rendimiento del base en GSM8K (93,25%) y mejora ligeramente MATH-500 (+0,40%), por lo que es adecuado para tareas de resolucion de problemas con formato controlado.
- Verificacion reproducible de bloques: el script verify_onchain_training_block.py y el manifest publico permiten a terceros verificar en CPU, sin nodo Pearl ni SDK, la correspondencia entre bloques y pesos del modelo.

## Benchmarks y rendimiento

Evaluacion greedy (temperature=0.0, enable_thinking=False) sobre los splits oficiales completos:

| Benchmark | Tamano | Base Qwen/Qwen3-8B | Adaptador rlvr-v60 | Delta | Format compliance (base -> tuned) |
|---|---:|---:|---:|---:|---:|
| MATH-500 | 500 | 68,40% (342/500) | 68,80% (344/500) | +0,40% | 79,40% -> 79,60% |
| GSM8K | 1.319 | 93,25% (1.230/1.319) | 93,25% (1.230/1.319) | 0,00% | 99,62% -> 99,77% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 349 MB y requiere cargar el modelo base Qwen3-8B (aproximadamente 16 GB en fp16, ~8-9 GB en cuantizacion 4 bits, estimacion orientativa no confirmada en la ficha).
- GPU recomendadas: el autor uso una NVIDIA RTX PRO 6000 Blackwell para el entrenamiento GRPO y la mineria de bloques Pearl; no se especifican requisitos minimos.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; por tamano del base (8B) seria viable en GPUs de 16-24 GB con cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue: al ser un adaptador PEFT estandar, es compatible con el ecosistema HuggingFace (transformers + peft); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El entrenamiento completo de 60 pasos GRPO con K=18 rollouts duro 23,9 minutos en la RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-8B (base) | ~8B | No disponible | 68,40% | 93,25% | Apache-2.0 | HuggingFace |
| Qwen3-8B-Pearl-PoUW-RLVR (este) | ~8B + LoRA 349 MB | No disponible | 68,80% | 93,25% | Apache-2.0 | HuggingFace |
| Otras alternativas de 8B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada en la informacion proporcionada es frente al modelo base Qwen/Qwen3-8B. No se aportan datos de otros modelos de la misma categoria.

## Limitaciones y advertencias
- La mejora sobre el modelo base es marginal: +0,40% en MATH-500 y 0,00% en GSM8K, por lo que el adaptador no aporta ganancias sustanciales de rendimiento en matematicas.
- El adaptador se evaluo unicamente en modo greedy y sin modo thinking (enable_thinking=False); no hay datos sobre su comportamiento con muestreo o con razonamiento extendido.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio matematico.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de un artefacto experimental sin validacion comunitaria.
- La verificacion PoUW depende de infraestructura externa (pool.vantacube.io, explorer.pearlresearch.ai) y de un manifest concreto; si esos servicios dejan de estar disponibles, la reproducibilidad de la atestacion se ve comprometida.
- Aunque la licencia es Apache-2.0, el uso comercial del adaptador hereda las condiciones del modelo base Qwen3-8B, que deben revisarse por separado.
- El entrenamiento se realizo con solo 60 pasos GRPO; el numero de pasos es bajo y podria no ser suficiente para generalizar a dominios distintos de GSM8K y MATH.

## Enlaces
- HuggingFace: https://huggingface.co/cmyocyte/Qwen3-8B-Pearl-PoUW-RLVR
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Pool Pearl TestNet2 V4: https://pool.vantacube.io
- Script de verificacion: https://pool.vantacube.io/downloads/verify_onchain_training_block.py
- Manifest: https://pool.vantacube.io/api/manifest
- Explorador Pearl (ejemplo de bloque): https://explorer.pearlresearch.ai/block/300b7e03be7780dbd3aae7374c957a3129310e41e75f7b0b433e207d44c48264?network=testnet
