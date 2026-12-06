# Mardiyyah/no_vague_label_all_false

## Resumen

`no_vague_label_all_false` es un modelo de clasificación de tokens (token classification) obtenido por fine-tuning de `microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext` sobre el dataset `OTAR3088/CeLLaTe_no_vague1.0_IOB`. Lo publica el usuario de Hugging Face Mardiyyah y está pensado para el etiquetado de secuencias en el dominio biomédico en inglés, presumiblemente para la detección de expresiones vagas o poco precisas ("vague expressions") en texto científico-técnico, aunque la model card no explicita la tarea exacta ni el conjunto de etiquetas.

Se trata de un modelo BERT base (arquitectura transformer encoder de 12 capas) con 108,9 millones de parámetros, derivado de BioBERT/PubMedBERT con vocabulario y preentrenamiento sobre literatura biomédica (resúmenes y texto completo de PubMed). La ventana de contexto efectiva es la típica de BERT: 512 tokens.

Su relevancia es acotada: es un artefacto de investigación con 77 descargas y sin métricas publicadas en el model-index (la lista de resultados está vacía). Los datos de evaluación que sí aporta el autor (micro F1 de 0,6920, precisión 0,6648, recall 0,7214, accuracy 0,9798) corresponden al conjunto de validación del entrenamiento y no a un benchmark estándar. Debe tratarse como un modelo experimental, no como un componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, 12 capas), fine-tuning para token classification |
| Parámetros totales | 108.897.031 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT; no confirmado explícitamente en la model card) |
| Tipos de cuantización | no disponible (pesos en safetensors; admite cuantización dinámica INT8 vía PyTorch/ONNX, no documentada por el autor) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,9 GB) |
| Modelo base | microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext |
| Pipeline | token-classification |
| Dataset de entrenamiento | OTAR3088/CeLLaTe_no_vague1.0_IOB (esquema IOB) |
| Librería | transformers 4.48.2 |

## Arquitectura y entrenamiento

El modelo es un BERT base estándar (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, vocabulario WordPiece sin distinguir mayúsculas) heredado de BiomedBERT, el checkpoint de Microsoft preentrenado sobre resúmenes y texto completo de PubMed. Sobre esa base se añade una cabeza de clasificación de tokens y se realiza fine-tuning supervisado con el esquema de etiquetado IOB del dataset CeLLaTe_no_vague1.0_IOB.

Los hiperparámetros documentados son: learning rate 2e-05, batch size de entrenamiento 16 con acumulación de gradientes de 2 (batch efectivo 32), optimizador AdamW (betas 0,9/0,999, epsilon 1e-08), scheduler lineal con warmup del 1 %, 20 épocas, semilla 3407 y precisión mixta nativa (AMP). El entrenamiento se ejecutó con PyTorch 2.4.1+cu121, Transformers 4.48.2, Datasets 3.0.2 y Tokenizers 0.21.0. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo técnicas de regularización adicionales; la curva de validación muestra sobreajuste claro a partir de la época 7-8 (la training loss cae de 0,34 a 0,0018 mientras la validation loss sube de 0,0786 a 0,1235).

No hay innovaciones arquitectónicas: es un fine-tuning convencional de clasificación de secuencias, sin decodificación especulativa, atención lineal ni modo de razonamiento.

## Capacidades

- Etiquetado de secuencias (token classification) en texto biomédico en inglés, con esquema IOB.
- Detección de expresiones vagas o imprecisas en literatura científica, según se deduce del nombre del dataset (`no_vague`); el conjunto exacto de etiquetas no está documentado.
- Clasificación a nivel de token con salida de etiquetas BIO, apta para extracción de spans.
- No genera texto: no es un modelo causal ni instruct, no hay chat ni instrucciones.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Multilingüe: no; solo inglés.
- No tiene visión, audio, thinking mode ni capacidades multimodales.
- Compatible con `endpoints_compatible` (etiqueta de Hugging Face), por lo que puede desplegarse en Inference Endpoints.

## Casos de uso

- Anotación asistida de corpus biomédicos: el modelo puede preetiquetar spans candidatos en resúmenes de PubMed para que un anotador humano los revise, reduciendo el coste de construir datasets de expresiones vagas o imprecisas. Es adecuado por su dominio (BiomedBERT) y su esquema IOB.
- Control de calidad editorial en revistas científicas: pasada por lotes sobre manuscritos para señalar frases con terminología ambigua antes de la revisión por pares, usando el modelo como filtro de primera línea.
- Extracción de información en pipelines de NLP clínico: integrado como etapa de NER dentro de un pipeline de `transformers` para enriquecer historiales o resúmenes con etiquetas de spans.
- Investigación en lingüística de la ciencia: análisis a escala de la prevalencia de expresiones vagas en un corpus, agregando las predicciones del modelo por sección y año.
- Filtrado de datos para entrenamiento de LLM: descartar o marcar fragmentos de corpus biomédicos con lenguaje impreciso antes de usarlos en preentrenamiento o fine-tuning.
- Prototipado y evaluación de baselines: servir como referencia (baseline) en experimentos de clasificación de tokens biomédicos frente a modelos mayores o enfoques con LLM, dado su bajo coste computacional.

