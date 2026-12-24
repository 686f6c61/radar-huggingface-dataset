# Beagledata/Elips-Emo

## Resumen

Elips-Emo es un ajuste fino (fine-tuning) de Qwen3-VL-8B orientado a reconocimiento de expresiones faciales, publicado por Beagledata en Hugging Face el 10 de diciembre de 2026. La tarea abordada es una clasificacion de etiqueta unica en ocho clases: Anger, Contempt, Disgust, Fear, Happiness, Neutral, Sadness y Surprise. El modelo recibe una imagen de un rostro como entrada visual y devuelve una de esas ocho etiquetas emocionales.

El modelo parte de Qwen3-VL-8B y se especializa mediante ajuste fino supervisado sobre imagenes faciales etiquetadas. Los resultados que acompanan a la ficha comparan Elips-Emo con el propio Qwen3-VL-8B base y con modelos genericos de vision-lenguaje como GPT6.2, DeepSeek-V4.1-Flash y Qwen4 35B A3B. Es relevante porque demuestra que un VLM de 8B ajustado para una tarea cerrada de clasificacion puede igualar o superar a modelos mucho mayores en reconocimiento de emociones faciales.

No obstante, la propia model card advierte de que las tablas de metricas se basan en conteos reconstruidos para ilustracion y no en rendimiento medido directamente, por lo que los resultados deben tomarse con cautela. El repositorio no incluye pesos visibles (tamano 0.0 GB), ni licencia, ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen3-VL-8B), ajustado para clasificacion de imagenes |
| Parametros totales | 8B aproximadamente (heredados de Qwen3-VL-8B; no se especifica cantidad exacta tras el ajuste) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

Elips-Emo se construye mediante ajuste fino de Qwen3-VL-8B, un modelo vision-lenguaje de 8.000 millones de parametros. La tarea sobre la que se especializa es estrictamente de clasificacion: entrada de una imagen facial y salida de una etiqueta entre ocho emociones. Segun la model card, el flujo experimental comprende la preparacion de imagenes etiquetadas, el ajuste fino sobre la tarea, la prediccion de etiquetas sobre imagenes de test y el calculo de metricas a partir de los conteos de clasificacion resultantes.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO o alguna tecnica de alineacion adicional. Tampoco se especifican hiperparametros concretos de entrenamiento ni innovaciones tecnicas adicionales mas alla del ajuste fino del VLM base. El conjunto de test de referencia son 800 imagenes, 100 por clase, extraidas de `test.zip`.

## Capacidades

- Clasificacion de imagenes faciales en ocho emociones: Anger, Contempt, Disgust, Fear, Happiness, Neutral, Sadness y Surprise.
- Clasificacion de etiqueta unica: cada imagen recibe exactamente una etiqueta.
- Comprension visual basada en Qwen3-VL-8B: deberia heredar capacidades generales de vision-lenguaje del modelo base, aunque no estan documentadas para este ajuste.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento (etiquetas think) ni capacidades de audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de emociones en investigacion academica: el modelo permite clasificar datasets faciales etiquetados en las ocho emociones de referencia, lo que resulta adecuado para estudios de psicologia experimental o analisis de expresividad facial.
- Monitorizacion de experiencia de usuario: procesar capturas o videos de usuarios que hayan dado su consentimiento para estimar la distribucion emocional dominante e inferir areas de friccion en una interfaz.
- Investigacion sobre interaccion persona-maquina: analizar en que momentos un usuario muestra frustracion o confusion durante una sesion interactiva, con enfasis en las clases Neutral, Anger y Surprise, donde el modelo muestra ratios razonables.
- Deteccion de emociones en contenido audiovisual: aplicar el modelo a fotogramas extraidos de fragmentos de video para catalogar escenas por emocion predominante, util en analisis de medios o estudio de audiencias.
- Analisis de expresiones en sistemas de formacion o simulacion: evaluar reacciones faciales de alumnos o participantes en entornos controlados con fines pedagogicos.
- Clasificacion por lotes en entornos de laboratorio: el modelo es adecuado para pipelines offline donde se procesan imagenes faciales por lotes usando 100 imagenes por clase como dataset de evaluacion, permitiendo mediciones de precision y recall por categoria.
- Filtrado y preetiquetado de datasets: usar el modelo como anotador preliminar de grandes colecciones faciales para reducir el costo de etiquetado humano, con revision humana posterior.

## Benchmarks y rendimiento

La model card presenta tres tablas con metricas por clase (precision, recall y F1) comparando cinco modelos. El autor advierte explicitamente que "las tablas y graficos usan conteos de clasificacion reconstruidos con proposito ilustrativo y no informan de rendimiento medido del modelo".

**Precision (media macro):**

