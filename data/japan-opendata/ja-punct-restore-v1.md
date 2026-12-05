# japan-opendata/ja-punct-restore-v1

## Resumen

ja-punct-restore-v1 es un modelo de restauración de puntuación para japonés desarrollado por Japan Open Data Lab (organización japan-opendata). Resuelve un problema muy concreto en pipelines de reconocimiento automático del habla (ASR): las transcripciones de sistemas como Whisper carecen de puntuación fiable o la generan de forma deficiente. El modelo recibe texto japonés sin puntuar y predice, carácter a carácter, una de cinco etiquetas: ninguna, coma (、), punto (。), interrogación (？) o exclamación (！).

Técnicamente es un modelo de clasificación de tokens basado en ModernBERT japonés (sbintuitions/modernbert-ja-130m), con 132.405.765 parámetros totales. No es un modelo generativo: es un componente especializado de post-procesado que se inserta después del ASR. Su relevancia radica en que mejora de forma medible la puntuación respecto a la salida nativa de Whisper: micro-F1 de 0.8881 frente a 0.6062 en el benchmark FLEURS japonés.

El modelo se distribuye con pesos en safetensors y una versión ONNX en FP32 que iguala al modelo PyTorch, lo que facilita su despliegue en CPU con onnxruntime. La licencia es Apache 2.0 y está entrenado sin datos personales reales, usando corpus públicos y frases coloquiales sintéticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza de clasificación de tokens |
| Parametros totales | 132.405.765 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de sbintuitions/modernbert-ja-130m; no especificada en la información) |
| Tipos de cuantizacion | no disponible (se publica ONNX en FP32; no se documentan otras cuantizaciones) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (onnx/model.onnx, FP32) |
| Pipeline | token-classification |
| Etiquetas de salida | O, 、, 。, ？, ！ (ids 0-4) |
| Modelo base | sbintuitions/modernbert-ja-130m |
| Dataset de entrenamiento | HuggingFaceFW/fineweb-2 (subconjunto japonés, ODC-By 1.0) + 15.000 frases coloquiales sintéticas |
| Tamano del repositorio | 1.1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT japonés de aproximadamente 130M parámetros al que se le añade una cabeza de clasificación de tokens con cinco clases. Cada token de entrada recibe una predicción que determina si se inserta un signo de puntuación tras el carácter correspondiente. La decodificación se realiza mediante offset mapping sobre los tokens del tokenizador, de modo que el texto original se reconstruye carácter a carácter con los signos insertados en las posiciones predichas.

El entrenamiento parte de sbintuitions/modernbert-ja-130m y utiliza ventanas concatenadas extraídas del subconjunto japonés de HuggingFaceFW/fineweb-2, complementadas con 15.000 frases coloquiales sintéticas para aproximar el registro oral típico de las transcripciones ASR. La información disponible no detalla el número total de tokens de entrenamiento ni si hubo una fase de ajuste con RLHF o DPO (no aplicable en un modelo de clasificación). Una innovación destacable es que los sesgos de logits por clase se ajustaron sobre el conjunto de desarrollo y se integraron directamente en la cabeza de clasificación, de modo que el consumidor del modelo no necesita aplicar correcciones adicionales en inferencia. La versión ONNX en FP32 reproduce el comportamiento del modelo PyTorch.

## Capacidades

- Restauración de puntuación en japonés: inserta comas (、), puntos (。), interrogaciones (？) y exclamaciones (！) en texto sin puntuar.
- Segmentación de fronteras de frase: el punto (。) actúa como delimitador de oraciones, con recall de 0.9364 en el conjunto de test sellado.
- Post-procesado de ASR: diseñado específicamente para limpiar y puntuar transcripciones de sistemas como Whisper.
- Clasificación de tokens a nivel de carácter mediante offset mapping, preservando el texto original sin reescritura.
- Inferencia en CPU eficiente gracias a la versión ONNX (16,3 ms por utterance de media en un Core i7-11700F).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un componente especializado y no un modelo generativo.
- Capacidad multilingüe limitada al japonés.

## Casos de uso

- Post-procesado de transcripciones ASR: integrar el modelo tras Whisper large-v3-turbo para insertar puntuación y fronteras de frase en las transcripciones, mejorando la legibilidad y la calidad del texto final (F1 de 0.8881 frente a 0.6062 de la salida nativa de Whisper).
- Generación de subtítulos para vídeo y audio: aplicar el modelo a las transcripciones antes de exportar a formatos SRT/VTT, donde la segmentación por frases es imprescindible para sincronizar correctamente los subtítulos.
- Actas de reuniones y notas de voz: procesar la salida de sistemas de transcripción de reuniones en japonés para obtener textos con puntuación que sean directamente legibles y archivables.
- Pipelines de subtitulado y doblaje: preparar guiones a partir de audio en japonés con puntuación coherente que facilite la traducción posterior a otros idiomas.
- Indexación y búsqueda de contenido hablado: puntuar transcripciones antes de indexarlas en motores de búsqueda o sistemas RAG, de modo que la segmentación por frases mejore la recuperación y el troceado de documentos.
- Atención al cliente basada en voz: limpiar las transcripciones de llamadas antes de pasarlas a un sistema de análisis de sentimiento o a un LLM, reduciendo la ambigüedad de frases sin delimitadores.
- Despliegue en entornos sin GPU: al disponer de ONNX FP32 y un coste de 16,3 ms por utterance en CPU, encaja en servicios de post-procesado de bajo coste o en dispositivos periféricos.

