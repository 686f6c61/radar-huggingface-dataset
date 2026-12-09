# Bhupati1998/Aachal-System-1-decision-model-14B

## Resumen

Aachal-System-1-decision-model-14B es un adaptador LoRA (QLoRA de 4 bits) sobre el modelo base Qwen/Qwen3-14B, desarrollado por el autor independiente Bhupati1998. Su objetivo no es la generacion de texto libre, sino convertir un LLM de proposito general en un motor de decision estructurado de "Sistema 1": en lugar de prosa, el modelo emite JSON estricto conforme a tres primitivas tipadas (noul, choice y score) con probabilidades calibradas y anclas de evidencia.

El modelo aborda un problema concreto de ingenieria: los LLM instructivos sin ajustar emiten texto libre, bloques con etiquetas think o claves JSON inventadas, lo que provoca fallos de contrato en pipelines downstream. Aachal fuerza una salida esquematica y calibrada (probabilidad en [0,1] con calibracion tipo Brier-DPO) para que las decisiones booleanas, de triaje categorico y de scoring de riesgo sean directamente consumibles por sistemas automatizados.

Se entrena mediante 4-bit NF4 QLoRA sobre un entorno de doble GPU Tesla T4 (Kaggle), con una tecnica de calibracion denominada RLCD Proper-Scoring-Rule Calibration. El repositorio es pequeno (0,3 GB) porque solo contiene los pesos del adaptador PEFT, no el modelo completo. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 14B (modelo base Qwen3-14B); el adaptador LoRA anade una fraccion no especificada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-14B; no declarada en la model card) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 QLoRA; cuantizaciones de inferencia no declaradas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer decoder-only, y se ajusta mediante QLoRA en 4 bits NF4 usando el loader unsloth/Qwen3-14B-bnb-4bit. El entrenamiento se realizo en Kaggle con dos NVIDIA Tesla T4. La innovacion principal es la calibracion RLCD (Proper-Scoring-Rule Calibration) con Brier-DPO, que optimiza las probabilidades emitidas para que sean epistemicamente calibradas en lugar de meramente plausibles. El modelo produce tres primitivas: noul (juicio booleano con decision, probabilidad calibrada y evidence_anchors), choice (triaje categorico fast/strong/reasoning con confianza) y score (scoring de riesgo acotado en [0,1] con confianza y anclas).

El autor declara que el checkpoint corresponde al Ciclo 1, con 4 de 8 puertas de calidad superadas; el enrutamiento choice y el refinamiento de ECE quedan pendientes para el Ciclo 2. Los datos de entrenamiento se basan en un corpus propio denominado Jev-Corpus-v1, con una particion de evaluacion disjunta (held-out) de n=150. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de las cinco categorias de dominio evaluadas (choice_routing, noul_compaction_keep, noul_safety_gate, reasoning_retention y score_governance).

## Capacidades

- Generacion de decisiones estructuradas en JSON estricto conforme a tres esquemas tipados (noul, choice, score).
- Juicio booleano calibrado con probabilidad en [0,1] y anclas de evidencia (noul).
- Triaje categorico discreto en tres rutas (fast, strong, reasoning) con confianza calibrada (choice).
- Scoring de gobernanza y riesgo acotado en [0,1] con confianza y anclas (score).
- Calibracion de probabilidades orientada a decisiones (Brier score, AUROC, ECE), no solo a exactitud.
- Compuerta de seguridad (noul_safety_gate) y retencion de razonamiento (reasoning_retention) como dominios evaluados.
- Soporte de tool calling / function calling: no declarado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no declarado; el diseno es explicitamente de "Sistema 1" (decision rapida), no de razonamiento extendido.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo de decision calibrada; no se declaran vision ni audio.

## Casos de uso

- Enrutamiento de consultas en pipelines de atencion al cliente: el modelo clasifica cada entrada en fast, strong o reasoning (primitiva choice), permitiendo derivar peticiones simples a modelos ligeros y complejas a modelos mayores; el 96,7% de validez JSON en choice_routing lo hace apto como clasificador de primera etapa.
- Compuerta de seguridad en produccion: la primitiva noul_safety_gate (83,3% de exactitud con tolerancia del 15% y probabilidad media positiva de 0,7135) permite bloquear o permitir peticiones con una probabilidad calibrada, integrable en un filtro previo al LLM generativo.
- Scoring de riesgo y gobernanza: la primitiva score, con MAE de 0,0 en el dominio score_governance, sirve para puntuar operaciones en [0,1] y alimentar umbrales de aprobacion automatica en flujos de compliance.
- Compactacion de contexto en agentes: la primitiva noul_compaction_keep (76,7% de exactitud) decide que fragmentos de memoria conservar, evitando la degradacion de contexto en agentes de larga duracion.
- Moderacion de contenido con umbral calibrado: al emitir probabilidades calibradas (ECE de 0,0753, AUROC de 0,9213), el operador puede fijar el umbral segun su tolerancia a falsos positivos y negativos en lugar de depender de una salida binaria opaca.
- Orquestacion de costes en inferencia: la decision de ruta (fast/strong/reasoning) permite reducir el gasto computacional enviando solo los casos dificiles a modelos de razonamiento, con una latencia media declarada de 3.420,5 ms.
- Pre-filtrado en pipelines de datos: el modelo puede etiquetar grandes lotes de registros con decisiones booleanas y scores antes de un procesamiento mas costoso, gracias a la validez de esquema del 98,67%.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre Jev-Corpus-v1, particion disjunta de evaluacion con n=150:

