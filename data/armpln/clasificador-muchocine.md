# armpln/clasificador-muchocine

## Resumen

`armpln/clasificador-muchocine` es un modelo de clasificación de texto en español que predice la puntuación en estrellas (de 1 a 5) de una reseña de cine a partir de su resumen. Lo desarrolla el usuario de Hugging Face armpln como ejercicio de curso universitario sobre ajuste fino de transformers con la API `Trainer` de Hugging Face.

El modelo parte de `mrm8488/electricidad-base-discriminator`, un ELECTRA discriminador en español de tamaño base con unos 110 millones de parámetros, y lo ajusta para una tarea de clasificación de secuencia con cinco clases. La entrada es un resumen de reseña en español truncado a 512 tokens y la salida es una de cinco etiquetas (`LABEL_0` a `LABEL_4`, correspondientes a 1 a 5 estrellas).

Su relevancia es limitada y de carácter educativo: el propio autor indica explícitamente que no está pensado para uso en producción ni para tomar decisiones sobre usuarios o contenidos reales. Aun así, sirve como ejemplo reproducible de ajuste fino de un encoder español para análisis de sentimiento granular en un dominio concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (discriminador, transformer encoder) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | es |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | Clasificación de secuencia, 5 clases (1 a 5 estrellas) |
| Modelo base | mrm8488/electricidad-base-discriminator |
| Dataset de entrenamiento | rubrix/frases_muchocine |

## Arquitectura y entrenamiento

El modelo es un ELECTRA discriminador de tamaño base. ELECTRA sustituye el objetivo de modelado de lenguaje enmascarado por un objetivo de detección de tokens reemplazados: un generador pequeño propone sustituciones y el discriminador aprende a distinguir tokens originales de reemplazados. El checkpoint base `mrm8488/electricidad-base-discriminator` fue entrenado en español y aquí se reutiliza como encoder para clasificación.

El ajuste fino se realizó con la API `Trainer` de Hugging Face, con padding dinámico (`DataCollatorWithPadding`) y evaluación una vez por época. Los hiperparámetros fueron: tasa de aprendizaje 5e-05, tamaño de lote de entrenamiento y evaluación de 64, semilla 42, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, planificador lineal y 3 épocas. El conjunto de datos es `rubrix/frases_muchocine`, publicado como un único split `unlabelled` de 69.732 filas con reseñas de cine en español de MuchoCine etiquetadas de 1 a 5 estrellas. El autor no detalla la composición exacta del conjunto ni si hubo etapas de RLHF o DPO (en un clasificador de este tipo no son habituales).

## Capacidades

- Clasificación de texto en español: asigna una de cinco etiquetas (`LABEL_0` a `LABEL_4`) que corresponden a 1, 2, 3, 4 y 5 estrellas.
- Entrada de hasta 512 tokens; los resúmenes más largos se truncan.
- Predicción de sentimiento granular (escala de 5 niveles) en el dominio de reseñas de cine.
- Integración directa con la librería `transformers` mediante `pipeline("text-classification", ...)`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No es un modelo generativo: no produce texto libre, solo etiquetas y puntuaciones.

## Casos de uso

- Clasificación educativa de reseñas: uso directo en ejercicios y demostraciones de ajuste fino de transformers, ejecutando el pipeline sobre frases de ejemplo para ilustrar la predicción de etiquetas.
- Análisis de opiniones en un corpus de cine en español: aplicar el modelo a resúmenes de reseñas para obtener una distribución de puntuaciones y estudiar tendencias de valoración por género, director o año.
- Prototipado de un sistema de recomendación basado en sentimiento: usar la puntuación predicha como señal auxiliar para ordenar o filtrar reseñas en una prueba de concepto.
- Etiquetado asistido en un flujo de anotación: preetiquetar resúmenes de reseñas antes de la revisión humana, siempre que el dominio coincida con el de entrenamiento.
- Investigación sobre sesgos en clasificadores de sentimiento: analizar cómo el modelo puntúa reseñas que mencionan géneros, directores o países concretos para detectar sesgos heredados del corpus.
- Evaluación comparativa de encoders en español: usar este checkpoint como línea base frente a otros modelos ajustados en la misma tarea y el mismo conjunto de datos.

## Benchmarks y rendimiento

El autor declara métricas de validación durante el entrenamiento (accuracy), pero el `model-index` oficial del modelo no incluye resultados (`results: []`). Los datos disponibles son los de la tabla de entrenamiento de la model card:

| Epoca | Paso | Perdida de entrenamiento | Perdida de validacion | Accuracy |
|---|---|---|---|---|
| 1.0 | 654 | 0.6381 | 0.0569 | 0.9861 |
| 2.0 | 1308 | 0.0764 | 0.0147 | 0.9972 |
| 3.0 | 1962 | 0.0203 | 0.0114 | 0.9983 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores corresponden al conjunto de validación del propio autor y no deben interpretarse como rendimiento general fuera del dominio de reseñas de MuchoCine.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB para los pesos (110 M de parámetros); en fp16 o bf16, alrededor de 0,22 GB. Con activaciones y overhead, menos de 1 GB en la práctica.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; funciona sin problemas en RTX 3060, RTX 4090, A100 o H100, y también en CPU.
- Cabe en cualquier GPU de consumo actual e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: `transformers` con `pipeline`, servidores de inferencia compatibles con `transformers` (por ejemplo TGI), y exportación a ONNX mediante herramientas externas. No hay pesos GGUF publicados en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, la inferencia en GPU es de milisegundos por secuencia, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| armpln/clasificador-muchocine | 109,9 M | 512 tokens | Clasificacion 1-5 estrellas (es) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | 512 tokens | Modelo base ELECTRA (es) | no disponible | Hugging Face |
| BETO (dbmdz/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens | Modelo base BERT (es) | no disponible | Hugging Face |
| Modelos de analisis de sentimiento en espanol en el Hub | variable | variable | Clasificacion binaria o multietiqueta | variable | Hugging Face |

La comparativa se limita a modelos base de tamaño similar porque no se dispone de otros clasificadores de reseñas de cine en español con la misma escala de 5 estrellas publicados en la información disponible. El modelo aquí descrito es un ajuste fino específico de dominio, mientras que Electricidad y BETO son encoders generales sin cabeza de clasificación.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo con reseñas de cine en español de MuchoCine; el rendimiento en otros dominios, otras variantes del español u otros idiomas es desconocido y probablemente peor.
- Etiquetas genéricas: la configuración usa `LABEL_0` a `LABEL_4` en lugar de nombres legibles; es necesario mapearlas a 1-5 estrellas según la tabla de la model card.
- Sesgos: puede reflejar sesgos presentes en las reseñas de entrenamiento (opiniones sobre géneros, directores o países).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas o poco calibradas fuera de la distribución de entrenamiento.
- Truncamiento a 512 tokens: los resúmenes más largos pierden información.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso productivo.
- El autor declara explícitamente que el modelo no está pensado para producción ni para tomar decisiones sobre usuarios o contenidos reales.
- Las métricas de accuracy cercanas al 99,8 % proceden del conjunto de validación del autor y no deben extrapolarse a datos reales no vistos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/armpln/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Dataset de entrenamiento: https://huggingface.co/datasets/rubrix/frases_muchocine
