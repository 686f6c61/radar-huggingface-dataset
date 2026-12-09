# gxy25301020046/distilbert-emotion-hw2

## Resumen

`distilbert-emotion-hw2` es un modelo de clasificación de texto en inglés obtenido mediante fine-tuning de `distilbert-base-uncased` sobre el conjunto de datos CARER (Saravia et al., EMNLP 2018), compuesto por tuits etiquetados con seis emociones: tristeza, alegría, amor, ira, miedo y sorpresa. Lo publica el usuario `gxy25301020046` como proyecto de curso (HW2) de la asignatura "人工智能基础" y no cuenta con descargas ni interacciones en el momento de redactar esta ficha.

El modelo resuelve una tarea acotada de clasificación multiclase de emociones en textos cortos, con un tamaño de 66.958.086 parámetros y una ventana de entrada limitada a 64 tokens durante el entrenamiento. Su interés práctico reside en que alcanza un 0,9440 de accuracy y un F1 macro de 0,9182 en el split de validación con solo dos épocas de ajuste fino, lo que lo convierte en un ejemplo útil de ajuste eficiente de un encoder pequeño sobre datos ruidosos de redes sociales.

Arquitectura DistilBERT (transformer encoder destilado de BERT), licencia Apache 2.0, pesos en formato safetensors y un repositorio de 0,3 GB. Es relevante como referencia para pipelines de análisis de sentimiento y emoción de bajo coste computacional, no como modelo generativo ni como sistema de razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, destilado de BERT-base) |
| Parámetros totales | 66.958.086 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (longitud máxima usada en entrenamiento); límite arquitectónico de DistilBERT: 512 tokens |
| Tipos de cuantización | no disponible (el autor no publica variantes cuantizadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`); tokenizador en `tokenizer.json` y `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `distilbert-base-uncased`, un encoder transformer de 6 capas y 66 millones de parámetros obtenido por destilación de conocimiento desde BERT-base. Sobre él se añade una cabeza de clasificación lineal con seis salidas correspondientes a las etiquetas del dataset CARER: `sadness`, `joy`, `love`, `anger`, `fear` y `surprise`. El orden de las etiquetas se almacena en `config.json` mediante los mapas `id2label` y `label2id`.

El ajuste fino se realizó con 16.000 tuits de entrenamiento y 2.000 de validación, 2 épocas, tasa de aprendizaje 2e-5, batch de 16, weight decay de 0,01, optimizador AdamW con el scheduler por defecto de Hugging Face `Trainer`, longitud máxima de 64 tokens con padding dinámico, semilla 42 y una única GPU NVIDIA RTX 5060 Laptop de 8 GB. No se documenta uso de RLHF, DPO ni aumentación de datos; el autor señala además que el mismo cuaderno compara este ajuste fino con un pipeline de características congeladas (vectores `[CLS]` de DistilBERT más un clasificador de scikit-learn), que solo alcanza 0,635 de accuracy en el mismo split.

## Capacidades

- Clasificación de texto en inglés en seis clases de emoción con puntuaciones de probabilidad por clase (`top_k=None` devuelve las seis).
- Análisis de sentimiento a nivel de emoción en textos cortos, especialmente tuits y mensajes de redes sociales.
- Inferencia rápida en CPU y GPU de gama baja gracias al tamaño reducido del encoder.
- Integración directa con la pipeline `text-classification` de Transformers.
- No soporta generación de texto, razonamiento multi-paso, código, matemáticas, visión ni audio.
- No dispone de tool calling ni function calling.
- No está diseñado para uso como agente ni para razonamiento encadenado.
- Capacidad multilingüe nula: solo inglés, con tokenizador `uncased`.

## Casos de uso

- Moderación de comunidades en redes sociales: clasificar respuestas de usuarios en seis emociones para priorizar revisiones de contenido con carga de ira o miedo; el modelo procesa tuits de hasta 64 tokens con latencia muy baja en CPU.
- Monitorización de sentimiento de marca en Twitter: agregar las predicciones por emoción sobre menciones de producto para detectar picos de `anger` o `sadness` y activar alertas al equipo de soporte.
- Enrutado de tickets de atención al cliente: usar la emoción detectada en el primer mensaje para derivar casos de `fear` o `anger` a agentes senior, aprovechando la inferencia barata del encoder de 66 millones de parámetros.
- Etiquetado asistido de datasets: preanotar corpus de tuits con las seis emociones y revisar manualmente solo los casos de baja confianza, dado el F1 macro de 0,9182 en validación.
- Investigación en análisis de afecto: servir como línea base reproducible (semilla 42, hiperparámetros documentados) para comparar con modelos mayores o con enfoques de características congeladas.
- Filtrado previo en pipelines de análisis de opiniones: descartar o priorizar textos con emoción negativa antes de pasarlos a un modelo generativo más costoso, reduciendo el coste total del sistema.
- Docencia y experimentación: ejemplo completo de ajuste fino de DistilBERT con `Trainer` en una GPU de consumo de 8 GB, útil para cursos de NLP.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de validación (2.000 muestras):

| Métrica | Valor |
|---|---|
| Accuracy | 0,9440 |
| F1 ponderado | 0,9441 |
| F1 macro | 0,9182 |
| Pérdida de evaluación | 0,1430 |
| Recall por clase | de 0,88 (`love`) a 0,98 (`sadness`) |
| Línea base con características congeladas + regresión logística | 0,635 de accuracy |

No se han publicado resultados en benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,3 GB de pesos; con overhead de activaciones, menos de 1 GB en la práctica.
- Cabe holgadamente en cualquier GPU de consumo (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU para lotes pequeños.
- Entrenamiento reproducido por el autor en una NVIDIA RTX 5060 Laptop de 8 GB con batch 16 y longitud 64.
- Opciones de despliegue: pipeline de Transformers, TorchServe, FastAPI con `transformers`, ONNX Runtime y conversión a GGUF para llama.cpp si se desea (no se publican ficheros GGUF).
- No se documentan latencias ni throughput medidos; por el tamaño del modelo se espera un throughput de miles de secuencias cortas por segundo en GPU moderna, pero es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gxy25301020046/distilbert-emotion-hw2` | 66,9 M | 64 tokens (entrenamiento) | Clasificación de 6 emociones (CARER) | Apache 2.0 | Hugging Face, 0 descargas |
| `bhadresh-savani/distilbert-base-uncased-emotion` | ~67 M | 512 tokens | Clasificación de 6 emociones (CARER) | Apache 2.0 | Hugging Face, ampliamente usado |
| `j-hartmann/emotion-english-distilroberta-base` | ~82 M | 512 tokens | Clasificación de 7 emociones (GoEmotions + otros) | MIT | Hugging Face, muy usado |
| `distilbert-base-uncased` (base sin ajustar) | 66,9 M | 512 tokens | Enmascarado de lenguaje | Apache 2.0 | Hugging Face |

No se dispone de comparación directa de métricas entre estos modelos en la información proporcionada; las cifras de accuracy del modelo descrito no son directamente comparables con las de los alternativos sin evaluarlos sobre el mismo split.

## Limitaciones y advertencias

- Entrenado exclusivamente con tuits cortos en inglés en minúsculas; el rendimiento cae con textos largos, formales o de otros dominios.
- Hereda el ruido de etiquetas de CARER, cuyas anotaciones son colaborativas y parcialmente subjetivas.
- Depende en gran medida de palabras de emoción explícitas; es más débil ante negación, sarcasmo e ironía.
- Confusión documentada entre `joy` y `love`, y entre `sadness`, `anger` y `fear`, clases con menos ejemplos de entrenamiento.
- No apto para análisis clínico de afecto ni para decisiones de alto riesgo.
- Solo inglés: no admite castellano ni otros idiomas sin reentrenamiento.
- Ventana efectiva de 64 tokens en entrenamiento; entradas más largas se truncan y pueden perder la emoción principal.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un proyecto de curso sin mantenimiento ni garantías; conviene validarlo en el dominio objetivo antes de producción.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en textos ambiguos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gxy25301020046/distilbert-emotion-hw2
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Dataset CARER: https://huggingface.co/datasets/emotion
- Paper de CARER (Saravia et al., EMNLP 2018): https://aclanthology.org/D18-1404/
- Documentación de DistilBERT: https://huggingface.co/docs/transformers/model_doc/distilbert
