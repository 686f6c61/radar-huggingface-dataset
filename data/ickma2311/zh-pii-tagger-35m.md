# ickma2311/zh-pii-tagger-35m

## Resumen

zh-pii-tagger-35m es un modelo de etiquetado de tokens (token classification) de 35,4 millones de parámetros especializado en la detección de datos personales (PII) en texto chino y en texto mixto chino-inglés. Lo desarrolla ickma2311 (Chao Lab) como un fine-tune del modelo base cjhwong/seatbelt-pii-tagger, del que hereda arquitectura, tokenizador y el mismo esquema de 18 tipos de entidad con 73 etiquetas en formato BIOES. Su propósito es actuar como filtro local, por petición, antes de que el texto abandone la máquina del usuario.

El modelo aborda un problema concreto del modelo base: la baja cobertura de nombres de persona en chino. Mediante la incorporación de contextos reales en chino procedentes de FineWeb-2 con nombres y direcciones sintéticos insertados, más una técnica de self-distillation replay para mitigar el olvido de las demás categorías y del comportamiento en inglés, consigue elevar el recall de personas entre 2 y 10 puntos en conjuntos de test no vistos durante el desarrollo.

Es relevante ahora porque ofrece una alternativa ligera (0,4 GB de repositorio) y desplegable en CPU para la desidentificación previa de texto en pipelines locales, un caso de uso creciente ante la presión regulatoria sobre tratamiento de datos personales. No obstante, el propio autor advierte que no es una herramienta de anonimización legal ni una mejora uniforme sobre el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) para token classification |
| Parámetros totales | 35.449.033 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncation max_length en el ejemplo de uso) |
| Tipos de cuantización | int8 (grafo ONNX fusionado); safetensors en precisión original |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (int8) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de cjhwong/seatbelt-pii-tagger, un encoder tipo BERT de 35M de parámetros para etiquetado de tokens. Mantiene el mismo tokenizador y el mismo esquema de anotación: 18 tipos de entidad y 73 etiquetas en formato BIOES. La cabeza de clasificación emite una etiqueta por token, y la decodificación requiere un post-procesado que una los fragmentos BIOES y elimine puntuación inicial y final de cada span.

El entrenamiento incorpora contextos reales en chino de FineWeb-2 con nombres y direcciones privadas sintéticas insertadas, junto con los datasets ai4privacy/pii-masking-openpii-1.5m, Wismut/nym-pii-multilingual-data y nvidia/Nemotron-PII. Se aplica self-distillation replay para reducir el olvido catastrófico de las demás categorías del modelo base y de su comportamiento en inglés. El autor no detalla el número total de tokens de entrenamiento ni si hubo RLHF o DPO, por lo que esos datos no están disponibles. Incluye un filtro opcional (cue_filter.py), desactivado por defecto, que descarta predicciones de dirección consistentes en un número aislado sin palabra de dirección cercana.

## Capacidades

- Detección de entidades PII en chino y texto mixto chino-inglés: personas, direcciones, teléfonos, correos electrónicos y el resto de los 18 tipos del esquema heredado.
- Etiquetado a nivel de token con decodificación BIOES; requiere post-procesado para unir spans y limpiar puntuación.
- Mejora específica en recall de nombres de persona en chino (entre +2 y +10 puntos en conjuntos no vistos).
- Comportamiento en inglés evaluado únicamente para persona, correo y teléfono.
- Filtro opcional de direcciones numéricas (cue_filter.py) para reducir falsos positivos.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es exclusivamente un etiquetador de tokens.
- Despliegue en CPU mediante ONNX int8; también disponible en safetensors para transformers.

## Casos de uso

- Filtro local previo al envío de texto a APIs externas: el modelo etiqueta el texto en la máquina del usuario y permite redactar o bloquear PII antes de que salga del entorno, gracias a su tamaño reducido y su ejecución en CPU.
- Desidentificación en pipelines de atención al cliente: procesar mensajes multi-turno (hasta 512 tokens por fragmento) para detectar nombres, teléfonos y direcciones antes de almacenarlos en logs.
- Preprocesado de datasets para entrenamiento: marcar y enmascarar PII en corpus chinos extraídos de la web antes de reutilizarlos en fine-tunes.
- Cumplimiento en aplicaciones de chat internas: integrar el tagger como paso de sanitización en herramientas corporativas que manejan texto de empleados en chino.
- Análisis de documentos con texto mixto chino-inglés: detectar correos y teléfonos en comunicaciones bilingües donde el modelo base tenía menor cobertura de nombres chinos.
- Evaluación comparativa de modelos PII: servir como referencia ligera en experimentos que midan recall de personas en chino frente a alternativas mayores, usando el repositorio de evaluación del autor.
- Despliegue en dispositivos con recursos limitados: el grafo ONNX int8 permite ejecución en portátiles sin GPU, adecuado para herramientas de escritorio de privacidad.

## Benchmarks y rendimiento

Los resultados publicados por el autor se expresan como deltas frente al modelo base, no como valores absolutos:

| Conjunto de evaluación | Métrica | Delta frente al base |
|---|---|---|
| Test sets generados nuevos (2) | Person F1 | +0,6 a +2,1 |
| MSRA NER train (no usado en desarrollo) | Person F1 | +4,2 a +6,7 |
| MSRA NER test (usado en desarrollo) | Person F1 | +3,3 a +5,7 |
| Weibo y CLUENER | Person F1 | no significativo (intervalos incluyen 0) |
| PII Bench ZH person (decoder del base) | Person | −0,4 a −0,65 (−1,0 con int8 en CPU x86) |
| Direcciones sintéticas completas | Address | el modelo base es ligeramente mejor |

No se han publicado valores absolutos de MMLU, HumanEval, GSM8K ni métricas equivalentes, ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp32 para los 35M de parámetros; alrededor de 150-200 MB en int8 ONNX.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060 o superior) sobra para lotes grandes.
- Cabe en cualquier GPU consumer e incluso en CPU; el autor probó el ONNX int8 en una CPU de Mac y en CPU x86.
- Opciones de despliegue: transformers (safetensors), ONNX Runtime (int8), integración con el hook agent-seatbelt del modelo base.
- Latencia y throughput: no disponibles de forma numérica; el autor documenta ejecución local fluida en CPU en el vídeo de demostración.
- Advertencia: si se sustituyen archivos en un directorio que aún contiene el model.mlpackage del modelo base, hay que eliminarlo o el hook seguirá ejecutando el modelo base en silencio; esta versión no incluye paquete Core ML.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| zh-pii-tagger-35m | 35,4M | 512 | zh, en | apache-2.0 | Fine-tune especializado en PII chino; mejora recall de personas |
| cjhwong/seatbelt-pii-tagger (base) | ~35M | 512 | zh, en | no disponible | Modelo base; mejor en direcciones sintéticas completas |
| Modelos PII multilingües de mayor tamaño (p. ej. basados en encoders de 100M+) | no disponible | no disponible | varios | variable | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- No es una herramienta de anonimización legal; el autor lo indica explícitamente.
- No es una mejora uniforme: en PII Bench ZH person rinde ligeramente por debajo del modelo base (−0,4 a −1,0 puntos).
- En direcciones no hay mejora consistente; detecta algo mejor direcciones sin calle ni ciudad, pero genera más falsos positivos en mensajes sin dirección.
- El filtro cue_filter.py reduce falsos positivos de direcciones pero elimina aproximadamente 33 puntos de recall en direcciones escritas solo con dígitos (por ejemplo, "我住502").
- El inglés solo se evaluó para persona, correo y teléfono; el resto de categorías en inglés no están validadas.
- Contexto limitado a 512 tokens; textos más largos requieren fragmentación.
- Riesgo de alucinación de spans: puede predecir entidades en mensajes que no las contienen, especialmente direcciones.
- Sin soporte de Core ML en esta versión; el hook de agent-seatbelt puede seguir usando el modelo base si no se elimina el paquete previo.
- Solo 57 descargas y 0 likes en el momento de la consulta; comunidad y validación externa muy limitadas.
- Sesgos específicos no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ickma2311/zh-pii-tagger-35m
- Modelo base: https://huggingface.co/cjhwong/seatbelt-pii-tagger
- Repositorio de evaluación: https://github.com/ickma2311/zh-pii-tagger-eval
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset ai4privacy/pii-masking-openpii-1.5m: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Dataset Wismut/nym-pii-multilingual-data: https://huggingface.co/datasets/Wismut/nym-pii-multilingual-data
- Dataset nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Demo (vídeo): https://huggingface.co/ickma2311/zh-pii-tagger-35m/resolve/main/demo/zh-pii-tagger-demo.mp4
