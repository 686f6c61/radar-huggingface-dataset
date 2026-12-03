# alpx02/bert-base-uncased-finetuned-mrpc-eee486

## Resumen

`alpx02/bert-base-uncased-finetuned-mrpc-eee486` es un ajuste fino (fine-tuning) del modelo `google-bert/bert-base-uncased` sobre la tarea MRPC (Microsoft Research Paraphrase Corpus) del benchmark GLUE. Lo desarrolla el usuario alpx02 en el contexto de la asignatura universitaria EEE 486/586 (Assignment 2, Part 1), por lo que se trata de un artefacto academico mas que de un modelo de produccion. La tarea consiste en clasificar pares de frases como parafrasis o no parafrasis (clasificacion binaria de similitud semantica).

Arquitectonicamente es un transformer encoder de tipo BERT-base con 109.483.778 parametros, sin parametros activos al no ser un modelo MoE. La longitud de contexto efectiva para el ajuste fue de 128 tokens. El modelo emplea la representacion `[CLS]` seguida de una cabeza lineal de clasificacion (`BertForSequenceClassification`), un esquema estandar para tareas de clasificacion de pares de frases.

Su relevancia es limitada fuera del ambito docente: se publica con licencia Apache 2.0, sin descargas ni interacciones registradas, y no esta pensado como modelo generalista sino como demostracion de un pipeline de fine-tuning supervisado sobre GLUE. Resulta util como referencia reproducible de hiperparametros y de resultados en MRPC, no como componente de sistemas en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), `BertForSequenceClassification` |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo base entrenado principalmente en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con atencion bidireccional y tokenizacion WordPiece en minusculas. Sobre la representacion del token especial `[CLS]` se anade una cabeza lineal de clasificacion con dropout de 0.1 para producir una prediccion binaria (parafrasis / no parafrasis). No incorpora innovaciones como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido: es un ajuste supervisado clasico.

El entrenamiento se realizo sobre el conjunto de entrenamiento de MRPC (derivado de `nyu-mll/glue`), usando el 90% para entrenamiento (split estratificado, semilla 2023) y el 10% restante para seleccion. Los hiperparametros declarados son: learning rate 2e-05, 5 epocas, longitud maxima 128, batch size 32, optimizador AdamW con weight decay 0.01, 10% de warm-up lineal, precision fp16 y semilla 42. No se menciona uso de RLHF, DPO ni datos adicionales fuera de MRPC.

## Capacidades

- Clasificacion binaria de pares de frases: determina si dos oraciones son parafrasis semanticas.
- Representacion contextual de texto en ingles (heredada del modelo base), util para extraccion de embeddings.
- Ajuste especifico para la tarea MRPC de GLUE, no para generacion de texto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el modelo base esta entrenado principalmente en ingles.
- Sin modo thinking, vision ni audio.

## Casos de uso

- Deteccion de duplicados en bases de conocimiento: dado un par de preguntas o titulos, el modelo clasifica si expresan la misma idea, lo que permite consolidar entradas redundantes en un FAQ o wiki interna.
- Deduplicacion de pares pregunta-respuesta en foros: comparar preguntas de usuarios para agrupar hilos equivalentes y reducir respuestas repetidas.
- Evaluacion de similitud en tareas de retrieval: como re-ranker ligero tras un primer filtro por embeddings, clasificando pares candidatos como parafrasis o no.
- Control de calidad en datasets de traduccion o parafraseo: verificar que pares de frases generados o recopilados mantienen equivalencia semantica antes de incorporarlos a un corpus.
- Filtrado de contenido casi duplicado en pipelines de crawling: detectar paginas o fragmentos con el mismo significado para evitar indexacion redundante.
- Docencia y reproducibilidad: servir como referencia de un pipeline de fine-tuning completo (hiperparametros, split, metricas) para asignaturas de NLP o experimentos comparativos sobre GLUE.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| GLUE MRPC (validacion oficial, 408 pares) | Accuracy | 83.33% |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0.45 GB solo para pesos; con activaciones y batch pequeno, menos de 1 GB.
- VRAM estimada en fp16: aproximadamente 0.22 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU para cargas moderadas.
- Cabe en GPU consumer y en la mayoria de entornos con poca memoria.
- Opciones de despliegue: PyTorch/Transformers nativo, ONNX Runtime, TorchScript; tambien es compatible con vLLM o TGI aunque su tamano no lo justifica. No hay confirmacion de pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alpx02/bert-base-uncased-finetuned-mrpc-eee486 | 109.483.778 | 128 | Clasificacion MRPC | apache-2.0 | Hugging Face (0 descargas) |
| google-bert/bert-base-uncased | 109.483.778 | 512 | Modelo base general | apache-2.0 | Hugging Face (ampliamente usado) |
| roberta-base | 124.645.121 | 512 | Modelo base general | mit | Hugging Face (ampliamente usado) |
| microsoft/deberta-v3-base | 184.000.000 (aprox.) | 512 | Modelo base general | mit | Hugging Face (ampliamente usado) |

La comparativa se limita a la familia de encoders BERT-like; no se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada para contrastar el 83.33% de accuracy en MRPC.

## Limitaciones y advertencias

- Modelo academico: desarrollado como parte de una asignatura, sin validacion en produccion ni mantenimiento declarado.
- Solo clasificacion de pares de frases; no genera texto ni soporta instrucciones.
- Entrenado exclusivamente en MRPC (ingles), por lo que su rendimiento fuera de ese dominio o idioma es incierto.
- Riesgo de sobreajuste al split de validacion de MRPC: la seleccion se hizo sobre el 10% del training set, no sobre el conjunto de validacion oficial.
- Sin datos sobre sesgos; hereda los del modelo base `bert-base-uncased`, entrenado con corpus web en ingles.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero si de falsos positivos/negativos en la clasificacion.
- Licencia Apache 2.0 permite uso comercial, aunque la calidad y robustez del artefacto no estan garantizadas.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alpx02/bert-base-uncased-finetuned-mrpc-eee486
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE (nyu-mll/glue): https://huggingface.co/datasets/nyu-mll/glue
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web.
