# classla/xlm-r-rogsent-si

## Resumen

`classla/xlm-r-rogsent-si` es un modelo de clasificación de sentimiento para esloveno, especializado en diálogo conversacional y en texto procedente de reconocimiento automático del habla (ASR). Lo desarrolla el grupo CLASSLA (Centro de Recursos e Infraestructuras Lingüísticas de Liubliana) y se construye mediante ajuste fino del modelo base `classla/xlm-r-parlasent`, que a su vez parte de la arquitectura XLM-RoBERTa. El problema que resuelve es concreto: el análisis de sentimiento en esloveno sobre discurso oral transcrito, un dominio donde los modelos entrenados con texto editorial rinden peor.

La innovación principal no está en la arquitectura, sino en el dominio de entrenamiento: el modelo se ajusta sobre ROG-Dialog v2, un corpus de diálogo hablado esloveno con transcripción gold, y se evalúa también contra versiones transcritas con ASR (Chirp-3), priorizando el rendimiento en condiciones reales de despliegue. La cabeza de salida es una regresión escalar sobre la escala ordinal 0–5 de ParlaSent, que en evaluación se redondea y se colapsa a tres clases (negativo, neutro, positivo) para calcular macro F1.

Con 559,9 millones de parámetros y un tamaño de repositorio de 2,3 GB, es un modelo compacto orientado a producción. Su relevancia actual radica en cubrir un nicho poco atendido (sentimiento en diálogo esloveno con robustez frente a errores de ASR) con métricas publicadas por semilla y una licencia CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) con cabeza de regresión escalar |
| Parametros totales | 559.891.457 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con `max_length=128`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Esloveno (sl) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa afinado con una cabeza de regresión que produce un escalar en el rango [0, 5], correspondiente a la escala ordinal de sentimiento de ParlaSent (0 = predominantemente negativo, 5 = predominantemente positivo). En inferencia, la salida se redondea y se recorta a los enteros {0..5} y, para uso de tres clases, se colapsa a {negativo, neutro, positivo}. La receta campeona emplea 4 épocas, tasa de aprendizaje 8e-6 y longitud máxima de 128 tokens, partiendo del backbone `classla/xlm-r-parlasent`.

El ajuste fino se realiza únicamente sobre la transcripción gold de ROG-Dialog v2 (unas 13.000 filas de diálogo hablado esloveno). Durante el barrido de experimentos se probaron también mezclas con la variante ASR del mismo corpus y entrenamiento solo con ASR, pero ninguna superó la receta gold-only en el ancla principal de despliegue (mejor celda ASR-train = 0,460; mejor mezcla = 0,445; gold-only = 0,467 en macro F1_3 sobre ROG-asr-full). ParlaSent SL (7.000 filas de frases parlamentarias escritas) y ParlaSpeech-SI emparejado (2.300 filas) se reservan como fuentes de evaluación held-out. No se documenta en la información disponible el uso de RLHF ni DPO, algo esperable en un modelo de clasificación.

## Capacidades

- Clasificación de sentimiento en esloveno sobre texto conversacional y diálogo hablado.
- Regresión ordinal: devuelve un escalar continuo en [0, 5] convertible a 6 clases ordinales o a 3 clases colapsadas.
- Robustez frente a texto transcrito por ASR: entrenado y evaluado con salidas de Chirp-3.
- Manejo de entradas cortas (evaluación específica en el subconjunto de 2–20 segundos de ROG-Dialog).
- Capacidad multilingüe: no disponible; el modelo está orientado exclusivamente al esloveno.
- Tool calling / function calling: no soportado (no es un modelo generativo).
- Agentes y razonamiento multi-paso: no aplica.
- Modo thinking, visión o audio nativo: no disponible; el modelo consume texto, no audio.

## Casos de uso

- Análisis de sentimiento en transcripciones de llamadas de atención al cliente: el modelo procesa turnos de diálogo esloveno ya transcritos y devuelve una puntuación ordinal que permite priorizar casos negativos; su entrenamiento sobre diálogo hablado lo hace adecuado frente a modelos de texto editorial.
- Monitorización de debates parlamentarios o sesiones grabadas: combinado con un pipeline ASR, permite puntuar el tono de intervenciones y construir series temporales de sentimiento por orador.
- Moderación y triaje de contenido en plataformas de audio eslovenas: la salida escalar permite umbrales configurables para derivar fragmentos a revisión humana.
- Investigación en lingüística de corpus: análisis de la evolución del sentimiento en corpus de diálogo con etiquetas ordinales comparables a ParlaSent.
- Evaluación de calidad de sistemas ASR: al medir el sentimiento sobre transcripciones gold frente a transcripciones ASR, sirve como sonda de la degradación semántica introducida por el reconocimiento.
- Enriquecimiento de datasets de audio con metadatos de sentimiento: etiquetado por lotes de conversaciones transcritas para alimentar buscadores o sistemas de recomendación.

