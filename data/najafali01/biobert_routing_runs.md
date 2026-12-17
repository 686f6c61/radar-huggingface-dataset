# NajafAli01/biobert_routing_runs

## Resumen

`NajafAli01/biobert_routing_runs` es un modelo de clasificación de texto en inglés basado en `dmis-lab/biobert-base-cased-v1.2`, un BERT con vocabulario y entrenamiento adaptados al dominio biomédico. El autor, NajafAli01, lo ha publicado como artefacto de un ajuste fino (fine-tuning) mediante el `Trainer` de Hugging Face, con 108.314.117 parámetros y pesos en formato safetensors.

El modelo resuelve una tarea de clasificación supervisada (el nombre sugiere enrutamiento de consultas o documentos, aunque la model card no lo especifica). Su relevancia es limitada: se trata de un experimento personal sin documentación técnica, sin dataset declarado y sin descargas ni valoraciones en el Hub. Aun así, reporta métricas de evaluación muy altas (accuracy y F1 macro de 0,9867) sobre un conjunto de validación no identificado.

Por su tamaño (108M parámetros, arquitectura BERT base) y su naturaleza de clasificador, es un modelo ligero que puede ejecutarse en CPU o en GPU de gama baja, pero su aplicabilidad en producción queda condicionada por la ausencia de información sobre los datos de entrenamiento, las etiquetas y la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base cased, adaptado al dominio biomédico |
| Parametros totales | 108.314.117 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BioBERT v1.2 usa 512 tokens, dato no confirmado en la ficha) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión completa; cuantización no documentada) |
| Idiomas soportados | No disponibles (el modelo base es en inglés) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `dmis-lab/biobert-base-cased-v1.2`, un BERT base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, ~110M parámetros) preentrenado con corpus biomédicos como PubMed y PMC. Sobre esa base se ha aplicado un ajuste fino con una cabeza de clasificación de secuencias, generando un modelo `BertForSequenceClassification` de 108.314.117 parámetros.

El entrenamiento se realizó con los siguientes hiperparámetros: learning rate 2e-05, batch de entrenamiento 16, batch de evaluación 32, semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal con 45 pasos de warmup, 3 épocas, precisión mixta nativa (AMP) y label smoothing de 0,05. El dataset de entrenamiento aparece como `None` en la model card, por lo que se desconoce su composición, tamaño y número de etiquetas. No se menciona RLHF, DPO ni técnicas de alineación; es un ajuste supervisado clásico.

## Capacidades

- Clasificación de texto (pipeline `text-classification`) sobre secuencias en inglés.
- Representaciones contextuales de dominio biomédico heredadas de BioBERT.
- Ajuste fino supervisado para una tarea concreta de enrutamiento o categorización (según el nombre del repositorio).
- No soporta generación de texto, tool calling, function calling ni razonamiento multi-paso.
- No tiene modo de pensamiento (thinking), visión, audio ni capacidades multimodales.
- Capacidad multilingüe no documentada; el modelo base es monolingüe en inglés.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face según las etiquetas del Hub.

## Casos de uso

- Enrutamiento de consultas biomédicas: clasificar preguntas o documentos entrantes en categorías predefinidas (por ejemplo, especialidad médica o tipo de consulta) para dirigirlos al módulo o especialista adecuado. El modelo es adecuado por su dominio biomédico y su bajo coste de inferencia.
- Triaje de literatura científica: etiquetar resúmenes de PubMed en categorías temáticas antes de un pipeline de revisión sistemática, aprovechando el preentrenamiento sobre corpus biomédicos.
- Clasificación de tickets o incidencias en entornos sanitarios: asignar automáticamente solicitudes a departamentos o colas de soporte, con latencia baja al ser un modelo de 108M parámetros.
- Filtrado previo en pipelines de extracción de información: descartar o priorizar documentos antes de pasarlos a un modelo generativo más costoso, reduciendo el coste total del sistema.
- Moderación o etiquetado de contenido clínico: detectar categorías sensibles en textos médicos, siempre que las etiquetas del ajuste fino coincidan con las necesidades del caso.
- Prototipado académico: servir como línea base reproducible para experimentos de clasificación biomédica, dado que el autor documenta hiperparámetros y métricas de validación.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluación no identificado):