## Benchmarks y rendimiento

Resultados en el conjunto de test sellado (5.003 muestras no usadas en entrenamiento ni ajuste):

| Metrica | Valor |
|---|---|
| micro-F1 (solo puntuación) | 0.8156 |
| Precision | 0.8154 |
| Recall | 0.8157 |
| MCC | 0.8284 |
| F1 coma (、) | 0.7591 |
| F1 punto (。) | 0.9188 |
| Recall punto (。) | 0.9364 |
| F1 interrogación (？) | 0.7300 |
| F1 exclamación (！) | 0.4884 |
| Recall exclamación (！) | 0.3920 |

Resultados en benchmark ASR real (FLEURS japonés, 650 utterances transcritas con Whisper large-v3-turbo, puntuación eliminada y restaurada por el modelo):

| Sistema | micro-F1 | Precision | Recall |
|---|---|---|---|
| ja-punct-restore-v1 | 0.8881 | 0.8537 | 0.9255 |
| Salida nativa de Whisper | 0.6062 | no disponible | no disponible |

F1 por símbolo en el benchmark ASR real (modelo): coma 0.8268, punto 0.9806. Las referencias de interrogación y exclamación en este benchmark son prácticamente inexistentes (0 y 1 casos respectivamente), por lo que el rendimiento en esos dos símbolos sobre ASR real no está evaluado.

Velocidad: 16,3 ms por utterance de media (ONNX, CPU, Core i7-11700F, 200 utterances de FLEURS ASR real).

## Requisitos de hardware

- VRAM estimada para inferencia: con 132M parámetros, en FP32 ocupa aproximadamente 0,53 GB de pesos; en FP16 unos 0,26 GB. La huella real es de pocos cientos de MB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) es más que suficiente; el modelo está pensado para CPU.
- Cabe en GPU consumer: sí, en todas las GPU modernas, incluso en iGPU.
- Opciones de despliegue: transformers (PyTorch), onnxruntime (versión ONNX FP32 incluida), y potencialmente vLLM o TGI no aplican al ser un modelo de clasificación de tokens; llama.cpp/Ollama no son adecuados para este tipo de tarea.
- Latencia y throughput: 16,3 ms por utterance en CPU (Core i7-11700F) con ONNX, lo que equivale a unos 61 utterances por segundo en un solo hilo de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ja-punct-restore-v1 | 132M | no disponible | Restauración de puntuación JA | Apache 2.0 | Hugging Face + ONNX |
| Whisper large-v3-turbo (puntuación nativa) | ~809M | 30 s audio | ASR con puntuación integrada | MIT (modelo OpenAI) | Hugging Face |
| sbintuitions/modernbert-ja-130m (base) | ~130M | no disponible | Encoder JA genérico | no disponible en la información | Hugging Face |

No se dispone en la información proporcionada de otros modelos especializados de restauración de puntuación japoneses con los que comparar directamente; los datos de la comparativa se limitan a los disponibles. La comparación con Whisper es la más relevante en términos de calidad final de puntuación: el modelo especializado supera a la salida nativa de Whisper en micro-F1 (0.8881 frente a 0.6062) en el benchmark FLEURS.

## Limitaciones y advertencias

- Detección débil de exclamaciones: F1 de 0.4884 y recall de 0.3920 en el test sellado; el modelo tiende a producir pocos signos de exclamación.
- Rendimiento en interrogación y exclamación sobre ASR real no evaluado: el benchmark FLEURS contiene 0 referencias de ？ y 1 de ！, por lo que no hay evidencia de calidad en esos casos reales.
- Sesgo hacia el registro escrito: el entrenamiento se basa principalmente en corpus escritos (fineweb-2) con frases coloquiales sintéticas añadidas; el habla espontánea o muy coloquial puede degradar la precisión.
- No corrige errores ortográficos ni reescribe frases: es exclusivamente un restaurador de puntuación.
- Limitado al japonés: no soporta otros idiomas.
- Sin datos sobre el contexto máximo efectivo: la longitud de contexto no está documentada en la información disponible, lo que puede afectar a textos muy largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del corpus fineweb-2 (ODC-By 1.0) para atribución.
- Riesgo de alucinación bajo: al ser un clasificador de tokens, no genera contenido nuevo; el riesgo se limita a inserciones de puntuación incorrectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-punct-restore-v1
- Página de presentación: https://jpopendata.jp/models/ja-punct-restore-v1/
- Demo en navegador: https://huggingface.co/spaces/japan-opendata/ja-punct-restore-demo
- Catálogo de modelos de Japan Open Data Lab: https://jpopendata.jp/models/
- Perfil del autor: https://huggingface.co/japan-opendata
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
