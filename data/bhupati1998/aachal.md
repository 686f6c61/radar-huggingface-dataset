# Bhupati1998/Aachal

## Resumen

Aachal-System-1-decision-model-14B es un adaptador PEFT (QLoRA) sobre el modelo base Qwen/Qwen3-14B, desarrollado por el usuario Bhupati1998. Su propósito no es la generación de texto libre, sino la conversión de un LLM instructivo en un motor de decisión estructurado de "sistema 1": en lugar de prosa, el modelo emite JSON estricto conforme a tres primitivas tipadas (noul, choice y score) con probabilidades calibradas y anclas de evidencia. El modelo está pensado para tomar decisiones rápidas y auditables en pipelines de enrutamiento, control de riesgo y compactación de contexto.

El adaptador se entrenó con QLoRA de 4 bits NF4 sobre dos GPU Tesla T4 de Kaggle, aplicando una técnica de calibración denominada RLCD (Proper-Scoring-Rule Calibration, variante Brier-DPO). El objetivo declarado es transformar la generación verbosa del modelo base en salidas conformes a un esquema JSON, con calibración probabilística medida mediante ECE, Brier score y AUROC. Según la model card, el checkpoint corresponde al ciclo 1 de calibración, con 4 de 8 puertas de calidad superadas.

El modelo es relevante por su enfoque poco habitual: no compite en benchmarks generales de razonamiento o código, sino en la fiabilidad de contratos JSON y en la calibración de probabilidades para decisiones binarias y de triaje. Su licencia Apache 2.0 y su tamaño de adaptador (0,3 GB) lo hacen ligero de distribuir, aunque requiere cargar el modelo base Qwen3-14B para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-14B) con adaptador PEFT LoRA (QLoRA 4-bit NF4) |
| Parametros totales | 14B en el modelo base; el adaptador LoRA se distribuye como pesos PEFT (tamaño de repo 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-14B; no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); el adaptador se distribuye en safetensors; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante QLoRA en precisión 4-bit NF4 sobre el modelo base Qwen/Qwen3-14B, un transformer decoder-only de 14.000 millones de parámetros. El adaptador se aplica sobre el modelo base congelado; no se redistribuyen los pesos completos, solo los del adaptador (repo de 0,3 GB). El entrenamiento se realizó en hardware de consumo/acceso gratuito: dos NVIDIA Tesla T4 en Kaggle.

La innovación técnica declarada es la calibración RLCD (Proper-Scoring-Rule Calibration, variante Brier-DPO), que ajusta las probabilidades emitidas por el modelo para que sean empíricamente calibradas, no solo correctas en la etiqueta. El corpus de entrenamiento es Jev-Corpus-v1, con evaluación en un split disjunto no visto (n=150). El modelo produce tres primitivas: noul (juicio booleano con probabilidad calibrada y anclas de evidencia), choice (triaje categórico entre fast, strong y reasoning con confianza calibrada) y score (puntuación de gobernanza/riesgo acotada en [0,1] con confianza y anclas). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset más allá de los dominios evaluados.

## Capacidades

- Generación de JSON estricto conforme a tres esquemas tipados (noul, choice, score), con validez de esquema declarada del 98,67 % en el split de evaluación.
- Decisiones booleanas calibradas (noul): emite decisión, probabilidad en [0,1] y anclas de evidencia.
- Triaje categórico (choice): clasifica en fast, strong o reasoning con confianza calibrada.
- Puntuación de gobernanza y riesgo (score): valor acotado en [0,1] con confianza y anclas de evidencia.
- Calibración probabilística: ECE de 0,0753 y AUROC de 0,9213 en noul según la model card.
- Compactación de contexto: dominio noul_compaction_keep con precisión del 76,7 % y probabilidad media de mantener de 0,6781.
- Puerta de seguridad (noul_safety_gate): precisión del 83,3 % en el dominio evaluado.
- Retención de razonamiento: precisión del 90,0 % en el dominio reasoning_retention.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está orientado a decisiones de sistema 1, no a cadenas de razonamiento largas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: modo de decisión estructurada con calibración de probabilidades; no se mencionan visión ni audio.

## Casos de uso

- Enrutamiento de consultas en pipelines de atención al cliente: el modelo emite la primitiva choice para clasificar cada consulta en fast, strong o reasoning, permitiendo derivar peticiones simples a modelos pequeños y reservar modelos grandes para las complejas. Es adecuado por su alta validez JSON (96,7 % en choice_routing) y su baja latencia declarada (3.420 ms de media).
- Puerta de seguridad en producción: usar noul_safety_gate para decidir si una respuesta o acción generada por otro modelo debe bloquearse, con una probabilidad calibrada que permite fijar umbrales de riesgo auditables (precisión del 83,3 % en el dominio evaluado).
- Compactación de contexto en agentes de larga duración: aplicar noul_compaction_keep para decidir qué fragmentos de memoria conservar o descartar, con una probabilidad media de mantener de 0,6781 que evita el colapso de contexto descrito en la model card.
- Puntuación de riesgo y gobernanza: usar la primitiva score para asignar un valor acotado en [0,1] a operaciones sensibles (por ejemplo, aprobación de transacciones o moderación de contenido), con MAE declarado de 0,0 en el dominio score_governance.
- Filtrado previo en pipelines RAG: decidir con noul si un documento recuperado es relevante antes de pasarlo a un modelo generador, reduciendo coste y latencia del pipeline.
- Auditoría de decisiones automatizadas: al emitir anclas de evidencia junto a cada decisión, el modelo facilita el registro y la revisión posterior de por qué se tomó cada decisión en sistemas sujetos a cumplimiento.
- Triaje de tickets de soporte técnico: combinar choice y score para priorizar incidencias según urgencia y riesgo, con confianza calibrada que permite escalar automáticamente los casos inciertos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre el split de evaluación disjunto Jev-Corpus-v1 (n=150):

