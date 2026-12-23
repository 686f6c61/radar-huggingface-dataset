# IbrahimAlrudayan/arabert-telecom-sentiment

## Resumen

`arabert-telecom-sentiment` es un modelo de clasificación binaria de sentimiento en árabe dialectal saudí, desarrollado por Ibrahim Alrudayan como fine-tuning de `aubmindlab/bert-base-arabertv02-twitter`. Su tarea concreta es clasificar tuits de clientes de las tres principales operadoras de telecomunicaciones de Arabia Saudí (stc, Mobily y Zain) como Positive o Negative. El modelo resuelve un problema de nicho: el análisis de opinión sobre operadores en un dialecto y dominio específicos, donde los enfoques clásicos como TF-IDF + regresión logística tienen dificultades con sarcasmo y desambiguación léxica (por ejemplo, distinguir "زين" como nombre de operadora frente a su significado de "bueno" en dialecto saudí).

Técnicamente es un BERT base (AraBERT v02 en su variante de Twitter) con 135,2 millones de parámetros y una ventana de contexto máxima de 64 tokens en entrenamiento. Se entrenó sobre el corpus AraCust (9.147 tuits únicos tras limpieza) con pérdida ponderada por clase para compensar el fuerte desequilibrio (88 % negativos, 12 % positivos). Alcanza un Macro-F1 de 0,93 en el conjunto de test, frente a 0,87 de la línea base TF-IDF + regresión logística. Su relevancia radica en que demuestra que un fine-tuning ligero y bien documentado de AraBERT puede superar con claridad a métodos clásicos en un dominio industrial concreto, con un coste de entrenamiento de 4,5 minutos en una GPU T4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base de AraBERT v02 Twitter |
| Parámetros totales | 135.194.882 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con fp16, int8 e int4 mediante herramientas externas) |
| Idiomas soportados | Árabe (dialecto saudí, según la model card y los tags) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 0,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `aubmindlab/bert-base-arabertv02-twitter`, un encoder BERT base preentrenado por el equipo de AUB MIND Lab sobre texto árabe de Twitter. Sobre esa base se añade una cabeza de clasificación de secuencia para dos clases (Positive/Negative). El fine-tuning se realizó durante 4 épocas con learning rate 2e-5, batch size 32, longitud máxima de 64 tokens y precisión fp16 sobre una GPU T4, con un tiempo total de entrenamiento de 4,5 minutos. Se empleó entropía cruzada ponderada por clase (peso aproximado de 4,2 para Positive y 0,57 para Negative) para mitigar el desequilibrio del corpus, y la selección de la mejor época se hizo por Macro-F1 en validación.

Los datos de entrenamiento provienen del corpus AraCust (Almuqren & Cristea, 2021), disponible en Kaggle. Tras eliminar duplicados y tuits con etiquetas contradictorias quedaron 9.147 tuits únicos, divididos 70/15/15 con estratificación. No se documenta uso de RLHF ni DPO; es un fine-tuning supervisado clásico. Como innovación técnica destacable, la model card insiste en un pipeline de limpieza específico (`light_clean`): eliminar URLs, menciones, "RT", "#" y "_", diacríticos y tatweel, reducir letras repetidas tres o más veces a dos y colapsar espacios, sin normalizar letras (ة, أ, ى). Este detalle es importante para reproducir el rendimiento.

## Capacidades

- Clasificación binaria de sentimiento (Positive/Negative) en texto árabe dialectal saudí.
- Especialización en dominio de telecomunicaciones: stc, Mobily y Zain.
- Manejo de sarcasmo y desambiguación de términos polisémicos del dialecto saudí mejor que enfoques TF-IDF.
- Inferencia mediante la librería `transformers` (pipeline `text-classification`) y compatible con el ecosistema Hugging Face.
- Capacidad multilingüe limitada al árabe; no se documenta soporte para otros idiomas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador de secuencia puro.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Monitorización de reputación de operadoras en redes sociales: el modelo clasifica en tiempo real tuits dirigidos a stc, Mobily o Zain y permite construir paneles de sentimiento por operadora, región o franja horaria. Su ventana de 64 tokens encaja con la longitud típica de un tuit.
- Atención al cliente proactiva: al detectar tuits negativos con alta confianza (F1 de 0,98 en la clase Negative), un sistema puede enrutar automáticamente las quejas al equipo de soporte o generar alertas para respuesta prioritaria.
- Análisis de campañas y lanzamientos: evaluar la reacción pública a nuevos planes, tarifas o servicios comparando la proporción de sentimiento positivo antes y después del anuncio.
- Investigación académica en procesamiento de árabe dialectal: el modelo sirve como línea base reproducible para estudios de sentimiento en dialecto saudí, con código y datos públicos.
- Detección de crisis reputacionales: picos anómalos de sentimiento negativo en una operadora concreta pueden disparar alertas tempranas en un sistema de monitorización continua.
- Enriquecimiento de datasets para otros modelos: usar las predicciones como etiquetado débil para ampliar corpus de sentimiento en árabe saudí antes de entrenar clasificadores más grandes o multimodales.
- Integración en pipelines de análisis de encuestas o formularios: aunque entrenado con tuits, el modelo puede aplicarse a respuestas cortas de clientes en árabe saudí siempre que se respete la limpieza de texto documentada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (1.373 tuits):

