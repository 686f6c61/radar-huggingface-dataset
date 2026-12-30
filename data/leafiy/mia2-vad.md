# leafiy/mia2-vad

## Resumen

Mia2 VAD es un modelo de clasificación de texto en chino especializado en análisis multidimensional de emociones. Lo desarrolla el usuario leafiy como un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-2B, con una arquitectura derivada de Qwen3.5 y orientada a la tarea de text-classification. El modelo resuelve un problema concreto: extraer no solo la polaridad sentimental (positivo, neutro, negativo) de una frase en chino, sino también dimensiones afectivas continuas como valencia, activación (arousal) y dominancia, además de las seis emociones básicas (alegría, ira, tristeza, miedo, sorpresa y asco) con sus intensidades.

Su relevancia actual reside en que ofrece una evaluación emocional granular y estructurada sobre texto chino, algo poco común en modelos abiertos de tamaño pequeño (basado en un modelo de 2B parámetros). El modelo devuelve etiquetas y puntuaciones numéricas en rangos definidos (valencia de -3 a 3, arousal de 0 a 4, dominancia de 0 a 4 con posibilidad de valor nulo cuando no es determinable), lo que lo hace adecuado para pipelines de análisis de sentimiento y minería de opiniones. El repositorio pesa 3,9 GB y se publica bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3.5-2B (transformer, ajustada para clasificación) |
| Parámetros totales | No disponible (modelo base de 2B; no se verifica el recuento) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 caracteres (truncado a 512) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

Mia2 VAD se construye como un ajuste fino de Qwen/Qwen3.5-2B, un transformer de 2B parámetros. En lugar de generar texto libre, el modelo realiza una clasificación estructurada que devuelve múltiples campos: sentimiento (etiqueta y probabilidad), valencia (-3 a 3), arousal (0 a 4), dominancia (0 a 4 con probabilidad p_known y nivel tier), emoción predominante, intensidad global (0 a 3) y las intensidades individuales de seis emociones básicas (0 a 3). El procesamiento se realiza por lotes (batch_size configurable, por ejemplo 16) mediante la clase `Mia2Vad` que carga el tokenizador y dos ficheros de pesos.

La model card no detalla el número de tokens de entrenamiento ni la composición del corpus, aunque menciona que las condiciones de uso de los datos dependen de sus fuentes respectivas. Se ha publicado un informe técnico (TECHNICAL_REPORT.md) que describe la estructura del modelo y un conjunto de evaluación de 1.000 frases con las tareas correspondientes; también se incluyen la lista de evaluación (evaluation.jsonl) y el programa de recálculo (evaluate.py). No se indica explícitamente si se empleó RLHF o DPO.

## Capacidades

- Clasificación de sentimiento en tres clases (negativo, neutro, positivo) con etiqueta y probabilidad.
- Estimación de valencia afectiva en escala continua de -3 a 3.
- Estimación de activación (arousal) en escala de 0 a 4.
- Estimación de dominancia en escala de 0 a 4, con probabilidad de que el valor sea determinable (p_known) y nivel (tier); devuelve valor nulo cuando la oración no permite juzgar quién decide.
- Identificación de la emoción predominante entre seis básicas o "sin emoción clara".
- Cálculo de intensidad emocional global (0 a 3) y por cada una de las seis emociones básicas.
- Detección de entradas vacías tras limpieza (`empty=True`) y marcas de truncado (`truncated=True`) para textos de más de 512 caracteres.
- Optimizado para texto en chino; no declara soporte multilingüe.
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Análisis de sentimiento en reseñas y comentarios en chino: el modelo clasifica polaridad y añade valencia, arousal y dominancia para matizar el análisis más allá de lo binario.
- Minería de opiniones en redes sociales: permite agregar puntuaciones emocionales continuas por publicación y medir intensidad de seis emociones básicas en grandes volúmenes de texto.
- Monitorización de atención al cliente: al analizar conversaciones por lotes (batch_size ajustable), se detectan picos de ira o frustración mediante el arousal e intensidad emocional.
- Investigación en psicología o lingüística afectiva: las escalas VAD (valencia, arousal, dominancia) y el nivel de dominancia con posibilidad de valor nulo son útiles para estudios sobre percepción de control o poder en el discurso.
- Moderación de contenidos: la identificación de emociones negativas intensas (ira, asco) y el arousal elevado pueden servir como señal para priorizar revisiones.
- Enriquecimiento de datasets anotados: el modelo, con su formato de salida estructurado, puede etiquetar automáticamente corpus chinos con múltiples dimensiones afectivas.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card corresponden a un conjunto de prueba de diálogo en chino:

| Tarea | Correctas / Total | Precisión |
|---|---:|---:|
| Clasificación binaria de sentimiento (positivo/negativo) | 509 / 527 | 96,6 % |
| Clasificación binaria de dominancia (alta/baja) | 240 / 262 | 91,6 % |

No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio pesa 3,9 GB, pero no se especifica el tamaño de los pesos ni la cuantización empleada. No se infiere VRAM a partir del recuento de parámetros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la model card indica que se ejecute en un entorno con CUDA, pero no detalla requisitos mínimos.
- Opciones de despliegue: la model card proporciona código propio (clase `Mia2Vad`) que carga el tokenizador y dos ficheros de pesos desde el directorio local, con soporte para CUDA y procesamiento por lotes. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el batch_size por defecto sugerido es 16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mia2 VAD | Basado en Qwen3.5-2B (no verificado) | 512 caracteres | VAD + sentimiento + 6 emociones (zh) | Apache 2.0 | Hugging Face, ModelScope |
| Qwen3.5-2B (base) | 2B | no disponible en los datos | Generación de texto general | no disponible | Hugging Face |
| Alternativas especializadas de emoción en chino | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparativa detallada con otros modelos: no disponible. El dato más relevante es que Mia2 VAD parte de Qwen3.5-2B pero ha sido especializado en clasificación emocional multidimensional en chino, mientras que el modelo base es un generador de texto general.

## Limitaciones y advertencias

- Alcance idiomático limitado al chino (zh); no está validado para otros idiomas.
- Contexto máximo de 512 caracteres; los textos más largos se truncan y se marca `truncated=True`, lo que puede perder información.
- La dominancia puede devolver `value=None` cuando el modelo no puede juzgar quién decide; en agregaciones hay que manejar estos nulos.
- No se dispone de información sobre sesgos, composición del corpus de entrenamiento ni riesgo de alucinación en esta tarea de clasificación.
- La model card no documenta la cuantización ni el tamaño exacto de los ficheros de pesos, lo que dificulta planificar el despliegue.
- La licencia Apache 2.0 permite uso comercial, pero el uso del corpus de entrenamiento queda sujeto a las condiciones de sus fuentes.
- El aviso sobre el alcance del recuento de parámetros resalta que el tamaño de los pesos y la VRAM no deben deducirse del recuento de parámetros.
- El modelo no declara soporte para tool calling, agentes, visión ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/leafiy/mia2-vad
- ModelScope: https://modelscope.cn/models/leafiy2/mia2-vad
- TaStats (demo): https://tastats.com/mia2-vad
- Informe técnico (en el repositorio): TECHNICAL_REPORT.md
- Lista de evaluación: evaluation.jsonl
- Programa de recálculo: evaluate.py
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia: LICENSE (Apache 2.0)
