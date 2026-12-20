# NajafAli01/biobert_routing_runs

## Resumen

`NajafAli01/biobert_routing_runs` es un modelo de clasificación de texto en inglés derivado de `dmis-lab/biobert-base-cased-v1.2` mediante ajuste fino supervisado con la librería Transformers. Se trata de un BERT-base cased especializado en dominio biomédico, con 108.314.117 parámetros, reentrenado sobre un conjunto de datos no identificado en la model card (el campo aparece como "None dataset") y orientado a tareas de enrutamiento o clasificación de textos clínicos.

El modelo se publica como un experimento de ajuste fino con métricas de evaluación declaradas por el autor: accuracy de 0,9833, F1 macro de 0,9833 y F1 ponderado de 0,9833, con una pérdida de validación de 0,2793 tras 3 épocas. Su relevancia práctica es limitada fuera del contexto específico de la tarea para la que fue entrenado, ya que la model card no documenta la naturaleza del dataset, las etiquetas ni el dominio de aplicación concreto.

El repositorio ocupa 7,8 GB, un tamaño inusualmente grande para un BERT-base (que en fp32 ronda los 430 MB), lo que sugiere la presencia de múltiples checkpoints o artefactos de entrenamiento además de los pesos finales. El modelo está etiquetado como compatible con text-embeddings-inference y endpoints, lo que facilita su despliegue como servicio de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional, base, cased) |
| Parametros totales | 108.314.117 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (BioBERT-base usa habitualmente 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (el modelo base BioBERT es en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a BERT-base cased, con 12 capas de encoder, atención multi-cabeza bidireccional y representaciones contextuales preentrenadas sobre corpus biomédicos (PubMed y PMC) en el modelo base `dmis-lab/biobert-base-cased-v1.2`. Sobre esa base se aplicó un ajuste fino con cabeza de clasificación de secuencia para una tarea de clasificación de texto, presumiblemente de enrutamiento (routing) según el nombre del repositorio.

El entrenamiento se realizó con los siguientes hiperparámetros: learning rate de 2e-5, tamaño de lote de entrenamiento de 16, tamaño de lote de evaluación de 32, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal con 45 pasos de warmup, 3 épocas, precisión mixta nativa (AMP) y label smoothing de 0,05. La evolución por épocas fue: época 1 con pérdida de validación 0,4280 y accuracy 0,9067; época 2 con 0,2941 y 0,97; época 3 con 0,2793 y 0,9833. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO (en un modelo de clasificación no sería lo habitual).

## Capacidades

- Clasificación de texto de secuencia completa (pipeline `text-classification`).
- Generación de embeddings contextuales de tokens y de secuencia, aprovechables para tareas downstream.
- Especialización en vocabulario y terminología biomédica heredada de BioBERT.
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face.
- No dispone de soporte de tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe no documentada; el modelo base es en inglés.

## Casos de uso

- Enrutamiento de documentos clínicos: el modelo puede clasificar informes, notas clínicas o resúmenes médicos en categorías predefinidas (por ejemplo, especialidad o tipo de documento) y dirigirlos al flujo de trabajo adecuado, aprovechando su ajuste específico sobre la tarea de routing.
- Clasificación de consultas en sistemas de triaje: integrar el modelo en un pipeline de atención sanitaria para asignar prioridad o departamento a textos breves de pacientes, con la ventaja de un coste de inferencia bajo al ser un BERT-base.
- Filtrado de literatura biomédica: usar el modelo como clasificador binario o multiclase para cribar abstracts de PubMed según relevancia para un tema concreto, dado su preentrenamiento en dominio biomédico.
- Extracción de señales en registros electrónicos de salud: etiquetar fragmentos de historia clínica para tareas de codificación o detección de eventos, siempre que las etiquetas coincidan con las de entrenamiento.
- Servicio de inferencia de baja latencia: desplegar el modelo con text-embeddings-inference o endpoints para clasificación en tiempo real, ya que 108 M de parámetros caben holgadamente en cualquier GPU consumer.
- Componente de un pipeline de agentes: utilizar el clasificador como router de intenciones o de dominios antes de invocar un LLM mayor, reduciendo coste y latencia en arquitecturas multi-modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluación no identificado):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,2793 |
| Accuracy | 0,9833 |
| F1 Macro | 0,9833 |
| F1 Weighted | 0,9833 |

Evolución durante el entrenamiento:

| Epoca | Paso | Training Loss | Validation Loss | Accuracy | F1 Macro | F1 Weighted |
|---|---|---|---|---|---|---|
| 1.0 | 150 | 0,4562 | 0,4280 | 0,9067 | 0,9067 | 0,9067 |
| 2.0 | 300 | 0,3134 | 0,2941 | 0,9700 | 0,9700 | 0,9700 |
| 3.0 | 450 | 0,2561 | 0,2793 | 0,9833 | 0,9833 | 0,9833 |

El campo `model-index` del modelo está vacío (`results: []`), por lo que no hay resultados de benchmarks estándar (MMLU, GLUE, etc.) publicados. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos, más overhead de activaciones; en fp16/bf16 baja a unos 0,22 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU consumer de gama baja (GTX 1650, RTX 3050) y en CPU para cargas moderadas.
- Opciones de despliegue: Transformers, text-embeddings-inference, endpoints de Hugging Face, vLLM (soporte de embeddings/clasificación limitado), ONNX Runtime y TorchScript.
- Latencia y throughput: no disponibles en la información proporcionada; para un BERT-base en GPU moderna se esperan decenas de milisegundos por lote pequeño, pero no hay mediciones publicadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NajafAli01/biobert_routing_runs | 108,3 M | no disponible (base: 512) | Accuracy 0,9833 en eval propio no documentado | no disponible | Hugging Face |
| dmis-lab/biobert-base-cased-v1.2 | ~110 M | 512 | Resultados BioBERT publicados en NER/QA biomédico | Apache 2.0 (modelo base) | Hugging Face |
| dmis-lab/biobert-v1.1 | ~110 M | 512 | Resultados BioBERT publicados en NER/QA biomédico | Apache 2.0 | Hugging Face |
| google-bert/bert-base-cased | ~110 M | 512 | GLUE estándar publicado | Apache 2.0 | Hugging Face |

La comparativa con alternativas es aproximada: el modelo ajustado no publica resultados en benchmarks estándar, por lo que la comparación directa de rendimiento con los modelos base no es posible con los datos disponibles.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"), incluyendo descripción, usos previstos y datos de entrenamiento.
- El dataset de entrenamiento aparece como "None dataset" en la model card, por lo que no es posible verificar la naturaleza de las etiquetas, el dominio real ni la validez de las métricas reportadas.
- La licencia no está especificada en los metadatos del Hub; no se puede asumir uso comercial sin consultar al autor, aunque el modelo base BioBERT es Apache 2.0.
- Riesgo de sobreajuste y de alucinación de etiquetas fuera de la distribución de entrenamiento, dado que las métricas de validación (0,9833) provienen de un conjunto no documentado.
- El idioma de entrenamiento no está declarado; el modelo base es en inglés, por lo que el rendimiento en castellano no está garantizado.
- El tamaño del repositorio (7,8 GB) sugiere artefactos adicionales (checkpoints intermedios, optimizador) que pueden complicar la descarga y el despliegue; conviene inspeccionar los archivos antes de integrarlo en producción.
- No se han publicado resultados de benchmarks independientes ni evaluaciones externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NajafAli01/biobert_routing_runs
- Modelo base: https://huggingface.co/dmis-lab/biobert-base-cased-v1.2
- Paper de BioBERT (referencia del modelo base): https://arxiv.org/abs/1901.08746
- Repositorio BioBERT: https://github.com/dmis-lab/biobert
