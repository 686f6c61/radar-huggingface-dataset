# himanshu-57/fake-news-bert

## Resumen

`himanshu-57/fake-news-bert` es un modelo de clasificación de texto basado en `google-bert/bert-base-uncased`, ajustado (fine-tuning) para distinguir noticias falsas de noticias reales. Lo publica el usuario himanshu-57 en Hugging Face y se distribuye con licencia Apache 2.0. El modelo resuelve una tarea binaria de clasificación: dada una noticia en inglés, devuelve la etiqueta 0 (fake) o 1 (real).

Se entrenó sobre una versión derivada del dataset ISOT de noticias falsas y reales, con 34.098 artículos tras limpieza y eliminación de duplicados. La arquitectura es un transformer BERT base con 109.483.778 parámetros y una ventana de contexto de 512 tokens, aunque el entrenamiento se realizó con longitud máxima de 256 tokens.

Es relevante como ejemplo reproducible de fine-tuning ligero (2 épocas, lr 2e-5, batch 32, fp16 en una T4) y porque el autor documenta de forma explícita sus limitaciones: el dataset es "fácil" y el modelo no verifica hechos. El repositorio ocupa 0,4 GB y las descargas registradas son 52.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, base uncased) |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrenado con max_length 256) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; compatible con cuantizacion estándar de transformers) |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT base uncased estándar (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, vocabulario uncased) con una cabeza de clasificación de secuencia añadida para dos clases. El fine-tuning se realizó durante 2 épocas con tasa de aprendizaje 2e-5, tamaño de batch 32, longitud máxima 256 y precisión fp16 sobre una GPU T4.

Los datos provienen de una versión derivada del dataset ISOT de noticias falsas y reales (`Phoenyx83/ISOT-Fake-News-Dataset-FineTuned-2022`), con 34.098 artículos tras limpieza y eliminación de duplicados, divididos en 23.868 de entrenamiento, 5.115 de validación y 5.115 de test. El autor indica que se eliminaron menciones a Reuters, restos de pies de foto y duplicados para reducir atajos (shortcuts) en el aprendizaje. No se documenta uso de RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Clasificación binaria de texto en inglés: noticia falsa (0) frente a noticia real (1).
- Procesamiento de textos de hasta 256 tokens efectivos durante el entrenamiento (ventana máxima del modelo base: 512 tokens).
- Salida de probabilidades por clase mediante la cabeza de clasificación estándar de `transformers`.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking), visión, audio ni capacidades multimodales.
- Capacidad multilingüe: no; el modelo está entrenado y etiquetado únicamente en inglés.

## Casos de uso

- Moderación de contenidos en plataformas de noticias: el modelo puede clasificar titulares y cuerpos de artículo en inglés como candidatos a noticia falsa antes de una revisión humana, aprovechando su salida probabilística para priorizar la cola de revisión.
- Filtrado previo en agregadores de noticias: integrar el modelo en un pipeline de ingestión para marcar artículos sospechosos y reducir el volumen que llega a editores humanos.
- Investigación académica sobre detección de desinformación: sirve como línea base reproducible (fine-tuning ligero sobre ISOT) para comparar con modelos más grandes o con enfoques basados en recuperación.
- Clasificación por lotes en entornos con recursos limitados: con 109 millones de parámetros y 0,4 GB de pesos, puede ejecutarse en CPU o en una GPU consumer para procesar miles de artículos al día.
- Análisis de corpus históricos en inglés: aplicar el modelo a colecciones de noticias para estudiar la prevalencia de estilo "fake" a lo largo del tiempo, siempre con validación humana.
- Componente de un sistema de alerta temprana: combinar la puntuación del modelo con reglas de dominio (fuente, fecha, autor) para generar alertas en un panel de monitorización.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 99,51 % | Test held-out (5.115 artículos) |
| F1 | 0,9951 | Test held-out (5.115 artículos) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que el dataset es "fácil" y que el rendimiento en otros medios o años será probablemente inferior.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 (109 millones de parámetros) y menos de 0,5 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA T4.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (GTX 1050 Ti en adelante, RTX 3060, RTX 4090, etc.) y también en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (el repo incluye el tag `text-embeddings-inference`), endpoints compatibles, y exportación a ONNX o cuantización con herramientas estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| himanshu-57/fake-news-bert | 109,5 M | 512 tokens | Clasificación fake/real (inglés) | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base (sin cabeza de clasificación) | Apache 2.0 | Hugging Face |
| Modelos de detección de fake news basados en RoBERTa | no disponible | 512 tokens | Clasificación fake/real | variable | Hugging Face (no verificados en esta búsqueda) |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos verificados de alternativas específicas de detección de fake news en la información proporcionada. Frente a `bert-base-uncased`, este modelo añade una cabeza de clasificación entrenada para la tarea binaria, pero hereda su ventana de contexto y su sesgo hacia el inglés.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo aprende diferencias de estilo de escritura entre noticias reales y falsas del dataset ISOT; puede sobrerrepresentar ese estilo y fallar en medios con registros distintos.
- Riesgo de alucinación: no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de falsos positivos y falsos negativos; el autor indica explícitamente que el modelo no verifica hechos.
- Limitaciones de contexto: solo procesa los primeros 256 tokens (entrenamiento) aunque el modelo base admite 512; los artículos largos se truncan.
- Limitaciones de idioma: solo inglés; no se garantiza comportamiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset de origen (ISOT) puede tener sus propias condiciones que conviene revisar antes de un despliegue comercial.
- Caveat para producción: el rendimiento del 99,51 % en test no es extrapolable a datos reales de otros medios o años; se recomienda validación adicional y umbrales de confianza ajustados antes de automatizar decisiones.

## Enlaces

- Hugging Face: https://huggingface.co/himanshu-57/fake-news-bert
- Demo (Streamlit): https://fake-news-detection-nvcn7jnblw5bmqqwvbdewx.streamlit.app/
- Código (GitHub): https://github.com/himanshu-57/fake-news-detection
- Dataset: https://huggingface.co/datasets/Phoenyx83/ISOT-Fake-News-Dataset-FineTuned-2022
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
