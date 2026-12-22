# MahithaTU/m_question_answering_model

## Resumen

`m_question_answering_model` es un modelo de respuesta a preguntas extractiva (question answering) publicado en Hugging Face por el usuario MahithaTU. Se trata de un ajuste fino (fine-tuning) de `distilbert/distilbert-base-uncased`, la variante destilada de BERT con 66,4 millones de parametros, entrenado mediante la libreria `transformers` con el flujo `generated_from_trainer`.

El modelo resuelve la tarea de localizar la respuesta a una pregunta dentro de un texto de contexto, devolviendo el fragmento (span) correspondiente. Por su tamano reducido y su arquitectura encoder-only, es adecuado para escenarios de bajo coste computacional y baja latencia, aunque la model card no documenta el dataset de entrenamiento ni resultados de evaluacion mas alla de la perdida de validacion.

Es relevante como ejemplo de modelo pequeno de QA desplegable en CPU o GPU consumer, pero debe tratarse con cautela: la informacion publicada es minima (dataset desconocido, sin benchmarks, sin idiomas declarados) y el modelo tiene 23 descargas y 0 likes, lo que sugiere un uso experimental o academico mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder-only, destilado de BERT-base) |
| Parametros totales | 66.364.418 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT-base soporta hasta 512 tokens por diseno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es `uncased` en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder-only de 6 capas obtenido por destilacion de BERT-base (12 capas, 110 M de parametros). DistilBERT conserva aproximadamente el 97 % del rendimiento de BERT-base con un 40 % menos de parametros y una velocidad de inferencia cercana al doble. La cabeza de salida se adapta a la tarea de question answering extractiva, que predice las posiciones de inicio y fin del span de respuesta dentro del contexto.

El entrenamiento se realizo con el `Trainer` de `transformers` sobre un dataset no identificado en la model card ("unknown dataset"). Los hiperparametros documentados son: learning rate 2e-05, train batch size 16, eval batch size 16, seed 42, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal, 3 epocas y 750 pasos totales. La perdida de validacion evoluciono de 2.2698 (epoca 1, paso 250) a 1.6971 (epoca 2, paso 500) y 1.6330 (epoca 3, paso 750). No se documenta el uso de RLHF, DPO ni tecnicas de destilacion adicionales durante el ajuste fino. Versiones de framework: Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1, Tokenizers 0.23.3.

## Capacidades

- Respuesta a preguntas extractiva: dado un contexto y una pregunta, devuelve el fragmento del contexto que responde a la pregunta.
- Procesamiento de texto en ingles (heredado del modelo base `uncased`; los idiomas no estan declarados explicitamente).
- Inferencia rapida y de bajo coste gracias a la arquitectura destilada de 66 M de parametros.
- No dispone de generacion de texto libre, razonamiento multi-paso, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta uso como agente ni multi-step reasoning.
- No dispone de modo de pensamiento (thinking) ni etiquetas think.
- Capacidad multilingue no disponible (el modelo base es en ingles).

## Casos de uso

- Extraccion de respuestas en formularios y documentos: el modelo puede recibir un parrafo de un contrato o manual y una pregunta concreta ("cual es la fecha de vencimiento") y devolver el span exacto, gracias a su cabeza de QA extractiva y su bajo coste de inferencia.
- Busqueda semantica sobre bases documentales: integrado en un pipeline de recuperacion (RAG ligero) para extraer la respuesta concreta de los fragmentos recuperados, sin necesidad de un modelo generativo.
- Atencion al cliente basada en FAQ: dado un catalogo de respuestas y la consulta del usuario, localizar el fragmento relevante en la FAQ; adecuado por su latencia baja en CPU.
- Clasificacion y extraccion en pipelines de datos: procesar lotes de pares (contexto, pregunta) para anotar conjuntos de datos o validar extracciones en tareas de anotacion.
- Prototipado academico y docencia: ejemplo reproducible de fine-tuning con `Trainer` para ensenar el flujo de QA extractiva en transformers.
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPUs consumer de gama baja, sirve para demos locales o servicios con presupuesto de VRAM muy reducido.
- Filtrado previo en pipelines de moderacion o compliance: localizar en un texto si aparece una mencion concreta (por ejemplo, clausulas o terminos prohibidos) antes de pasar a un modelo mayor.

## Benchmarks y rendimiento

El model-index oficial declara una lista de resultados vacia (`"results": []`). La unica metrica publicada es la perdida de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Validation loss (epoca 3, paso 750) | 1.6330 |
| Validation loss (epoca 2, paso 500) | 1.6971 |
| Validation loss (epoca 1, paso 250) | 2.2698 |

No se han publicado resultados de benchmarks (SQuAD, MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 265 MB solo para pesos (66,4 M de parametros x 4 bytes), mas activaciones y overhead; en fp16/bf16 se reduce a unos 133 MB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090) y tambien en CPU.
- GPU recomendadas: no requiere GPU dedicada; para lotes grandes se puede usar cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: `transformers` (pipeline `question-answering`), ONNX Runtime, y exportacion a formatos ligeros; no se documenta soporte verificado de vLLM, TGI ni llama.cpp (este ultimo no aplica a un encoder-only en safetensors sin conversion a GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de decenas de milisegundos por consulta en CPU moderna y de pocos milisegundos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MahithaTU/m_question_answering_model` | 66,4 M | no disponible (base: 512) | QA extractiva | apache-2.0 | Hugging Face (23 descargas) |
| `distilbert/distilbert-base-uncased` (modelo base) | 66,4 M | 512 | encoder general (sin cabeza QA) | apache-2.0 | Hugging Face |
| `distilbert-base-uncased-distilled-squad` | 66,4 M | 512 | QA extractiva (SQuAD) | apache-2.0 | Hugging Face |
| `deepset/bert-base-cased-squad2` | 110 M | 512 | QA extractiva | apache-2.0 | Hugging Face |

La comparativa se basa en el modelo base y en alternativas conocidas de la misma categoria; no se dispone de resultados de benchmarks del modelo evaluado para comparar rendimiento numerico.

## Limitaciones y advertencias

- Dataset de entrenamiento desconocido: la model card indica "unknown dataset", por lo que no se puede evaluar la distribucion de los datos ni el dominio de aplicacion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (F1/EM) frente a alternativas como `distilbert-base-uncased-distilled-squad`.
- Idioma: el modelo base es `uncased` en ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera pobre.
- Riesgo de alucinacion: al ser un modelo extractivo, no inventa texto, pero puede devolver spans incorrectos o irrelevantes si la respuesta no esta en el contexto; no hay umbral de confianza documentado.
- Sesgos: heredados de BERT-base y del dataset no documentado; no se han publicado analisis de sesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales, pero el autor no ofrece informacion sobre el origen de los datos de entrenamiento, lo que puede afectar a la seguridad juridica en produccion.
- Caveat de produccion: con 23 descargas y 0 likes, el modelo parece experimental; se recomienda validarlo en el dominio objetivo antes de desplegarlo.
- Longitud de contexto: no declarada en la ficha; el limite de 512 tokens del modelo base es una restriccion importante para documentos largos, que requeriran troceado previo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MahithaTU/m_question_answering_model
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Documentacion de la tarea question-answering en transformers: https://huggingface.co/docs/transformers/task_summary#question-answering
