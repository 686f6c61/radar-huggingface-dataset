# Hooshaai/svd-linear-attention-distilbert-base-uncased-finetuned-sst-2-english-aegis-v6

## Resumen

`Hooshaai/svd-linear-attention-distilbert-base-uncased-finetuned-sst-2-english-aegis-v6` es un checkpoint comprimido del modelo DistilBERT base fine-tuneado en SST-2, publicado por el usuario Hooshaai. El modelo aplica una factorización/compresión mediante el módulo denominado `aegis_v6` sobre el clasificador de sentimiento en inglés `distilbert-base-uncased-finetuned-sst-2-english`, manteniendo la tarea de clasificación de texto binaria (positivo/negativo).

El objetivo declarado es la eficiencia: reducir el número de parámetros del modelo original (66 955 010) hasta 60 528 464, lo que supone una compresión del 9,6 % (ratio 1,1062x). El checkpoint se presenta como validado en el conjunto de validación de SST-2 con una precisión del 89,11 % y un F1 de 0,8977.

Es relevante únicamente como experimento de compresión de modelos: el ahorro de parámetros es modesto, no reduce FLOPs (0,0 %) y no se han publicado datos sobre idiomas soportados ni sobre el proceso de entrenamiento más allá de la configuración de benchmark incluida en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), con factorización SVD según el módulo aegis_v6 |
| Parametros totales | 60 528 464 (comprimido; original: 66 955 010) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (seq_len de evaluación: 128) |
| Tipos de cuantizacion | no disponible (el benchmark usa fp16) |
| Idiomas soportados | no disponible (el modelo base es en inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch / transformers (tamaño del repo: 0,1 GB) |

## Arquitectura y entrenamiento

La arquitectura base es DistilBERT (`distilbert-base-uncased`), un transformer encoder de 6 capas destilado de BERT, fine-tuneado originalmente para clasificación de sentimiento binaria en SST-2. Sobre ese checkpoint se aplica una compresión mediante el módulo `aegis_v6`, que según la model card produce una factorización SVD con compresión del 9,6 % de parámetros, sin capas factorizadas efectivas (`Factorized Layers: 0`) ni capas de fallback (`Fallback Layers: 0`), y sin reducción de FLOPs (0,0 %).

La configuración de benchmark incluida indica un fine-tuning de recuperación de 200 pasos en modo `head`, con LoRA (`lora_r: 16`, `lora_alpha: 32.0`, `lora_dropout: 0.05`), optimizador AdamW, learning rate 0,0002, batch size 32, precisión fp16, longitud de secuencia 128 y semilla 42. No se especifica el número de tokens de entrenamiento ni la composición del dataset más allá de SST-2. La model card menciona un estado de verificación `PASS` con fecha 2026-09-23.

## Capacidades

- Clasificación de texto binaria de sentimiento (positivo/negativo) en inglés.
- Generación de embeddings de texto (tag `text-embeddings-inference`, `endpoints_compatible`).
- Inferencia eficiente: throughput declarado de 51 537,65 tokens/s y pico de VRAM de 523,87 MB en la configuración de benchmark.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (modelo base en inglés).
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas cortas en positivo/negativo con una precisión del 89,11 % en SST-2, adecuado para pipelines de monitorización de opiniones a escala con bajo coste de inferencia.
- Moderación de comentarios: detección rápida de polaridad negativa en foros o redes sociales, con un consumo de VRAM de aproximadamente 524 MB que permite desplegarlo en una GPU compartida.
- Enrutamiento de tickets de soporte: clasificación preliminar de quejas frente a feedback positivo para priorizar colas de atención.
- Análisis de encuestas NPS: procesamiento por lotes de respuestas abiertas cortas (hasta 128 tokens) para agregar sentimiento por segmento.
- Clasificación de titulares de prensa: etiquetado automático de titulares en positivo/negativo como señal auxiliar en sistemas de análisis de medios.
- Experimentación en compresión de modelos: el checkpoint sirve como referencia reproducible para comparar técnicas de factorización SVD frente al DistilBERT original en una tarea estándar (SST-2).
- Extracción de embeddings para búsqueda semántica: uso de las representaciones del encoder para indexar frases cortas en inglés.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (SST-2) | 89,11 % |
| F1 | 0,8977 |
| Precision | 0,895 |
| Recall | 0,8902 |
| Validation Loss | 0,3386 |
| Parametros originales | 66 955 010 |
| Parametros comprimidos | 60 528 464 |
| Ratio de compresion | 9,6 % (1,1062x) |
| Reduccion de FLOPs | 0,0 % |
| Pico de VRAM | 523,87 MB |
| Throughput de inferencia | 51 537,65 tokens/s |

No se proporcionan resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 524 MB en fp16 según el pico medido en el benchmark (tamaño del repo: 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en GPUs consumer (RTX 3060, RTX 4090) y también en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: transformers (librería declarada), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles; no se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: 51 537,65 tokens/s según la model card (configuración de benchmark con seq_len 128 y fp16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (aegis_v6) | 60,5 M | no disponible | 89,11 % acc | MIT | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens (base) | no disponible en la informacion | Apache 2.0 (base) | Hugging Face |
| Modelos de sentimiento basados en BERT base | ~110 M | 512 tokens | no disponible en la informacion | variable | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La compresión es mínima (9,6 %) y no reduce FLOPs (0,0 %), por lo que las ventajas de eficiencia son limitadas frente al modelo original.
- El modelo solo realiza clasificación binaria de sentimiento; no es un modelo generativo ni apto para tareas de razonamiento.
- No se documentan los idiomas soportados; el modelo base es en inglés y no hay evidencia de funcionamiento en castellano.
- Riesgo de alucinación no aplicable a una tarea de clasificación, pero sí riesgo de errores en textos fuera de dominio (sarcasmo, negaciones complejas, jerga).
- La model card incluye una configuración de benchmark muy extensa con rutas locales (`D:\SVD_Project\...`) y parámetros de múltiples métodos de compresión no aplicados; la reproducibilidad no está garantizada.
- El número de descargas (2) y likes (0) indica que el checkpoint no tiene validación comunitaria.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base DistilBERT.
- La fecha de creación (2026-09-23) y el estado `PASS` provienen de la model card y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-base-uncased-finetuned-sst-2-english-aegis-v6
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2: https://huggingface.co/datasets/sst2
- No se han encontrado otros enlaces relevantes (papers, blogs, repos o demos) en la busqueda web.
