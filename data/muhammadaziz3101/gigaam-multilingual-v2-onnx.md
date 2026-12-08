# Muhammadaziz3101/GigaAM-Multilingual-v2-ONNX

## Resumen

GigaAM-Multilingual-v2-ONNX es una exportación cuantizada del modelo de reconocimiento automático del habla ai-sage/GigaAM-Multilingual-v2, publicada por el usuario Muhammadaziz3101. Se trata de una conversión a formato ONNX con cuantización dinámica INT8 e INT4, pensada específicamente para inferencia en CPU y en dispositivos de borde o móviles, donde no hay GPU disponible. El modelo base emplea una arquitectura RNNT (Recurrent Neural Network Transducer), un esquema clásico de ASR que combina un encoder acústico con un predictor y una capa de unión para la decodificación.

La relevancia de esta ficha radica en que reduce el peso del modelo original a aproximadamente 764,5 MB en INT8 y 429,3 MB en INT4, manteniendo una calidad de transcripción razonable en uzbeko según la evaluación incluida en la model card. El repositorio no aporta información sobre el número de parámetros, la longitud de contexto acústico ni los idiomas soportados más allá del uzbeko, por lo que varios apartados de esta ficha quedan marcados como no disponibles.

El modelo se distribuye bajo licencia MIT y el repositorio ocupa 0,8 GB. No se han publicado resultados de benchmarks más allá de la evaluación interna en FLEURS uzbeko, y la información sobre el proceso de entrenamiento original del modelo base no está incluida en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (Recurrent Neural Network Transducer) exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica e INT4 |
| Idiomas soportados | uzbeko (unico idioma evaluado en la model card); resto no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (rnnt_encoder.onnx, rnnt_advance.onnx) con tokenizadores SentencePiece (rnnt_e2e_tokenizer.model, rnnt_raw_tokenizer.model) |

## Arquitectura y entrenamiento

El modelo base ai-sage/GigaAM-Multilingual-v2 es un sistema ASR basado en RNNT. En esta exportación, la arquitectura se divide en dos grafos ONNX: un encoder acústico (`rnnt_encoder.onnx`) y un paso de avance del decodificador (`rnnt_advance.onnx`), acompañados de un fichero de configuración (`rnnt.yaml`) y dos tokenizadores SentencePiece. La cuantización aplicada es dinámica, lo que reduce el peso de los tensores de pesos sin requerir un conjunto de calibración, a costa de una ligera pérdida de precisión frente al modelo en coma flotante.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base empleó RLHF, DPO u otras técnicas de ajuste. Tampoco se detalla si el modelo original incorpora innovaciones como atención lineal o decodificación especulativa. La model card solo indica que se trata de una exportación cuantizada del modelo base y que el objetivo es la inferencia en CPU y edge.

## Capacidades

- Reconocimiento automático del habla (ASR) en uzbeko, con evaluación sobre el split `uz_uz` de `google/fleurs`.
- Transcripción de audio a texto mediante decodificación RNNT con tokenizadores SentencePiece.
- Inferencia en CPU mediante `CPUExecutionProvider` de ONNX Runtime, sin necesidad de GPU.
- Ejecución en dispositivos de borde o móviles gracias a los tamaños reducidos de INT8 (764,5 MB) e INT4 (429,3 MB).
- Soporte multilingüe declarado en el nombre del modelo, aunque la model card solo documenta evaluación en uzbeko.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido, al tratarse de un modelo puramente de ASR.

## Casos de uso