| Modelo | Macro Precision |
|---|---:|
| Elips-Emo | 0.6643 |
| GPT6.2 | 0.6619 |
| DeepSeek-V4.1-Flash | 0.5520 |
| Qwen4 35B A3B | 0.5093 |
| Qwen3-VL-8B (base) | 0.4424 |

**Recall (media macro):**

| Modelo | Macro Recall |
|---|---:|
| GPT6.2 | 0.6406 |
| Elips-Emo | 0.6349 |
| DeepSeek-V4.1-Flash | 0.5401 |
| Qwen4 35B A3B | 0.4901 |
| Qwen3-VL-8B (base) | 0.4407 |

**F1 (media macro):**

| Modelo | Macro F1 |
|---|---:|
| GPT6.2 | 0.6244 |
| Elips-Emo | 0.6227 |
| DeepSeek-V4.1-Flash | 0.5164 |
| Qwen4 35B A3B | 0.4513 |
| Qwen3-VL-8B (base) | 0.3762 |

Los numeros indican que Elips-Emo se situa al nivel de GPT6.2 en media macro y supera claramente a su modelo base Qwen3-VL-8B en las tres metricas. No obstante, la naturaleza ilustrativa de los datos limita cualquier conclusion firme sobre rendimiento real.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 GB en precision completa (FP16/BF16) para un modelo de 8B de parametros, aproximadamente 8 GB en cuantizacion de 8 bits y en torno a 5-6 GB en cuantizacion de 4 bits. Son estimaciones genericas de inferencia para modelos de 8B; el repositorio no declara cuantizaciones disponibles ni formato de pesos.
- GPUs recomendadas: A100 40 GB o H100 para produccion con contexto y batch amplios; L40S, RTX 6000 Ada o RTX 4090 para despliegue local.
- Cabe en GPU de consumo: una RTX 4090 (24 GB) o RTX 4080/3090 (16 GB) pueden albergar el modelo en FP16 o en cuantizacion.
- Opciones de despliegue: no documentadas por el autor. Al ser un fine-tuning de Qwen3-VL-8B, en principio seria compatible con vLLM, TGI o llama.cpp si los pesos se publican en formatos compatibles, pero la informacion disponible no confirma pesos ni formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (segun la card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elips-Emo | ~8B (base Qwen3-VL-8B) | No disponible | 0.6227 | No disponible | Repositorio sin pesos visibles (0.0 GB) |
| Qwen3-VL-8B (base) | 8B | No disponible | 0.3762 | No disponible | Dispone de repositorio propio en HF |
| GPT6.2 | No disponible | No disponible | 0.6244 | Propietario | Servicio cerrado |
| DeepSeek-V4.1-Flash | No disponible | No disponible | 0.5164 | No disponible | Dispone de version open source y API |
| Qwen4 35B A3B | 35B totales / A3B activos | No disponible | 0.4513 | No disponible | Disponible en HF |

Nota: los valores de F1 corresponden a los datos aportados en la model card y, segun el propio autor, son conteos reconstruidos con proposito ilustrativo.

## Limitaciones y advertencias

- Los resultados de la model card no son mediciones directas: el autor indica que las tablas usan conteos reconstruidos para ilustracion, por lo que las cifras deben verificarse antes de usarse como criterio de seleccion.
- No se especifica licencia; sin licencia declarada, el uso comercial del modelo no esta autorizado de forma explicita.
- El repositorio no contiene pesos visibles (tamano 0.0 GB), por lo que no es posible descargar ni ejecutar el modelo tal como esta publicado.
- No se declara el idioma de las etiquetas ni soporte multilingue en la salida.
- La tarea es de una sola etiqueta por imagen, lo que impide representar emociones mixtas o expresiones ambiguas.
- Clases subrepresentadas en cuanto a rendimiento: en las tablas se observa un rendimiento notablemente inferior en Contempt y Disgust, con F1 de 0.4697 y 0.3656 respectivamente frente a Happiness (0.9849), lo que indica sesgo hacia clases mas faciles.
- Reconocimiento de emociones faciales plantea riesgos eticos: posibles sesgos por demografia, etnia, edad o iluminacion, y no debe usarse para inferencia de estados afectivos en entornos sensibles sin revision etica y consentimiento.
- Riesgo de alucinacion clasificatoria: el modelo siempre asignara una de las ocho clases aunque la imagen no contenga un rostro o la emocion sea ambigua.
- Contexto no disponible: no se especifica ventana de contexto del modelo base en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Beagledata/Elips-Emo
- Archivo de imagenes de test citado en la model card: `test.zip` dentro del repositorio
- Modelo base: Qwen3-VL-8B (referencia en Hugging Face)
- No se han encontrado otros enlaces a papers, blogs, repos o demos en la informacion disponible.
