# jatin5432/adaption_clinical_lab_handover

## Resumen

adaption_clinical_lab_handover es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante ajuste fino supervisado (SFT) sobre el modelo base mistralai/Mixtral-8x7B-Instruct-v0.1. Lo desarrolla el usuario jatin5432 utilizando AutoScientist, la herramienta de entrenamiento de Adaption Labs, y está orientado a tareas de traspaso de información en laboratorios clínicos (clinical lab handover). El adaptador se distribuye como pesos PEFT en safetensors y no como un modelo completo.

El modelo hereda del base una arquitectura de mezcla de expertos (MoE) con 46.700 millones de parámetros totales y 12.900 millones activos por token, junto con una ventana de contexto de 32.000 tokens. El adaptador añade 0,2 GB de pesos entrenados con rango LoRA 64, alpha 128 y dropout 0,05, aplicados a las proyecciones q_proj, k_proj, v_proj y o_proj.

Su relevancia es acotada: se trata de un experimento de adaptación de dominio muy específico (datos médicos y científicos) publicado sin pipeline declarado, sin descargas y con licencia "other". Resulta útil como ejemplo de flujo de trabajo AutoScientist y como adaptador especializado para evaluar en entornos clínicos, pero no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, adaptador LoRA sobre Mixtral-8x7B-Instruct-v0.1 |
| Parámetros totales | 46.700 millones (modelo base); adaptador LoRA de 0,2 GB |
| Parámetros activos | 12.900 millones por token (modelo base) |
| Longitud de contexto | 32.000 tokens (heredada del modelo base) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del base) |
| Idiomas soportados | inglés (en), francés (fr) |
| Licencia | other |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mixtral-8x7B-Instruct-v0.1, un transformer decoder-only con mezcla de expertos de tipo sparse: ocho expertos por capa, de los que dos se activan por token, con 46.700 millones de parámetros totales y 12.900 millones activos. El adaptador LoRA modifica únicamente las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) con rango 64, alpha 128 y dropout 0,05.

El entrenamiento se realizó con SFT en formato chat, sin entrenar sobre las entradas (train_on_inputs false), durante 6 épocas con tamaño de lote máximo, learning rate 0,00025, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max_grad_norm 1 y ratio mínimo de learning rate 0,1. El dataset contiene 5.309 filas con distribución de dominios: medicina (56%), ciencia (13%), escritura-edición-comunicación (9%), tecnología (7%), análisis de datos y visualización (4%), legal (2%), académico-educación (2%), corporativo-negocio (2%), gobernanza (2%), cultura (1%) e historia (1%). No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés y francés, heredada del modelo base Mixtral-8x7B-Instruct.
- Razonamiento y conocimiento especializado en dominio médico y científico, reforzado por el adaptador.
- Redacción de traspasos clínicos de laboratorio (clinical lab handover), tarea objetivo del entrenamiento.
- Soporte de conversaciones multi-turno en formato chat.
- Capacidad de tool calling y function calling heredada del base (no verificada específicamente en el adaptador).
- Razonamiento multi-paso y uso como agente, sujeto a las capacidades del modelo base.
- Capacidades multilingües limitadas a inglés y francés según la model card.

## Casos de uso

- Traspaso de turnos en laboratorio clínico: el adaptador está entrenado específicamente para generar resúmenes estructurados de traspaso entre turnos, con datos médicos que representan el 56% del dataset.
- Resumen de resultados analíticos: puede condensar paneles de laboratorio y observaciones en informes concisos, aprovechando el dominio científico del entrenamiento.
- Asistencia documental en entornos sanitarios: redacción y edición de notas técnicas y comunicaciones internas, apoyándose en el 9% de datos de escritura-edición-comunicación.
- Soporte a la revisión de literatura científica: el 13% de datos científicos permite generar síntesis de artículos o notas técnicas en inglés y francés.
- Análisis exploratorio de datos clínicos: el 4% de datos de análisis y visualización habilita la generación de descripciones y guiones de análisis.
- Prototipado de asistentes conversacionales bilingües (inglés/francés) en contextos médicos, desplegando el adaptador fusionado sobre el base con transformers y PEFT.
- Evaluación comparativa de adaptadores LoRA: sirve como referencia para medir la ganancia de un adaptador de dominio frente al base en tareas médicas.

## Benchmarks y rendimiento

La model card reporta únicamente una tasa de victoria frente al modelo base en el dominio médico, medida sobre un conjunto de test retenido en distribución y un conjunto específico de dominio:

| Dominio | Win rate vs. modelo base |
|---|---|
| medical | 90% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB, pero requiere cargar el modelo base Mixtral-8x7B-Instruct completo para inferencia.
- VRAM estimada en precisión completa (bf16): aproximadamente 93 GB para los pesos del base, más overhead de activaciones y KV cache.
- VRAM estimada con cuantización de 4 bits: aproximadamente 24-28 GB, viable en una RTX 4090 (24 GB) con margen ajustado o en una A6000 (48 GB).
- GPU recomendadas: A100 80 GB, H100 80 GB o múltiples RTX 4090 para bf16; una sola RTX 4090 o A6000 para cuantización 4 bits.
- Opciones de despliegue: transformers + PEFT (con merge_and_unload para fusionar el adaptador), vLLM, TGI y llama.cpp/Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_clinical_lab_handover (este) | 46,7B totales / 12,9B activos + LoRA | 32.000 | other | Hugging Face, 0 descargas |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 46,7B totales / 12,9B activos | 32.000 | Apache 2.0 | Hugging Face, ampliamente usado |
| mistralai/Mistral-7B-Instruct-v0.2 | 7,2B | 32.000 | Apache 2.0 | Hugging Face, muy extendido |
| meta-llama/Llama-3-8B-Instruct | 8B | 8.000 | Llama 3 Community License | Hugging Face, muy extendido |

El adaptador no aporta una mejora medible fuera del dominio médico y su licencia "other" es más restrictiva que la Apache 2.0 del base. Para tareas generales, el modelo base sin adaptador o alternativas densas de menor tamaño resultan más prácticos y económicos en despliegue.

## Limitaciones y advertencias

- Licencia "other" sin texto detallado en la información disponible: es necesario revisar los términos antes de cualquier uso comercial.
- El adaptador solo modifica las proyecciones de atención; no se ha validado su comportamiento fuera del dominio médico.
- Riesgo de alucinación inherente al modelo base, especialmente crítico en contexto clínico; requiere supervisión humana.
- Idiomas limitados a inglés y francés; no se garantiza un rendimiento adecuado en castellano.
- Dataset de entrenamiento pequeño (5.309 filas) y con fuerte sesgo hacia medicina (56%), lo que puede degradar el rendimiento en otros dominios.
- No se han publicado benchmarks estándar ni evaluaciones de sesgo; el único dato es una win rate del 90% en dominio médico.
- Sin pipeline declarado, sin descargas y con fecha de creación futura en los metadatos (2026-12-09): la trazabilidad y reproducibilidad no están garantizadas.
- El despliegue exige cargar el modelo base completo, con requisitos de VRAM elevados pese al reducido tamaño del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jatin5432/adaption_clinical_lab_handover
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- Adaption Labs: https://adaptionlabs.ai