## Benchmarks y rendimiento

Resultados declarados por el autor (checkpoint semilla 42; media ± desviación típica sobre 5 semillas en el mismo punto de la rejilla). Métrica principal: macro F1_3 tras colapsar la salida ordinal a tres clases.

| Conjunto de evaluacion | n | F1_3 media ± σ (n=5) | F1_3 (s42) | MAE (s42) | Spearman ρ (s42) |
|---|---:|---:|---:|---:|---:|
| ROG-gold-full | 2233 | 0,453 ± 0,037 | 0,487 | 0,810 | 0,255 |
| ROG-gold-2s | 434 | 0,547 ± 0,072 | 0,591 | 0,773 | 0,416 |
| ROG-asr-full | 2233 | 0,437 ± 0,024 | 0,467 | 0,833 | 0,222 |
| ParlaSent-test | 366 | 0,543 ± 0,061 | 0,538 | 0,987 | 0,668 |
| ParlaSpeech-matched | 295 | 0,700 ± 0,060 | 0,690 | 0,515 | 0,891 |

La información proporcionada no incluye los valores completos de las filas de referencia con las que el autor compara estos resultados, por lo que no se pueden reproducir aquí. Todos los valores están marcados como no verificados en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo de pesos, más memoria de activaciones; en la práctica, unos 4–6 GB con lotes pequeños.
- En fp16/bf16: alrededor de 1,1 GB de pesos; cabe holgadamente en cualquier GPU consumer con 8 GB o más.
- GPU recomendadas: RTX 3060/4060 y superiores para inferencia; A100/H100 solo necesarias para procesamiento masivo por lotes o ajuste fino.
- Despliegue: compatible con transformers, Text Embeddings Inference (el tag `text-embeddings-inference` está presente), y exportable a ONNX o cuantización dinámica para CPU.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un encoder de 560 M de parámetros con entradas de 128 tokens, se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| classla/xlm-r-rogsent-si | 559,9 M | No disponible (entrenado a 128) | Diálogo esloveno + ASR | CC BY-SA 4.0 | Hugging Face |
| classla/xlm-r-parlasent | No disponible | No disponible | Parlamentario escrito esloveno | No disponible | Hugging Face |
| XLM-RoBERTa base | ~278 M | 512 | Multilingüe general | MIT | Hugging Face |

El modelo base ParlaSent está orientado a texto parlamentario escrito y el propio autor recomienda usarlo directamente para escritura formal no conversacional. XLM-RoBERTa base es un encoder multilingüe genérico sin ajuste específico de sentimiento. No se dispone de resultados de benchmarks comparativos entre estos tres modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo esloveno: no está recomendado para texto en otros idiomas.
- No apto para escritura formal no conversacional; para ese caso el autor remite al modelo base ParlaSent.
- No soporta sentimiento basado en aspectos ni granularidad fina.
- El rendimiento en 3 clases es moderado (F1_3 entre 0,437 y 0,700 según conjunto), con varianza apreciable entre semillas (σ de hasta 0,072), lo que exige validación en el dominio objetivo antes de producción.
- La columna ParlaSpeech-matched presenta baja varianza por una advertencia de autoetiquetado señalada por el autor, por lo que sus cifras deben interpretarse con cautela.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de calibración deficiente: la MAE en ParlaSent-test es de 0,987, lo que indica desviaciones notables en la escala ordinal.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribución y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Los resultados de benchmarks están marcados como no verificados en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/classla/xlm-r-rogsent-si
- Modelo base: https://huggingface.co/classla/xlm-r-parlasent
- Corpus ROG-Dialog v2 (CLARIN.SI): https://www.clarin.si/repository/xmlui/handle/11356/1948
- Paper de referencia (arXiv:2306.00419): https://arxiv.org/abs/2306.00419
- Dataset ParlaSent: https://huggingface.co/datasets/classla/parlasent
- Dataset ParlaSpeech-SI: https://huggingface.co/datasets/classla/parlaspeech-SI
