# Kairom/distilbert-base-uncased-archive

## Resumen

Kairom/distilbert-base-uncased-archive es un repositorio de archivo comunitario que replica los pesos de distilbert/distilbert-base-uncased, el modelo destilado de BERT desarrollado originalmente por Hugging Face. No se trata de un modelo nuevo ni de un fine-tuning: el autor declara explicitamente que todos los pesos, la arquitectura y el credito pertenecen al modelo original, y que este repositorio solo existe como copia en formato safetensors dentro de la iniciativa community-archive.

El modelo subyacente, DistilBERT, es un transformer encoder de 6 capas obtenido mediante destilacion de conocimiento de BERT-base. Con 66.985.530 parametros, conserva aproximadamente el 97 % del rendimiento de BERT-base en tareas de comprension del lenguaje (GLUE) siendo un 40 % mas pequeno y un 60 % mas rapido en inferencia. Es un modelo exclusivamente de representaciones (encoder), sin cabeza de generacion de texto, pensado para extraccion de embeddings y fine-tuning en tareas discriminativas.

Su relevancia actual es limitada pero concreta: sirve como referencia estable y reproducible para pipelines de clasificacion, NER o similitud semantica que necesitan un encoder ligero, y este repositorio concreto anade el valor de estar en safetensors, lo que facilita su carga con las librerias modernas de Hugging Face sin depender del formato pytorch binario original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT destilado, 6 capas) |
| Parametros totales | 66.985.530 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de BERT; no confirmada en la informacion del repositorio) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (el modelo base es predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de DistilBERT: un transformer encoder con 6 capas, 12 cabezas de atencion y dimension oculta de 768, resultado de aplicar destilacion de conocimiento sobre BERT-base durante la fase de preentrenamiento. El objetivo de destilacion combina la distribucion de probabilidad del profesor (soft targets), la perdida de enmascaramiento de tokens y una perdida de coseno sobre los estados ocultos. No incorpora atencion lineal, decodificacion especulativa ni mecanismos MoE.

El entrenamiento original se realizo sobre el mismo corpus que BERT (BooksCorpus y Wikipedia en ingles), con aproximadamente 3.300 millones de tokens, sin datos de RLHF ni DPO, ya que es un encoder y no un modelo generativo. Este repositorio de Kairom no aporta entrenamiento adicional: es una conversion o copia de los pesos originales a safetensors, sin modificaciones de arquitectura ni de pesos segun la model card.

## Capacidades

- Generacion de texto: no. Es un encoder sin cabeza de lenguaje; no produce texto autoregresivo.
- Extraccion de embeddings contextuales de frases y tokens, aptos para similitud semantica y recuperacion.
- Clasificacion de secuencias (sentimiento, topicos, spam) mediante fine-tuning con cabeza lineal.
- Etiquetado de tokens: NER, POS tagging, chunking.
- Question answering extractivo (SQuAD-style) tras fine-tuning.
- Razonamiento y matematicas: no disponible de forma nativa; depende de fine-tuning especifico.
- Tool calling / function calling: no soportado de forma nativa.
- Capacidades de agente o multi-step reasoning: no soportadas.
- Capacidades multilingues: limitadas; el modelo base esta entrenado principalmente en ingles.
- Capacidades especiales: ninguna (sin vision, audio ni thinking mode).

## Casos de uso

- Clasificacion de tickets de soporte: fine-tuning de una cabeza lineal sobre los embeddings del encoder para categorizar incidencias por area y prioridad; el bajo coste computacional permite procesar lotes grandes en CPU.
- Deteccion de spam y moderacion de contenido: el modelo sirve como clasificador binario rapido en pipelines de pre-filtrado antes de modelos mas grandes.
- Extraccion de entidades en documentos: NER sobre textos en ingles con un coste de inferencia muy inferior al de un LLM generativo, adecuado para procesar volumenes altos.
- Busqueda semantica y deduplicacion: generacion de embeddings de frases para indexar y recuperar documentos similares en un motor vectorial; 66 M de parametros caben holgadamente en memoria.
- Question answering extractivo sobre base documental: fine-tuning sobre SQuAD o un corpus propio para responder preguntas localizando el span relevante en el contexto.
- Clasificacion de sentimiento en resenas: modelo de referencia para comparar mejoras de fine-tuning o como baseline en experimentos academicos.
- Pre-filtrado en pipelines RAG: descartar fragmentos irrelevantes antes de enviarlos a un modelo generativo, reduciendo coste y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye metricas y el autor remite al modelo original; los datos de GLUE de DistilBERT no se reproducen aqui para no inventar cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB de pesos; en fp16 alrededor de 0,13 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) e incluso en telefonos moviles con runtime optimizado.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, TorchScript, TGI para serving de encoders; llama.cpp y Ollama no aplican porque no hay variantes GGUF publicadas.
- Latencia y throughput: no disponibles en la informacion proporcionada; en CPU moderna se espera un throughput de cientos de secuencias por segundo con batching, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kairom/distilbert-base-uncased-archive | 66,9 M | 512 (heredado) | Apache 2.0 | Hugging Face | Copia en safetensors del original |
| distilbert/distilbert-base-uncased | 66,9 M | 512 | Apache 2.0 | Hugging Face | Modelo original, misma arquitectura y pesos |
| bert-base-uncased | 110 M | 512 | Apache 2.0 | Hugging Face | Profesor de DistilBERT, mayor precision y coste |
| MiniLM-L6-v2 | 22,7 M | 256 | Apache 2.0 | Hugging Face | Encoder mas pequeno, habitual en sentence embeddings |

La diferencia practica entre este repositorio y el modelo original es nula en pesos; la eleccion entre ambos es de conveniencia de formato. Frente a BERT-base, DistilBERT ofrece un 40 % menos de parametros a cambio de una perdida de rendimiento en GLUE de aproximadamente 2-3 puntos segun la literatura original.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para chat, redaccion ni resumen sin una cabeza entrenada especificamente.
- Entrenado principalmente en ingles; el rendimiento en castellano u otros idiomas sera notablemente inferior sin fine-tuning.
- Ventana de contexto de 512 tokens, insuficiente para documentos largos sin troceado previo.
- Riesgo de sesgos heredados del corpus de Wikipedia y BooksCorpus, incluyendo sesgos de genero y culturales.
- Riesgo de alucinacion no aplica en el sentido generativo, pero puede producir clasificaciones erroneas con alta confianza en dominios fuera de distribucion.
- Licencia Apache 2.0 permite uso comercial, pero conviene citar el modelo original y verificar la procedencia de los pesos del archivo comunitario.
- Repositorio con 0 descargas y sin pipeline declarado: no hay garantia de que los pesos sean identicos byte a byte al original; conviene validar contra distilbert/distilbert-base-uncased antes de usarlo en produccion.
- Fecha de creacion en 2026 y ausencia de documentacion adicional: la trazabilidad del archivo es limitada.

## Enlaces

- Repositorio del archivo: https://huggingface.co/Kairom/distilbert-base-uncased-archive
- Modelo original: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Paper de BERT (Devlin et al., 2018): https://arxiv.org/abs/1810.04805