| Modelo | Macro-F1 | F1 Positive | F1 Negative |
|---|---|---|---|
| Baseline (siempre "Negative") | 0,47 | 0,00 | 0,94 |
| TF-IDF + Logistic Regression | 0,87 | 0,78 | 0,97 |
| **Este modelo** | **0,93** | **0,87** | **0,98** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un clasificador de dominio específico y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (135 M de parámetros), unos 0,27 GB en fp16 y menos de 0,2 GB en int8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU sin problema para volúmenes moderados. Para entrenamiento se usó una NVIDIA T4.
- Cabe en GPU consumer: sí, en cualquier RTX (incluso GTX 1050 o inferiores) y en placas integradas con suficiente memoria.
- Opciones de despliegue: `transformers` (pipeline nativo), TorchServe, ONNX Runtime, FastAPI con `transformers`, y exportación a ONNX o TensorRT para optimización. No es un modelo generativo, por lo que vLLM, llama.cpp u Ollama no son aplicables directamente (llama.cpp no soporta BERT de clasificación de forma estándar).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (135 M de parámetros) y la longitud máxima de 64 tokens, se espera una latencia de milisegundos por petición en GPU y de decenas de milisegundos en CPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Macro-F1 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **arabert-telecom-sentiment** | 135 M | 64 tokens | Sentimiento binario árabe saudí (telecom) | 0,93 | MIT | Hugging Face |
| TF-IDF + Logistic Regression (línea base del autor) | No aplica | No aplica | Sentimiento binario árabe saudí (telecom) | 0,87 | No especificada | Código en GitHub |
| `aubmindlab/bert-base-arabertv02-twitter` (modelo base) | 135 M | 512 tokens (típico de BERT) | Preentrenamiento / fine-tuning genérico | No aplica (no clasifica sentimiento por sí solo) | MIT (según el repo base) | Hugging Face |
| Baseline "siempre Negative" | No aplica | No aplica | Sentimiento binario | 0,47 | No aplica | — |

No se dispone de comparativas con otros modelos de sentimiento en árabe saudí en la información proporcionada. La comparación más directa es con la línea base TF-IDF del propio autor, que el modelo supera en 0,06 puntos de Macro-F1 y en 0,09 puntos de F1 en la clase Positive.

## Limitaciones y advertencias

- Solo dos clases: los tuits neutros (noticias, anuncios, preguntas) se fuerzan a Positive o Negative, lo que introduce ruido en aplicaciones donde el neutro es relevante.
- Opiniones mixtas y sarcasmo siguen siendo los errores más frecuentes, según la model card.
- El conjunto de test positivo es pequeño (164 tuits), por lo que las métricas tienen varianza; los resultados para Zain son poco fiables (solo 4 tuits positivos en test).
- Entrenado con tuits de hace varios años: jerga nueva o servicios recientes pueden degradar la precisión.
- Las etiquetas provienen del dataset original y el análisis de errores del autor mostró que algunas son incorrectas.
- Requiere replicar exactamente el pipeline de limpieza `light_clean` para obtener el rendimiento documentado; no normalizar letras (ة, أ, ى) es crítico.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución, sin restricciones adicionales.
- No es un modelo generativo: no puede explicar sus predicciones ni mantener conversaciones; solo devuelve una etiqueta y una puntuación de confianza.
- El contexto máximo de 64 tokens limita su uso a textos cortos; textos más largos se truncan y pueden perder información relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IbrahimAlrudayan/arabert-telecom-sentiment
- Modelo base: https://huggingface.co/aubmindlab/bert-base-arabertv02-twitter
- Demo en Streamlit: https://ibrahim-arabic-sentiment.streamlit.app/
- Código en GitHub: https://github.com/ibrahimalrudayan/arabic-telecom-sentiment
- Código de la app (limpieza `light_clean`): https://github.com/ibrahimalrudayan/arabic-telecom-sentiment/blob/main/app/app.py
- Dataset AraCust en Kaggle: https://www.kaggle.com/datasets/alhanouf6051/aracust
- Paper de AraCust: Almuqren, L., & Cristea, A. (2021). AraCust: a Saudi Telecom Tweets corpus for sentiment analysis. PeerJ Computer Science, 7, e510.
