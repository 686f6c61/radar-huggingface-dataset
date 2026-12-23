# BCCODER/hhrlhf-reward-model

## Resumen

BCCODER/hhrlhf-reward-model es un modelo de recompensa (reward model) de pequeno tamano disenado para aprendizaje por refuerzo con retroalimentacion humana (RLHF). Desarrollado por BCCODER y afinado a partir de `distilbert/distilroberta-base`, recibe una conversacion junto con una respuesta candidata y devuelve una puntuacion escalar donde un valor mayor indica mayor preferencia. Esto permite comparar dos respuestas o clasificar varias (best-of-k).

El modelo se entrena sobre el conjunto de datos Anthropic/hh-rlhf con una funcion de perdida Bradley-Terry y se distribuye bajo licencia Apache 2.0. Su interes practico radica en que ofrece un pipeline reproducible con versiones inmutables etiquetadas (rm-v1.0, rm-v1.1 y rm-v1.2), verificacion de integridad mediante SHA-256 y una API local con endpoints de puntuacion, comparacion y ranking. Con aproximadamente 0,7 GB de repositorio, esta pensado para investigacion y docencia, no para produccion directa sin controles adicionales.

La version actual, rm-v1.2, aplica escalado de temperatura (T = 2,38) sobre rm-v1.1 y alcanza un 63,9 % de precision agrupada en un conjunto de test de 3.004 pares, con un ECE de 0,022.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de distilbert/distilroberta-base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle propio por tag (pesos, config del encoder, tokenizador, contrato de entrada y bundle.json con SHA-256); no es un checkpoint estandar de transformers |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilroberta-base`, un encoder tipo RoBERTa destilado, y se afina como modelo de recompensa con perdida Bradley-Terry sobre pares de preferencia. No se especifica en la informacion disponible el numero exacto de parametros ni la longitud maxima de contexto efectiva.

Los datos de entrenamiento provienen de Anthropic/hh-rlhf (Bai et al., 2022), con licencia MIT y commit fijado `09be8c5`. El split se realiza por grupo de prompt para evitar que un mismo prompt aparezca en dos particiones. Existen tres versiones: rm-v1.0 con 24.122 pares de entrenamiento, rm-v1.1 con 40.638 pares (16.516 mas) y rm-v1.2, que anade escalado de temperatura (T = 2,38 ajustado en dev) sobre rm-v1.1. Cada version es un tag git inmutable con huella SHA-256 verificable.

## Capacidades

- Puntuacion de respuestas: asigna una puntuacion escalar a una respuesta candidata dado un contexto conversacional.
- Comparacion por pares: permite decidir que respuesta es preferible entre dos.
- Ranking best-of-k: ordena multiples respuestas candidatas por preferencia.
- Calibracion de puntuaciones: la version rm-v1.2 incorpora escalado de temperatura para mejorar la calibracion (ECE de 0,022).
- Verificacion de integridad: el bundle incluye checksums SHA-256 de todos los ficheros.
- API local: endpoints `/score`, `/compare` y `/rank` servidos via `make serve-hub`.
- No soporta tool calling, agentes, vision, audio ni generacion de texto.

## Casos de uso

- Reranking de respuestas de un LLM: dado un prompt y varias candidatas generadas, el modelo ordena las respuestas por preferencia para seleccionar la mejor (best-of-k) en pipelines de evaluacion o generacion.
- Investigacion en reward modelling: estudio academico de la relacion entre longitud, rechazos y preferencia humana, con datos y codigo reproducibles.
- Docencia en RLHF: ejemplo practico y ligero para ensenar el entrenamiento de modelos de recompensa con perdida Bradley-Terry y evaluacion con intervalos de confianza.
- Evaluacion de calidad de asistentes conversacionales: puntuar respuestas generadas por un chatbot en tareas de analisis offline, siempre con controles de longitud y rechazo.
- Filtrado de datos de preferencia: uso del modelo para prefiltrar o validar pares de preferencia antes de entrenar un modelo de politica.
- Comparacion A/B de variantes de un asistente: el endpoint `/compare` permite contrastar dos versiones de respuesta sobre el mismo contexto en pruebas de regresion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de test retenido de 3.004 pares, puntuado una sola vez:

| Modelo | Precision agrupada [IC 95 %] | ECE en test |
|---|---|---|
| rm-v1.0 | 62,5 % [60,7; 64,3] | 0,039 |
| rm-v1.2 | 63,9 % [62,2; 65,8] | 0,022 |

La diferencia emparejada entre rm-v1.0 y rm-v1.2 es de +1,4 puntos [−0,2; +3,0] con McNemar p = 0,084: no hay evidencia suficiente de mejora en precision, pero si en calibracion. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,7 GB y el modelo base es un encoder destilado de pequeno tamano, por lo que cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente; no se requieren A100 ni H100.
- Cabe en consumer GPU: si, dado el tamano del bundle (0,7 GB).
- Opciones de despliegue: el proyecto proporciona su propio servidor via `make serve-hub` (descarga el tag y sirve la API en `http://127.0.0.1:8000/docs`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la model card advierte de que no son checkpoints estandar de `transformers`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna, las tres versiones del propio modelo se comparan en la seccion de benchmarks (rm-v1.0 frente a rm-v1.2).

## Limitaciones y advertencias

- Dependencia parcial de la longitud de la respuesta: el modelo favorece respuestas mas largas en algunos subconjuntos.
- Dependencia de rechazos: el efecto de las respuestas de rechazo varia segun el subconjunto; en `helpful-online` la precision es cercana a la de una linea base basada solo en longitud.
- Solo ingles: no soporta otros idiomas.
- Datos de entrenamiento con contenido danino: hh-rlhf incluye contenido perjudicial procedente de red-teaming, lo que puede sesgar las puntuaciones.
- No apto para decisiones sobre personas.
- No apto para optimizar un modelo de chat en produccion sin controles de longitud y rechazo.
- Precision moderada: 63,9 % en el conjunto de test, lejos de un modelo de recompensa de alta calidad.
- Formato no estandar: requiere el codigo del proyecto para cargar el bundle; no funciona con `transformers` directamente.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones anteriores desaconsejan su uso en produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/BCCODER/hhrlhf-reward-model
- Repositorio GitHub del pipeline: https://github.com/bounchun/rlhf-reward-model-pipeline-m4
- Model card completa en el repositorio: https://github.com/bounchun/rlhf-reward-model-pipeline-m4/blob/main/docs/MODEL_CARD.md
- Dataset Anthropic/hh-rlhf: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Modelo base distilbert/distilroberta-base: https://huggingface.co/distilbert/distilroberta-base
