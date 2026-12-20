# Bhupati1998/Aachal-System-1-decision-model-14B

## Resumen

Aachal-System-1-decision-model-14B es un adaptador LoRA (PEFT) publicado por el usuario Bhupati1998 sobre el modelo base Qwen/Qwen3-14B. Su objetivo no es la generacion de texto abierta, sino convertir el modelo en un motor de decision estructurado de tipo "System-1": en lugar de prosa, emite JSON estricto conforme a tres primitivas tipadas denominadas Jev: `noul` (juicio booleano calibrado con probabilidad en [0, 1]), `choice` (enrutamiento categorico entre `fast`, `strong` y `reasoning`) y `score` (puntuacion acotada de gobernanza o riesgo).

El entrenamiento se realizo con QLoRA de 4 bits (NF4) y tecnicas de calibracion RLCD (Brier-DPO) sobre dos GPU NVIDIA Tesla T4 en Kaggle, segun declara el autor. El modelo esta orientado a tareas de enrutamiento, filtrado, control de seguridad y puntuacion de riesgo con salidas verificables por esquema, lo que resulta relevante para pipelines de agentes donde se necesita una capa de decision rapida y auditable antes de invocar modelos mayores.

La ficha refleja el estado del checkpoint de ciclo 2 (GRPO), con 5 de 8 puertas de calidad superadas y una regresion documentada en la calibracion de `noul` que el autor planifica corregir en el ciclo 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA/PEFT sobre Qwen/Qwen3-14B |
| Parametros totales | 14B en el modelo base; el repositorio contiene solo el adaptador (0,8 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el modelo base Qwen/Qwen3-14B |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer decoder-only de 14.000 millones de parametros, y se ajusta mediante QLoRA con cuantizacion NF4 de 4 bits (cargador `unsloth/Qwen3-14B-bnb-4bit`) sobre dos Tesla T4 en Kaggle. El ajuste se realiza con PEFT, de modo que el repositorio solo almacena los pesos del adaptador, no el modelo completo.

El entrenamiento combina una fase SFT con una fase de calibracion RLCD (Reinforcement Learning with Contrastive Distillation) mediante Brier-DPO, disenada para que las probabilidades emitidas por el modelo esten calibradas frente a etiquetas binarias. El checkpoint publicado corresponde al ciclo 2, entrenado con GRPO, que mejoro el cumplimiento de esquema JSON y el enrutamiento `choice` pero provoco un colapso bimodal en las probabilidades de `noul` (concentradas en extremos 0,01 y 0,98, sin predicciones en la banda intermedia). El autor documenta un plan de ciclo 3 para volver a `calibrated_dpo` sobre el corpus ampliado y recuperar la calibracion intermedia.

## Capacidades

- Generacion de salidas JSON estrictas conformes a tres primitivas tipadas: `noul`, `choice` y `score`.
- Juicio booleano calibrado (`noul`) con probabilidad en [0, 1] y anclas de evidencia (`evidence_anchors`).
- Enrutamiento categorico (`choice`) entre las rutas `fast`, `strong` y `reasoning` con confianza calibrada.
- Puntuacion acotada de gobernanza o riesgo (`score`) en [0, 1] con confianza y anclas de evidencia.
- Cumplimiento de esquema JSON: 100 % de validez (150/150) en el conjunto de evaluacion del autor.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento extendido mas alla de lo que hereda del modelo base.

## Casos de uso

- Enrutamiento de peticiones en pipelines de agentes: el modelo emite `choice` con etiqueta `fast`, `strong` o `reasoning` y confianza calibrada, lo que permite decidir si una consulta se resuelve con un modelo pequeno, con uno grande o con un bucle de razonamiento, reduciendo coste y latencia.
- Filtrado y compactacion de contexto (`noul_compaction_keep`): dado un fragmento de memoria o historial, el modelo devuelve un juicio booleano con probabilidad de conservacion, util para decidir que entradas permanecen en la ventana de contexto de un agente.
- Puerta de seguridad (`noul_safety_gate`): clasificacion binaria calibrada de peticiones potencialmente inseguras antes de enviarlas a un modelo generativo, con anclas de evidencia que permiten auditar la decision.
- Puntuacion de riesgo y gobernanza (`score_governance`): asignacion de una puntuacion acotada en [0, 1] a acciones, prompts o contenidos, adecuada para politicas de cumplimiento que requieren un umbral numerico y trazabilidad.
- Retencion de razonamiento (`reasoning_retention`): verificacion de si una traza de razonamiento debe conservarse o descartarse en un sistema multi-paso, con salida JSON verificable por esquema.
- Clasificacion por lotes con contrato estricto: al garantizar validez JSON del 100 % en la evaluacion del autor, el modelo puede integrarse en procesos batch donde un parseo fallido romperia el pipeline.
- Capa de decision previa a un LLM mayor: el modelo actua como "System-1" rapido (latencia media declarada de 3.485,6 ms en el entorno de evaluacion del autor, frente a 12.930,9 ms del modelo base) antes de invocar un "System-2" mas costoso.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el conjunto Jev-Corpus-v1, split de evaluacion disjunto con n=150:

| Metrica | Modelo base (antes) | Aachal-System-1 (despues) | Delta | Puerta objetivo |
|---|---|---|---|---|
| Validez de esquema JSON | 0,0 | 1,0 | +100,0 % | >= 0,99 |
| Expected Calibration Error (ECE) | 1,0 | 0,1519 | -0,8481 | <= 0,05 |
| Brier Score (`noul`) | 1,0 | 0,1611 | -0,8389 | <= 0,14 |
| AUROC (`noul`) | 0,5 | 0,8685 | +0,3685 | >= 0,88 |
| Macro F1 | 0,0 | 0,8648 | +0,8648 | >= 0,82 |
| Probabilidad media de conservacion positiva | 0,0 | 0,604 | +0,604 | >= 0,55 |
| MAE de gobernanza (`score`) | 1,0 | 0,0 | -1,0 | <= 0,15 |
| ECE de `choice` | 1,0 | 0,06 | -0,94 | <= 0,08 |
| Latencia media de inferencia (ms) | 12.930,9 | 3.485,6 | -9.445,3 | System-1 rapido |

Desglose por dominio (ciclo 2, GRPO):

| Dominio | JSON valido (%) | Precision / tolerancia 15 % | Prob. positiva media | Base valido (%) |
|---|---|---|---|---|
| `choice_routing` | 100,0 | 90,0 | No aplica | 0,0 |
| `noul_compaction_keep` | 100,0 | 76,7 | 0,6040 | 0,0 |
| `noul_safety_gate` | 100,0 | 83,3 | 0,7661 | 0,0 |
| `reasoning_retention` | 100,0 | 90,0 | 0,8111 | 0,0 |
| `score_governance` | 100,0 | 100,0 | No aplica | 0,0 |

Comparativa entre ciclos (calibrated_dpo frente a GRPO):

| Metrica | Ciclo 1 (calibrated_dpo) | Ciclo 2 (GRPO) | Objetivo | Resultado ciclo 2 |
|---|---|---|---|---|
| Validez JSON | 0,9867 | 1,0 | >= 0,99 | Supera |
| Macro F1 | 0,5428 | 0,8648 | >= 0,82 | Supera |
| Precision de enrutamiento `choice` | 0,4333 | 0,9000 | No disponible | Mejora |
| ECE de `choice` | 0,3072 | 0,06 | <= 0,08 | Supera |
| MAE de gobernanza (`score`) | 0,0 | 0,0 | <= 0,15 | Supera |
| Prob. media de conservacion positiva | 0,6781 | 0,604 | >= 0,55 | Supera |
| ECE (`noul`) | 0,0753 | 0,1519 | <= 0,05 | Regresion |
| Brier Score (`noul`) | 0,1166 | 0,1611 | <= 0,14 | Regresion |
| AUROC (`noul`) | 0,9213 | 0,8685 | >= 0,88 | Regresion |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador LoRA sobre Qwen3-14B, los requisitos son los del modelo base. En cuantizacion 4 bits se estiman aproximadamente 9-10 GB de VRAM; en 8 bits, unos 15-16 GB; en FP16, unos 28-30 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para FP16 o cuantizacion 8 bits; GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) para cuantizacion 4 bits.
- Cabe en GPU consumer: si, en configuraciones de 4 bits con GPUs de 12 GB o mas; el autor entreno en dos Tesla T4 (16 GB cada una).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF; tambien es posible cargar el adaptador con la libreria PEFT sobre el modelo base en transformers.
- Latencia y throughput estimados: el autor declara una latencia media de inferencia de 3.485,6 ms en su entorno de evaluacion (dos T4), frente a 12.930,9 ms del modelo base sin ajustar. No se han publicado cifras de throughput.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a modelos de la misma categoria (clasificadores calibrados de decision sobre modelos de 14B). La tabla siguiente recoge unicamente los datos disponibles del propio modelo y de su base:

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aachal-System-1-decision-model-14B | 14B (base) + adaptador LoRA | No disponible | JSON valido 1,0; Macro F1 0,8648; AUROC 0,8685 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3-14B (base) | 14B | No disponible | JSON valido 0,0; Macro F1 0,0; AUROC 0,5 en la evaluacion del autor | Apache 2.0 | Hugging Face |
| Alternativas de clasificacion calibrada de 14B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Regresion de calibracion en `noul`: el ciclo 2 (GRPO) colapso las probabilidades a los extremos 0,01 y 0,98, sin predicciones en la banda [0,2, 0,8]. El ECE (0,1519), el Brier Score (0,1611) y el AUROC (0,8685) no alcanzan las puertas objetivo (<= 0,05, <= 0,14 y >= 0,88 respectivamente).
- Todos los errores del ciclo 2 en `noul` fueron errores de confianza extrema: 15 de 15 predicciones incorrectas tenian confianza muy alta.
- El modelo solo esta entrenado en ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- El checkpoint corresponde a un ciclo intermedio (5 de 8 puertas superadas) y el autor anuncia cambios en el ciclo 3; no debe tratarse como una version estable para produccion.
- Riesgo de alucinacion en las anclas de evidencia (`evidence_anchors`) y en las puntuaciones de gobernanza: no se documenta verificacion externa de las referencias emitidas.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-14B tiene sus propios terminos que deben cumplirse.
- Al ser un adaptador PEFT, el despliegue requiere cargar el modelo base completo o fusionar los pesos; el repositorio de 0,8 GB no es autosuficiente.
- No se documentan sesgos especificos, pero al derivar de Qwen3-14B hereda los sesgos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Bhupati1998/Aachal-System-1-decision-model-14B
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Cargador 4-bit: https://huggingface.co/unsloth/Qwen3-14B-bnb-4bit
- Codigo, notebooks y documentacion tecnica: https://github.com/PRATHMESHTALHANDE/Tuning-LLM-to-Jev
