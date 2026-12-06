# Bhupati1998/Aachal-System-1-decision-model-14B

## Resumen

Aachal-System-1-decision-model-14B es un adaptador LoRA (PEFT) sobre Qwen/Qwen3-14B que transforma el modelo base en un motor de decisión "System-1" con salida estructurada en JSON y probabilidades calibradas. Lo desarrolla el usuario Bhupati1998 y se entrenó mediante QLoRA de 4 bits (NF4) junto con una rutina de calibración denominada RLCD (Proper-Scoring-Rule Calibration, variante Brier-DPO), sobre dos GPU Tesla T4 en Kaggle.

El modelo no genera prosa: emite objetos JSON que respetan tres primitivas tipadas denominadas "jev": noul (juicio booleano calibrado con probabilidad y anclas de evidencia), choice (triaje categórico entre fast, strong y reasoning con confianza calibrada) y score (puntuación de riesgo/gobernanza acotada en [0,1]). El objetivo es sustituir la generación libre por decisiones rápidas y verificables, aptas para enrutado y control en pipelines.

Su relevancia práctica reside en la mejora medida sobre el modelo base en validez de esquema JSON (de 0,0 a 0,9867) y en calibración (ECE de 1,0 a 0,0753), con una latencia media de inferencia reducida de 12.416,7 ms a 3.420,5 ms. No obstante, el propio autor marca el checkpoint como "Cycle 1" con 4 de 8 puertas de calidad superadas, por lo que Macro F1 (0,5428) y la calibración de choice (ECE 0,3072) quedan por debajo de los objetivos declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-14B) con adaptador LoRA (PEFT); entrenamiento QLoRA 4-bit NF4 |
| Parametros totales | 14B en el modelo base; el adaptador LoRA se distribuye como pesos PEFT (tamano de repo 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4 sobre unsloth/Qwen3-14B-bnb-4bit; el adaptador puede combinarse con el base en otras cuantizaciones (no documentado) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen3-14B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen3-14B, un transformer decoder-only de 14.000 millones de parametros. El entrenamiento se realizo con QLoRA de 4 bits en formato NF4, usando el loader unsloth/Qwen3-14B-bnb-4bit, sobre hardware de dos NVIDIA Tesla T4 (Kaggle Dual T4). La innovacion central es la rutina de calibracion RLCD (Proper-Scoring-Rule Calibration, Brier-DPO), que ajusta las probabilidades emitidas para que se correspondan con la frecuencia empirica de acierto, y la conversion del modelo hacia salidas JSON estrictas que respetan tres primitivas tipadas (noul, choice, score).

El conjunto de evaluacion es un corpus propio denominado Jev-Corpus-v1, con un split held-out disjunto de n=150 prompts. La model card reporta el estado como "Cycle 1 Checkpoint" con 4 de 8 puertas superadas, y deja para un Cycle 2 la mejora del enrutado choice y el refinamiento del ECE. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas adicionales de RLHF/DPO mas alla de la calibracion Brier-DPO.

## Capacidades

- Generacion de decisiones estructuradas en JSON estricto conforme a tres primitivas: noul, choice y score.
- Juicio booleano calibrado (noul) con probabilidad en [0,1] y anclas de evidencia.
- Triaje categorico (choice) entre las rutas fast, strong y reasoning con confianza calibrada.
- Puntuacion de gobernanza y riesgo (score) acotada en [0,1] con confianza y anclas de evidencia.
- Calibracion probabilistica de las salidas (ECE global de 0,0753; Brier de 0,1166 en noul).
- Decision rapida tipo System-1 (latencia media declarada de 3.420,5 ms frente a 12.416,7 ms del base).
- Capacidad de retencion de razonamiento (dominio reasoning_retention con 90,0% de acierto/tolerancia).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible como capacidad declarada; el modelo esta orientado a decisiones puntuales.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking: la model card menciona que el modelo base emite etiquetas think; el adaptador busca eliminarlas para forzar JSON.

## Casos de uso

- Enrutado de consultas en produccion: el modelo emite la primitiva choice para clasificar cada peticion en fast, strong o reasoning, permitiendo derivar consultas simples a modelos pequenos y reservar los grandes para casos complejos. Es adecuado porque la salida es JSON valido el 96,7% de las veces en choice_routing.
- Puerta de seguridad (safety gate): uso de noul para decidir si una peticion o respuesta debe bloquearse, con probabilidad calibrada y anclas de evidencia que permiten auditar la decision. El dominio noul_safety_gate reporta 83,3% de acierto.
- Compactacion de contexto: aplicacion de noul_compaction_keep para decidir que fragmentos de un historial conservar antes de pasarlos a un modelo mayor; el dominio reporta 76,7% de acierto y probabilidad media positiva de 0,6781.
- Puntuacion de riesgo y gobernanza: uso de score para asignar un valor acotado en [0,1] a operaciones o contenido, con confianza asociada; el dominio score_governance alcanza 100% de acierto/tolerancia en la evaluacion del autor.
- Filtro previo en pipelines de agentes: insercion del modelo como primera etapa que decide si una accion requiere razonamiento profundo (reasoning) o puede resolverse con una respuesta rapida (fast), reduciendo coste y latencia aguas abajo.
- Validacion de contratos JSON en CI/CD: dado que el 98,67% de las salidas respetan el esquema, puede usarse como generador de decisiones estructuradas en automatizaciones donde el consumidor espera JSON tipado y no prosa.
- Moderacion y triaje de contenido: combinacion de noul y score para clasificar contenido con probabilidad calibrada, util en flujos donde se necesita umbral ajustable y trazabilidad de la evidencia.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre Jev-Corpus-v1 (split held-out disjunto, n=150). No verificados de forma independiente.

| Metrica | Modelo base (antes) | Aachal-System-1 (despues) | Delta | Puerta objetivo |
|---|---|---|---|---|
| Validez de esquema JSON | 0,0 | 0,9867 | +0,9867 | >= 0,99 |
| ECE (calibracion global) | 1,0 | 0,0753 | -0,9247 | <= 0,05 |
| Brier score (noul) | 1,0 | 0,1166 | -0,8834 | <= 0,14 |
| AUROC (noul) | 0,5 | 0,9213 | +0,4213 | >= 0,88 |
| Macro F1 | 0,0 | 0,5428 | +0,5428 | >= 0,82 |
| Probabilidad media positiva (keep) | 0,0 | 0,6781 | +0,6781 | >= 0,55 |
| MAE de gobernanza (score) | 1,0 | 0,0 | -1,0 | <= 0,15 |
| ECE de choice | 1,0 | 0,3072 | -0,6928 | <= 0,08 |
| Latencia media de inferencia (ms) | 12.416,7 | 3.420,5 | -8.996,2 | System-1 rapido |

Desglose por dominio (tras Cycle 1):

| Dominio | JSON valido (%) | Acierto / tolerancia 15% | Prob. media positiva | Base valido (%) |
|---|---|---|---|---|
| choice_routing | 96,7 | 43,3 | no aplica | 0,0 |
| noul_compaction_keep | 100,0 | 76,7 | 0,6781 | 0,0 |
| noul_safety_gate | 96,7 | 83,3 | 0,7135 | 0,0 |
| reasoning_retention | 100,0 | 90,0 | 0,8067 | 0,0 |
| score_governance | 100,0 | 100,0 | no aplica | 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,3 GB, pero requiere cargar el modelo base Qwen3-14B. En cuantizacion 4-bit NF4 (la usada en entrenamiento) se estima en torno a 9-10 GB de VRAM para los pesos, mas overhead de contexto y activaciones; en FP16 serian aproximadamente 28 GB. Estas cifras son estimaciones a partir del tamano del modelo base, no datos publicados en la model card.
- GPU recomendadas: el entrenamiento se realizo en 2x Tesla T4 (16 GB cada una). Para inferencia en 4-bit, una unica T4, RTX 3090 o RTX 4090 (24 GB) es suficiente; para FP16 se recomienda A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en 4-bit cabe en GPUs de 16 GB o mas (RTX 4080, RTX 4090, RTX 3090); en FP16 no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF. El adaptador PEFT puede servirse directamente con la libreria peft sobre transformers.
- Latencia y throughput: latencia media declarada de 3.420,5 ms por inferencia en el entorno de evaluacion del autor (2x T4). No se publican datos de throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aachal-System-1-decision-model-14B | 14B (adaptador LoRA) | no disponible | Decision estructurada JSON calibrada | apache-2.0 | Hugging Face (29 descargas) |
| Qwen/Qwen3-14B (base) | 14B | no disponible en esta ficha | Generacion de texto general | apache-2.0 | Hugging Face |
| Adaptadores de clasificacion/enrutado especializados | variable | variable | Clasificacion o enrutado | variable | no disponible |

No se dispone en la informacion proporcionada de benchmarks comparativos frente a alternativas de la misma categoria; la unica comparacion publicada es contra el propio modelo base Qwen3-14B.

## Limitaciones y advertencias

- Checkpoint incompleto: el autor lo marca como "Cycle 1" con 4 de 8 puertas superadas; Macro F1 (0,5428 frente a objetivo 0,82), ECE de choice (0,3072 frente a 0,08) y ECE global (0,0753 frente a 0,05) no alcanzan los objetivos declarados.
- El acierto en choice_routing es bajo (43,3%), por lo que el enrutado entre fast, strong y reasoning no es fiable en produccion sin revision.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo verified: false).
- El modelo solo declara soporte de ingles; no hay evidencia de comportamiento en castellano u otros idiomas.
- Riesgo de alucinacion: aunque la salida sea JSON valido, las probabilidades y anclas de evidencia pueden no corresponder a hechos reales; la validez de esquema no garantiza correccion semantica.
- Posible sesgo heredado del corpus Jev-Corpus-v1, de composicion no documentada, y del modelo base Qwen3-14B.
- La model card advierte de conservadurismo en la banda media de probabilidad (predicciones ligeramente por encima de la diagonal de calibracion).
- Licencia apache-2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen3-14B.
- Requiere cargar el modelo base Qwen3-14B ademas del adaptador; no es un modelo autonomo.
- Longitud de contexto no documentada: no debe asumirse la ventana nativa de Qwen3-14B sin verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/Bhupati1998/Aachal-System-1-decision-model-14B
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Loader 4-bit usado en entrenamiento: https://huggingface.co/unsloth/Qwen3-14B-bnb-4bit
- Codigo, notebooks y documentacion tecnica: https://github.com/PRATHMESHTALHANDE/Tuning-LLM-to-Jev
