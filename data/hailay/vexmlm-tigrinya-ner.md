# Hailay/VEXMLM-Tigrinya-NER

## Resumen

VEXMLM-Tigrinya-NER es un modelo de reconocimiento de entidades nombradas (NER) para tigriña, obtenido por ajuste fino del modelo base Hailay/VEXMLM, una variante de XLM-R con vocabulario extendido para lenguas de escritura ge'ez. Lo desarrolla Hailay Kidu Teklehaymanot y colaboradores, y resuelve la tarea de etiquetado de entidades (persona, organización, localización, fecha y miscelánea) en una lengua africana de bajos recursos para la que los modelos multilingües genéricos rinden de forma deficitaria.

El modelo se publica como cinco checkpoints independientes, uno por semilla (42 a 46), y las métricas oficiales corresponden a la media y desviación típica de esas cinco ejecuciones sobre el split de test: Entity-F1 de 72,82 ± 0,79, Macro-F1 de 82,19 ± 0,69 y precisión de 95,15 ± 0,05. Es relevante ahora porque acompaña a un artículo aceptado en el workshop LM4UC de IJCAI 2026 sobre expansión de vocabulario para lenguas africanas, e incluye código de reproducción completa.

Arquitectónicamente es un `XLMRobertaForTokenClassification` con un vocabulario de 280.002 subpalabras (30.000 tokens ge'ez añadidos al SentencePiece original) y una longitud máxima de secuencia de 256 tokens durante el ajuste fino. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) para token classification, `XLMRobertaForTokenClassification` |
| Parametros totales | no disponible (heredados de XLM-R base con vocabulario ampliado a 280.002) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima usada en ajuste fino; la del encoder base no se especifica) |
| Tipos de cuantizacion | no disponible (repo en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | tigriña (ti) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa con la cabeza de clasificación token a token estándar de Hugging Face, inicializado desde Hailay/VEXMLM. Ese modelo base parte de XLM-R y amplía el vocabulario a 280.002 subpalabras mediante la fusión de 30.000 tokens ge'ez en el modelo SentencePiece, seguido de preentrenamiento MLM continuado. La cabeza produce 11 etiquetas en formato BIO que cubren PER, ORG, LOC, DATE y MISC.

El ajuste fino se realizó con una única configuración (hash `ce27cc194946`) sobre el dataset Tigrinya NER, con longitud máxima de 256, batch de 32, 4 épocas, tasa de aprendizaje 2e-5 con decaimiento lineal y 10 % de warmup, weight decay 0,01, clipping de gradiente 1,0, optimizador AdamW y precisión bf16, entrenando todos los parámetros en una A100 de 40 GB. Las ejecuciones son reproducibles bit a bit mediante `enable_full_determinism`, `CUBLAS_WORKSPACE_CONFIG=:4096:8` y `dataloader_num_workers=0`. No se realizó búsqueda de hiperparámetros y las comparativas del artículo son de una sola semilla.

## Capacidades

- Reconocimiento de entidades nombradas en tigriña con 11 etiquetas BIO (PER, ORG, LOC, DATE, MISC y sus variantes B-/I-).
- Etiquetado a nivel de token sobre texto tokenizado por palabras (`is_split_into_words=True`).
- Manejo de texto en escritura ge'ez gracias al vocabulario extendido del modelo base.
- Inferencia por lotes con la API estándar de transformers (`AutoTokenizer`, `AutoModelForTokenClassification`).
- Selección de checkpoint por semilla mediante el argumento `subfolder`, útil para análisis de varianza.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un clasificador de tokens.

## Casos de uso

- Extracción de entidades en noticias en tigriña: el modelo identifica personas, organizaciones y localizaciones en artículos periodísticos, adecuado por su entrenamiento específico en el dominio de NER sobre texto general.
- Construcción de bases de conocimiento: poblar grafos de entidades y relaciones a partir de corpus en tigriña, usando las etiquetas PER/ORG/LOC como nodos iniciales.
- Anonimización y seudonimización de documentos: detectar nombres de persona y organizaciones antes de publicar corpus o informes, con la precisión de 95,15 del benchmark como referencia orientativa.
- Indexación y búsqueda semántica: enriquecer índices documentales con metadatos de entidades para mejorar la recuperación en archivos en tigriña.
- Análisis de discurso y monitorización de medios: seguimiento de menciones de actores políticos y organizaciones a lo largo del tiempo en colecciones de texto.
- Investigación lingüística de bajos recursos: servir como línea base reproducible (cinco semillas publicadas) para estudios comparativos de NER en lenguas ge'ez.
- Procesamiento de documentos históricos o administrativos digitalizados: extracción de fechas y localizaciones en texto plano tras OCR, con la advertencia de que el rendimiento fuera del dominio del dataset no está caracterizado.

## Benchmarks y rendimiento

Evaluación sobre el split de test del dataset Tigrinya NER, media ± desviación típica de cinco semillas (42 a 46), una sola configuración, A100-PCIE-40GB.

| Metrica | Resultado |
|---|---|
| Entity-F1 | 72,82 ± 0,79 |
| Macro-F1 | 82,19 ± 0,69 |
| Accuracy | 95,15 ± 0,05 |

No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 6,0 GB e incluye cinco checkpoints; un solo checkpoint en fp32 ronda los 1,1-1,2 GB. En fp16/bf16, aproximadamente 0,6 GB de pesos más activaciones para secuencias de hasta 256 tokens.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente para inferencia en precisión reducida; el ajuste fino se validó en una NVIDIA A100 de 40 GB con batch 32.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers con PyTorch, pipeline `token-classification` de Hugging Face, TorchServe o endpoints compatibles (el repo está marcado como `endpoints_compatible`). Para CPU, exportación a ONNX recomendable; no hay variantes GGUF publicadas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NER en tigriña | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VEXMLM-Tigrinya-NER | no disponible (XLM-R ampliado, vocab 280.002) | 256 en ajuste fino | Entity-F1 72,82 ± 0,79 (5 semillas) | Apache 2.0 | Hugging Face, 5 checkpoints |
| XLM-RoBERTa base (NER multilingüe) | ~278 M | 512 | no disponible en la información | MIT | Hugging Face |
| Modelos NER multilingües genéricos (p. ej. variantes de mBERT) | ~178 M | 512 | no disponible en la información | según variante | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el artículo reporta comparativas de una sola semilla que no se detallan aquí.

## Limitaciones y advertencias

- Ajustado exclusivamente para tigriña y para el esquema de 11 etiquetas del dataset Tigrinya NER; el rendimiento en otros idiomas, dominios o esquemas de etiquetas no está caracterizado.
- El modelo base cubre amharico y tigriña; otras lenguas de escritura ge'ez no formaron parte del preentrenamiento.
- El texto de preentrenamiento es de origen no documentado y licencia desconocida, e incluye traducciones religiosas junto a prosa web general; el modelo puede reflejar esos sesgos y distribuciones.
- Estudio de una sola configuración sin búsqueda de hiperparámetros; las comparativas del artículo son de una sola semilla, por lo que la robustez frente a cambios de configuración no está medida.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la detección de entidades; la puntuación de 72,82 de Entity-F1 implica un margen de error apreciable en producción.
- Las predicciones sobre texto arbitrario del usuario son demostrativas y no reproducen la métrica del benchmark, que proviene del split de test.
- La licencia Apache 2.0 se hereda de xlm-roberta-base; conviene verificar la procedencia del corpus de preentrenamiento antes de un uso comercial sensible.
- Longitud máxima de 256 tokens en el ajuste fino: documentos más largos requieren fragmentación y pueden perder entidades en los límites de los segmentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hailay/VEXMLM-Tigrinya-NER
- Modelo base: https://huggingface.co/Hailay/VEXMLM
- Repositorio oficial con código de ajuste fino y evaluación: https://github.com/hailaykidu/VEXMLM
- Artículo: Teklehaymanot, Hailay Kidu; Yadeta, Debela Desalegn; Nejdl, Wolfgang. "Vocabulary Expansion for Low-Resource African Languages: A Case Study in Amharic and Tigrinya". LM4UC Workshop, IJCAI 2026.
