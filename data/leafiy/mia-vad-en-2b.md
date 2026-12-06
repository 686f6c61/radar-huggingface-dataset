# leafiy/mia-vad-en-2b

## Resumen

mia-vad-en-2b es un modelo de clasificación de texto en inglés especializado en análisis multidimensional de emoción y sentimiento. Lo desarrolla el autor independiente leafiy y deriva de la cadena Qwen/Qwen3.5-2B-Base → Mapika/decider-2b v11 → mia-vad-2b, sobre la que se aplica un ajuste fino adicional de una época con datos en inglés. El modelo responde en una sola pasada seis preguntas sobre un texto corto: sentimiento (negativo/neutro/positivo), valencia (0-6), arousal (0-4), dominancia (0-4), emoción dominante (joy, anger, sadness, fear, surprise, disgust, none) e intensidad emocional (0-3), cada una como probabilidades calibradas.

La relevancia del modelo reside en su enfoque: no genera texto libre, sino que lee las respuestas desde los logits de las letras de opción en la posición de respuesta de un modelo causal de 1.882M parámetros. Esto permite obtener distribuciones de probabilidad interpretables y puntuaciones como medias ponderadas por probabilidad, con correlaciones reportadas de r 0.855 en valencia de SemEval-2018 y 0.710 en valencia de EmoBank frente a anotaciones humanas.

El modelo está pensado para pipelines de análisis de opinión y emoción a escala, donde se necesita una señal estructurada y calibrada en lugar de texto generado. Su licencia Apache 2.0 y su tamaño (3,8 GB en bf16) lo hacen desplegable en una única GPU de consumo, aunque requiere el paquete `decider-ai` y `transformers>=5` con soporte para `qwen3_5`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3_5ForCausalLM), respuestas leídas desde logits de letras de opción |
| Parametros totales | 1.882M (1,882M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 3,8 GB); configuración en `final/decider_config.json` |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 1.882M parámetros basado en Qwen3.5-2B-Base, pasado por el modelo de decisión Mapika/decider-2b v11 y posteriormente por mia-vad-2b (versión china). mia-vad-en-2b continúa el entrenamiento de mia-vad-2b durante una época sobre datos en inglés. La innovación clave es el mecanismo de respuesta: en lugar de generar texto, el modelo lee las respuestas desde los logits de las letras de opción en la posición de respuesta, lo que produce distribuciones de probabilidad calibradas por pregunta. Las temperaturas por tipo de respuesta (sentimiento 1.04, puntuaciones 0.88, emoción 1.2) se heredan de mia-vad-2b y se almacenan en `decider_config.json`.

El entrenamiento usó 15.713 filas de seis preguntas (13.197 textos en inglés, con repetición de emociones raras), 14.767 filas de sentimiento (el conjunto de entrenamiento de mia-sentiment-en-2b) y 5.379 filas de replay de los datos de decisión general de decider. Se ejecutó con `python -m decider.train`, 1 época, 460 pasos de optimizador de 32.768 tokens, lr 4e-6, warmup 46, la mitad de las muestras con las preguntas primero, `none_prob 0`, bf16 y semilla 0; aproximadamente 37 minutos en una RTX 4090. Los textos provienen de documentos reales en inglés (no distribuidos), GoEmotions, EmoBank, SemEval-2018 Task 1 y TweetEval, etiquetados por dos LLMs bajo una rúbrica escrita (mitad cada uno). La respuesta de sentimiento solo se aprende donde coincide con mia-sentiment-en-2b (10.762 de 13.197 textos).

## Capacidades

- Clasificación de sentimiento en tres clases (negativo, neutro, positivo) con probabilidades calibradas.
- Predicción de valencia en escala 0-6 (3 = sin inclinación), arousal 0-4 y dominancia 0-4 como distribuciones sobre niveles.
- Identificación de emoción dominante entre joy, anger, sadness, fear, surprise, disgust y none.
- Predicción de intensidad emocional en escala 0-3.
- Salida de probabilidades por nivel para cada puntuación, permitiendo calcular medias ponderadas como puntuación final.
- Procesamiento por lotes (`schema.batch`) para grandes volúmenes de textos.
- Capacidad de decisión general heredada de decider (puntuaciones de 0.927 y 0.935 en dos conjuntos held-out de decisiones generales en inglés).
- No soporta tool calling, agentes, visión, audio ni generación de texto libre; es un modelo de clasificación puro.

## Casos de uso

- Análisis de opiniones a escala: procesar reseñas o comentarios en inglés por lotes para obtener sentimiento y valencia con distribución de probabilidad, útil en paneles de monitorización de reputación donde se necesita una señal numérica calibrada en lugar de texto generado.
- Moderación de contenido emocional: detectar emociones de alta intensidad (ira, miedo) en comentarios de usuarios para priorizar revisiones humanas, aprovechando la salida de intensidad y emoción dominante.
- Investigación en psicolingüística: obtener puntuaciones de valencia, arousal y dominancia sobre corpus en inglés con correlaciones documentadas frente a EmoBank y SemEval-2018, lo que permite replicar estudios afectivos con una herramienta reproducible.
- Análisis de redes sociales: clasificar tuits (el modelo se entrenó con TweetEval y SemEval-2018) para medir el tono emocional de conversaciones, con la ventaja de obtener seis dimensiones en una sola pasada.
- Enrutamiento de atención al cliente: usar la emoción dominante y la intensidad para derivar conversaciones a agentes especializados o activar protocolos de escalado cuando se detecta ira o frustración.
- Etiquetado de datos para entrenamiento: generar etiquetas de sentimiento y emoción calibradas sobre grandes corpus en inglés para preentrenar o evaluar otros clasificadores, con la posibilidad de filtrar por confianza usando las probabilidades por nivel.
- Monitorización de salud mental (con cautela): la dimensión de valencia y la emoción dominante pueden servir como señal auxiliar en estudios observacionales, aunque el modelo no es un instrumento clínico.

