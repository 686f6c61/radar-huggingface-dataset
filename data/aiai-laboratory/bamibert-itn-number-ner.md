# aiai-laboratory/bamibert-itn-number-ner

## Resumen

BamiBERT Vietnamese Number-Span NER es un modelo de reconocimiento de entidades nombradas (NER) especializado en detectar y delimitar fragmentos de números hablados en vietnamita, con el objetivo de facilitar tareas de normalización inversa de texto (ITN, inverse text normalization). Está desarrollado por aiai-laboratory y se construye mediante fine-tuning del modelo base Qualcomm-AI-Research/BamiBERT, un transformer tipo RoBERTa adaptado al vietnamita.

El problema que resuelve es concreto: en pipelines de voz a texto, los números dictados oralmente ("tám trăm bốn mươi mốt") deben convertirse a su forma numérica ("841") antes de pasarlos a sistemas posteriores. Este modelo actúa como primer eslabón, identificando exactamente qué tokens forman parte de un span numérico y cuáles no, distinguiendo de forma explícita unidades, títulos de parentesco, días de la semana e idiomas que contienen palabras numéricas pero no son números.

Con 102 millones de parámetros, licencia Apache 2.0 y un checkpoint ONNX INT8 de 98,4 MB, es un componente ligero y desplegable en CPU. Su relevancia actual radica en que cubre una tarea de nicho (ITN en vietnamita) con métricas de validación muy altas (F1 de 0,9820) y con un conjunto de casos límite verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (BamiBERT, fine-tuned para token-classification) |
| Parametros totales | 102.362.883 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 dinamica (ONNX); pesos originales en safetensors |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo parte de Qualcomm-AI-Research/BamiBERT, un encoder transformer de tipo RoBERTa con vocabulario y preentrenamiento orientados al vietnamita. Sobre esa base se aplica una cabeza de clasificación de tokens con tres etiquetas: `O` (token no numérico), `B-NUM` (inicio de span numérico) e `I-NUM` (continuación de span numérico). El resultado es un modelo de etiquetado secuencial (BIO) con 102 millones de parámetros.

El fine-tuning se realizó sobre el dataset nguyenvulebinh/spoken_norm_pattern, complementado con muestras negativas en vietnamita que incluyen títulos de parentesco (cô hai, chú ba), días de la semana (thứ hai) y expresiones idiomáticas comunes (một chút). Esta inclusión de negativos es la innovación técnica principal: evita que el modelo marque como número cualquier token que contenga una palabra numeral. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de spans numéricos en texto vietnamita con esquema BIO de tres etiquetas.
- Distinción entre números hablados y palabras que contienen numerales pero no son números (títulos de parentesco, días de la semana, modismos).
- Exclusión explícita de unidades de medida y sustantivos temporales del span numérico (việt nam đồng trên giây, mét khối, ngày, tháng, giờ).
- Procesamiento a nivel de palabra con alineación de word_ids, apto para entrada pre-tokenizada.
- Inferencia en CPU mediante el modelo ONNX INT8 incluido.
- No soporta tool calling, agentes, visión, audio ni modos de razonamiento extendido.
- Capacidad multilingüe limitada al vietnamita.

## Casos de uso

- Normalización inversa en pipelines ASR: tras la transcripción de voz a texto en vietnamita, el modelo identifica los spans numéricos para que un módulo posterior los convierta a dígitos antes de enviarlos a un sistema de facturación o de reservas.
- Extracción de importes en asistentes financieros: al detectar "tám trăm bốn mươi mốt việt nam đồng", el span se aísla y se transforma en "841 VND", evitando que la unidad se incluya erróneamente en la cifra.
- Procesamiento de comandos de voz para dispositivos: en un asistente doméstico en vietnamita, el modelo delimita cantidades dictadas ("hai mươi phút") para programar temporizadores o ajustar parámetros.
- Preprocesado de formularios dictados: en aplicaciones de dictado médico o administrativo, separa cantidades de unidades y fechas para su validación estructurada.
- Filtrado de falsos positivos en motores de búsqueda: descarta que expresiones como "thứ hai" (lunes) o "một chút" (un poco) se traten como números en la indexación o en consultas.
- Etiquetado de datos para entrenamiento de modelos ITN más grandes: el modelo sirve como anotador automático de spans numéricos en corpus vietnamitas, reduciendo el coste de anotación manual.
- Despliegue en entornos con recursos limitados: el checkpoint ONNX INT8 de 98,4 MB y 8,63 ms por frase en CPU de 4 núcleos permite integrarlo en servicios edge o contenedores sin GPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision (valid, seqeval) | 0,9826 |
| Recall (valid, seqeval) | 0,9814 |
| F1 (valid, seqeval) | 0,9820 |
| Suite de casos límite | 13/13 coincidencias ITN exactas |
| Latencia ONNX INT8 | 8,63 ms/frase en CPU de 4 núcleos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que se trata de un modelo de etiquetado de tokens y no de generación.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la práctica; el modelo cabe en CPU. En GPU, los pesos en safetensors ocupan aproximadamente 410 MB en FP32, por lo que cualquier GPU con 1 GB o más es suficiente.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) puede ejecutarlo con holgura.
- Cabe en cualquier GPU consumer y también en CPU; el artefacto ONNX INT8 de 98,4 MB está pensado para despliegue en CPU de 4 núcleos.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime con el modelo INT8 incluido, y exportación a otros runtimes compatibles con ONNX.
- Latencia estimada: 8,63 ms por frase en CPU de 4 núcleos con el modelo INT8; en GPU la latencia sería inferior pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aiai-laboratory/bamibert-itn-number-ner | 102 M | NER de spans numéricos (vi) | No disponible | Apache 2.0 | Hugging Face |
| Qualcomm-AI-Research/BamiBERT | No disponible | Encoder base vietnamita | No disponible | No disponible | Hugging Face |
| Modelos NER multilingües tipo XLM-R base | ~278 M | NER general | 512 tokens | MIT / varias | Hugging Face |

La comparación con alternativas genéricas de NER no es directa: este modelo está especializado en una tarea muy concreta (spans numéricos en vietnamita) y no compite con modelos de NER de entidades generales. No se dispone de datos de rendimiento de modelos comparables en la misma tarea.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre un dataset concreto de patrones de habla vietnamita puede tener un rendimiento inferior en variantes dialectales o registros no representados.
- Riesgo de alucinación: bajo en sentido estricto (es un clasificador, no un generador), pero puede producir falsos positivos o falsos negativos en spans ambiguos no cubiertos por las muestras negativas.
- Limitación de idioma: solo soporta vietnamita; no debe usarse con otros idiomas.
- Limitación de contexto: no se especifica la longitud máxima de secuencia; conviene verificar el config.json antes de procesar entradas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base BamiBERT y del dataset de entrenamiento.
- En producción: el modelo solo delimita spans; requiere un módulo ITN posterior que convierta el texto a dígitos. La calidad final depende de ese segundo componente.
- El checkpoint ONNX INT8 puede presentar una ligera pérdida de precisión frente al modelo en safetensors; no se han publicado métricas comparativas entre ambas versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiai-laboratory/bamibert-itn-number-ner
- Modelo base BamiBERT: https://huggingface.co/Qualcomm-AI-Research/BamiBERT
- Dataset de entrenamiento: https://huggingface.co/datasets/nguyenvulebinh/spoken_norm_pattern
