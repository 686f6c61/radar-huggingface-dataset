# Faisalkamili/arabic-service-reviews-sentiment

## Resumen

El modelo `Faisalkamili/arabic-service-reviews-sentiment` es un clasificador de sentimiento en arabe para resenas de servicios, desarrollado por el usuario de Hugging Face Faisalkamili. Se trata de un ajuste fino (fine-tuning) del modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix, un BERT en variante arabe, sobre el conjunto de datos OCLAR (Omari et al., 2019). El modelo clasifica cada resena en una de tres categorias: negativo, neutro o positivo.

El problema que aborda es el analisis de sentimiento en resenas de servicios en arabe, una tarea relevante para la monitorizacion de opinion y el filtrado previo de comentarios en plataformas de servicios. Con 109 millones de parametros, es un modelo compacto que puede ejecutarse en hardware modesto, lo que facilita su despliegue en entornos con recursos limitados.

Es relevante ahora por su caracter abierto (licencia MIT) y su enfoque en un dominio concreto, aunque su alcance es limitado: el conjunto de datos de entrenamiento es pequeno (2.987 resenas tras la limpieza) y predominantemente libanes, lo que restringe su generalizacion a otras variantes dialectales del arabe. No obstante, sirve como punto de partida para tareas de clasificacion de sentimiento en arabe y como ejemplo de ajuste fino de CAMeLBERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (encoder), variante CAMeLBERT-mix |
| Parametros totales | 109.083.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT base, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible (formato safetensors; cuantizacion no documentada) |
| Idiomas soportados | arabe (ar) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en CAMeL-Lab/bert-base-arabic-camelbert-mix, un BERT base adaptado al arabe mediante un entrenamiento mixto de datos. Sobre esta base se realizo un ajuste fino para clasificacion de secuencias en tres clases (negativo, neutro, positivo). El entrenamiento utilizo el conjunto de datos OCLAR (Omari et al., 2019), con 2.987 resenas tras la limpieza, divididas en 2.090 para entrenamiento, 448 para validacion y 449 para prueba.

Los hiperparametros de ajuste fino fueron: tasa de aprendizaje 2e-5, tamano de lote 16, 4 epocas y pesos de clase para compensar el desequilibrio entre categorias. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, dado que es un modelo discriminativo de clasificacion y no generativo.

## Capacidades

- Clasificacion de sentimiento en arabe en tres categorias: negativo, neutro y positivo.
- Analisis de resenas de servicios en arabe, con enfasis en textos de origen libanes.
- Inferencia mediante la libreria transformers con la pipeline de text-classification.
- No soporta tool calling ni function calling (es un modelo de clasificacion, no generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al arabe; no se documenta soporte para otros idiomas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Filtrado previo de resenas en plataformas de servicios: el modelo puede clasificar automaticamente comentarios de usuarios en arabe para priorizar la atencion de resenas negativas, gracias a su tamano compacto y su licencia MIT.
- Monitorizacion de reputacion en linea: integrado en un pipeline de scraping y clasificacion, permite agregar el sentimiento de resenas de servicios de forma periodica y detectar tendencias negativas.
- Moderacion asistida de comentarios: clasifica resenas en categorias de sentimiento para que los moderadores humanos revisen primero las negativas, reduciendo el volumen de revision manual.
- Analisis de opinion en encuestas de satisfaccion: aplicable a respuestas abiertas en arabe en encuestas de servicios, siempre que el dominio y el dialecto sean compatibles con el conjunto de entrenamiento.
- Prototipado rapido de sistemas de analisis de sentimiento: al estar disponible en safetensors y con licencia MIT, sirve como base para experimentos academicos o pruebas de concepto en procesamiento de lenguaje natural en arabe.
- Clasificacion por lotes en entornos con recursos limitados: con 109 millones de parametros, puede ejecutarse en CPU o en GPU de gama baja para procesar grandes volumenes de resenas sin infraestructura costosa.

## Benchmarks y rendimiento

Resultados en el conjunto de prueba (449 resenas) segun la model card:

| Modelo | Accuracy | Precision | Recall | Macro-F1 |
|---|---|---|---|---|
| TF-IDF + Logistic Regression | 0.735 | 0.539 | 0.577 | 0.553 |
| CAMeLBERT antes del ajuste | 0.134 | 0.377 | 0.335 | 0.081 |
| CAMeLBERT despues del ajuste | 0.795 | 0.641 | 0.637 | 0.636 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en precision completa (fp32) para 109 millones de parametros; menos de 0,3 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en tarjetas de gama baja como GTX 1050, RTX 2060 o superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime, y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado).
- Latencia y throughput estimados: no disponibles; al ser un modelo BERT base, se espera una latencia de milisegundos por muestra en GPU y de decenas de milisegundos en CPU, aunque no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Faisalkamili/arabic-service-reviews-sentiment | 109 M | no disponible | MIT | Clasificacion de sentimiento en arabe (3 clases) |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | 109 M | 512 tokens (tipico) | MIT | Modelo base arabe (encoder) |
| TF-IDF + Logistic Regression (referencia) | no aplica | no aplica | no aplica | Clasificacion de sentimiento (linea base) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgo dialectal: los datos son predominantemente libaneses, por lo que el rendimiento puede degradarse con otras variantes del arabe.
- Desequilibrio de clases: la categoria neutra es la mas dificil y los resultados de precision y recall son moderados (0,641 y 0,637).
- Riesgo de error con sarcasmo y textos no arabes: el modelo puede clasificar incorrectamente estos casos.
- Fuga de datos potencial: la division se realizo a nivel de resena, por lo que la misma entidad puede aparecer en entrenamiento y prueba, lo que puede inflar las metricas.
- Uso responsable: no debe emplearse para decisiones que afecten a personas sin revision humana; no debe introducir datos personales.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al de entrenamiento.
- Contexto limitado: al ser un BERT base, la longitud de contexto tipica es de 512 tokens, aunque no se documenta explicitamente.

## Enlaces

- Hugging Face: https://huggingface.co/Faisalkamili/arabic-service-reviews-sentiment
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Conjunto de datos OCLAR (UCI): doi:10.24432/C5SP66
- Referencia: Omari et al., 2019 (OCLAR)