- Transcripción de audio en uzbeko en servidores sin GPU: el modelo en INT8 puede ejecutarse con ONNX Runtime sobre CPU y procesar audio a un RTF de 0,212, es decir, aproximadamente 4,7 veces más rápido que tiempo real.
- Subtitulado automático en dispositivos de borde: la variante INT4, con 429,3 MB, cabe en dispositivos con memoria limitada y mantiene un RTF de 0,236, adecuado para generar subtítulos casi en tiempo real.
- Aplicaciones móviles de dictado o notas de voz en uzbeko: el tamaño reducido permite empaquetar el modelo dentro de una app sin depender de la nube.
- Procesamiento por lotes de archivos de audio en pipelines de datos: la inferencia en CPU permite escalar horizontalmente con contenedores ligeros en lugar de instancias con GPU.
- Transcripción de reuniones o entrevistas en uzbeko: el modelo puede integrarse en herramientas de actas automáticas donde la latencia no es crítica.
- Sistemas de atención al cliente con entrada de voz: combinado con un motor de diálogo, el ASR transcribe la consulta del usuario en uzbeko antes de pasarla a un componente de comprensión del lenguaje.
- Investigación en ASR de bajos recursos: sirve como referencia cuantizada para comparar el impacto de INT8 frente a INT4 en precisión (WER 6,78 % frente a 7,20 %) y velocidad.

## Benchmarks y rendimiento

Evaluación sobre `google/fleurs` `uz_uz`, split `test`, con 200 muestras y 2444,64 s de audio total, ejecutada en CPU con `CPUExecutionProvider`. La coincidencia exacta entre las salidas INT8 e INT4 fue de 134/200 muestras (67,0 %).

| Modelo | Tamano | Tiempo de inferencia | RTF | WER (%) | CER (%) |
|---|---:|---:|---:|---:|---:|
| ONNX INT8 | ~764,5 MB | 517,95 s | 0,212 | 6,78 | 1,86 |
| ONNX INT4 | ~429,3 MB | 577,05 s | 0,236 | 7,20 | 1,85 |

No se han publicado resultados de benchmarks frente a otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo está diseñado para CPU; en GPU requeriría aproximadamente 1 GB o menos según la variante.
- GPU recomendadas: no se especifican; el modelo está orientado a `CPUExecutionProvider` de ONNX Runtime.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 1 GB de memoria libre podría alojar la variante INT8, aunque no es el escenario previsto.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con los grafos `rnnt_encoder.onnx` y `rnnt_advance.onnx` y el fichero `rnnt.yaml`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo RNNT de ASR.
- Latencia y throughput estimados: RTF de 0,212 en INT8 y 0,236 en INT4 sobre CPU, lo que implica entre 4 y 4,7 veces más rápido que tiempo real en el hardware de la evaluación (no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER uzbeko (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-Multilingual-v2-ONNX INT8 | no disponible | no disponible | 6,78 % | MIT | Hugging Face |
| GigaAM-Multilingual-v2-ONNX INT4 | no disponible | no disponible | 7,20 % | MIT | Hugging Face |
| ai-sage/GigaAM-Multilingual-v2 (original) | no disponible | no disponible | no disponible en esta ficha | MIT (presumible, no confirmado) | Hugging Face |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada, por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- La evaluación se limita a 200 muestras de uzbeko; no hay datos sobre otros idiomas pese al nombre "Multilingual".
- El WER en INT4 (7,20 %) es superior al de INT8 (6,78 %), y solo el 67 % de las transcripciones coinciden exactamente entre ambas variantes, lo que indica una degradación medible por la cuantización.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre datos no descritos, pueden aparecer sesgos propios del corpus original.
- Riesgo de alucinación en ASR: en segmentos con ruido, acentos marcados o vocabulario fuera de dominio, el modelo puede generar transcripciones incorrectas sin señalizarlo.
- No se especifican limitaciones de longitud de audio ni de contexto acústico; conviene validar el comportamiento en audios largos antes de producción.
- Licencia MIT: permite uso comercial, pero el autor de la exportación no detalla posibles restricciones adicionales del modelo base.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento activo.
- Los tokenizadores SentencePiece incluidos deben cargarse junto con los grafos ONNX; un uso incorrecto del tokenizador puede degradar la transcripción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muhammadaziz3101/GigaAM-Multilingual-v2-ONNX
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
