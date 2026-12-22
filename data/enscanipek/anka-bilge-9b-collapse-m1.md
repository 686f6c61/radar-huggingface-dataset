# enscanipek/ANKA-Bilge-9B-Collapse-M1

## Resumen

ANKA-Bilge-9B-Collapse-M1 es un adaptador LoRA de investigación publicado por enscanipek sobre el modelo base enscanipek/ANKA-Bilge-9B-M0, un modelo de 9.000 millones de parámetros de la familia Qwen3 adaptado al turco. El repositorio no distribuye pesos completos, sino un adaptador PEFT de 47.185.920 parámetros (180,06 MiB en FP32, 504 tensores) que debe aplicarse sobre la versión fusionada M0.

El modelo forma parte de un estudio controlado sobre el fenómeno de colapso de modelos (*model collapse*) en entrenamiento recursivo: tras una pasada de ajuste supervisado sobre continuaciones sintéticas generadas por el propio modelo (8.192 ejemplos, prefijo de 48 tokens, hasta 128 tokens objetivo), la NLL de validación sobre documentos humanos retenidos sube de 0,8890 (M0) a 0,9996 (Collapse M1), frente a 0,9370 del brazo de control Guard M1, que añade regularización KL hacia el profesor M0 fijo.

Es relevante porque cuantifica de forma reproducible la degradación que introduce el entrenamiento recursivo sobre texto sintético en un modelo de 9B, con un diseño experimental que aísla la procedencia de los objetivos (D1 idéntico entre brazos) y publica intervalos bootstrap pareados. No es un modelo de chat ni un modelo listo para producción: es un artefacto de investigación sobre dinámica de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) con adaptador LoRA; 36 capas |
| Parametros totales | 9B en el modelo base M0; adaptador LoRA de 47.185.920 parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa prefijos de 48 tokens y objetivos de hasta 128 tokens) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en FP32; base en FP16) |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (adaptador PEFT/LoRA en `student/adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3 de 9B parámetros, un transformer causal denso con 36 capas. El adaptador LoRA tiene rango 16, alpha 32, dropout 0 y se aplica a las proyecciones q, k, v, o, gate, up y down en las 36 capas. El adaptador se entrena en FP32 sobre una base FP16 congelada, en dos GPU Tesla T4.

El entrenamiento de Collapse M1 usa 8.192 continuaciones sintéticas con prefijo de 48 tokens y hasta 128 tokens objetivo, generadas con temperatura 0,8, top-p 0,9 y sin penalización de repetición. La función de pérdida es entropía cruzada con tasa de aprendizaje 1 × 10⁻⁴, optimizador AdamW con weight decay 0,01, gradient clipping 1,0, 512 actualizaciones, batch 16, microbatch 2 y semilla 2204, con 1.048.576 objetivos puntuados. El brazo de control Guard M1 usa los mismos datos D1 pero añade una penalización KL forward desde el profesor M0 fijo a temperatura 1 (ponderada por 0,25) y una tasa de aprendizaje menor; según la model card, esa diferencia de tasa impide aislar la contribución pura de la KL.

El estudio proviene de documentos de Turkish Wiki-40B: tras M0, los prefijos humanos aportan contexto y solo las continuaciones generadas contribuyen como objetivos. Los brazos Collapse y Guard generan sus propios datos en cada generación (M1, M2, M3), partiendo siempre del mismo LoRA inicial sobre el M0 fusionado.

## Capacidades

- Generación de texto en turco (continuación de texto, *causal LM*).
- Completado de texto a partir de prefijos cortos (48 tokens en el régimen de entrenamiento).
- Modelado de lenguaje y evaluación de perplejidad sobre texto turco.
- No es un modelo de chat: no hay formato de conversación ni ajuste por instrucciones.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento (*thinking*) ni capacidades de visión o audio.
- Capacidad multilingüe limitada al turco según la model card.

## Casos de uso

- Investigación sobre colapso de modelos: servir como punto de referencia M1 en una curva de degradación recursiva (M0 → M1 → M2 → M3) para medir cómo evoluciona la NLL sobre texto humano retenido tras cada generación sintética.
- Estudio de regularización KL en entrenamiento recursivo: comparar directamente Collapse M1 con Guard M1 sobre el mismo conjunto D1 para evaluar el efecto de anclar al profesor M0.
- Reproducción de experimentos de ajuste fino con LoRA: el repositorio publica configuración, hashes y registro de entrenamiento (512 actualizaciones, batch 16, semilla 2204), lo que permite reconstruir el adaptador en hardware modesto (dos T4).
- Evaluación de perplejidad en turco: usar el checkpoint para calcular NLL y PPL sobre paneles de documentos turcos y comparar con M0 y con los brazos Guard.
- Análisis de procedencia de datos sintéticos: el diseño con D1 byte-idéntico entre brazos permite estudiar el efecto de la receta de entrenamiento separado de la fuente de los objetivos.
- Docencia y divulgación sobre dinámica de entrenamiento: ilustrar con números concretos (NLL 0,8890 → 0,9996; PPL 2,4327 → 2,7171) qué significa el colapso de modelos en un LM de 9B.

## Benchmarks y rendimiento

La model card publica NLL media y perplejidad sobre un panel de validación de 1.024 documentos turcos (175 objetivos por documento), no benchmarks estándar como MMLU o HumanEval.

| Checkpoint | NLL media | PPL | Objetivos de entrenamiento |
|---|---:|---:|---|
| Reference M0 | 0,8890 | 2,4327 | Texto humano |
| Collapse M1 | 0,9996 | 2,7171 | D1 compartido |
| Guard M1 | 0,9370 | 2,5524 | D1 compartido |
| Collapse M2 | 1,2506 | 3,4924 | D2 de Collapse M1 |
| Guard M2 | 0,9829 | 2,6721 | D2 de Guard M1 |
| Collapse M3 | 1,5000 | 4,4816 | D3 de Collapse M2 |
| Guard M3 | 0,9978 | 2,7123 | D3 de Guard M2 |

La comparación principal (Guard M3 menos Collapse M3) da una diferencia de NLL de −0,50219 nats por token, con intervalo bootstrap pareado al 95 % de −0,51674 a −0,48773. La perplejidad es exp(NLL media). Los autores advierten de que las comparaciones deben hacerse dentro de esta familia, porque la tokenización y la evaluación difieren del estudio de Qwen. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 180,06 MiB en FP32; el modelo base M0 de 9B en FP16 requiere aproximadamente 18 GB de VRAM, y en cuantización de 8 bits o 4 bits bajaría a rangos de 9-10 GB y 5-6 GB respectivamente (estimación orientativa, no publicada por el autor).
- GPU recomendadas: el entrenamiento se realizó en dos Tesla T4 (16 GB cada una) en FP16 base y FP32 LoRA; para inferencia del modelo fusionado se recomienda A100, H100 o L40S para servicio, y RTX 4090 (24 GB) para uso local en FP16.
- Cabe en GPU de consumo: sí, en RTX 4090 en FP16; en GPUs de 12-16 GB requeriría cuantización del modelo base fusionado.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3, puede servirse con vLLM o TGI tras fusionar el adaptador con el M0; para entornos locales, llama.cpp/Ollama tras convertir el modelo fusionado a GGUF. La carga debe respetar el orden indicado: fusionar M0 en la base FP16 fijada y después adjuntar solo este estudiante desde `student/`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANKA-Bilge-9B-Collapse-M1 | 9B + LoRA 47,2M | no disponible | NLL 0,9996 / PPL 2,7171 (panel turco) | bilge-community-1.0 | Hugging Face (adaptador) |
| ANKA-Bilge-9B-Guard-M1 | 9B + LoRA 47,2M | no disponible | NLL 0,9370 / PPL 2,5524 (panel turco) | bilge-community-1.0 | Hugging Face (adaptador) |
| ANKA-Bilge-9B-M0 | 9B | no disponible | NLL 0,8890 / PPL 2,4327 (panel turco) | bilge-community-1.0 | Hugging Face (pesos fusionados) |
| Qwen3-8B/9B base | ~8-9B | no disponible en la información | no comparable directamente (otra tokenización y evaluación) | según el modelo Qwen3 original | Hugging Face |

La comparativa relevante es interna a la familia ANKA: Collapse M1 frente a Guard M1 y a la referencia M0, con el mismo panel de validación y la misma tokenización.

## Limitaciones y advertencias

- No es un modelo de chat ni está ajustado por instrucciones; solo completa texto en turco.
- El checkpoint muestra degradación medible respecto a M0 (NLL 0,8890 → 0,9996; PPL 2,4327 → 2,7171) por el entrenamiento sobre objetivos sintéticos propios; no debe usarse como sustituto de M0 en tareas de calidad.
- La comparación Collapse frente a Guard no aísla la contribución de la KL, porque los brazos también difieren en la tasa de aprendizaje.
- Las pruebas de generación y preferencia solo cubren M0 y los dos extremos M3; no se interpolaron tasas de generación intermedias para M1.
- El orden de carga es crítico: primero fusionar M0 en la base FP16 fijada y después adjuntar solo este adaptador; cargarlo sobre Bilge sin adaptar o apilar estudiantes anteriores invalida el experimento.
- Licencia bilge-community-1.0: es una licencia comunitaria con términos propios; conviene revisar el archivo LICENSE antes de cualquier uso comercial.
- Sesgos conocidos y riesgo de alucinación: no documentados específicamente en la información disponible, aunque son esperables en un LM causal de 9B entrenado sobre Wiki-40B turco.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M1
- Modelo base M0: https://huggingface.co/enscanipek/ANKA-Bilge-9B-M0
- Brazo de control Guard M1: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M1
- Endpoint Collapse M3: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M3
- Colección ANKA Guard (mitigación de colapso): https://huggingface.co/collections/enscanipek/anka-guard-model-collapse-mitigation-6b280c7c4ebe9eb3b732ca0a
- Research Atlas (Space): https://huggingface.co/spaces/enscanipek/anka-guard
- Código: https://github.com/enscanipek/anka-guard
- Paquete PyPI: https://pypi.org/project/anka-guard/0.1.1/
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Turkish Wiki-40B: https://huggingface.co/datasets/google/wiki40b