| Metrica | Modelo base (antes) | Aachal (despues) | Objetivo |
|---|---|---|---|
| Validez de esquema JSON | 0,0 | 0,9867 | >= 0,99 |
| Expected Calibration Error (ECE) | 1,0 | 0,0753 | <= 0,05 |
| Brier score (noul) | 1,0 | 0,1166 | <= 0,14 |
| AUROC (noul) | 0,5 | 0,9213 | >= 0,88 |
| Macro F1 | 0,0 | 0,5428 | >= 0,82 |
| Probabilidad media de mantener positivo | 0,0 | 0,6781 | >= 0,55 |
| MAE de gobernanza (score) | 1,0 | 0,0 | <= 0,15 |
| ECE de choice | 1,0 | 0,3072 | <= 0,08 |
| Latencia media de inferencia (ms) | 12.416,7 | 3.420,5 | Sistema 1 rápido |

Desglose por dominio (tras el ciclo 1):

| Dominio | JSON valido (%) | Precision / tolerancia 15 % | Probabilidad media positiva |
|---|---|---|---|
| choice_routing | 96,7 | 43,3 | No aplica |
| noul_compaction_keep | 100,0 | 76,7 | 0,6781 |
| noul_safety_gate | 96,7 | 83,3 | 0,7135 |
| reasoning_retention | 100,0 | 90,0 | 0,8067 |
| score_governance | 100,0 | 100,0 | No aplica |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB, pero la inferencia requiere cargar el modelo base Qwen3-14B completo.
- VRAM estimada para inferencia en FP16: en torno a 28 GB para los pesos del modelo base, más overhead de contexto; en 4-bit NF4, aproximadamente 8-9 GB para los pesos.
- GPU recomendadas: A100 40 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 ajustado o 8-bit; RTX 3090/4080 (16-24 GB) en 4-bit.
- Cabe en GPU de consumo: sí, en 4-bit NF4 en GPUs con 12-16 GB o más; el entrenamiento se realizó en dos Tesla T4 (16 GB cada una).
- Opciones de despliegue: al ser un adaptador PEFT, se puede cargar con la librería peft sobre transformers; para servicio en producción se puede fusionar el adaptador con el modelo base y servir con vLLM o TGI; llama.cpp y Ollama requerirían convertir los pesos fusionados a GGUF.
- Latencia declarada por el autor: 3.420,5 ms de media por inferencia (frente a 12.416,7 ms del modelo base), medida en el entorno de evaluación del autor; el throughput no está disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables directos en la misma categoría (motores de decisión estructurada calibrada). Se compara con su modelo base y con alternativas genéricas de la misma escala:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aachal-System-1-decision-model-14B | 14B (adaptador LoRA) | No disponible | Decision estructurada calibrada (JSON) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B (base) | 14B | No disponible en la informacion | Generacion de texto general | Apache 2.0 | Hugging Face |
| Alternativas de 14B con salida JSON | 14B | No disponible | Generacion general con formato | Variable | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de ciclo 1: según la model card, solo 4 de 8 puertas de calidad están superadas; choice_routing (precisión del 43,3 %) y el ECE de choice (0,3072 frente al objetivo de 0,08) quedan pendientes de refinamiento en el ciclo 2.
- La Macro F1 (0,5428) está muy por debajo del objetivo declarado (0,82), lo que indica un rendimiento limitado en clasificación equilibrada.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false en el model-index).
- La evaluación se realizó sobre un corpus propio (Jev-Corpus-v1) y no sobre benchmarks estándar, por lo que la comparabilidad con otros modelos es limitada.
- Idioma: solo inglés según la model card; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación: aunque el modelo emite JSON válido en el 98,67 % de los casos, la validez del esquema no garantiza la corrección semántica de la decisión ni de las anclas de evidencia.
- El modelo está diseñado para decisiones de sistema 1; no es adecuado para razonamiento multi-paso complejo ni para generación de texto abierto.
- Requiere cargar el modelo base Qwen3-14B, por lo que el coste de despliegue en VRAM es el de un modelo de 14B, no el de un adaptador ligero.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base Qwen3-14B.
- Advertencia de producción: al ser un checkpoint intermedio con puertas de calibración no superadas, no se recomienda su uso en producción sin una evaluación adicional sobre datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bhupati1998/Aachal
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Código, notebooks y documentación técnica: https://github.com/PRATHMESHTALHANDE/Tuning-LLM-to-Jev
- Cargador 4-bit del modelo base: https://huggingface.co/unsloth/Qwen3-14B-bnb-4bit
