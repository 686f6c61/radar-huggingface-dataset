# Gopal04/bharat-on-the-line-models

## Resumen

Bharat on the Line es un conjunto de modelos de clasificación de texto y voz desarrollado por el usuario Gopal04 como proyecto de estudiante. El objetivo es alimentar un asistente de voz multilingüe (inglés, hindi, tamil, bengalí y maratí) para llamadas de atención al cliente en banca. El repositorio agrupa dos tareas: identificación del idioma hablado a partir de audio y clasificación del tipo de solicitud bancaria (12 categorías) a partir de la transcripción de la llamada.

Los modelos combinan enfoques clásicos y neuronales: SVM sobre vectores MFCC y CNN+GRU sobre espectrogramas log-mel para la detección de idioma, y TF-IDF con regresión logística, CNN/RNN de caracteres y transformers ajustados (IndicBERTv2 y MuRIL) para la clasificación de intención. Los transformers se almacenan en fp16 para reducir el tamaño de descarga. El repositorio ocupa 1,1 GB y la licencia es MIT, aunque los pesos ajustados heredan también los términos de sus modelos base (Apache-2.0 para MuRIL, MIT para IndicBERT v2).

Es relevante como ejemplo práctico de pipeline de voz multilingüe para el mercado indio, aunque el propio autor advierte de que se trata de un proyecto de curso y no de un sistema bancario listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensamblaje de modelos: SVM sobre MFCC, CNN+GRU sobre log-mel, TF-IDF + regresión logística, CNN/RNN de caracteres y transformers ajustados (IndicBERTv2, MuRIL) |
| Parámetros totales | No disponible (el repositorio contiene varios modelos; tamaños de archivo entre 665,9 KB y 537,8 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; los transformers se guardan en fp16 y se cargan en float32 |
| Idiomas soportados | Inglés, hindi, tamil, bengalí, maratí |
| Licencia | MIT (los pesos ajustados heredan además Apache-2.0 de MuRIL y MIT de IndicBERT v2) |
| Formato de pesos | joblib, PyTorch state dict (.pt), safetensors (transformers) y JSON de configuración |

## Arquitectura y entrenamiento

El repositorio no contiene un único modelo, sino una colección de clasificadores para dos subtareas. Para la identificación de idioma hablado se entrenan modelos clásicos sobre vectores MFCC (SVM, `model.joblib`) y modelos neuronales CNN y CNN+GRU sobre espectrogramas log-mel (`model.pt`), combinados mediante un ensamblaje que multiplica probabilidades (`language/ensemble.json`). Para la clasificación de intención se usan TF-IDF con regresión logística, CNN/RNN de caracteres con vocabulario en `info.json` y transformers ajustados a partir de IndicBERTv2-MLM-only y MuRIL-base-cased, guardados con `save_pretrained` en fp16.

Los datos de entrenamiento son llamadas bancarias sintéticas con voces generadas por ordenador y grabaciones de Google FLEURS. Las frases de test y la voz de test nunca se usaron en entrenamiento. Cada carpeta incluye un `info.json` con los hiperparámetros de entrenamiento. No se especifica el número de tokens ni el detalle de RLHF/DPO, y no se describen innovaciones técnicas más allá del ensamblaje por multiplicación de probabilidades y el voto blando para la clasificación de intención.

## Capacidades

- Identificación del idioma hablado entre inglés, hindi, tamil, bengalí y maratí a partir de audio.
- Clasificación de la intención de la llamada en 12 tipos de solicitud bancaria a partir de la transcripción.
- Procesamiento multilingüe en los cinco idiomas indicados.
- Ensamblaje de modelos (multiplicación de probabilidades para idioma, voto blando para intención).
- Integración con el Space `Gopal04/bharat-on-the-line`, que descarga el repositorio en la carpeta `models/` al arrancar.
- API de carga mediante el código del proyecto (`step1_language.load_language_model(key)` y `step3_request.load_request_model(name)`).
- No se documentan capacidades de generación de texto, razonamiento general, tool calling ni agentes.

## Casos de uso

- Enrutamiento de llamadas bancarias por idioma: el modelo de identificación de idioma permite dirigir la llamada al agente o al flujo adecuado antes de transcribir, usando el ensamblaje de CNN+GRU y SVM sobre MFCC para mayor robustez.
- Clasificación automática de solicitudes en un centro de atención: el modelo de intención etiqueta la llamada en una de las 12 categorías bancarias para priorizar o asignar al departamento correspondiente.
- Prototipado académico de asistentes de voz multilingües: sirve como base reproducible para proyectos de curso con licencia MIT y pesos abiertos.
- Análisis de grabaciones de atención al cliente: el pipeline permite segmentar llamadas por idioma e intención para estudios de calidad o estadísticas internas.
- Integración en un Space de Hugging Face: el repositorio está pensado para descargarse automáticamente al arrancar el Space, lo que facilita demos públicas sin infraestructura propia.
- Evaluación comparativa de enfoques clásicos frente a transformers en lenguas índicas: el repositorio incluye TF-IDF, CNN/RNN y transformers ajustados, lo que permite comparar rendimiento y coste en un mismo conjunto de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los modelos pequeños (CNN+GRU de 2,4 MB, RNN de 665,9 KB, TF-IDF de 5 MB) caben en CPU sin problema. Los transformers ajustados (IndicBERTv2 de 537,8 MB y MuRIL de 459,3 MB en fp16) requieren aproximadamente 1-2 GB de VRAM en inferencia.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente para los transformers en fp16.
- Cabe en GPU consumer: sí, con holgura para los modelos transformers y sin GPU para los modelos clásicos y neuronales pequeños.
- Opciones de despliegue: el proyecto usa su propio código de carga (`load_language_model`, `load_request_model`) y el Space de Hugging Face; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bharat on the Line (este repositorio) | No disponible (varios modelos) | No disponible | Identificación de idioma hablado y clasificación de intención bancaria | MIT (con herencia Apache-2.0/MIT de los base) | Hugging Face |
| IndicBERTv2-MLM-only | No disponible en la información | No disponible | Modelo base multilingüe índico | MIT | Hugging Face |
| MuRIL-base-cased | No disponible en la información | No disponible | Modelo base multilingüe índico | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento para comparar numéricamente con alternativas.

## Limitaciones y advertencias

- Es un proyecto de curso, no un sistema bancario listo para producción, según advierte el propio autor.
- Entrenado con llamadas sintéticas y grabaciones de FLEURS; el rendimiento con voces reales de clientes puede degradarse.
- No se han publicado benchmarks ni métricas de evaluación.
- Riesgo de alucinación no aplica directamente (son clasificadores), pero sí de clasificaciones erróneas en intenciones poco representadas.
- Limitado a cinco idiomas y a 12 tipos de solicitud bancaria predefinidos.
- Los pesos ajustados están sujetos también a las licencias de los modelos base (Apache-2.0 para MuRIL, MIT para IndicBERT v2).
- El repositorio incluye un `request_placeholder.joblib` que sigue usando `pipeline.py`, lo que puede inducir a confusión sobre qué modelo está activo.
- No se documenta el número de tokens de entrenamiento ni el detalle de los datos sintéticos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gopal04/bharat-on-the-line-models
- Space asociado: https://huggingface.co/spaces/Gopal04/bharat-on-the-line
- Modelo base IndicBERTv2-MLM-only: https://huggingface.co/ai4bharat/IndicBERTv2-MLM-only
- Modelo base MuRIL-base-cased: https://huggingface.co/google/muril-base-cased
