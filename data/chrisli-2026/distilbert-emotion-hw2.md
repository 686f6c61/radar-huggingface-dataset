# ChrisLi-2026/distilbert-emotion-hw2

## Resumen

`distilbert-emotion-hw2` es un modelo de clasificación de texto en inglés desarrollado por el usuario ChrisLi-2026, consistente en un ajuste fino parcial de `distilbert/distilbert-base-uncased` sobre el dataset `dair-ai/emotion`. Clasifica textos cortos (típicamente tuits) en seis emociones: sadness, joy, love, anger, fear y surprise. El modelo resuelve una tarea concreta de análisis de sentimiento granular a nivel de emoción, no solo polaridad positiva/negativa.

Arquitectura DistilBERT (transformer encoder destilado) con 66.958.086 parámetros totales, de los cuales solo se actualizaron 14.770.950 durante el ajuste fino: se congelaron las capas de embeddings y las cuatro primeras capas Transformer, y se entrenaron las dos últimas, la capa pre-clasificadora y la cabeza de clasificación de seis clases. El contexto máximo operativo en la práctica está limitado por el truncado a 96 tokens que sugiere la model card, aunque la arquitectura base soporta hasta 512 tokens.

Es relevante como ejemplo reproducible de ajuste fino eficiente (menos del 25 % de los parámetros entrenables) con métricas publicadas en validación y test, y como pieza ligera para pipelines de procesamiento de texto en inglés. No obstante, tiene 0 descargas y 0 likes en el Hub, sin licencia declarada explícitamente en los metadatos, lo que limita su uso en producción sin verificación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en la arquitectura base; la model card sugiere truncado a 96 tokens en inferencia |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas como ONNX/INT8) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible en metadatos del Hub; la model card indica que la base DistilBERT es Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas con 66 millones de parámetros, destilado de BERT-base. El ajuste fino reemplaza la cabeza de preentrenamiento (MLM) por una cabeza de clasificación de seis clases. Se congelaron las embeddings y las cuatro primeras capas Transformer; se actualizaron las dos últimas capas, la capa pre-clasificadora y la capa de salida, sumando 14.770.950 parámetros entrenables.

El entrenamiento utilizó el dataset `dair-ai/emotion` en su configuración split: 16.000 textos de entrenamiento, 2.000 de validación y 2.000 de test. Se empleó AdamW con learning rate inicial 0,0001, batch size 64 y weight decay 0,01. El checkpoint seleccionado corresponde a la época 3, elegida por accuracy de validación. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa. Los resultados provienen de una única ejecución con semilla fija.

## Capacidades

- Clasificación de texto en inglés en seis emociones: sadness (0), joy (1), love (2), anger (3), fear (4) y surprise (5).
- Devuelve la clase de mayor probabilidad junto con su puntuación softmax.
- Diseñado para textos cortos (tuits y frases breves); funciona mejor con entradas de hasta 96 tokens.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Análisis de sentimiento en redes sociales: clasificar tuits o comentarios cortos en seis emociones para monitorización de marca o detección de crisis, aprovechando su tamaño reducido (66 M de parámetros) para procesar grandes volúmenes con bajo coste computacional.
- Moderación de contenido en comunidades en inglés: detectar mensajes con carga de anger o fear como señal previa para revisión humana, usando la puntuación softmax como umbral de confianza.
- Enrutamiento de tickets de soporte: etiquetar automáticamente quejas o solicitudes por emoción dominante para priorizar casos con anger o sadness.
- Investigación académica en psicología computacional o análisis de discurso: el modelo sirve como línea base reproducible para experimentos de clasificación emocional en textos cortos.
- Filtrado previo en pipelines de datos: etiquetar corpus de tuits antes de entrenar modelos generativos o de análisis de opinión, reduciendo el coste frente a modelos más grandes.
- Clasificación en dispositivos con recursos limitados: al ser DistilBERT, puede ejecutarse en CPU o en GPUs de gama baja mediante ONNX o cuantización INT8 para aplicaciones de bajo consumo.

## Benchmarks y rendimiento

| Conjunto | Accuracy | Macro F1 | Weighted F1 |
|---|---:|---:|---:|
| Validación | 92,10 % | 89,31 % | 92,07 % |
| Test | 91,35 % | 87,21 % | 91,30 % |

Resultados de una única ejecución con semilla fija según la model card. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para pesos (66,9 M × 4 bytes) más overhead; en INT8, alrededor de 70 MB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, así como en CPU.
- GPU de datacenter (A100, H100) innecesarias; el modelo está pensado para despliegue ligero.
- Opciones de despliegue: `transformers` con pipeline de text-classification, Text Embeddings Inference (el Hub indica compatibilidad con `text-embeddings-inference` y endpoints compatibles), exportación a ONNX y cuantización INT8.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por tamaño, se espera inferencia en milisegundos por lote en GPU consumer y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento en emoción |
|---|---:|---|---|---|---|
| distilbert-emotion-hw2 | 66,9 M | 512 (uso recomendado 96) | no disponible | Hub, 0 descargas | 91,35 % accuracy en test (dair-ai/emotion) |
| distilbert-base-uncased fine-tuned en emotion (referencia común) | 66,9 M | 512 | Apache 2.0 | Hub, múltiples variantes | no disponible en la información proporcionada |
| RoBERTa-base fine-tuned en emotion | ~125 M | 512 | MIT/Apache 2.0 según variante | Hub | no disponible en la información proporcionada |
| BERT-base-uncased fine-tuned en emotion | ~110 M | 512 | Apache 2.0 | Hub | no disponible en la información proporcionada |

No se dispone de datos comparativos de benchmarks de los modelos alternativos en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos: entrenado solo con el dataset `dair-ai/emotion` en inglés; puede reflejar sesgos de la distribución de tuits de ese corpus.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar etiquetas con alta confianza a entradas ambiguas; la model card advierte de errores en ironía, emociones mixtas, paráfrasis y cambios temporales.
- Limitaciones de contexto e idioma: solo inglés; el truncado a 96 tokens descarta información en textos más largos.
- Restricciones de licencia: la licencia no está declarada en los metadatos del Hub; la model card menciona que la base es Apache 2.0, pero no confirma la licencia del modelo derivado. Verificar antes de uso comercial.
- Caveat de producción: 0 descargas y 0 likes, entrenamiento con una sola semilla y sin validación cruzada; el rendimiento puede variar en dominios distintos al de tuits.
- El modelo no infiere el estado psicológico real del autor, solo señales emocionales visibles en el texto.

## Enlaces

- Hugging Face: https://huggingface.co/ChrisLi-2026/distilbert-emotion-hw2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/dair-ai/emotion
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
