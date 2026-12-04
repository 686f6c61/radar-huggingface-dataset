# gg233gg/distilbert-emotion-hw2

## Resumen

distilbert-emotion-hw2 es un modelo de clasificación de texto en inglés obtenido mediante ajuste fino (fine-tuning) de distilbert-base-uncased sobre el split de entrenamiento del dataset dair-ai/emotion. Lo desarrolla el usuario gg233gg y su propósito es predecir seis emociones en textos cortos: sadness, joy, love, anger, fear y surprise. Se trata, por tanto, de una tarea de clasificación multiclase de una sola etiqueta por secuencia, no de un modelo generativo.

El modelo es una destilación de BERT con 66.958.086 parámetros (aproximadamente 67 millones) y una arquitectura transformer encoder de 6 capas. Su relevancia es práctica: ofrece un clasificador de emociones ligero, rápido y con licencia Apache 2.0, adecuado para integrarse en pipelines de análisis de sentimiento y emociones en producción con requisitos de cómputo muy bajos.

El repositorio ocupa 0,3 GB y contiene pesos en formato safetensors. El autor reporta una accuracy del 94,15 % y un F1 ponderado del 94,16 % en validación, y un 92,60 % de accuracy y 92,64 % de F1 ponderado en test. El modelo fue seleccionado por F1 ponderado de validación y se entrenó con un learning rate de 2e-05, 2 épocas, batch size 8 y semilla 42 sobre una NVIDIA GeForce RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base distilbert-base-uncased admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible; al ser safetensors, admite cuantizacion a int8 y a formatos GGUF/ONNX mediante herramientas externas |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un transformer encoder de 6 capas y 66.958.086 parámetros obtenido por destilación de distilbert-base-uncased. Sobre esta base se añade una cabeza de clasificación de secuencia con 6 etiquetas de salida (sadness, joy, love, anger, fear, surprise). El modelo procesa texto tokenizado con el tokenizador WordPiece de distilbert-base-uncased y produce una distribución de probabilidad sobre las seis clases.

El ajuste fino se realizó sobre el split de entrenamiento del dataset dair-ai/emotion con los hiperparámetros indicados en la model card: learning rate 2e-05, 2 épocas, batch size 8 y semilla 42, ejecutado en una NVIDIA GeForce RTX 5090. La selección del checkpoint final se hizo por F1 ponderado en validación. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa, lo cual es coherente con un modelo discriminativo y no generativo.

## Capacidades

- Clasificación de emociones en textos cortos en inglés con seis etiquetas: sadness, joy, love, anger, fear y surprise.
- Asignación de una única etiqueta por secuencia, con puntuación de confianza asociada.
- Procesamiento de frases y párrafos breves (típicamente comentarios, tuits, reseñas o mensajes).
- Inferencia de baja latencia y bajo coste computacional por su tamaño reducido.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking ni de capacidades de visión o audio.
- Capacidad multilingüe limitada al inglés; no se ha entrenado para otros idiomas.

## Casos de uso

- Análisis de sentimiento y emociones en redes sociales: clasificar tuits o comentarios cortos en las seis categorías para monitorizar la percepción de una marca o un evento, aprovechando la baja latencia del modelo.
- Moderación de comunidades: detectar mensajes con carga emocional negativa (anger, sadness) para priorizar la revisión humana en foros o chats.
- Encuestas y formularios abiertos: etiquetar automáticamente respuestas de texto libre de clientes o empleados para agregar resultados por emoción sin revisión manual.
- Atención al cliente: enriquecer tickets con una etiqueta emocional que permita enrutar los casos de frustración o enfado a agentes especializados.
- Investigación en ciencias sociales: clasificar grandes corpus de texto corto en inglés para estudios de opinión o análisis de discurso, dado el reducido coste de inferencia.
- Enriquecimiento de datasets: generar etiquetas emocionales preliminares sobre corpus no etiquetados que luego se revisen o se usen para entrenar otros modelos.
- Filtrado previo en pipelines de NLP: como primer clasificador rápido que descarte o marque documentos antes de pasarlos a modelos más grandes y costosos.

## Benchmarks y rendimiento

| Split | Accuracy | Weighted F1 |
|---|---:|---:|
| Validation | 94,15 % | 94,16 % |
| Test | 92,60 % | 92,64 % |

No se han publicado en la información disponible resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un modelo de clasificación de emociones.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 268 MB de pesos); en int8, alrededor de 67 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo se entrenó en una NVIDIA GeForce RTX 5090, pero para inferencia basta una GPU integrada o una GTX 1050.
- Cabe en cualquier GPU de consumo actual e incluso en CPU con latencias aceptables para textos cortos.
- Opciones de despliegue: pipeline de transformers, vLLM, TGI, ONNX Runtime, llama.cpp (previa conversión a GGUF) y Ollama (previa conversión).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por su tamaño, se espera un throughput alto en GPU y suficiente en CPU para cargas moderadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gg233gg/distilbert-emotion-hw2 | 66,9 M | no disponible (base: 512) | Clasificación de emociones (6 clases, inglés) | apache-2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 | Análisis de sentimiento binario (inglés) | apache-2.0 | Hugging Face |
| bhadresh-savani/bert-base-uncased-emotion | ~110 M | 512 | Clasificación de emociones (6 clases, inglés) | apache-2.0 | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Clasificación de emociones (7 clases, inglés) | apache-2.0 | Hugging Face |

La comparación con estos modelos es orientativa: no se dispone en la información proporcionada de sus métricas exactas para contrastar directamente con el 92,60 % de accuracy en test de este modelo.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; su uso con textos en castellano u otros idiomas producirá predicciones poco fiables.
- Entrenado sobre el dataset dair-ai/emotion, con posible sesgo de dominio y de anotación; puede no generalizar bien a registros muy distintos (texto técnico, jurídico o literario).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en textos ambiguos o con emociones mixtas.
- Asigna una sola etiqueta por secuencia, por lo que no representa emociones simultáneas.
- El contexto efectivo está limitado por el modelo base distilbert-base-uncased (512 tokens); los textos más largos deben truncarse.
- Licencia Apache 2.0, que permite uso comercial con atribución y sin garantías; conviene revisar los términos del dataset de entrenamiento para usos derivados.
- Modelo con pocas descargas (18) y sin likes en el momento de la consulta; no hay evidencia de validación externa más allá de las métricas reportadas por el autor.
- No apto para diagnóstico clínico ni para decisiones sensibles sobre personas basadas únicamente en la emoción detectada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gg233gg/distilbert-emotion-hw2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/dair-ai/emotion
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
