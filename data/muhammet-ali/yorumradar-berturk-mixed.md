# Muhammet-Ali/yorumradar-berturk-mixed

## Resumen

YorumRadar BERTurk (mixed split) es un modelo de clasificación de texto en turco obtenido mediante fine-tuning de `dbmdz/bert-base-turkish-cased` sobre reseñas de comercio electrónico. Desarrollado por Muhammet-Ali en el contexto de un proyecto académico (CIF425), su objetivo es asignar cada reseña a una de seis categorías temáticas (envío, defecto de producto, devolución/atención al cliente, precio, neutra o positiva) utilizando únicamente el texto de la reseña, sin emplear la puntuación por estrellas como señal de entrada.

El modelo cuenta con 110,6 millones de parámetros y una ventana de contexto de 128 tokens, suficiente para reseñas cortas típicas de plataformas de comercio electrónico. Su relevancia radica en que aborda una tarea concreta y poco cubierta en turco: la clasificación automática de quejas y opiniones de clientes, un caso de uso habitual en analítica de experiencia del cliente y enrutamiento de tickets de soporte.

El modelo se publica bajo licencia CC BY-SA 4.0, con pesos en formato safetensors y un tamaño de repositorio de 0,4 GB. No obstante, sus etiquetas fueron generadas por un LLM (ChatGPT) siguiendo una guía escrita y no han sido verificadas por anotadores humanos, lo que condiciona su fiabilidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, base, cased) |
| Parametros totales | 110.621.958 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | turco (tr) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `dbmdz/bert-base-turkish-cased`, un transformer encoder de tipo BERT en su variante base con 110,6 millones de parámetros y tokenización cased para turco. Sobre esa base se realizó un fine-tuning supervisado para clasificación multiclase con seis etiquetas: `shipping_delivery`, `product_quality_defect`, `return_customer_service`, `price_general`, `neutral` y `positive`.

Los datos provienen del dataset `turkish-nlp-suite/MusteriYorumlari` (CC BY-SA 4.0). El split es group-aware, de modo que un mismo texto nunca aparece en dos particiones: 3.250 ejemplos de entrenamiento, 480 de validación (80 por clase) y 600 de test (100 por clase). Las etiquetas fueron producidas por ChatGPT siguiendo una guía escrita (v3) y no están verificadas por humanos. El entrenamiento usó learning rate 2e-5, 4 épocas, batch size 16, longitud máxima 128, warmup 0.1, weight decay 0.01, semilla 42 y sin pesos de clase; la mejor época se seleccionó por macro F1 de validación. Se realizó una única ejecución sobre una GPU Colab T4.

## Capacidades

- Clasificación de texto en turco en seis clases temáticas de reseñas de comercio electrónico.
- Clasificación basada únicamente en el texto de la reseña, sin usar la puntuación por estrellas.
- Detección de quejas relacionadas con envío, defectos de producto, devoluciones y atención al cliente, precio, y reseñas neutras o positivas.
- Salida de etiqueta única por reseña (clasificación multiclase).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene modo de pensamiento (thinking) ni capacidades de visión o audio.
- Capacidad multilingüe limitada al turco; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar automáticamente reseñas o mensajes de clientes turcos en categorías como envío, devolución o defecto de producto para dirigirlos al equipo correspondiente, aprovechando la ventana de 128 tokens adecuada para mensajes breves.
- Analítica de experiencia del cliente: agregar volúmenes de reseñas de comercio electrónico por categoría temática para detectar qué tipo de queja predomina en un periodo o producto.
- Monitorización de calidad de producto: identificar reseñas etiquetadas como `product_quality_defect` para alertar a los equipos de calidad o de catálogo.
- Priorización de incidencias logísticas: detectar reseñas de `shipping_delivery` para medir el impacto de retrasos o problemas de entrega en la percepción del cliente.
- Filtrado de reseñas positivas y neutras: separar automáticamente las reseñas `positive` y `neutral` de las que contienen quejas, reduciendo el volumen que requiere revisión manual.
- Investigación académica en PLN turco: servir como línea base reproducible para experimentos de clasificación de reseñas en turco, dado que el autor documenta split, hiperparámetros y semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye marcadores sin rellenar (`[value]`, `[low]`, `[high]`) para macro F1, intervalo de confianza bootstrap al 95 %, accuracy, subconjunto natural de 376 filas, F1 de la clase más débil (`product_quality_defect`) y la línea base TF-IDF + LogReg, por lo que no hay cifras verificables que reportar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 para 110,6 millones de parámetros, y menos de 0,5 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo se entrenó en una Colab T4, por lo que una T4 es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, y exportación a otros runtimes estándar de BERT; no se documenta soporte específico de vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible; el autor no publica mediciones de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YorumRadar BERTurk (mixed split) | 110,6 M | 128 tokens | Clasificación de reseñas turcas en 6 clases | CC BY-SA 4.0 | Hugging Face |
| dbmdz/bert-base-turkish-cased | 110,6 M | 512 tokens (BERT base) | Modelo base turco sin fine-tuning | no disponible en la informacion | Hugging Face |
| TF-IDF + LogReg (línea base del autor) | no aplica | no aplica | Clasificación de reseñas turcas | no disponible | No publicada |

El modelo base `dbmdz/bert-base-turkish-cased` comparte arquitectura y número de parámetros, pero no está ajustado a la tarea de clasificación de reseñas; YorumRadar añade las seis clases específicas de comercio electrónico. La línea base TF-IDF + LogReg mencionada por el autor no tiene métricas publicadas, por lo que no es posible comparar rendimiento. No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Las etiquetas provienen de un LLM (ChatGPT) siguiendo una guía escrita, no de anotadores humanos, por lo que pueden contener errores sistemáticos.
- Parte de las filas de validación y test fueron seleccionadas mediante patrones regex o un modelo base, lo que puede hacerlas más fáciles que datos del mundo real.
- El modelo no ha sido evaluado en datos externos; el autor indica que falta esa evaluación.
- La clase más débil reportada es `product_quality_defect`, aunque no se publica su valor de F1.
- La longitud máxima de entrenamiento es de 128 tokens, por lo que reseñas más largas se truncan.
- El modelo solo está entrenado y evaluado en turco; no se documenta comportamiento en otros idiomas.
- La licencia CC BY-SA 4.0 impone obligaciones de atribución y compartir-igual para obras derivadas, lo que debe revisarse antes de uso comercial.
- No se documentan sesgos específicos más allá de los derivados del dataset de origen y del etiquetado por LLM.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en reseñas ambiguas o fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Muhammet-Ali/yorumradar-berturk-mixed
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Dataset: https://huggingface.co/datasets/turkish-nlp-suite/MusteriYorumlari
