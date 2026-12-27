# bilal7000/bert-mrpc-paraphrase

## Resumen
`bilal7000/bert-mrpc-paraphrase` es un modelo de clasificación de texto basado en `google-bert/bert-base-uncased` y ajustado para la tarea de detección de paráfrasis del corpus MRPC (Microsoft Research Paraphrase Corpus, incluido en el dataset `nyu-mll/glue`). El autor, `bilal7000`, lo entrenó como ejercicio del curso de LLM de Hugging Face, con 3 épocas, tasa de aprendizaje 2e-5 y tamaño de lote 16.

El modelo resuelve una tarea binaria: dadas dos frases en inglés, predecir si son equivalentes semánticamente. Con 109.483.778 parámetros y formato safetensors, se posiciona como un clasificador pequeño y ligero, apto para despliegues de bajo coste.

Su relevancia actual es limitada pero práctica: sirve como referencia didáctica de fine-tuning de BERT sobre GLUE/MRPC y como componente de bajo coste en pipelines de deduplicación, comparación de preguntas frecuentes o filtrado de pares similares. No obstante, apenas tiene tracción en el Hub (0 descargas, 0 me gusta en la fecha de creación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base) |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (BERT-base admite hasta 512 tokens como límite arquitectónico) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (la model card indica inglés; entrenado con frases de noticias en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, con ~109M parámetros. Se ha ajustado como clasificador binario de secuencias de pares (posiblemente con una cabeza de clasificación sobre la representación `[CLS]`, aunque la model card no detalla la configuración exacta de la cabeza).

El entrenamiento se realizó sobre `nyu-mll/glue` (MRPC), durante 3 épocas, con tasa de aprendizaje 2e-5 y tamaño de lote 16. No se reportan detalles sobre el número exacto de pares de entrenamiento, técnicas de regularización, decodificación especulativa ni optimizaciones adicionales. No se menciona RLHF ni DPO, algo esperable en un modelo de clasificación.

## Capacidades
- Detección de paráfrasis binaria: dado un par de frases en inglés, predice si son semánticamente equivalentes.
- Clasificación de texto en general bajo la tubería `text-classification`.
- Procesamiento de frases cortas típicas de noticias (dominio MRPC), con el límite de 512 tokens propio de BERT-base.
- Soporte multilingüe: no disponible (solo inglés, y de forma específica dominio de noticias).
- No dispone de capacidades de generación, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso
- Deduplicación de FAQs: el modelo puede comparar preguntas de un corpus de soporte y etiquetar como duplicadas aquellas con respuesta equivalente, gracias a su salida de probabilidad binaria por par.
- Filtrado de pares de noticias similares: en agregadores de noticias, sirve para agrupar titulares o entradillas que describen el mismo hecho.
- Detección de preguntas repetidas en foros o sistemas de tickets: clasificar pares de consultas entrantes frente a una base histórica para reutilizar respuestas existentes.
- Evaluación de calidad de conjuntos de datos de entrenamiento: detectar pares sospechosos de fuga o duplicación semántica en datasets propios.
- Componente en pipelines de búsqueda semántica ligera: como filtro de reordenación de candidatos (pares query-documento) antes de modelos más costosos.
- Línea base educativa: replicar el proceso de fine-tuning de BERT sobre GLUE/MRPC en talleres de NLP, dado el bajo coste y la documentación mínima de hiperparámetros.

## Benchmarks y rendimiento

Los únicos datos disponibles son los de la model card para el conjunto de test de MRPC (1.725 pares):

| Modelo | Accuracy | F1 |
|---|---|---|
| Línea base siempre «equivalente» | 0.665 | 0.799 |
| `bilal7000/bert-mrpc-paraphrase` | 0.846 | 0.888 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware
- VRAM para inferencia: en FP32, los ~109M parámetros ocupan aproximadamente 0,44 GB de pesos; con activaciones y overhead, la inferencia cabe holgadamente por debajo de 2 GB.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060/4060 o superior) puede ejecutar el modelo sin esfuerzo; en CPU es viable para lotes pequeños con latencias de decenas de milisegundos por par.
- Cabe en GPU de consumo: sí, con amplio margen, incluso en tarjetas con 4 GB de VRAM.
- Opciones de despliegue: `transformers` y su pipeline `text-classification`, exportación a ONNX Runtime, TorchScript y servidores de inferencia estándar como TGI o Triton; llama.cpp u Ollama no son aplicables de forma directa por tratarse de un modelo de clasificación con cabeza específica.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para BERT-base en GPU moderna, el throughput suele superar varios cientos de pares por segundo, pero no hay mediciones publicadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `bilal7000/bert-mrpc-paraphrase` | 109,48 M | no disponible (BERT-base: 512 tokens) | Apache 2.0 | Fine-tune en MRPC; Accuracy 0.846, F1 0.888 en test |
| `google-bert/bert-base-uncased` | ~110 M | 512 tokens | Apache 2.0 | Modelo base sin ajuste para clasificación; sirve de base |
| Modelos BERT ajustados en GLUE/MRPC en el Hub | variable | 512 tokens | según autor | No verificado en la información disponible |

No hay datos de benchmarks comparativos con alternativas en la información disponible.

## Limitaciones y advertencias
- Dominio restringido: entrenado con noticias en inglés (MRPC); el rendimiento fuera de ese dominio no está garantizado.
- Sesgos: la model card advierte explícitamente de que puede heredar sesgos de BERT (sesgos sociolinguisticos presentes en las ventanas de entrenamiento originales de `bert-base-uncased`).
- Riesgo de alucinación: bajo por tratarse de un clasificador binario, pero la output puede ser inconsistente si las frases están truncadas o superan los 512 tokens.
- Cobertura multilingüe: no disponible; solo se declara inglés en la model card.
- Restricciones de licencia: Apache 2.0; uso comercial permitido con atribución y aviso de licencia.
- Proyecto formativo y con muy poca tracción (0 descargas/0 me gusta en la fecha de creación): en producción conviene validar el modelo con datos propios antes de desplegarlo y considerar alternativas más estables como los checkpoints oficiales de GLUE/MRPC.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bilal7000/bert-mrpc-paraphrase
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE / MRPC: https://huggingface.co/datasets/nyu-mll/glue
- Curso de LLM de Hugging Face (referenciado por el autor): https://huggingface.co/learn/llm-course
