# bamnlp/emotionhub-deberta-v3-base-dims-context-contarga-reader

## Resumen

El modelo `emotionhub-deberta-v3-base-dims-context-contarga-reader` es un clasificador de texto afinado a partir de `microsoft/deberta-v3-base` por el equipo bamnlp. Su tarea no es la clasificación de sentimiento al uso, sino la predicción de emociones y valoraciones cognitivas (appraisals) que un receptor experimenta ante un argumento. Concretamente, devuelve ocho categorías emocionales (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust) y quince dimensiones de appraisal del esquema ContArgA-15 (suddenness, suppression, familiarity, pleasantness, unpleasantness, consequencial_importance, positive_consequentiality, negative_consequentiality, consequence_manageability, internal_check, external_check, response_urgency, cognitive_effort, argument_internal_check, argument_external_check).

La relevancia del modelo reside en su enfoque de evaluación contextualizada de argumentos: en lugar de analizar el texto aislado, exige que la entrada se presente en una plantilla fija que describe al hablante, el tema, la postura del receptor y su familiaridad con el tema. El modelo predice entonces las emociones y appraisals del receptor del argumento. Esto lo hace útil para investigación en psicología cognitiva, análisis de discurso y sistemas de persuasión computacional.

Técnicamente es un modelo compacto (184,4 millones de parámetros, ~0,4 GB en safetensors), con una ventana de contexto limitada a 256 tokens por truncamiento en el ejemplo de uso, licencia CC BY 4.0 y únicamente inglés. Es un modelo de nicho, de investigación, no un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabezas lineales auxiliares para cada tarea de rating |
| Parametros totales | 184.428.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncamiento indicado en el ejemplo de uso); máximo nativo de DeBERTa-v3-base no especificado en la información disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/ONNX) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (modelo principal) + heads.pt (cabezas auxiliares) + card.json (umbrales y definición de dimensiones) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un encoder transformer con atención desacoplada y embeddings de posición relativos. Sobre la representación del primer token (último estado oculto) se montan pequeñas cabezas de salida independientes por tarea: cada cabeza es un `Sequential` con dropout 0.1, una capa lineal de tamaño `hidden_size` a `hidden_size`, activación tanh, otro dropout 0.1 y una capa lineal final al número de dimensiones de la tarea. Las emociones se obtienen aplicando sigmoid sobre los logits y umbralizando con los valores de `card.json`; los appraisals se mapean de la escala original 1-5 a 0..1.

El entrenamiento se realizó sobre un único corpus: Context-ContArgA (reader), descrito en Greschner, Weber y Klinger (2026), "Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus" (LREC). El modelo solo debe aplicarse a textos dentro de la plantilla fija `{speaker} brings up an argument to another person. The topic is {topic}. The receiver of the argument {stance} and is {familiarity} with the topic. The argument is: "{argument}"`. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO (no procede en un clasificador).

## Capacidades

- Clasificación multi-etiqueta de ocho emociones: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust.
- Predicción de quince dimensiones de appraisal del esquema ContArgA-15, en escala 0..1.
- Predicción de las emociones y valoraciones del receptor de un argumento (no del emisor).
- Condicionamiento explícito por hablante, tema, postura y familiaridad del receptor mediante la plantilla de entrada.
- Salidas probabilísticas (sigmoid) y umbrales configurables desde `card.json`.
- Solo inglés.
- No soporta tool calling, function calling, agentes, visión, audio ni modo thinking.
- No es un modelo generativo: no produce texto libre.

## Casos de uso

- Investigación en psicología cognitiva de la persuasión: medir cómo la postura y familiaridad del receptor modulan sus emociones ante un argumento, alimentando estudios controlados con la plantilla fija.
- Análisis de discurso político: evaluar reacciones emocionales simuladas de receptores con distintas posturas ante declaraciones sobre temas concretos.
- Sistemas de argumentación computacional: puntuar argumentos por su capacidad de generar urgencia, sorpresa o incomodidad en un receptor definido.
- Evaluación de campañas de comunicación: comparar el perfil emocional de mensajes alternativos sobre un mismo tema variando hablante y familiaridad.
- Generación de datos sintéticos etiquetados: producir etiquetas de emoción y appraisal para corpus de argumentos que carezcan de anotación humana.
- Filtrado y moderación contextualizada: detectar argumentos que probablemente provoquen respuestas emocionales intensas (ira, miedo) en receptores con posturas opuestas.
- Docencia y divulgación sobre appraisal theory: herramienta didáctica para ilustrar cómo se descomponen las reacciones emocionales en dimensiones evaluativas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation score (Pearson r para dimensiones valoradas, macro-F1 para sí/no) | 0.178 (esquema contarga-15, seed 13) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible; además, dichos benchmarks no son aplicables a un clasificador de emociones.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,4 GB en fp32 (184 M parámetros), ~0,2 GB en fp16; en la práctica menos de 1 GB incluyendo tokenizer y cabezas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer y en entornos sin GPU; la inferencia en CPU es viable para lotes pequeños.
- Opciones de despliegue: transformers (referencia), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles (tag `endpoints_compatible`); llama.cpp/Ollama no aplican al no haber GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia, pero no se documentan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-dims-context-contarga-reader | 184,4 M | 256 tokens (truncamiento en ejemplo) | Emociones + appraisals ContArgA-15 | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | ~184 M | no disponible en la información | Modelo base (encoder) | MIT (modelo base) | Hugging Face |
| Clasificadores de emoción tipo GoEmotions (p. ej. RoBERTa-base) | ~125 M | 512 tokens típicamente | Emociones multi-etiqueta | variable | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada; la comparación se limita a parámetros, tarea y licencia.

## Limitaciones y advertencias

- Solo debe aplicarse a textos dentro de la plantilla fija; usarlo con texto libre produce predicciones no fiables.
- Entrenado en un único corpus (Context-ContArgA reader), lo que limita su generalización a otros dominios.
- Rendimiento de validación bajo (0,178 en la métrica combinada), por lo que las predicciones deben tratarse como señales débiles.
- Solo inglés; no soporta otros idiomas.
- Ventana de contexto limitada a 256 tokens en el ejemplo de uso; argumentos largos se truncan.
- Riesgo de sesgos heredados del corpus de anotación (posturas, familiaridad, temas concretos) y del modelo base.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones erróneas con alta confianza; calibrar umbrales con `card.json`.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar los papers del corpus de entrenamiento.
- No es un modelo generativo ni un asistente: no admite tool calling ni agentes.
- Fecha de creación (2026-11-24) y actualización (2026-12-06) indicadas en la ficha de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-dims-context-contarga-reader
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus (LREC 2026): https://aclanthology.org/2026.lrec-main.659/
- Datos en formato unificado: https://www.emotionanalysis.de/datasets/#context-contarga@reader
- Sitio del proyecto: https://www.emotionanalysis.de
