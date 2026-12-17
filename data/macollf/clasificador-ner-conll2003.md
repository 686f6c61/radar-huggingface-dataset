# macollf/clasificador-ner-conll2003

## Resumen

`clasificador-ner-conll2003` es un modelo de reconocimiento de entidades nombradas (NER) obtenido mediante ajuste fino de `google-bert/bert-base-cased`, publicado por el usuario `macollf` en Hugging Face. Se trata de un modelo encoder-only de la familia BERT con 107.726.601 parámetros, orientado a la tarea de `token-classification` (etiquetado por token) y entrenado con el `Trainer` de Hugging Face sobre un conjunto de datos no especificado en la model card, aunque el nombre del repositorio sugiere CoNLL-2003.

El modelo declara métricas de evaluación de Precision 0,9076, Recall 0,9186, F1 0,9131 y Accuracy 0,9825, con una pérdida de evaluación de 0,1380. Es relevante como ejemplo de pipeline NER ligero y desplegable en infraestructura modesta, pero conviene señalar que la model card está generada automáticamente y no documenta el dataset, los idiomas ni los usos previstos, por lo que su madurez para producción es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base) |
| Parametros totales | 107.726.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (arquitectura BERT base, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base `bert-base-cased` es multilingue-ingles; el autor no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `google-bert/bert-base-cased`, un transformer encoder-only con 12 capas y 107.726.601 parámetros. La cabeza de clasificación es de tipo token-classification, que asigna una etiqueta NER a cada token de la secuencia de entrada. No se trata de un modelo MoE ni híbrido; es una arquitectura densa estándar de BERT.

El entrenamiento se realizó con el `Trainer` de Hugging Face durante 3 épocas, con learning rate 5e-05, batch de entrenamiento y evaluación de 8, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, y scheduler lineal. El conjunto de datos de entrenamiento no está documentado en la model card ("on an unknown dataset"), aunque el nombre del repositorio apunta a CoNLL-2003. No se menciona RLHF, DPO ni técnicas de alineación. Las versiones de framework declaradas son Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

## Capacidades

- Etiquetado de entidades nombradas por token (NER) sobre texto en formato secuencia.
- Clasificación de tokens con etiquetas del esquema del dataset de entrenamiento (no documentado).
- Inferencia mediante la pipeline `token-classification` de Transformers.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se declara soporte de visión, audio ni multimodalidad.
- Capacidades multilingües: no disponibles; el autor no declara idiomas.

## Casos de uso

- Extracción de entidades en documentos estructurados: el modelo puede etiquetar personas, organizaciones y localizaciones en textos administrativos o periodísticos, siempre que el esquema de etiquetas coincida con el del dataset de entrenamiento (no documentado).
- Enriquecimiento de bases de datos y CRM: integrado en un pipeline de ingesta, permite poblar campos de entidades a partir de texto libre mediante la pipeline `token-classification`.
- Preprocesado para búsqueda y recuperación: las entidades extraídas pueden usarse como metadatos para indexar documentos y mejorar la recuperación.
- Anonimización parcial de textos: detectar entidades de tipo persona u organización antes de aplicar redacción o seudonimización en flujos de datos.
- Análisis de reseñas y noticias: extracción de entidades mencionadas para agregación y análisis de tendencias.
- Prototipado académico y evaluación de pipelines NER: al ser un modelo pequeño (0,4 GB de repo) y con licencia Apache 2.0, sirve como línea base para comparar con modelos NER más grandes.
- Despliegue en entornos con recursos limitados: al ser un BERT base, puede ejecutarse en CPU o en GPU consumer para tareas de etiquetado por lotes.

## Benchmarks y rendimiento

El model-index declarado por el autor contiene una entrada con `results: []`, es decir, sin resultados estructurados. La model card sí incluye métricas de evaluación en texto y una tabla de evolución por época:

| Metrica | Valor declarado (evaluacion final) |
|---|---|
| Loss | 0,1380 |
| Precision | 0,9076 |
| Recall | 0,9186 |
| F1 | 0,9131 |
| Accuracy | 0,9825 |

Evolución por época declarada por el autor:

| Epoca | Step | Validation Loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|---|
| 1.0 | 1756 | 0,0496 | 0,9150 | 0,9297 | 0,9223 | 0,9874 |
| 2.0 | 3512 | 0,0469 | 0,9420 | 0,9436 | 0,9428 | 0,9902 |
| 3.0 | 5268 | 0,0416 | 0,9462 | 0,9529 | 0,9495 | 0,9915 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores son los declarados por el autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 430 MB solo de pesos (107,7 M de parámetros), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB para lotes pequeños.
- VRAM estimada en fp16/bf16: aproximadamente 215 MB de pesos, más overhead; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo con al menos 2 GB de VRAM es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales y en CPU.
- Opciones de despliegue: pipeline `token-classification` de Transformers, `transformers` con PyTorch, exportación a ONNX, y en general cualquier runtime compatible con modelos BERT (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `macollf/clasificador-ner-conll2003` | 107,7 M | no disponible (BERT base, tipicamente 512) | F1 0,9131 (autor) | Apache 2.0 | Hugging Face |
| `google-bert/bert-base-cased` | 108 M aprox. | 512 | no disponible (modelo base sin fine-tuning NER) | Apache 2.0 | Hugging Face |
| `dbmdz/bert-large-cased-finetuned-conll03-english` | no disponible en la informacion proporcionada | 512 | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face |

La comparativa se limita a los datos disponibles; no se han proporcionado métricas de los modelos alternativos en esta ficha, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset de entrenamiento, los idiomas ni los usos previstos; el nombre del repositorio sugiere CoNLL-2003, pero no está confirmado.
- Riesgo de alucinación y errores de etiquetado: como todo modelo NER, puede asignar etiquetas incorrectas o fragmentar entidades; las métricas declaradas (F1 0,9131) implican un margen de error no despreciable.
- Sesgos conocidos: no documentados por el autor; al derivar de `bert-base-cased`, hereda los sesgos del corpus de preentrenamiento de BERT, no evaluados en esta ficha.
- Limitaciones de contexto: no se declara la longitud máxima; BERT base admite típicamente 512 tokens, por lo que textos más largos requieren troceado.
- Limitaciones de idioma: no se declaran idiomas soportados; el modelo base es principalmente inglés, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantía; no se declaran restricciones adicionales.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, no hay resultados de benchmarks estructurados en el model-index y no se han publicado pruebas independientes; se recomienda validación propia antes de usarlo en producción.
- No se documenta compatibilidad con runtimes de alto rendimiento (vLLM, TGI, llama.cpp), lo que limita el despliegue escalado.

## Enlaces

- Hugging Face: https://huggingface.co/macollf/clasificador-ner-conll2003
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Repositorio de Transformers: https://github.com/huggingface/transformers
