# AhmedBenel/maghrebi-yt-dialect-id-marbertv2-s42

## Resumen
AhmedBenel/maghrebi-yt-dialect-id-marbertv2-s42 es un clasificador de texto derivado de UBC-NLP/MARBERTv2, ajustado por AhmedBenel para identificar el dialecto magrebí (argelino, marroquí o tunecino) en comentarios de YouTube. El modelo recibe texto y devuelve una etiqueta entre 0 (DZ), 1 (MA) y 2 (TN), lo que lo convierte en una herramienta específica para filtrado y caracterización dialectal en entornos de redes sociales.

El punto de partida es un BERT multilingüe especializado en árabe con 162.843.651 parámetros de pesos completos. Se entrenó sobre el split de entrenamiento del dataset Maghrebi YouTube Dialects con learning rate 2e-5, 3 épocas, batch 32 y longitud máxima 128, y se publica como checkpoint de la semilla 42 de un notebook de evaluación externa del repositorio del dataset.

Su relevancia es doble: por un lado, ofrece un artefacto reproducible (macro-F1 de 74,97 ± 0,63 sobre cinco semillas) para una tarea de dialect identification de bajo recurso; por otro, documenta sus etiquetas débiles basadas en el país del canal, de modo que el usuario puede calibrar la confianza en producción. Licencia CC-BY-4.0 y formato safetensors.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, fine-tune de MARBERTv2) |
| Parametros totales | 162.843.651 |
| Parametros activos | no disponible |
| Longitud de contexto | 128 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe dialectal magrebí (DZ/MA/TN); datos lingüísticos no declarados |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un encoder transformer BERT obtenido mediante fine-tuning de UBC-NLP/MARBERTv2, un modelo preentrenado en árabe multilingüe. La cabeza de clasificación se ha ajustado para resolver un problema de tres clases: DZ (0), MA (1) y TN (2). No hay componentes MoE en la arquitectura; el modelo expone los pesos completos del clasificador.

El entrenamiento se realizó sobre el split de train del dataset Maghrebi YouTube Dialects (cap 128, batch 32, lr 2e-5, 3 épocas). La model card indica que se trata del run de semilla 42 del notebook `code/yt09_external_eval.ipynb` del repositorio del dataset, con los mismos hiperparámetros que el baseline MARBERTv2, cuyo test macro-F1 es 74,34. El checkpoint reporta un test macro-F1 de 74,97 ± 0,63 sobre cinco semillas. Las etiquetas son etiquetas débiles derivadas del país del canal de YouTube, no anotación humana por lengua.

## Capacidades
- Clasificación de texto en tres clases de dialecto magrebí: argelino (DZ), marroquí (MA) y tunecino (TN).
- Clasificación de texto corto, orientada a comentarios de YouTube, con una ventana de hasta 128 tokens.
- Detección de dialecto sobre texto árabe de redes sociales, aceptando variabilidad de escritura del corpus.
- Inferencia con la librería `transformers` mediante `pipeline("text-classification")`.
- No incluye generación de texto, tool calling ni razonamiento multi-paso, por ser un encoder de clasificación.

## Casos de uso
- Moderación y enrutado de comentarios: clasificar automáticamente los comentarios entrantes de canales de YouTube para enviarlos a equipos o colas de revisión específicas de cada país (DZ, MA, TN) con un coste de inferencia bajo en CPU o GPU.
- Análisis de audiencias regionales: analizar la composición dialectal de los comentarios de un canal para decidir si la estrategia de idioma o de contenido debe orientarse a audiencia argelina, marroquí o tunecina.
- Filtrado de corpus para investigación sociolingüística: separar comentarios por procedencia dialectal antes de estudios de variación o de análisis de sentimiento segmentado por país.
- Construcción de datasets anotados provisionalmente: servir como preanotador para revisión humana, dado que las etiquetas del modelo se derivan de metadatos de canal y no de anotación fina.
- Monitorización de campañas en redes sociales: detectar el alcance geográfico aproximado de un debate en YouTube en función de los dialectos presentes en los comentarios.
- Detección de cambios de código o mezcla dialectal en entornos de streaming: clasificar mensajes individuales de chat y comentarios para analizar patrones de conversación por comunidad lingüística.
- Evaluación comparativa de sistemas NLP para árabe: usar este checkpoint como baseline reproducible (semilla 42) para validar nuevos modelos de dialect identification frente a MARBERTv2.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Test macro-F1 (media 5 semillas) | 74,97 ± 0,63 | Reportado en la model card |
| Test macro-F1 (semilla 42) | 74,34 | Checkpoint publicado |
| Baseline MARBERTv2 | 74,34 | Mismas configuraciones y semilla 42 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos completos son 162.843.651 parámetros; en FP32 ocupan aproximadamente 0,65 GB y en FP16 unos 0,33 GB. No se declaran cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con 1 GB de VRAM o más es suficiente para inferencia en FP16, incluidas GTX 1050 Ti, RTX 3050, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1 GB de VRAM, y también en CPU.
- Opciones de despliegue: `transformers` (entrenamiento e inferencia), TGI, vLLM y ONNX Runtime; el formato safetensors se carga directamente con `AutoModelForSequenceClassification`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AhmedBenel/maghrebi-yt-dialect-id-marbertv2-s42 | 162,8 M | 128 tokens | Clasificación DZ/MA/TN | CC-BY-4.0 | Hugging Face |
| UBC-NLP/MARBERTv2 | 162,8 M | 512 tokens | Encoder árabe multilingüe (preentrenamiento) | no disponible en la información | Hugging Face |
| Baseline MARBERTv2 del dataset (semilla 42) | 162,8 M | 128 tokens | Clasificación DZ/MA/TN | no disponible en la información | Referenciado en la model card, no publicado como checkpoint separado |

No se dispone de datos de benchmarks comparativos con otros modelos de dialect identification magrebí en la información proporcionada.

## Limitaciones y advertencias
- Etiquetas débiles: las etiquetas se derivan del país del canal de YouTube, no de anotación por dialecto. El modelo puede aprender sesgos correlacionados con el canal y no una detección pura de dialecto.
- Sesgo de dominio: entrenado sobre comentarios de YouTube; su rendimiento fuera de ese dominio (texto formal, noticias, diálogo, asistentes) no está documentado.
- Longitud de contexto limitada: la longitud máxima de entrenamiento es 128 tokens; los textos más largos se truncan.
- Riesgo de alucinación no aplica a tareas de generación, pero sí existe riesgo de confusión entre dialectos muy próximos dentro del magrebí; la desviación estándar de 0,63 implica variabilidad entre semillas.
- Licencia CC-BY-4.0: permite uso comercial con atribución; deben respetarse las condiciones de atribución del autor y del dataset subyacente.
- Cobertura lingüística no declarada en metadatos: los idiomas no constan en la información de Hugging Face y se deduce del README y del modelo base.
- Citación: el artículo asociado está pendiente de revisión; los resultados deben considerarse preliminares hasta la publicación final.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AhmedBenel/maghrebi-yt-dialect-id-marbertv2-s42
- Dataset utilizado: https://huggingface.co/datasets/AhmedBenel/maghrebi-yt-dialects
- Modelo base: https://huggingface.co/UBC-NLP/MARBERTv2
- Referencia de citación: Benelkhiraoui, Ahmed; El Bazi, Ismail; Moussa, Hicham. "A Channel-Labelled Multi-Script Corpus of Algerian, Moroccan and Tunisian YouTube Comments for Dialect Identification", manuscrito en revisión (2026).
