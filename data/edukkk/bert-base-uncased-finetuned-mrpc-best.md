# edukkk/bert-base-uncased-finetuned-mrpc-best

## Resumen

El modelo `edukkk/bert-base-uncased-finetuned-mrpc-best` es un ajuste fino (fine-tuning) de BERT-base-uncased sobre la tarea de clasificación de pares de frases del corpus MRPC (Microsoft Research Paraphrase Corpus). Lo publica el usuario edukkk en Hugging Face, y por el nombre del repositorio ("best") se deduce que corresponde al mejor checkpoint obtenido durante un proceso de entrenamiento, probablemente en el contexto de un ejercicio academico o de un experimento personal. No hay informacion adicional sobre el autor ni sobre el proceso de entrenamiento en la model card.

Se trata de un modelo encoder-only de la familia BERT, con 109.483.778 parametros y un tamano de repositorio de 0,4 GB en formato safetensors. Su funcion es la clasificacion de texto: dado un par de frases, predice si son parafrasis o no. No es un modelo generativo ni soporta conversacion, tool calling ni razonamiento multi-paso; es una pieza de infraestructura para pipelines de NLP clasico.

La relevancia de esta ficha es limitada pero concreta: sirve como referencia para quien necesite un clasificador de parafrasis ligero, desplegable en CPU o en GPU de gama baja, y como ejemplo de modelo derivado de BERT con licencia incierta. La model card esta practicamente vacia (generada automaticamente por la plataforma), por lo que la mayoria de los datos tecnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT-base) |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo estandar de BERT-base; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente fp32) |
| Idiomas soportados | no disponible (el modelo base es principalmente ingles; no confirmado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de BERT-base: un transformer encoder-only con 12 capas, atencion multi-cabeza bidireccional y una cabeza de clasificacion sobre el token `[CLS]`. El modelo parte de `bert-base-uncased` (vocabulario de 30.522 tokens, 768 dimensiones ocultas, 12 cabezas de atencion) y se ajusta sobre la tarea MRPC, que consiste en clasificar pares de frases como parafrasis o no parafrasis. El numero de parametros reportado (109,48 M) coincide con el de BERT-base mas la cabeza de clasificacion.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, hiperparametros, uso de RLHF/DPO ni innovaciones tecnicas. El tag `arxiv:1910.09700` hace referencia al paper de Lacoste et al. sobre el calculo de emisiones de carbono (Machine Learning Impact calculator), no a un paper del modelo. No se documenta decodificacion especulativa, atencion linear ni ninguna tecnica especial: es un fine-tuning estandar de BERT.

## Capacidades

- Clasificacion de pares de frases: predice si dos oraciones son parafrasis (etiqueta positiva) o no (etiqueta negativa).
- Clasificacion de texto en general, siempre que se reformule la tarea como un par de secuencias.
- Inferencia en CPU y GPU de gama baja gracias a su tamano reducido.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el modelo base es principalmente ingles.
- No dispone de modo "thinking", audio ni ninguna capacidad especial.

## Casos de uso

- Deteccion de duplicados en bases de datos documentales: dado un par de titulares o parrafos, el modelo indica si son parafrasis, lo que permite deduplicar articulos, FAQs o tickets de soporte.
- Agrupacion de preguntas frecuentes: en un sistema de atencion al cliente, se compara la consulta del usuario con las preguntas canonicas del FAQ para redirigirla a la respuesta correcta.
- Evaluacion de similitud semantica en pipelines de busqueda: como re-ranker ligero de pares (consulta, documento) para filtrar resultados antes de un modelo mas costoso.
- Deteccion de plagio o reescritura: comparar fragmentos de texto para identificar parafrasis en entornos educativos o editoriales.
- Etiquetado de datos para entrenamiento: usar el modelo para pre-etiquetar pares de frases como parafrasis y reducir el esfuerzo de anotacion manual.
- Clasificacion de intenciones en chatbots: reformular la tarea como par (mensaje del usuario, intencion canonica) para asignar intenciones en sistemas conversacionales sencillos.
- Filtrado de contenido duplicado en foros o redes sociales: comparar publicaciones nuevas con las existentes para evitar repeticiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (accuracy, F1, etc.) ni comparaciones con otros modelos. El nombre del repositorio sugiere que se selecciono el mejor checkpoint de un entrenamiento, pero no se documenta el valor de la metrica alcanzada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (tamano del repositorio); en fp16 se reduce a unos 0,2 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, A100, H100). El modelo no aprovecha GPUs de gama alta por su tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (segun el tag `text-embeddings-inference`), endpoints compatibles (tag `endpoints_compatible`), ONNX Runtime, y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado).
- Latencia y throughput estimados: no disponibles. Por el tamano, se espera latencia de milisegundos por par en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| edukkk/bert-base-uncased-finetuned-mrpc-best | 109,48 M | 512 (estandar BERT) | Clasificacion de pares (MRPC) | no disponible | Hugging Face |
| bert-base-uncased (Google) | 110 M | 512 | Modelo base, sin fine-tuning | Apache 2.0 | Hugging Face |
| textattack/bert-base-uncased-MRPC | 110 M | 512 | Clasificacion de pares (MRPC) | Apache 2.0 (heredada) | Hugging Face |
| roberta-base (Facebook) | 125 M | 512 | Modelo base, sin fine-tuning | MIT | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano. No hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa con las alternativas.

## Limitaciones y advertencias

- La model card esta vacia y generada automaticamente: no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion.
- Licencia no disponible: no se puede garantizar el uso comercial. Aunque BERT-base original es Apache 2.0, el fine-tuning no declara licencia, lo que introduce incertidumbre legal.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el clasificador puede producir falsos positivos y falsos negativos en la deteccion de parafrasis.
- Limitacion de contexto: 512 tokens como maximo (estandar de BERT-base); pares de frases mas largas deben truncarse.
- Limitacion de idioma: el modelo base es principalmente ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Sin datos de evaluacion: no se puede afirmar que supere a otras alternativas de la misma tarea.
- El nombre "best" no va acompanado de la metrica que lo justifica; no hay evidencia publicada del rendimiento.
- Uso en produccion: requiere validacion propia con un conjunto de test representativo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/edukkk/bert-base-uncased-finetuned-mrpc-best
- Paper de referencia del tag arxiv (Lacoste et al., 2019, sobre emisiones de carbono): https://arxiv.org/abs/1910.09700
- Modelo base BERT: https://huggingface.co/bert-base-uncased
- Paper original de BERT (Devlin et al., 2018): https://arxiv.org/abs/1810.04805
- Corpus MRPC (GLUE): https://huggingface.co/datasets/glue
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact
