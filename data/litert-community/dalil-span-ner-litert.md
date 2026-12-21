# litert-community/dalil-span-ner-litert

## Resumen

Dalil Span NER es un modelo de clasificación de tokens (token classification) en formato LiteRT (`.tflite`) que extrae referencias y citas del Corán, el Hadiz y la jurisprudencia islámica (fiqh) a partir de texto no entrecomillado en indonesio, árabe e inglés, incluidas transcripciones ASR de sesiones de estudio (kajian). Lo publica la comunidad `litert-community` a partir de un modelo base de `ridloabelian` (`dalil-span-ner-onnx`) y está pensado para ejecutarse en dispositivo (on-device), en particular en Android.

La tarea es un etiquetado BIO de 11 etiquetas sobre una arquitectura XLM-RoBERTa de 117,5 millones de parámetros (el autor menciona también `intfloat/multilingual-e5-small` como referencia del backbone). El modelo se distribuye en tres variantes cuantizadas con paridad numérica verificada frente a PyTorch FP32 y ONNX INT8, con licencia MIT.

Su relevancia radica en el nicho: identificación automática de citas religiosas sin comillas en texto multilingüe y en transcripciones de voz, un problema poco cubierto por los NER generalistas, y con un formato de despliegue (LiteRT) orientado a móvil y edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder), clasificador BIO de 11 etiquetas |
| Parametros totales | 117,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (secuencia de inferencia verificada, `seq256`) |
| Tipos de cuantizacion | FP32, weight-only INT8, dynamic INT8 |
| Idiomas soportados | indonesio (id), arabe (ar), ingles (en) |
| Licencia | MIT |
| Formato de pesos | `.tflite` (LiteRT); modelo base en ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer XLM-RoBERTa de 117,5 M de parámetros con una cabeza de clasificación de tokens que predice etiquetas BIO (11 etiquetas) para identificar referencias y citas del Corán, el Hadiz y el fiqh. El autor indica como backbone XLM-RoBERTa y menciona `intfloat/multilingual-e5-small`; no se detalla en la información disponible cuál de los dos es el backbone efectivo ni la composición exacta de la cabeza.

El entrenamiento se realizó sobre conjuntos públicos de citas islámicas (`ridloabelian/dalil-citation-bench` y `ridloabelian/fiqh-muashir`), declarados libres de información personal identificable (PII). No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo ajuste por RLHF o DPO (en una tarea de etiquetado de tokens no es lo habitual). La conversión a LiteRT se hizo con `litert-torch` y `ai-edge-quantizer`, con verificación de paridad numérica (similitud coseno) frente a PyTorch FP32 y ONNX INT8.

## Capacidades

- Extracción de entidades con etiquetado BIO de 11 etiquetas: referencias y citas del Corán, referencias y citas del Hadiz, y referencias de fiqh.
- Funciona sobre texto no entrecomillado, es decir, detecta citas sin delimitadores explícitos.
- Procesa transcripciones ASR de sesiones de estudio (kajian), con el ruido típico de la transcripción automática.
- Multilingüe en indonesio, árabe e inglés.
- Diseñado para inferencia on-device en Android mediante LiteRT.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades de visión ni audio; el audio debe transcribirse previamente con un ASR.

## Casos de uso

- Moderación y verificación de citas en foros y redes: el modelo marca las referencias coránicas y de hadiz en publicaciones de usuarios para comprobar que la cita existe y está bien atribuida, gracias a su detección de citas sin comillas.
- Indexación de transcripciones de kajian: al procesar transcripciones ASR, se extraen automáticamente las referencias citadas por el ponente para enlazarlas a la fuente original en una base de datos de estudio.
- Asistente de estudio islámico en Android: integrado en una app móvil, resalta en tiempo real las citas que aparecen en un texto o en una transcripción, aprovechando el formato `.tflite` y la latencia de 147 ms en CPU para secuencias de 256 tokens.
- Construcción de datasets de citas: extracción masiva de pares (texto, referencia) de corpus públicos en indonesio, árabe e inglés para alimentar sistemas de búsqueda o recuperación aumentada.
- Filtrado de contenido en plataformas: detección de referencias religiosas para aplicar políticas de contenido o etiquetado temático sin depender de palabras clave.
- Búsqueda y enlazado en bibliotecas digitales: localizar automáticamente las referencias de fiqh en textos jurídicos islámicos digitalizados para generar enlaces a la fuente.
- Procesamiento en dispositivos sin conectividad: al ser un modelo on-device de 116 MB en INT8, permite la extracción de citas en entornos sin red, como apps de estudio offline.

## Benchmarks y rendimiento

Métricas publicadas por el autor (evaluación upstream):

| Metrica | Valor |
|---|---|
| Unquoted Kajian Exact Micro F1 | 0,9890 |
| Zero-Shot `dalil-citation-bench` Unquoted Relaxed F1 | 0,9959 |
| Hard Negatives False Positive Rate | 0,0000 |

Paridad y latencia de las variantes LiteRT (CPU, secuencia de 256 tokens):

| Variante | Tamano (MB) | Latencia CPU | Coseno vs PyTorch FP32 | Coseno vs ONNX INT8 |
|---|---:|---:|---:|---:|
| FP32 | 448,783 | 172,05 ms | 1,0 | 0,990431 |
| Weight-Only INT8 | 116,718 | 893,65 ms | 0,999979 | 0,990279 |
| Dynamic INT8 | 116,653 | 147,34 ms | 0,999889 | 0,991055 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: unos 449 MB en FP32 y unos 117 MB en INT8 (tamaño de los artefactos `.tflite`).
- GPU recomendadas: no aplica de forma específica; el modelo está orientado a CPU y ejecución on-device. No se proporcionan datos de GPU (A100, H100, RTX 4090).
- Cabe en cualquier GPU de consumo e incluso en móviles Android; en INT8 ocupa unos 117 MB.
- Opciones de despliegue: runtime LiteRT (antes TensorFlow Lite) en Android, Linux, macOS y Windows; el modelo base está en ONNX, por lo que también puede ejecutarse con ONNX Runtime.
- Latencia y throughput: en CPU, 147,34 ms por secuencia de 256 tokens con dynamic INT8, 172,05 ms con FP32 y 893,65 ms con weight-only INT8 (esta última variante es notablemente más lenta en CPU pese a su menor tamaño).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia de categoría, el propio modelo base `ridloabelian/dalil-span-ner-onnx` es la alternativa directa (mismo backbone y tarea, en formato ONNX), pero no se han publicado métricas comparativas detalladas en la información disponible.

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| dalil-span-ner-litert | 117,5 M | 256 tokens | `.tflite` | MIT |
| dalil-span-ner-onnx (base) | no disponible | no disponible | ONNX | no disponible |

## Limitaciones y advertencias

- Ventana de contexto limitada a 256 tokens: los textos o transcripciones más largos deben trocearse, con riesgo de perder referencias que crucen el límite de fragmento.
- Cobertura lingüística restringida a indonesio, árabe e inglés; otros idiomas (incluido el español) no están soportados oficialmente.
- Es un modelo discriminativo de etiquetado de tokens: no genera texto ni responde preguntas, y no debe usarse como asistente conversacional.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos o negativos en la detección de citas; el autor reporta una tasa de falsos positivos de 0,0000 sobre negativos difíciles, una métrica que conviene validar en datos propios.
- La variante weight-only INT8 es mucho más lenta en CPU (893,65 ms) que dynamic INT8 (147,34 ms); para despliegue en CPU conviene elegir dynamic INT8.
- El modelo se entrenó con datos declarados libres de PII, pero no se detalla el proceso de verificación ni la composición exacta del dataset.
- Licencia MIT: permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por la comunidad es todavía escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/dalil-span-ner-litert
- Modelo base (ONNX): https://huggingface.co/ridloabelian/dalil-span-ner-onnx
- LiteRT (documentación de Google): https://developers.google.com/edge/litert
- Repositorio LiteRT en GitHub: https://github.com/google-ai-edge/litert
- LiteRT.org: https://litert.org/
- LiteRT-LM (orquestación de LLM en LiteRT): https://developers.google.com/edge/litert-lm/overview
- Comunidad LiteRT en Hugging Face: https://huggingface.co/litert-community
