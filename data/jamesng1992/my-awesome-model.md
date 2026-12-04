# jamesng1992/my-awesome-model

## Resumen

My Awesome Model es un clasificador binario de sentimiento en inglés construido mediante fine-tuning de DistilBERT (distilbert-base-uncased) con la API Trainer de Hugging Face Transformers. Lo publica el usuario jamesng1992 como artefacto de un laboratorio educativo (Lab 1) cuyo objetivo es demostrar el flujo completo de ajuste, evaluacion, guardado y publicacion de un clasificador transformer. No es un modelo pensado para produccion ni para decisiones reales.

El modelo resuelve una tarea muy acotada: asignar etiqueta negativa (clase 0) o positiva (clase 1) a texto en inglés. Su relevancia es exclusivamente didactica: sirve como ejemplo reproducible de fine-tuning con hiperparametros documentados y de las trampas habituales (dataset sintetico diminuto, metricas pobres, necesidad de evaluacion independiente).

Arquitectura DistilBERT (transformer encoder destilado de BERT-base), 66.955.010 parametros totales, licencia Apache 2.0 y un repositorio de 0,3 GB en safetensors. El contexto maximo es el de DistilBERT: 512 tokens. Con solo 32 ejemplos de entrenamiento y 8 de validacion, sus resultados no permiten extrapolar comportamiento en dominios reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT for sequence classification (transformer encoder, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (limite de DistilBERT) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas; al ser un modelo pequeno es viable conversion a ONNX o cuantizacion dinamica con herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

DistilBERT es un transformer encoder de 6 capas obtenido por destilacion de conocimiento de BERT-base, con aproximadamente la mitad de parametros y una velocidad de inferencia superior. Sobre ese checkpoint se anade una cabeza de clasificacion de secuencia con dos etiquetas (negativo/positivo). El fine-tuning se realizo con Hugging Face Transformers Trainer sobre PyTorch, con learning rate 2e-5, batch size 8 y 3 epocas.

Los datos de entrenamiento son 32 ejemplos sinteticos en ingles balanceados entre sentimiento positivo y negativo, mas 8 ejemplos de validacion separados. No es un dataset publicado en Hugging Face y no representa poblaciones reales ni la diversidad del ingles. No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales; tampoco innovaciones de decodificacion o atencion. El entrenamiento es un ejercicio academico sin preprocesamiento ni aumentacion de datos descritos.

## Capacidades

- Clasificacion binaria de sentimiento (negativo/positivo) en texto en inglés.
- Inferencia via `pipeline("text-classification")` de Transformers, con truncamiento a 512 tokens.
- Salida de etiquetas `LABEL_0` (negativo) y `LABEL_1` (positivo) con puntuacion de confianza asociada.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles (segun tags del repositorio).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidad multilingue: no; solo ingles.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Docencia de fine-tuning: reproducir el flujo completo (carga de DistilBERT, entrenamiento con Trainer, evaluacion, guardado y publicacion) en un laboratorio o curso introductorio de NLP.
- Demostracion de pipelines de Hugging Face: ilustrar como se invoca un clasificador con `pipeline` y como se interpretan `LABEL_0`/`LABEL_1` en ejemplos controlados.
- Pruebas de integracion de infraestructura: validar el despliegue de un endpoint compatible con Text Embeddings Inference usando un modelo pequeno de 0,3 GB y 67 M de parametros.
- Benchmark educativo de limitaciones: comparar sus metricas (accuracy 0,375) con la linea base de clase mayoritaria para discutir por que un dataset diminuto no generaliza.
- Ejemplo de auditoria de model cards: usar la ficha del autor como caso practico de documentacion de hiperparametros, datos y limitaciones eticas.
- Prototipado interno sin valor de decision: probar el formato de entrada/salida de un clasificador de sentimiento antes de sustituirlo por un modelo entrenado con datos reales.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los 8 ejemplos de validacion (precision, recall y F1 para la clase positiva):

| Metrica | Valor |
|---|---|
| Validation loss | 0,6860 |
| Accuracy | 0,3750 (37,5 %) |
| Precision (clase 1) | 0,4286 |
| Recall (clase 1) | 0,7500 |
| F1 (clase 1) | 0,5455 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, GLUE, SST-2) en la informacion disponible. La accuracy queda por debajo del 50 % de la linea base de clase mayoritaria en un conjunto balanceado.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (67 M de parametros, ~268 MB de pesos); ~70-140 MB con cuantizacion de 8 o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, T4); tambien funciona en CPU con latencia de milisegundos por lote pequeno.
- Cabe holgadamente en GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: Transformers con `pipeline`, Text Embeddings Inference (tag `text-embeddings-inference`), ONNX Runtime y contenedores de inferencia compatibles con endpoints; no se documenta soporte nativo de vLLM, llama.cpp u Ollama para este checkpoint.
- Latencia y throughput: no disponibles de forma oficial; por tamano, se espera inferencia en CPU del orden de decenas de milisegundos por lote pequeno y throughput alto en GPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jamesng1992/my-awesome-model | 66,96 M | 512 | Clasificacion de sentimiento (2 clases) | Apache 2.0 | Hugging Face, 11 descargas |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 | Clasificacion de sentimiento (2 clases) | Apache 2.0 | Hugging Face, muy extendido |
| distilbert-base-uncased (base) | 66,96 M | 512 | Modelo base, requiere fine-tuning | Apache 2.0 | Hugging Face |
| roberta-base | ~125 M | 512 | Clasificacion/generacion de representaciones | MIT | Hugging Face |

El modelo solo es comparable en tamano y arquitectura con DistilBERT; en calidad de prediccion no hay datos publicados que permitan una comparacion rigurosa con clasificadores de sentimiento establecidos, y sus metricas de validacion son inferiores a la linea base.

## Limitaciones y advertencias

- Accuracy de validacion del 37,5 %, por debajo del 50 % de la linea base de clase mayoritaria en un conjunto balanceado.
- Dataset de entrenamiento sintetico de 32 ejemplos y validacion de 8: no permite establecer generalizacion ni equidad en dominios reales.
- El autor declara explicitamente que no es apto para produccion, priorizacion de soporte al cliente ni decisiones que requieran predicciones fiables.
- Dificultades esperadas con negacion, sarcasmo, textos largos, idioma no ingles y estilos de escritura poco representados.
- No se evaluo equidad demografica ni sesgos por subgrupo.
- Solo ingles; el truncamiento a 512 tokens puede perder informacion en documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas hacen desaconsejable cualquier uso en produccion sin reentrenamiento y validacion independiente.
- Las puntuaciones de confianza no estan calibradas ni garantizadas como correctas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesng1992/my-awesome-model
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentacion de DistilBERT en Transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
- Documentacion de la API Trainer: https://huggingface.co/docs/transformers/main_classes/trainer
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
