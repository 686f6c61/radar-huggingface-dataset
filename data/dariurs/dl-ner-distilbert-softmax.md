# dariurs/dl-ner-distilbert-softmax

## Resumen

`dariurs/dl-ner-distilbert-softmax` es un modelo de reconocimiento de entidades nombradas (NER) obtenido mediante fine-tuning de `distilbert-base-cased` para la tarea de token classification. Lo publica el usuario `dariurs` en Hugging Face con licencia Apache 2.0 y un total de 65.203.985 parámetros declarados en los metadatos del Hub, lo que resulta llamativo para un DistilBERT (que habitualmente ronda los 66 millones de parámetros incluyendo embeddings y cabeza de clasificación).

El modelo se entrenó con el `Trainer` de Transformers durante 3 épocas sobre un conjunto de datos no especificado en la model card, y el autor reporta métricas de evaluación en la propia tarjeta: F1 de 0,8406, precisión de 0,8361 y recall de 0,8452, además de un Macro F1 de 0,6476 y 193 transiciones inválidas en la decodificación BIO. Es relevante como ejemplo de modelo pequeño y desplegable para extracción de entidades en entornos con recursos limitados, aunque la documentación publicada es muy escasa y no permite reproducir el entrenamiento ni conocer el esquema de etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT-base-cased), cabeza de token classification con activación softmax |
| Parametros totales | 65.203.985 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (DistilBERT base admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización dinámica INT8 posible vía PyTorch/ONNX, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base `distilbert-base-cased` se entrenó principalmente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-cased`, un encoder transformer de 6 capas destilado de BERT-base-cased mediante conocimiento destilado (DistilBERT, Sanh et al., 2019). Sobre ese backbone se añade una cabeza de clasificación por token para NER, con salida softmax sobre las etiquetas del esquema de anotación. El pipeline declarado en el Hub es `token-classification` y el modelo se generó con `Trainer` de Transformers (`generated_from_trainer`).

Los hiperparámetros reportados en la model card son: learning rate 5e-05, batch de entrenamiento 16, batch de evaluación 32, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con warmup del 10 % de los pasos, 3 épocas y precisión mixta nativa (AMP). El conjunto de entrenamiento no se describe ("unknown dataset"), por lo que se desconoce el dominio, el esquema de etiquetas (BIO/BIOES) y el número de tokens vistos. Las versiones de framework declaradas son Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

## Capacidades

- Reconocimiento de entidades nombradas a nivel de token (token classification) con decodificación tipo BIO, según el pipeline declarado.
- Generación de etiquetas por token con probabilidades softmax (el nombre del modelo incluye `softmax`).
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad multilingüe; el backbone base está orientado a inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- El autor reporta métricas de "Strict F1" y "Invalid Transitions", lo que sugiere una evaluación con restricciones de transición en el esquema de etiquetas, pero el esquema concreto no se detalla.

## Casos de uso

- Extracción de entidades en textos cortos en inglés: el modelo puede etiquetar nombres de personas, organizaciones o lugares en documentos de hasta 512 tokens, aprovechando su tamaño reducido para procesar lotes grandes en CPU o GPU modesta.
- Preprocesado para pipelines de búsqueda y análisis documental: integrar el modelo como paso previo de anonimización o enriquecimiento de metadatos antes de indexar documentos en un motor de búsqueda.
- Anonimización y seudonimización de datos: sustituir entidades detectadas por marcadores antes de almacenar o compartir textos, siempre que el esquema de etiquetas incluya las categorías sensibles necesarias (no documentado).
- Clasificación de registros en bases de datos: extraer campos estructurados (nombres, ubicaciones) de descripciones libres en formularios o tickets para poblar tablas relacionales.
- Servicio de inferencia ligero en el borde: al tener ~65 M de parámetros y pesos en safetensors de ~0,3 GB, puede desplegarse en contenedores pequeños con `transformers` o exportarse a ONNX para latencias bajas en CPU.
- Evaluación comparativa de esquemas de decodificación: las métricas de "Strict F1" e "Invalid Transitions" permiten usarlo como referencia interna para medir el impacto de restricciones de transición BIO en la decodificación.
- Prototipado académico de NER: punto de partida para fine-tuning adicional sobre un dominio concreto, dado su bajo coste de entrenamiento (3 épocas, batch 16).

## Benchmarks y rendimiento

El model-index oficial no declara resultados (`results: []`). El autor sí reporta métricas en la model card sobre el conjunto de evaluación (no identificado):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,0928 |
| Precision | 0,8361 |
| Recall | 0,8452 |
| F1 | 0,8406 |
| Macro F1 | 0,6476 |
| Strict F1 | 0,8460 |
| Invalid Transitions | 193 |

Evolución por época según la tabla de entrenamiento de la model card:

| Epoca | Validation Loss | Precision | Recall | F1 | Macro F1 | Strict F1 | Invalid Transitions |
|---|---|---|---|---|---|---|---|
| 1 | 0,0962 | 0,8213 | 0,8282 | 0,8248 | 0,5877 | 0,8308 | 424 |
| 2 | 0,0890 | 0,8336 | 0,8428 | 0,8382 | 0,6216 | 0,8429 | 202 |
| 3 | 0,0928 | 0,8361 | 0,8452 | 0,8406 | 0,6476 | 0,8460 | 193 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, CoNLL-2003, etc.) en la información disponible. La diferencia entre F1 micro (0,8406) y Macro F1 (0,6476) indica un desequilibrio notable entre clases, típico de esquemas NER con etiquetas poco frecuentes.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: ~260 MB para los pesos (65,2 M × 4 bytes) más activaciones; en FP16/BF16: ~130 MB de pesos.
- Cabe en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) con holgura; también en CPU con latencias de milisegundos por secuencia corta.
- GPU recomendadas para producción con alto throughput: A100, H100 o L4 para servir lotes grandes; para desarrollo, cualquier RTX con ≥4 GB.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), exportación a ONNX Runtime, TorchScript o `optimum`; también es compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags). No se documenta soporte GGUF/llama.cpp (no aplica a un encoder de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU y decenas de secuencias por segundo en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dariurs/dl-ner-distilbert-softmax` | 65,2 M | hasta 512 (backbone) | NER (token classification) | Apache 2.0 | Hugging Face, 17 descargas |
| `distilbert-base-cased` (base sin fine-tuning) | ~65 M | 512 | Representaciones / fine-tuning | Apache 2.0 | Hugging Face, ampliamente usado |
| `dslim/bert-base-NER` | ~110 M | 512 | NER en inglés (CoNLL-2003) | MIT | Hugging Face, muy popular |
| `dbmdz/bert-large-cased-finetuned-conll03-english` | ~340 M | 512 | NER en inglés (CoNLL-2003) | MIT | Hugging Face |

La comparativa se basa en características públicas de los modelos citados; no hay datos de benchmarks comparativos directos en la información proporcionada. El modelo de `dariurs` es más pequeño que las alternativas BERT-base y BERT-large, lo que reduce coste de inferencia, pero su esquema de etiquetas y dominio de entrenamiento no están documentados, lo que dificulta la comparación justa.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones vacías ("More information needed"): no se describe el dataset, el esquema de etiquetas ni el dominio de aplicación.
- El autor declara que el modelo se entrenó sobre un "unknown dataset", por lo que no es posible verificar la calidad ni la cobertura de las entidades.
- El Macro F1 (0,6476) es sustancialmente inferior al F1 global (0,8406), lo que sugiere bajo rendimiento en clases minoritarias.
- Se reportan 193 transiciones inválidas en la evaluación, indicando que la decodificación BIO puede producir secuencias inconsistentes si no se aplican restricciones.
- Riesgo de alucinación de entidades: como todo modelo NER, puede etiquetar tokens como entidades cuando no lo son, especialmente en dominios distintos al de entrenamiento.
- Idiomas: no se documenta soporte multilingüe; el backbone base está orientado a inglés y el comportamiento en castellano no está garantizado.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no hay restricciones adicionales conocidas.
- Número de descargas muy bajo (17) y sin likes: no hay evidencia de uso en producción ni de validación por la comunidad.
- Para producción se recomienda validar el esquema de etiquetas y el rendimiento en el dominio objetivo antes de desplegar, y considerar alternativas con documentación más completa si se requiere trazabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/dariurs/dl-ner-distilbert-softmax
- Modelo base: https://huggingface.co/distilbert-base-cased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Documentación de token classification en Transformers: https://huggingface.co/docs/transformers/tasks/token_classification
