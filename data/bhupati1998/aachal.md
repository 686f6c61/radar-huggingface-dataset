# Bhupati1998/Aachal

## Resumen

Aachal-System-1-decision-model-14B es un adaptador LoRA (PEFT) publicado por Bhupati1998 que convierte el modelo base Qwen/Qwen3-14B en un motor de decisión estructurado de "Sistema 1". En lugar de generar prosa, el modelo emite JSON estricto conforme a tres primitivas tipadas denominadas Jev: `noul` (juicio booleano calibrado con probabilidad), `choice` (enrutamiento categórico entre `fast`, `strong` y `reasoning`) y `score` (puntuación acotada de gobernanza o riesgo). El entrenamiento se realizó con QLoRA de 4 bits en formato NF4 y calibración mediante reglas de puntuación propias (RLCD, Brier-DPO), sobre un corpus propietario denominado Jev-Corpus-v1.

El modelo está orientado a toma de decisiones de baja latencia con salidas verificables por esquema, lo que lo hace relevante para pipelines de enrutamiento, control de calidad y gobernanza donde la salida debe ser parseable y la confianza debe estar calibrada. El adaptador ocupa 0,8 GB en el repositorio y se distribuye bajo licencia Apache 2.0, con soporte exclusivo de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-14B) con adaptador LoRA/PEFT entrenado en QLoRA 4-bit NF4 |
| Parametros totales | 14B en el modelo base; tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B y se ajusta mediante un adaptador LoRA entrenado con QLoRA de 4 bits en NF4, cargando el modelo base a traves de `unsloth/Qwen3-14B-bnb-4bit`. El entrenamiento se ejecuto en Kaggle con dos NVIDIA Tesla T4 (GPU T4 x2). El proceso consta de una fase SFT y dos ciclos de refinamiento con metodos de RL: el ciclo 1 uso `calibrated_dpo` y el ciclo 2 uso `grpo`. La calibracion se realiza con una funcion de recompensa propia (`compute_jev_rlcd_reward`) que puntua Brier y log-score frente a etiquetas binarias duras.

La innovacion principal es la formulacion del problema como decision estructurada con salida JSON tipada y probabilidades calibradas, en lugar de generacion libre. El checkpoint publicado corresponde al ciclo 2 (GRPO), con 5 de 8 puertas de calidad superadas y una refinacion de calibracion de `noul` pendiente para el ciclo 3. El autor documenta que GRPO provoco un colapso de calibracion en `noul`, empujando las probabilidades a extremos de 0,01 y 0,98 sin predicciones en la banda intermedia [0,2, 0,8].

## Capacidades

- Generacion de texto estructurado en JSON estricto conforme a tres esquemas: `noul`, `choice` y `score`.
- Juicio booleano calibrado (`noul`) con probabilidad en [0, 1] y anclas de evidencia.
- Enrutamiento categorico (`choice`) entre las clases `fast`, `strong` y `reasoning` con confianza calibrada.
- Puntuacion acotada de gobernanza o riesgo (`score`) en [0, 1] con confianza y anclas de evidencia.
- Cumplimiento de contrato JSON con validez del 100 % en el conjunto de evaluacion (150/150).
- Capacidad de calibracion probabilistica parcial: ECE de 0,1519 y Brier de 0,1611 en `noul`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo se presenta como motor de decision de un solo paso (Sistema 1).
- Capacidades multilingues: solo ingles.
- Modo de razonamiento extendido, vision o audio: no disponible.

## Casos de uso

- Enrutamiento de consultas en pipelines de atencion: el modelo `choice` clasifica cada entrada entre `fast`, `strong` y `reasoning` con confianza calibrada, permitiendo derivar peticiones simples a modelos pequenos y reservar los grandes para casos complejos. La precision de enrutamiento documentada es del 90 %.
- Control de calidad y compactacion de contexto: la primitiva `noul` decide si conservar o descartar fragmentos de memoria o contexto, con una precision del 76,7 % en el dominio `noul_compaction_keep`.
- Gobernanza y evaluacion de riesgo: la primitiva `score` asigna una puntuacion acotada en [0, 1] con error absoluto medio de 0,0 en el dominio `score_governance`, adecuada para clasificar solicitudes por nivel de riesgo antes de ejecutar acciones.
- Puertas de seguridad en produccion: el dominio `noul_safety_gate` alcanza un 83,3 % de precision, util como filtro previo a la ejecucion de herramientas o acciones sensibles.
- Clasificacion de solicitudes en APIs: al devolver JSON estricto con validez del 100 %, la salida se puede parsear sin logica de recuperacion, lo que simplifica la integracion en servicios backend.
- Retencion de razonamiento en sistemas hibridos: el dominio `reasoning_retention` alcanza un 90 % de precision, permitiendo decidir cuando un caso requiere derivarse a un modelo de razonamiento mas costoso.
- Evaluacion de confianza en decisiones automatizadas: las probabilidades calibradas permiten aplicar umbrales de abstenccion o revision humana cuando la confianza cae por debajo de un nivel definido.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el conjunto Jev-Corpus-v1, split de evaluacion disjunto de n=150:

