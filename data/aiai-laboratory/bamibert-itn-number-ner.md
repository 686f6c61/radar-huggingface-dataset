# aiai-laboratory/bamibert-itn-number-ner

## Resumen

BamiBERT Vietnamese Number-Span NER es un modelo de clasificación de tokens (token classification) especializado en la detección de tramos de números hablados en vietnamita, con tres etiquetas: `O`, `B-NUM` e `I-NUM`. Lo desarrolla aiai-laboratory y parte del modelo base Qualcomm-AI-Research/BamiBERT, un encoder tipo RoBERTa adaptado al vietnamita. El modelo resuelve un subproblema concreto dentro de los pipelines de normalización inversa de texto (inverse text normalization, ITN): identificar qué fragmentos de una transcripción oral corresponden a cantidades numéricas antes de convertirlas a dígitos.

Es relevante porque la ITN es una pieza crítica en sistemas de reconocimiento de voz, asistentes conversacionales y transcripción automática en vietnamita, donde expresiones como "tám trăm bốn mươi mốt" deben convertirse en "841" sin confundir palabras homógrafas o expresiones idiomáticas. El modelo incorpora ejemplos negativos explícitos (títulos de parentesco, días de la semana, modismos) para reducir falsos positivos en esos casos límite.

Con 102.362.883 parámetros y un tamaño de repositorio de 0,5 GB, es un modelo compacto orientado a producción de baja latencia, con una versión ONNX cuantizada dinámicamente a INT8 de 98,4 MB que corre a 9,56 ms por frase en una CPU de cuatro núcleos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (BamiBERT) para token classification |
| Parametros totales | 102.362.883 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinámica (ONNX); pesos originales en safetensors sin cuantizar |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia RoBERTa, inicializado desde Qualcomm-AI-Research/BamiBERT y adaptado a la tarea de token classification mediante una cabeza de clasificación con tres etiquetas (`O`, `B-NUM`, `I-NUM`). La formulación sigue el esquema BIO clásico para detección de spans, lo que permite delimitar el inicio y la continuación de cada tramo numérico.

El ajuste fino se realizó sobre el dataset nguyenvulebinh/spoken_norm_pattern, complementado con muestras negativas en vietnamita que incluyen títulos de parentesco (`cô hai`, `chú ba`), días de la semana (`thứ hai`) y modismos comunes (`một chút`). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. La model card reporta métricas de validación con seqeval: precisión 0,9817, recall 0,9809 y F1 0,9813, además de 11/13 coincidencias exactas en una suite de casos límite de ITN.

## Capacidades

- Detección de spans numéricos en texto vietnamita con etiquetas BIO (`B-NUM`, `I-NUM`).
- Clasificación de tokens no numéricos como `O`, incluyendo unidades (`việt nam đồng trên giây`, `mét khối`), sustantivos temporales (`ngày`, `tháng`, `giờ`) y modismos o títulos.
- Discriminación de falsos positivos en expresiones como títulos de parentesco y días de la semana.
- Integración en pipelines de normalización inversa de texto (ITN) previa a la conversión de números hablados a dígitos.
- Tokenización a nivel de palabra mediante `is_split_into_words=True`.
- Exportación a ONNX con cuantización INT8 dinámica para inferencia en CPU.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al vietnamita.

## Casos de uso

- Normalización inversa en transcripción automática: el modelo identifica los tramos numéricos en la salida de un ASR en vietnamita para que un módulo posterior los convierta a dígitos, evitando errores en cifras de facturas, direcciones o cantidades.
- Asistentes de voz para banca y finanzas: detección fiable de cantidades monetarias habladas (`việt nam đồng`) sin confundir unidades ni sufijos temporales como "trên giây".
- Procesamiento de comandos de voz en domótica o industria: extracción de magnitudes y unidades (`mét khối`) en instrucciones orales antes de su conversión a valores numéricos.
- Preprocesado de corpus orales para investigación lingüística: etiquetado de spans numéricos en transcripciones para análisis de frecuencia y variación dialectal.
- Sistemas de atención al cliente por voz: identificación de números de pedido, importes o cantidades dictados por el usuario en conversaciones multi-turno.
- Despliegue en dispositivos de borde: la versión ONNX INT8 de 98,4 MB y 9,56 ms por frase en CPU de cuatro núcleos permite ejecución local sin GPU en entornos con requisitos estrictos de latencia y privacidad.
- Filtrado y control de calidad de datasets: detección automática de spans numéricos para validar la coherencia de transcripciones antes de entrenar otros modelos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision (valid, seqeval) | 0,9817 |
| Recall (valid, seqeval) | 0,9809 |
| F1 (valid, seqeval) | 0,9813 |
| Suite de casos limite (ITN) | 11/13 coincidencias exactas |
| Latencia ONNX INT8 | 9,56 ms/frase en CPU de 4 nucleos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que la tarea es de clasificación de tokens y no de generación.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,4 GB para los pesos (102 M de parámetros) más overhead de activaciones; en la práctica cabe en cualquier GPU consumer.
- VRAM estimada en INT8: en torno a 0,1 GB para los pesos, con huella total inferior a 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer y en CPU: la versión ONNX INT8 está pensada para CPU de cuatro núcleos con 9,56 ms por frase.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime, y potencialmente servidores de inferencia compatibles con token classification como TGI o vLLM (no verificado en la información disponible); llama.cpp y Ollama no aplican por no ser un modelo generativo.
- Throughput estimado: no disponible más allá de la latencia por frase reportada para ONNX INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aiai-laboratory/bamibert-itn-number-ner | 102,4 M | no disponible | NER de spans numéricos en vietnamita | Apache 2.0 | Hugging Face |
| Qualcomm-AI-Research/BamiBERT | no disponible | no disponible | Encoder base vietnamita | no disponible | Hugging Face |
| nguyenvulebinh/spoken_norm_pattern (dataset) | no aplica | no aplica | Corpus de normalización oral | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de NER numérico en vietnamita en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para vietnamita; su uso en otros idiomas no está soportado.
- La tarea se limita a detectar spans numéricos; no realiza la conversión a dígitos, que debe implementarse en un módulo posterior.
- Riesgo de falsos positivos en expresiones ambiguas no cubiertas por las muestras negativas de entrenamiento.
- Riesgo de falsos negativos en variantes dialectales o formas numéricas poco representadas en el dataset.
- No se han publicado análisis de sesgos; se desconoce el comportamiento ante sesgos demográficos o regionales del vietnamita.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base BamiBERT, cuya licencia no se detalla en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación externa por parte de la comunidad.
- La fecha de creación del repositorio (2026-12-11) es posterior a la fecha actual en muchos entornos; conviene verificar la vigencia del artefacto antes de integrarlo en producción.
- No se dispone de información sobre el volumen ni la composición exacta del dataset de entrenamiento, lo que dificulta evaluar su cobertura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiai-laboratory/bamibert-itn-number-ner
- Modelo base BamiBERT: https://huggingface.co/Qualcomm-AI-Research/BamiBERT
- Dataset de entrenamiento: https://huggingface.co/datasets/nguyenvulebinh/spoken_norm_pattern
