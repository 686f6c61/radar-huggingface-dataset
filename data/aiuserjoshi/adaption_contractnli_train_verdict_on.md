# aiUserJoshi/adaption_contractnli_train_verdict_on

## Resumen

`adaption_contractnli_train_verdict_on` es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `Qwen/Qwen3-4B-Base`, publicado por el usuario aiUserJoshi. No es un modelo completo, sino un conjunto de pesos adicionales que modifican el comportamiento del base para una tarea muy concreta: la clasificación de contratos en el marco del dataset ContractNLI, en su variante de veredicto (verdict). El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con la herramienta AutoScientist de Adaption Labs.

El interés de esta ficha es limitado pero claro: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a un dominio 100 % legal y a una tarea de clasificación binaria o de veredicto sobre cláusulas contractuales. Su relevancia radica en servir como ejemplo reproducible de un pipeline de adaptación LoRA con hiperparámetros documentados y de cómo especializar un modelo de 4B parámetros en una tarea jurídica concreta sin reentrenar el modelo completo.

El adaptador se guarda en FP32 (los pesos LoRA se conservan como tensores float32 de precisión completa) y el repositorio ocupa 0,5 GB. No se proporcionan datos de benchmarks numéricos, ni de idiomas soportados, ni de longitud de contexto específica del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Base |
| Parametros totales | no disponible (adaptador LoRA; r=64, alpha=128 sobre el base de 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-4B-Base) |
| Tipos de cuantizacion | no disponible (adaptador guardado en FP32; el base admite las cuantizaciones de Qwen3-4B-Base) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado sobre los módulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj` del modelo base Qwen3-4B-Base. El entrenamiento se realizó con SFT en precisión mixta BF16, manteniendo los pesos entrenables LoRA como pesos maestros FP32 y guardando el adaptador directamente en FP32 sin cuantización. Los hiperparámetros documentados incluyen 5 épocas, batch size máximo, learning rate 1e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,1, weight decay 0,01, max grad norm 1, lora_dropout 0 y `train_on_inputs` desactivado.

Los datos de entrenamiento consisten en 6.067 filas adaptadas con distribución de dominio 100 % legal, correspondientes al dataset `contractnli_train_verdict_only`. El formato de datos es de chat. La evaluación se realizó sobre un conjunto de test held-out in-distribution y sobre un conjunto de test más amplio del dominio específico para medir generalización, aunque los resultados no se presentan como cifras numéricas en la información disponible.

## Capacidades

- Clasificación de veredictos sobre cláusulas contractuales en el marco de ContractNLI (tarea de inferencia de lenguaje natural sobre contratos).
- Generación de texto y razonamiento heredados del modelo base Qwen3-4B-Base.
- Soporte de conversación multi-turno en formato chat, ya que el entrenamiento usó `data_format: chat`.
- Capacidad de ser fusionado con el base mediante `merge_and_unload()` para inferencia más rápida.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Clasificación de cláusulas en contratos legales: el adaptador está entrenado específicamente para emitir un veredicto sobre cláusulas de contratos en el esquema ContractNLI, por lo que puede integrarse en un pipeline de revisión documental para etiquetar automáticamente cláusulas como implicadas o no implicadas.
- Revisión previa de contratos en despachos: un flujo que extraiga cláusulas de un PDF, las pase por el adaptador y genere un veredicto preliminar que un abogado revisa después, reduciendo el tiempo de triaje.
- Automatización de due diligence: procesamiento por lotes de contratos históricos para clasificar cláusulas y construir un índice de riesgos contractuales.
- Extracción de información en pipelines de compliance: el adaptador puede servir como clasificador intermedio que alimente un sistema de alertas cuando una cláusula concreta cumple ciertos criterios.
- Investigación en NLP jurídico: reproducción de experimentos de adaptación LoRA sobre ContractNLI con hiperparámetros documentados, útil para comparar metodologías de fine-tuning.
- Prototipado de asistentes legales: combinado con el base Qwen3-4B-Base, puede usarse en demos de asistentes que respondan preguntas sobre contratos con un sesgo hacia el dominio legal.
- Evaluación de generalización: el adaptador y su configuración sirven como punto de partida para estudiar cómo se transfiere un LoRA entrenado en un subconjunto de ContractNLI a otros conjuntos del dominio legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona evaluación sobre un conjunto held-out in-distribution y un conjunto de test de dominio más amplio, con gráficas de métricas de entrenamiento y win rates, pero no se incluyen cifras numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en FP32 ocupa aproximadamente 0,5 GB; el modelo base Qwen3-4B-Base en BF16 requiere alrededor de 8-9 GB de VRAM, y en cuantización de 4 bits puede bajar a unos 2,5-3 GB. La VRAM total depende del base, no del adaptador.
- GPU recomendadas: el base de 4B cabe en GPUs consumer como RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 4080 (16 GB) en BF16; en cuantización 4 bits cabe en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Cabe en consumer GPU: sí, siempre que se use el base en BF16 o cuantizado; el adaptador por sí solo es ligero.
- Opciones de despliegue: transformers + peft (según el ejemplo de la model card), fusión con `merge_and_unload()` para usar el modelo fusionado con vLLM, llama.cpp u Ollama si se convierte a GGUF; TGI no está documentado para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_contractnli_train_verdict_on | LoRA r=64 sobre Qwen3-4B-Base | no disponible | other | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Base | 4B | no disponible | no disponible en la informacion | Hugging Face, modelo base publico |
| Adaptadores LoRA similares para ContractNLI | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores comparables en la búsqueda proporcionada. La comparación más directa es con el modelo base Qwen3-4B-Base, del que este adaptador hereda arquitectura y contexto, y al que especializa en la tarea de veredicto sobre ContractNLI.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente con datos del dominio legal (100 % legal) y sobre un único dataset (ContractNLI, variante verdict), por lo que su generalización fuera de ese dominio es muy limitada.
- No se documentan sesgos conocidos, pero al tratarse de un modelo entrenado en contratos, puede heredar sesgos del corpus legal utilizado.
- Riesgo de alucinación: heredado del modelo base Qwen3-4B-Base; el adaptador no lo elimina y puede amplificarlo en tareas fuera de su dominio.
- Longitud de contexto e idiomas soportados no disponibles en la información proporcionada; se asumen los del base, pero no se confirma.
- Licencia "other": no se especifican los términos exactos de uso comercial; es necesario consultar el repositorio del autor antes de usarlo en producción.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, lo que indica que no ha sido validado por la comunidad.
- El adaptador se guarda en FP32, lo que aumenta el tamaño del repositorio (0,5 GB) frente a un adaptador cuantizado, aunque facilita la fusión con el base.
- No se proporcionan métricas numéricas de evaluación, por lo que no es posible verificar su rendimiento real frente al base sin ejecutar evaluaciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/aiUserJoshi/adaption_contractnli_train_verdict_on
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Adaption Labs: https://adaptionlabs.ai