| Metrica | Modelo base (antes) | Aachal 14B (despues) | Delta | Puerta objetivo |
|---|---|---|---|---|
| Validez de esquema JSON | 0,0 | 0,9867 | +0,9867 | >= 0,99 |
| Expected Calibration Error (ECE) | 1,0 | 0,0753 | -0,9247 | <= 0,05 |
| Brier score (noul) | 1,0 | 0,1166 | -0,8834 | <= 0,14 |
| AUROC (noul) | 0,5 | 0,9213 | +0,4213 | >= 0,88 |
| Macro F1 | 0,0 | 0,5428 | +0,5428 | >= 0,82 |
| Media de probabilidad positiva de conservacion | 0,0 | 0,6781 | +0,6781 | >= 0,55 |
| MAE de gobernanza (score) | 1,0 | 0,0 | -1,0 | <= 0,15 |
| ECE de choice | 1,0 | 0,3072 | -0,6928 | <= 0,08 |
| Latencia media de inferencia (ms) | 12.416,7 | 3.420,5 | -8.996,2 | Sistema 1 rapido |

Desglose por dominio (tras el Ciclo 1):

| Dominio | JSON valido (%) | Exactitud / tolerancia 15% | Probabilidad positiva media |
|---|---|---|---|
| choice_routing | 96,7 | 43,3 | N/A |
| noul_compaction_keep | 100,0 | 76,7 | 0,6781 |
| noul_safety_gate | 96,7 | 83,3 | 0,7135 |
| reasoning_retention | 100,0 | 90,0 | 0,8067 |
| score_governance | 100,0 | 100,0 | N/A |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio contiene solo el adaptador LoRA (0,3 GB); para inferencia es necesario cargar el modelo base Qwen3-14B completo.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo base (14B), en 4 bits se situa en torno a 8-10 GB y en precision completa (bf16) en torno a 28-30 GB, como estimacion orientativa no declarada por el autor.
- GPU recomendadas: no declaradas para inferencia. El entrenamiento se realizo en 2x NVIDIA Tesla T4 (16 GB cada una).
- Cabe en GPU de consumo: si, en teoria, con el modelo base cuantizado a 4 bits en GPUs de 16 GB o mas (por ejemplo RTX 4080/4090); no confirmado por el autor.
- Opciones de despliegue: PEFT sobre transformers para cargar el adaptador; vLLM, llama.cpp, Ollama o TGI no estan declarados como soportados.
- Latencia y throughput: latencia media de inferencia declarada de 3.420,5 ms (frente a 12.416,7 ms del base) en el entorno de evaluacion del autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aachal-System-1-decision-model-14B | 14B (base) + LoRA | no disponible | Decision estructurada calibrada (JSON) | Apache 2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3-14B | 14B | no disponible | LLM generativo de proposito general | Apache 2.0 | Hugging Face |
| Modelos de clasificacion/calibracion dedicados | no disponible | no disponible | Clasificacion y scoring | variable | no disponible |

No se dispone de comparativas publicadas con alternativas equivalentes de decision calibrada en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de Ciclo 1: solo 4 de 8 puertas de calidad superadas; el enrutamiento choice (ECE de 0,3072 frente a objetivo de 0,08) y el refinamiento de ECE (0,0753 frente a 0,05) quedan pendientes.
- Macro F1 de 0,5428, muy por debajo de la puerta objetivo de 0,82; la exactitud en choice_routing es solo del 43,3%.
- Solo soporta ingles; no se declara soporte multilingue.
- El modelo esta disenado para emitir JSON estructurado, no para generacion de texto libre ni conversacion abierta; usarlo fuera de ese contrato degrada su utilidad.
- Riesgo de alucinacion en las anclas de evidencia y en la justificacion de decisiones: no se han publicado evaluaciones de fidelidad de las evidence_anchors.
- Los benchmarks son declarados por el autor y no estan verificados (verified: false); la linea base se evaluo con n=30 tras fallar 30/30 prompts en el parseo JSON estricto.
- No se declaran sesgos conocidos ni evaluaciones de seguridad independientes.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-14B conviene revisar las condiciones del modelo base.
- No se declaran soportes de tool calling, agentes multi-paso ni despliegue en servidores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Bhupati1998/Aachal-System-1-decision-model-14B
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Loader 4-bit usado: https://huggingface.co/unsloth/Qwen3-14B-bnb-4bit
- Codigo, notebooks y documentacion tecnica: https://github.com/PRATHMESHTALHANDE/Tuning-LLM-to-Jev
