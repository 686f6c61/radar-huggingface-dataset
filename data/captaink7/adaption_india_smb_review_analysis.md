# captaink7/adaption_india_smb_review_analysis

## Resumen

`adaption_india_smb_review_analysis` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `google/gemma-3-4b-pt`, desarrollado por el usuario captaink7 mediante la plataforma AutoScientist de Adaption Labs. Se trata de un ajuste fino supervisado (SFT) orientado a una tarea muy concreta: el análisis de reseñas de pequeñas y medianas empresas (SMB) del mercado indio, según indica el nombre del repositorio y la distribución de datos de entrenamiento (dominio corporate-business al 100%).

El modelo no es un modelo independiente, sino un conjunto de pesos de adaptador de aproximadamente 0,3 GB que deben combinarse con el Gemma 3 de 4.000 millones de parámetros para funcionar. Su relevancia es limitada y de nicho: se publica como experimento de Adaption Labs para demostrar su flujo de entrenamiento automático, con cero descargas y cero interacciones en el momento de la consulta, y sin pipeline declarado.

Por su naturaleza (adaptador de tarea específica sobre un base preentrenado, entrenado con solo 789 filas), debe considerarse un artefacto experimental antes que un modelo de producción. La información pública disponible es escasa y se limita a la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (base: google/gemma-3-4b-pt) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA tiene un tamaño de repo de 0,3 GB (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Gemma 3; no confirmada por el autor) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones de Gemma 3) |
| Idiomas soportados | en (inglés) |
| Licencia | other (licencia no especificada; el base Gemma 3 tiene su propia licencia) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, librería peft) |

## Arquitectura y entrenamiento

El adaptador se entrena con SFT sobre el modelo base `google/gemma-3-4b-pt`, un transformer decoder-only de 4.000 millones de parámetros. La configuración LoRA usa rango r=32, alpha=64, dropout=0 y aplica las matrices de adaptación a los módulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. El entrenamiento se ejecutó durante 4 épocas con batch size máximo, learning rate de 5e-5, scheduler coseno con 0,5 ciclos, warmup ratio de 0,03, weight decay de 0,01, max_grad_norm de 1 y `train_on_inputs=false`. El formato de datos es de instrucciones.

El conjunto de entrenamiento consta de 789 filas de datos adaptados, con una distribución de dominio 100% corporate-business. No se especifica el número de tokens, la composición detallada del dataset ni si hubo etapas de RLHF o DPO (el método declarado es únicamente SFT). El autor indica que el modelo se evaluó sobre un conjunto de test retenido in-distribution y sobre un conjunto de test más amplio específico de dominio para medir generalización, pero no se aportan cifras numéricas en la información disponible.

## Capacidades

- Generación de texto en inglés mediante formato de instrucción crudo (`### Instruction:` / `### Response:`), ya que el base no incorpora plantilla de chat.
- Análisis de reseñas de pequeñas y medianas empresas en el contexto del mercado indio, según el dominio declarado del entrenamiento.
- Ajuste especializado por adaptador LoRA: puede combinarse con el base mediante `merge_and_unload()` para acelerar la inferencia.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades de visión ni audio (aunque el base Gemma 3 es multimodal, el adaptador se entrena sobre `gemma3_text` y no se confirma soporte de imagen).
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Análisis de opiniones de clientes de pymes indias: el adaptador puede clasificar y resumir reseñas en inglés de negocios locales, aprovechando el ajuste específico sobre datos corporate-business.
- Extracción de temas recurrentes en reseñas: útil para identificar quejas y elogios frecuentes en un conjunto de reseñas de una pyme concreta, con el formato de instrucción entrenado.
- Prototipado rápido de asistentes de atención al cliente para pymes: al ser un adaptador ligero (0,3 GB) sobre un base de 4B, permite iterar con bajo coste de almacenamiento y despliegue.
- Evaluación de pipelines de Adaption AutoScientist: sirve como ejemplo reproducible de entrenamiento SFT con LoRA para equipos que quieran replicar el flujo con sus propios datos.
- Investigación sobre ajuste fino de bajo rango: el adaptador documenta hiperparámetros completos (r=32, alpha=64, módulos objetivo) y puede usarse como referencia en experimentos de PEFT.
- Generación de informes estructurados a partir de reseñas: con `max_new_tokens` de 512 y temperatura 0,6, puede producir resúmenes y recomendaciones en formato de texto libre para un analista humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. El autor menciona evaluaciones sobre un test retenido in-distribution y un test específico de dominio, con gráficas de métricas de entrenamiento y de win rates, pero no se proporcionan cifras (MMLU, HumanEval, GSM8K u otras) en la información accesible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Gemma 3 de 4B en precisión completa requiere aproximadamente 8-10 GB; en cuantización de 4 bits puede reducirse a unos 3-4 GB. El adaptador añade un coste mínimo (0,3 GB en disco; tras el merge, se integra en el base).
- GPU recomendadas: A100, H100 o L40S para despliegues con concurrencia; RTX 4090 o RTX 3090 para uso individual en precisión completa o mixta.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 4 bits (por ejemplo, RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB).
- Opciones de despliegue: transformers + peft + accelerate (flujo documentado por el autor); tras el merge, el modelo resultante puede servirse con vLLM, TGI o llama.cpp si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_india_smb_review_analysis | 4B (base) + LoRA | no disponible | Adaptador LoRA sobre Gemma 3 | other | Hugging Face (0 descargas) |
| google/gemma-3-4b-pt | 4B | no disponible en esta ficha | Modelo base preentrenado | Gemma license | Hugging Face (ampliamente usado) |
| Adaptadores LoRA genéricos sobre Gemma 3 | 4B (base) + LoRA | depende del base | Adaptador PEFT | variable | Hugging Face |
| Modelos de análisis de opiniones especializados | variable | variable | Modelo completo o adaptador | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) para situar este adaptador frente a alternativas de la misma categoría. La comparación se limita a parámetros, tipo de artefacto y licencia.

## Limitaciones y advertencias

- Entrenado con solo 789 filas y un único dominio (corporate-business), por lo que la generalización fuera de reseñas de pymes indias es muy limitada.
- Idioma restringido al inglés; no se declara soporte de hindi ni de otras lenguas indias.
- Licencia "other" sin texto de licencia visible: es imprescindible revisar los términos antes de cualquier uso comercial, así como la licencia del base Gemma 3.
- Riesgo de alucinación elevado en un adaptador de tarea específica con pocos datos y sin evaluación numérica publicada.
- Sin pipeline declarado, cero descargas y cero likes: no hay evidencia de uso en producción ni validación comunitaria.
- El base no tiene plantilla de chat; el adaptador espera el formato crudo `### Instruction:` / `### Response:`, lo que puede provocar degradación si se usa con plantillas de chat estándar.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no debe asumirse que las herede del base sin verificación.
- Las gráficas de métricas y win rates se referencian en la model card pero no se aportan cifras, lo que impide auditar el rendimiento real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/captaink7/adaption_india_smb_review_analysis
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Adaption Labs (plataforma de entrenamiento): https://adaptionlabs.ai
- Librería PEFT: https://github.com/huggingface/peft