| Metrica | Valor |
|---|---|
| Loss (evaluación) | 0,2586 |
| Accuracy | 0,9867 |
| F1 Macro | 0,9867 |
| F1 Weighted | 0,9867 |

Evolución por época según la tabla de entrenamiento:

| Epoca | Step | Validation Loss | Accuracy | F1 Macro | F1 Weighted |
|---|---|---|---|---|---|
| 1 | 150 | 0,2566 | 0,9867 | 0,9867 | 0,9867 |
| 2 | 300 | 0,2624 | 0,9867 | 0,9867 | 0,9867 |
| 3 | 450 | 0,2586 | 0,9867 | 0,9867 | 0,9867 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, BLURB, etc.) en la información disponible. Las métricas anteriores provienen de un conjunto de validación no descrito y no son comparables con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB para los pesos (108M parámetros × 4 bytes), más overhead de activaciones; en fp16/bf16, unos 0,22 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequeños.
- GPU recomendadas para alto throughput: A100, H100 o L4 si se necesita servir muchas peticiones por segundo; para uso puntual, cualquier GPU con más de 2 GB de VRAM es suficiente.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints de Hugging Face; también es convertible a ONNX o cuantizable a int8 para CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por secuencia en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NajafAli01/biobert_routing_runs | 108,3M | No disponible | Clasificación de texto biomédico | No disponible | Hugging Face (0 descargas) |
| dmis-lab/biobert-base-cased-v1.2 | ~110M | 512 tokens | Modelo base biomédico (MLM) | Apache 2.0 (según el repo original) | Hugging Face |
| dmis-lab/biobert-v1.1 | ~110M | 512 tokens | Modelo base biomédico (MLM) | Apache 2.0 (según el repo original) | Hugging Face |
| google-bert/bert-base-cased | ~110M | 512 tokens | Modelo base general en inglés | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos base de la misma familia; no se dispone de datos de rendimiento comparables porque el ajuste fino no reporta benchmarks públicos ni dataset identificable.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"); no hay descripción de la tarea, las etiquetas ni el dataset.
- El dataset de entrenamiento aparece como `None`, por lo que no se puede evaluar la calidad, el sesgo ni la representatividad de los datos.
- Las métricas de 0,9867 de accuracy y F1 son sospechosamente altas y provienen de un conjunto de validación no descrito; podrían reflejar un problema trivial o un conjunto muy pequeño. No deben tomarse como indicador de rendimiento general.
- La licencia no está disponible, lo que impide determinar si el uso comercial está permitido. El modelo base BioBERT se distribuye bajo Apache 2.0, pero el ajuste fino no declara licencia propia.
- El modelo es monolingüe en inglés (heredado de BioBERT cased) y no está pensado para castellano ni para otros idiomas.
- No hay información sobre sesgos; al ser un modelo biomédico ajustado con datos desconocidos, puede heredar sesgos de los corpus de PubMed y PMC.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificaciones erróneas en dominios alejados de los datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 valoraciones, y un tamaño de 5,2 GB que sugiere la presencia de checkpoints intermedios; conviene revisar el contenido antes de usarlo en producción.
- No se recomienda su uso en producción sin validar previamente el modelo sobre un conjunto de datos propio y verificar la coherencia de las etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NajafAli01/biobert_routing_runs
- Modelo base BioBERT v1.2: https://huggingface.co/dmis-lab/biobert-base-cased-v1.2
- Repositorio BioBERT (DMIS-Lab): https://github.com/dmis-lab/biobert
- Paper BioBERT: https://arxiv.org/abs/1901.08746
- Librería transformers: https://github.com/huggingface/transformers
