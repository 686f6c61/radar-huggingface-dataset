# antipula388/bert-finetuned-ner

## Resumen

bert-finetuned-ner es un modelo de clasificación de tokens (token classification) obtenido mediante fine-tuning supervisado del modelo de embeddings BAAI/bge-small-en-v1.5, un transformer encoder de la familia BERT con 33,2 millones de parámetros. Lo publica el usuario antipula388 en Hugging Face y su propósito declarado es el reconocimiento de entidades nombradas (NER), aunque la model card no especifica el dataset de entrenamiento ni el esquema de etiquetas utilizado.

El modelo parte de un backbone orientado a recuperación de información y similitud semántica (bge-small-en-v1.5), no de un encoder de propósito general como bert-base, lo que condiciona su comportamiento: el punto de partida ya está ajustado para representaciones densas de frases en inglés, y el fine-tuning posterior lo reorienta hacia etiquetado secuencial. Con 33 millones de parámetros y un repositorio de 1,2 GB (que incluye checkpoints intermedios del Trainer), es un modelo ligero, desplegable en CPU y en cualquier GPU de consumo.

Su relevancia práctica es la de un artefacto de referencia para tareas de extracción de entidades de bajo coste computacional. No obstante, la información publicada es mínima: no hay idiomas declarados, no hay dataset documentado, no hay resultados en el model-index y la model card conserva el texto autogenerado por el Trainer. Cualquier evaluación seria de su calidad debe hacerse contra un conjunto de validación propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base: BAAI/bge-small-en-v1.5) |
| Parametros totales | 33.215.625 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el backbone bge-small-en-v1.5 admite 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion INT8/GGUF no publicada por el autor) |
| Idiomas soportados | no disponible (el backbone base es de inglés; la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia BERT con 33,2 millones de parámetros, inicializado desde BAAI/bge-small-en-v1.5 y adaptado a clasificación de tokens mediante una cabeza de token classification. El fine-tuning se realizó con la librería Transformers 4.50.0 sobre PyTorch 2.10.0+cu128, con AdamW (betas 0,9/0,999, epsilon 1e-8), learning rate de 2e-5, scheduler lineal, batch size de 16 en entrenamiento y evaluación, semilla 42 y 3 épocas completas (1878 pasos totales, 626 por época). No se documenta el dataset de entrenamiento, el esquema de etiquetas (BIO, BIOES u otro), el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de este tipo pero no confirmado.

La innovación técnica relevante no está en el fine-tuning, que es convencional, sino en el punto de partida: bge-small-en-v1.5 es un encoder entrenado para embeddings de recuperación, con representaciones optimizadas para similitud semántica a nivel de frase. Reutilizarlo para NER implica que las capas inferiores ya capturan semántica léxica densa, lo que puede favorecer la generalización en entidades poco frecuentes, pero también que la cabeza de clasificación debe aprender el etiquetado secuencial desde cero sobre unas representaciones no especializadas en morfosintaxis fina. No se declara decodificación especulativa, atención lineal ni otras optimizaciones de inferencia.

## Capacidades

- Clasificación de tokens para reconocimiento de entidades nombradas (NER), con salida por token según el esquema de etiquetas usado en el entrenamiento (no documentado).
- Extracción de entidades en texto plano en una sola pasada del encoder, sin generación autoregresiva.
- Pipeline `token-classification` de Transformers, con integración directa en `pipeline()` y en endpoints compatibles.
- Compatibilidad con `generated_from_trainer`, lo que permite reentrenamiento y ajuste fino adicional con el Trainer estándar.
- No se declaran capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.
- Capacidad multilingüe no declarada; el backbone base es de inglés, por lo que el uso en castellano requiere validación empírica previa.

## Casos de uso

- Extracción de entidades en pipelines de procesamiento documental: dado un texto (contratos, facturas, informes), el modelo etiqueta tokens como personas, organizaciones o lugares según el esquema entrenado; su tamaño de 33 millones de parámetros permite procesar lotes grandes en CPU sin coste de GPU.
- Preanotación en flujos de etiquetado humano: se usa como primer paso para generar candidatos de entidades que un anotador revisa, reduciendo el tiempo de anotación manual; el F1 de 0,8996 en validación lo hace razonable como generador de borradores, no como verdad final.
- Enriquecimiento de índices de búsqueda: extraer entidades de un corpus para construir campos estructurados (autor, organización, ubicación) que complementen la búsqueda por embeddings del propio backbone bge.
- Moderación y análisis de contenido: detección de menciones a personas u organizaciones en textos de usuario para señalización o filtrado, con la advertencia de que el modelo no está documentado para este dominio.
- Servicio de inferencia de bajo coste: desplegado con `transformers` o convertido a ONNX para servir NER en un microservicio con latencia de milisegundos por frase en CPU moderna.
- Base para fine-tuning específico de dominio: al ser un checkpoint pequeño con licencia MIT, sirve como inicialización para adaptar NER a un esquema de etiquetas propio (por ejemplo, entidades clínicas o financieras) con pocos datos y una sola GPU.

## Benchmarks y rendimiento

El model-index oficial no contiene resultados (`results: []`). La model card sí reporta métricas de validación del propio entrenamiento, que se reproducen a continuación tal cual las declara el autor:

| Metrica | Valor (epoca 3, paso 1878) |
|---|---|
| Loss de validacion | 0,0814 |
| Precision | 0,8811 |
| Recall | 0,9189 |
| F1 | 0,8996 |
| Accuracy | 0,9801 |

Evolución por época según la model card:

| Epoca | Paso | Validation loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|---|
| 1 | 626 | 0,0899 | 0,8697 | 0,9106 | 0,8897 | 0,9791 |
| 2 | 1252 | 0,0834 | 0,8775 | 0,9123 | 0,8946 | 0,9798 |
| 3 | 1878 | 0,0814 | 0,8811 | 0,9189 | 0,8996 | 0,9801 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni CoNLL-2003) en la información disponible, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 130 MB de pesos (33,2 M parámetros × 4 bytes), más activaciones y overhead del runtime; en la práctica cabe holgadamente en menos de 1 GB.
- En FP16: unos 66 MB de pesos; en INT8: unos 33 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo y solo se justifican por volumen de peticiones concurrentes.
- Cabe en GPU de consumo y en CPU: es viable servir en un portátil o en un contenedor sin GPU.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, exportación a ONNX Runtime, TorchScript o integración en FastAPI/Triton; llama.cpp y Ollama no son la vía natural para un encoder de clasificación, aunque es posible convertirlo a GGUF para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 33 M de parámetros y secuencias de hasta 512 tokens, se espera latencia de pocos milisegundos por frase en CPU y throughput de cientos a miles de frases por segundo en GPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| antipula388/bert-finetuned-ner | 33,2 M | no disponible | NER (token classification) | MIT | Hugging Face, 46 descargas |
| dslim/bert-base-NER | ~110 M | 512 tokens | NER (CoNLL-2003, 4 clases) | MIT | Hugging Face, ampliamente usado |
| BAAI/bge-small-en-v1.5 (base) | 33,4 M | 512 tokens | Embeddings de frases | MIT | Hugging Face |
| Jean-Baptiste/roberta-large-ner-english | ~355 M | 512 tokens | NER (CoNLL-2003) | MIT | Hugging Face |