| Metrica | Modelo base (antes) | Aachal (despues) | Delta | Objetivo |
|---|---|---|---|---|
| Validez de esquema JSON | 0,0 | 1,0 | +100,0 % | >= 0,99 |
| ECE | 1,0 | 0,1519 | -0,8481 | <= 0,05 |
| Brier Score (`noul`) | 1,0 | 0,1611 | -0,8389 | <= 0,14 |
| AUROC (`noul`) | 0,5 | 0,8685 | +0,3685 | >= 0,88 |
| Macro F1 | 0,0 | 0,8648 | +0,8648 | >= 0,82 |
| Probabilidad media de conservar | 0,0 | 0,604 | +0,604 | >= 0,55 |
| MAE de gobernanza (`score`) | 1,0 | 0,0 | -1,0 | <= 0,15 |
| ECE de `choice` | 1,0 | 0,06 | -0,94 | <= 0,08 |
| Latencia media de inferencia (ms) | 12930,9 | 3485,6 | -9445,3 | Sistema 1 rapido |

Desglose por dominio (ciclo 2, GRPO):

| Dominio | JSON valido (%) | Precision / tolerancia 15 % | Prob. media positiva |
|---|---|---|---|
| `choice_routing` | 100,0 % | 90,0 % | No aplica |
| `noul_compaction_keep` | 100,0 % | 76,7 % | 0,6040 |
| `noul_safety_gate` | 100,0 % | 83,3 % | 0,7661 |
| `reasoning_retention` | 100,0 % | 90,0 % | 0,8111 |
| `score_governance` | 100,0 % | 100,0 % | No aplica |

Comparativa entre ciclos (ciclo 1 con `calibrated_dpo` frente a ciclo 2 con `grpo`):

| Metrica | Ciclo 1 | Ciclo 2 | Resultado ciclo 2 |
|---|---|---|---|
| Validez JSON | 0,9867 | 1,0 | Superado |
| Macro F1 | 0,5428 | 0,8648 | Superado |
| Precision de enrutamiento | 0,4333 | 0,9000 | Mejorado (13/30 a 27/30) |
| ECE de `choice` | 0,3072 | 0,06 | Superado |
| MAE de gobernanza | 0,0 | 0,0 | Superado |
| Probabilidad media de conservar | 0,6781 | 0,604 | Superado (colapso corregido) |
| ECE (`noul`) | 0,0753 | 0,1519 | Regresion (colapso bimodal) |
| Brier (`noul`) | 0,1166 | 0,1611 | Regresion |
| AUROC (`noul`) | 0,9213 | 0,8685 | Regresion |

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,8 GB; el modelo base Qwen3-14B en 4 bits NF4 requiere aproximadamente 8-10 GB de VRAM, y en precision completa (BF16) en torno a 28 GB. Estimaciones orientativas, no publicadas por el autor.
- GPU recomendadas: el entrenamiento se ejecuto en dos NVIDIA Tesla T4 (16 GB cada una). Para inferencia en BF16 se recomienda A100 40 GB, H100 o L40S; en 4 bits es viable en RTX 4090 (24 GB) y GPUs de 16 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizacion de 4 bits, y potencialmente en GPUs de 16 GB con cuantizacion agresiva.
- Opciones de despliegue: PEFT sobre el modelo base con transformers; vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: latencia media de inferencia declarada de 3485,6 ms en el entorno de evaluacion del autor (dos T4). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aachal-System-1-decision-model-14B | 14B (base) + adaptador LoRA | No disponible | Decision estructurada JSON calibrada | Apache 2.0 | Hugging Face (79 descargas, 0 likes) |
| Qwen/Qwen3-14B (modelo base) | 14B | No disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Alternativas de clasificacion estructurada de 14B | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base Qwen3-14B es la referencia directa: Aachal anade cumplimiento de esquema JSON (de 0,0 a 1,0) y calibracion, a costa de restringir la salida a tres primitivas tipadas. No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint publicado corresponde al ciclo 2 (GRPO) y no supera 5 de 8 puertas de calidad; la calibracion de `noul` esta pendiente de refinamiento en el ciclo 3.
- Colapso de calibracion documentado en `noul`: todas las predicciones caen en [0, 0,2) o [0,8, 1,0), sin banda intermedia; los 15 errores del conjunto de evaluacion son errores de confianza extrema.
- ECE de `noul` (0,1519) y Brier (0,1611) no alcanzan los objetivos declarados (<= 0,05 y <= 0,14 respectivamente).
- AUROC de `noul` (0,8685) queda por debajo del objetivo de 0,88.
- Idioma: solo ingles; no hay soporte multilingue documentado.
- Longitud de contexto: no disponible, lo que impide evaluar su comportamiento en entradas largas.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo base Qwen3-14B tiene sus propios terminos que deben respetarse.
- Entrenado en hardware limitado (dos T4) y con un corpus propietario de 150 ejemplos de evaluacion; el autor no ha publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.
- Uso de etiquetas think del modelo base: la model card no documenta si el adaptador conserva el modo de razonamiento de Qwen3.
- Riesgo de alucinacion en las anclas de evidencia (`evidence_anchors`): no se han evaluado metricas de fidelidad de las anclas.
- Repositorio con 0 likes y 79 descargas: no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Bhupati1998/Aachal
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Cargador 4-bit: https://huggingface.co/unsloth/Qwen3-14B-bnb-4bit
- Codigo, notebooks y documentacion tecnica: https://github.com/PRATHMESHTALHANDE/Tuning-LLM-to-Jev