## Benchmarks y rendimiento

El model-index oficial no contiene resultados (`results: []`). Los únicos datos disponibles son las métricas de validación declaradas por el autor en la model card, correspondientes al dataset de evaluación del entrenamiento (no a un benchmark público estándar):

| Métrica | Valor (época 18, mejor checkpoint) |
|---|---|
| Loss (validación) | 0,1240 |
| Precision | 0,6648 |
| Recall | 0,7214 |
| Micro F1 | 0,6920 |
| Weighted F1 | 0,6930 |
| Macro F1 | 0,6863 |
| Accuracy | 0,9798 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; además, esos benchmarks no aplican a un modelo de clasificación de tokens.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 GB en FP32 (108,9 M de parámetros, unos 0,44 GB de pesos); en FP16 unos 0,22 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: ninguna específica; funciona en CPU para lotes pequeños. Para throughput alto, una T4, L4 o RTX 4090 son más que suficientes; A100/H100 solo tendrían sentido para procesar corpus masivos en paralelo.
- Cabe en cualquier GPU consumer (GTX 1060 en adelante) e incluso en CPU con latencias de decenas de milisegundos por secuencia de 512 tokens.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), Hugging Face Inference Endpoints, ONNX Runtime, TorchScript, y exportación a GGUF para llama.cpp no está documentada (los modelos BERT de clasificación no son el caso de uso habitual de llama.cpp).
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia orientativa de la arquitectura (no medida para este checkpoint), un BERT base procesa del orden de cientos de secuencias por segundo en una GPU moderna con batch grande.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| no_vague_label_all_false | 108,9 M | 512 tokens | Token classification (biomédico, EN) | Apache 2.0 | Hugging Face, 77 descargas |
| microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext | 108,9 M | 512 tokens | Modelo base (MLM), sin cabeza de clasificación | MIT (según el repo original; verificar) | Hugging Face, ampliamente usado |
| dslim/bert-base-NER | 108,3 M | 512 tokens | NER general (PER, ORG, LOC, MISC) | MIT | Hugging Face, muy popular |
| OTAR3088/CeLLaTe (modelos derivados) | no disponible | no disponible | Clasificación de lenguaje vago en ciencia | no disponible | Hugging Face |

La comparación directa de rendimiento no es posible: este checkpoint no publica métricas en benchmarks estándar y los modelos alternativos citados no han sido evaluados sobre el mismo dataset (`CeLLaTe_no_vague1.0_IOB`). La ventaja principal frente a un BERT genérico es el dominio biomédico del preentrenamiento y el ajuste específico a la tarea; la desventaja es la falta de validación externa y la ausencia de documentación de etiquetas.

## Limitaciones y advertencias

- Model card incompleta: las secciones de descripción, usos previstos, limitaciones y datos de entrenamiento dicen literalmente "More information needed". No se conocen las etiquetas exactas ni el significado de cada una.
- Sin métricas de benchmark públicas: el micro F1 de 0,6920 es modesto y procede del conjunto de validación del propio entrenamiento; el rendimiento en datos externos es desconocido.
- Sobreajuste evidente: la training loss cae a 0,0018 mientras la validation loss asciende desde la época 7; el checkpoint final (época 20) no es el mejor en todas las métricas.
- Sesgos: al derivar de PubMed, hereda el sesgo de la literatura biomédica publicada (inglés, dominio anglosajón, sobrerrepresentación de ciertas áreas). No evaluado por el autor.
- Riesgo de alucinación: no aplica en el sentido generativo (no produce texto libre), pero sí puede producir falsos positivos y negativos en el etiquetado de spans; con precisión de 0,66, aproximadamente un tercio de las predicciones positivas podrían ser incorrectas.
- Idioma: solo inglés; no soporta castellano ni otros idiomas.
- Longitud de contexto: 512 tokens; los documentos más largos deben trocearse, con riesgo de perder spans en los límites.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se recomienda verificar la licencia del modelo base (BiomedBERT) y del dataset de entrenamiento antes de un despliegue comercial.
- No apto para producción sin validación adicional: 77 descargas, 0 likes, sin revisión por pares ni evaluación independiente.
- Alucinación de etiquetas: al no estar documentado el conjunto de etiquetas, no se puede garantizar la compatibilidad con esquemas IOB de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mardiyyah/no_vague_label_all_false
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Dataset de entrenamiento: https://huggingface.co/datasets/OTAR3088/CeLLaTe_no_vague1.0_IOB
- Paper de BiomedBERT (PubMedBERT): https://arxiv.org/abs/2007.15779
- Documentación de token classification en Transformers: https://huggingface.co/docs/transformers/tasks/token_classification