## Benchmarks y rendimiento

Conjunto de validación, 922 textos reservados del pool etiquetado:

| Métrica | mia-vad-2b | mia-vad-en-2b |
|---|---|---|
| Precisión de sentimiento | 0.786 | 0.829 |
| Precisión de emoción | 0.744 | 0.731 |
| Macro-F1 de emoción | 0.632 | 0.626 |
| Pearson r valencia | 0.877 | 0.883 |
| Pearson r arousal | 0.838 | 0.844 |
| Pearson r dominancia | 0.695 | 0.693 |
| Pearson r intensidad | 0.822 | 0.818 |

F1 de emoción de mia-vad-en-2b: joy 0.780, anger 0.609, sadness 0.689, fear 0.600, surprise 0.400, disgust 0.476, none 0.827.

Valoraciones humanas (Pearson r entre la puntuación esperada y la humana, splits de test públicos):

| Métrica | mia-vad-2b | mia-vad-en-2b |
|---|---|---|
| EmoBank valencia (891 frases) | 0.702 | 0.710 |
| EmoBank arousal (891 frases) | 0.405 | 0.420 |
| EmoBank dominancia (891 frases) | 0.356 | 0.348 |
| SemEval-2018 valencia (906 tuits) | 0.845 | 0.855 |

En el conjunto de validación de mia-sentiment-en-2b (1.206 filas), la precisión de sentimiento es 0.827 para mia-vad-2b y 0.878 para mia-vad-en-2b (mia-sentiment-en-2b: 0.881). En los dos conjuntos held-out de decisiones generales en inglés de decider obtiene 0.927 y 0.935.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan 3,8 GB; con caché de prefijo de preguntas y grafos CUDA el consumo puede crecer notablemente. En lotes grandes de longitudes mixtas, el autor advierte que puede llenar incluso una tarjeta de 48 GB si se mantienen los grafos CUDA activados.
- GPU recomendadas: RTX 4090 (usada en el entrenamiento, 37 minutos para una época), A100, H100. Cabe en GPUs de consumo con al menos 8-12 GB si se desactivan los grafos CUDA y se usan lotes pequeños.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y previsiblemente en tarjetas de 8 GB o más con configuración adecuada.
- Opciones de despliegue: el paquete `decider-ai>=1.4` con `transformers>=5` (con `qwen3_5`) y `torch`. Para lotes grandes de longitudes mixtas, desactivar los grafos CUDA mediante `SchemaEngine(d.eng, use_graphs=False, chat=d.chat)` antes de `d.schema(...)`; las respuestas no cambian.
- Latencia y throughput: no disponible. El entrenamiento de una época (460 pasos de 32.768 tokens) requirió unos 37 minutos en una RTX 4090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mia-vad-en-2b | 1.882M | No disponible | Seis juicios VAD + sentimiento + emoción en una pasada | Apache 2.0 | Hugging Face |
| mia-vad-2b | No disponible | No disponible | Versión china del mismo modelo multidimensional | No disponible | ModelScope |
| mia-sentiment-en-2b | No disponible | No disponible | Clasificación de sentimiento en inglés (tres clases) | No disponible | Hugging Face |
| Mapika/decider-2b | No disponible | No disponible | Modelo de decisión general base | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sorpresa es la emoción más débil (F1 0.400) y el disgusto a menudo se pasa por alto (recall 0.379).
- La emoción dominante no mejoró respecto a mia-vad-2b en esta ronda (precisión 0.744 → 0.731); la mejora se concentra en la pregunta de sentimiento.
- La dominancia es difícil de juzgar: su correlación es la más baja de las cuatro puntuaciones, tanto en validación como en EmoBank (0.348).
- Solo soporta inglés; no se ha evaluado su comportamiento en otros idiomas.
- Las puntuaciones deben interpretarse como expectativas (media ponderada por probabilidad de los niveles); la valencia debe restarse 3 para obtener el rango −3…+3.
- Las probabilidades de emoción requieren reescalado: elevar a la potencia 1.04/1.2 y renormalizar, porque decider aplica la temperatura de elección del sentimiento (1.04) a ambas preguntas de elección.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración errónea en textos fuera de dominio (el entrenamiento usó documentos reales, GoEmotions, EmoBank, SemEval-2018 y TweetEval).
- Los datos de entrenamiento originales en inglés no se distribuyen, lo que limita la reproducibilidad completa del ajuste fino.
- En producción con lotes grandes de longitudes mixtas, los grafos CUDA por defecto pueden agotar la VRAM; es necesario desactivarlos.
- Requiere `transformers>=5` con `qwen3_5`, una versión que puede no estar disponible en todos los entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leafiy/mia-vad-en-2b
- Configuraciones y ficheros de evaluación en GitHub: https://github.com/leafiy/mia-vad-en-2b
- Serie Mia en chino: https://github.com/leafiy/mia
- Modelo base decider-2b: https://huggingface.co/Mapika/decider-2b
- Versión china mia-vad-2b: https://modelscope.cn/models/leafiy2/mia-vad-2b
- Modelo de sentimiento mia-sentiment-en-2b: https://huggingface.co/leafiy/mia-sentiment-en-2b
