# Danyou7/indobert-base-p1-smsa

## Resumen

indobert-base-p1-smsa es un modelo de clasificación de sentimiento en indonesio obtenido mediante fine-tuning de indobenchmark/indobert-base-p1, un encoder BERT-base preentrenado específicamente para indonesio por el proyecto IndoBenchmark. El autor, Danyou7, lo ha ajustado sobre el conjunto de datos SmSA (Sentiment Analysis) del benchmark IndoNLU para una tarea de clasificación en tres clases: negativo, neutro y positivo. El modelo forma parte del repositorio indo-summarization-review-insights, orientado al análisis de reseñas.

Se trata de un modelo encoder-only de 124,4 millones de parámetros, con arquitectura BERT-base estándar (12 capas, 768 dimensiones ocultas, 12 cabezas de atención), especializado exclusivamente en clasificación de texto y no en generación. Su relevancia es acotada: resuelve una tarea concreta de análisis de sentimiento en un idioma con cobertura limitada de herramientas NLP (indonesio) y ofrece métricas publicadas sobre el conjunto de test de SmSA (exactitud 0,9020 y macro-F1 0,8664 sobre 500 ejemplos), lo que permite evaluar su utilidad antes de integrarlo.

El modelo tiene un uso muy específico y un volumen de adopción bajo (9 descargas y 0 likes en el momento de la consulta), por lo que debe considerarse un artefacto de investigación más que un componente listo para producción a gran escala. Su licencia MIT facilita la reutilización comercial, pero la calidad en la clase neutra es notablemente inferior a las otras dos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (encoder transformer, 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion) |
| Parametros totales | 124.443.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base IndoBERT-base-p1 usa 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de indobenchmark/indobert-base-p1, un BERT-base entrenado por IndoBenchmark sobre un corpus en indonesio. Sobre esa base, el autor aplica un fine-tuning supervisado para clasificación de sentimiento en tres clases utilizando el conjunto SmSA del benchmark IndoNLU, que contiene reseñas y textos en indonesio etiquetados como negativos, neutros o positivos. La model card indica que la mejor época se seleccionó mediante validación, aunque no se especifican hiperparámetros, número de épocas evaluadas, tamaño del conjunto de entrenamiento ni detalles del preprocesado.

No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un encoder de clasificación. Tampoco se detallan innovaciones técnicas adicionales: es un fine-tuning convencional de un encoder BERT sobre una cabeza de clasificación lineal con tres salidas. El repositorio ocupa 0,5 GB, coherente con los pesos en float32 de un BERT-base.

## Capacidades

- Clasificación de sentimiento en indonesio en tres clases: negativo, neutro y positivo.
- Análisis de polaridad a nivel de documento o fragmento de texto (reseñas, comentarios, mensajes).
- Integración directa con la librería transformers mediante el pipeline de text-classification.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No dispone de tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al indonesio; no se declaran otros idiomas.
- No incluye modo de pensamiento, visión ni audio.

## Casos de uso

- Análisis de reseñas de productos en indonesio: el modelo clasifica cada reseña en negativa, neutra o positiva, lo que permite agregar la opinión de clientes en paneles de control. Es adecuado por su fine-tuning específico sobre SmSA y su exactitud del 90,2 % en test.
- Monitorización de opiniones en redes sociales: procesar comentarios y publicaciones en indonesio para detectar tendencias de sentimiento negativo y activar alertas tempranas.
- Enrutamiento de tickets de soporte: clasificar mensajes entrantes por polaridad para priorizar quejas negativas hacia agentes humanos, usando la inferencia de bajo coste de un BERT-base.
- Análisis de encuestas de satisfacción (NPS): convertir respuestas abiertas en indonesio en categorías de sentimiento para calcular métricas agregadas.
- Filtrado de contenido en plataformas: identificar comentarios negativos o tóxicos como paso previo a una revisión manual, dado el alto recall de la clase negativa (0,985).
- Investigación en NLP para indonesio: servir como línea base reproducible en experimentos de análisis de sentimiento, al estar publicado con métricas y código de ejemplo.
- Procesamiento por lotes en pipelines de datos: al ser un encoder de 124 M de parámetros, puede ejecutarse en CPU o GPU modesta para clasificar grandes volúmenes de texto sin requisitos de generación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de SmSA (n = 500):

| Metrica | Valor |
|---|---|
| Exactitud (accuracy) | 0,9020 |
| Macro-F1 | 0,8664 |

Desglose por clase:

| Clase | Precision | Recall | F1 |
|---|---:|---:|---:|
| negative | 0,910 | 0,985 | 0,946 |
| neutral | 0,964 | 0,602 | 0,741 |
| positive | 0,879 | 0,947 | 0,912 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en float32 para los pesos (124 M de parámetros); en float16 o cuantización int8 se reduce a unos 0,25 GB o 0,13 GB respectivamente.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, T4, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para ellas.
- Cabe en cualquier GPU de consumo actual e incluso en CPU para inferencia por lotes con latencia aceptable.
- Opciones de despliegue: transformers (pipeline), TorchServe, ONNX Runtime, TGI (con soporte de encoder), y exportación a ONNX para producción. llama.cpp y Ollama no aplican al no ser un modelo generativo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; al ser un BERT-base, el throughput en GPU moderna es del orden de miles de secuencias por segundo, pero no se aporta medición concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indobert-base-p1-smsa | 124,4 M | no disponible (base: 512) | Clasificacion de sentimiento (3 clases) | MIT | Hugging Face |
| indobenchmark/indobert-base-p1 | 124,4 M | 512 | Modelo base (preentrenamiento) | MIT | Hugging Face |
| indobenchmark/indobert-lite-base-p1 | no disponible | 512 | Modelo base ligero | MIT | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Rendimiento notablemente inferior en la clase neutra: recall de 0,602 y F1 de 0,741, frente a F1 superiores a 0,91 en las clases negativa y positiva. El modelo tiende a no detectar correctamente los textos neutros.
- Entrenado exclusivamente en indonesio; no debe esperarse un comportamiento fiable en otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, irónicos o fuera de dominio.
- No se documentan sesgos específicos ni la composición del conjunto SmSA, por lo que pueden existir sesgos de dominio (reseñas de productos) que no generalicen a otros tipos de texto.
- El modelo base IndoBERT-base-p1 tiene un límite de 512 tokens; textos más largos requerirán truncamiento o segmentación.
- Volumen de adopción muy bajo (9 descargas, 0 likes) y creado en 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se especifican hiperparámetros de entrenamiento ni tamaño del conjunto de entrenamiento, lo que dificulta reproducir o auditar el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Danyou7/indobert-base-p1-smsa
- Modelo base: https://huggingface.co/indobenchmark/indobert-base-p1
- Repositorio del proyecto: https://github.com/Danyou7/indo-summarization-review-insights
- Benchmark IndoNLU (SmSA): https://indobenchmark.github.io/