La comparación con dslim/bert-base-NER y roberta-large-ner-english es pertinente por tarea, pero no se dispone de métricas comparables en el mismo conjunto de evaluación para este modelo, por lo que no es posible afirmar superioridad o inferioridad. Frente al backbone bge-small-en-v1.5, la diferencia es de propósito: el base genera embeddings, este clasifica tokens.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: se desconoce el dominio, el esquema de etiquetas y la distribución de clases, lo que impide saber qué entidades reconoce realmente.
- Idiomas no declarados: el backbone base es de inglés; el rendimiento en castellano u otros idiomas no está validado y probablemente sea inferior.
- Métricas de validación sin contexto: el F1 de 0,8996 corresponde a un conjunto de validación no descrito, por lo que no es extrapolable a producción.
- Riesgo de alucinación de entidades: como todo modelo de clasificación de tokens, puede etiquetar fragmentos sin entidad real o fragmentar entidades compuestas de forma incorrecta.
- Sesgos desconocidos: no se ha publicado ningún análisis de sesgo demográfico, geográfico o de dominio.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene conservar el aviso de copyright.
- Model card autogenerada: conserva el texto por defecto del Trainer y no incluye usos previstos ni limitaciones redactadas por el autor.
- Sin resultados en el model-index: las herramientas que consumen benchmarks automáticamente no encontrarán datos.
- Fecha de creación futura en los metadatos (2026): conviene verificar la procedencia y el estado del repositorio antes de integrarlo en un sistema en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antipula388/bert-finetuned-ner
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Documentación del pipeline token-classification: https://huggingface.co/docs/transformers/main/en/tasks/token_classification
- Documentación de Trainer: https://huggingface.co/docs/transformers/main/en/main_classes/trainer
