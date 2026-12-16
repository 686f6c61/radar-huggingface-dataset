# Alejo11931/BETO-Prostata-bs32

## Resumen

BETO-Prostata-bs32 es un modelo de clasificación de tokens (token-classification) basado en BETO, el modelo BERT en castellano preentrenado por el grupo DCC de la Universidad de Chile (dccuchile/bert-base-spanish-wwm-uncased). Lo desarrolla el usuario Alejo11931 y está especializado en el reconocimiento de entidades nombradas (NER) en textos clínicos sobre próstata.

Se trata de un ajuste fino (fine-tuning) del checkpoint base con 109.276.437 parámetros, entrenado durante 10 épocas con un tamaño de batch de 32, una tasa de aprendizaje de 2e-5 y semilla 42, conservando el checkpoint con mayor F1 en validación. El modelo está pensado para extraer entidades clínicas relevantes (como hallazgos, medidas o términos anatómicos) en informes y notas médicas en español relacionadas con la próstata.

Su relevancia radica en que aplica un modelo BERT en español ampliamente validado a un dominio clínico muy concreto, con métricas de prueba reportadas por el autor (F1 de 0,9545 y accuracy de 0,9925), lo que lo hace útil como componente en pipelines de procesamiento de lenguaje clínico en castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base_model dccuchile/bert-base-spanish-wwm-uncased |
| Parametros totales | 109.276.437 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BETO base usa típicamente 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (español) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un BERT base en español (BETO) ajustado para clasificación de tokens. La arquitectura subyacente es un transformer encoder bidireccional con 109.276.437 parámetros, heredada de dccuchile/bert-base-spanish-wwm-uncased, un modelo preentrenado con enmascaramiento de palabras completas (whole word masking) sobre un corpus en español.

El ajuste fino se realizó sobre un conjunto de datos clínicos de próstata (no se detalla el número de ejemplos ni la composición del dataset en la información disponible). Los hiperparámetros reportados por el autor son: batch 32, 10 épocas, learning rate 2e-5 y semilla 42, seleccionando el checkpoint con mejor F1 de validación. No se mencionan técnicas de RLHF, DPO ni innovaciones arquitectónicas adicionales; es un fine-tuning estándar de token classification.

## Capacidades

- Clasificación de tokens (NER) en textos clínicos en español sobre próstata.
- Extracción de entidades nombradas del dominio médico-urológico.
- Procesamiento de texto en castellano (idioma único declarado: es).
- Integración con la librería transformers y compatible con endpoints.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento (thinking).

## Casos de uso

- Extracción de entidades en informes de urología: el modelo puede etiquetar términos clínicos (hallazgos, medidas, localizaciones) en notas e informes de próstata, aprovechando su ajuste específico al dominio.
- Estructuración de historiales clínicos: convertir texto libre de informes prostáticos en campos estructurados para bases de datos o sistemas de historia clínica electrónica.
- Apoyo a la codificación clínica: identificar menciones de entidades para facilitar la asignación de códigos o categorías en documentación médica en español.
- Preprocesado para pipelines de NLP clínico: servir como primer paso de extracción de entidades antes de tareas posteriores (resumen, búsqueda, análisis estadístico).
- Indexación y búsqueda semántica de informes: etiquetar entidades para enriquecer metadatos y mejorar la recuperación de documentos clínicos sobre próstata.
- Investigación en NLP biomédico en español: como baseline ajustado para experimentos de NER clínico en castellano, con métricas de referencia reportadas por el autor.
- Anonimización asistida: detectar entidades clínicas y nombres propios en textos médicos como paso previo a procesos de desidentificación (requiere validación adicional).

## Benchmarks y rendimiento

Resultados de prueba reportados por el autor en la model card:

| Metrica | Valor |
|---|---|
| Precision | 0.947132 |
| Recall | 0.962006 |
| F1 | 0.954511 |
| Accuracy | 0.992481 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica que la comparación entre batches está en el archivo comparacion_batches.json, no incluido en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 109 M de parámetros, en fp32 ocuparía aproximadamente 0,44 GB de pesos, y en fp16 alrededor de 0,22 GB, más memoria para activaciones y batch.
- GPU recomendadas: no especificadas por el autor; por tamaño, el modelo cabe en GPUs consumer (por ejemplo, RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problemas.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BETO-Prostata-bs32 | 109.276.437 | no disponible | F1 0.9545 (prueba, autor) | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-uncased | no disponible en la ficha | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros modelos NER clínico en español | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un ajuste fino sobre datos clínicos de próstata, puede heredar sesgos del corpus de entrenamiento y del modelo base BETO.
- Riesgo de alucinación: al ser un modelo de clasificación de tokens (no generativo), el riesgo de alucinación de texto no aplica, pero sí el de falsos positivos y falsos negativos en la etiquetación de entidades.
- Limitaciones de contexto o idioma: idioma único declarado (español); la longitud de contexto no está confirmada en la ficha (BETO base suele usar 512 tokens).
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; debe verificarse antes de producción.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, sin validación externa; las métricas son autoinformadas por el autor y el conjunto de datos de entrenamiento no está detallado; se recomienda validación independiente antes de uso clínico real.
- Dominio muy restringido (próstata), lo que limita su uso fuera de ese ámbito clínico.

## Enlaces

- Hugging Face: https://huggingface.co/Alejo11931/BETO-Prostata-bs32
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased
