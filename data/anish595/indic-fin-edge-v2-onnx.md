# anish595/indic-fin-edge-v2-onnx

## Resumen

`anish595/indic-fin-edge-v2-onnx` es un encoder compacto en formato ONNX cuantizado a INT8, diseñado por el usuario anish595 para la extracción de entidades financieras (NER con etiquetado BIO) y clasificación dual-head sobre notificaciones financieras y registros de voz en inglés indio y hinglish romanizado. El modelo parte del backbone `microsoft/MiniLM-L12-H384-uncased` y se distribuye como un artefacto de 32 MB en opset 17 con cuantización `QUInt8`, pensado para inferencia en CPU y despliegue en dispositivos móviles o entornos de borde.

El modelo está orientado al proyecto ExpenseFlow y resuelve el problema de procesar texto financiero ruidoso (notificaciones bancarias, registros de voz transcritos) con latencias bajas en CPU (P50 de 57,03 ms y P95 de 60,68 ms). Es relevante porque combina un tamaño inferior a 45 MB con dos cabeceras de salida (clasificación y NER) en un único encoder, lo que permite ejecutar extracción de importes, comercios y detección de spam sin GPU.

La información pública disponible es escasa: el repositorio tiene 0 descargas y 0 likes, no se declara licencia ni pipeline, y el tamaño del repo figura como 0.0 GB pese a que la model card indica 32 MB para el artefacto INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM-L12-H384-uncased) con doble cabecera (clasificación + NER BIO) |
| Parametros totales | No disponible (backbone MiniLM-L12-H384, ~33 M parámetros en precisión completa; el artefacto INT8 ocupa 32 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el backbone MiniLM-L12 soporta hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | INT8 (`QUInt8`), opset 17 de ONNX |
| Idiomas soportados | Inglés (`en`) e hindi (`hi`), con hinglish romanizado en los datos de evaluación |
| Licencia | No disponible |
| Formato de pesos | ONNX (INT8, `QUInt8`) |

## Arquitectura y entrenamiento

El modelo se construye sobre `microsoft/MiniLM-L12-H384-uncased`, un encoder transformer de 12 capas y dimensión oculta 384, destilado por Microsoft. Sobre este backbone se añaden dos cabeceras: una de clasificación (probablemente para detección de notificaciones legítimas frente a spam, dado el FPR reportado) y otra de reconocimiento de entidades con esquema BIO para importes y comercios. El artefacto exportado a ONNX en opset 17 con cuantización `QUInt8` reduce el tamaño a 32 MB.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO o ajuste supervisado. Tampoco se especifican técnicas de decodificación especulativa ni atención lineal. La evaluación se realizó sobre `eval_hard.jsonl` (n=1.000) con métricas OOD, lo que sugiere un conjunto de evaluación separado del de entrenamiento, pero no se describe su construcción.

## Capacidades

- Clasificación binaria o multiclase de notificaciones financieras (detección de spam con FPR de 0,0079).
- Reconocimiento de entidades nombradas (NER) con etiquetado BIO para comercios (Merchant Entity F1 de 0,6814) e importes (Amount Exact Match de 0,8032).
- Procesamiento de texto financiero en inglés indio y hinglish romanizado.
- Procesamiento de registros de voz transcritos (Voice Macro-F1 de 0,4476).
- Inferencia en CPU con latencias de decenas de milisegundos.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se declara capacidad de visión, audio directo ni generación de texto libre (es un encoder, no un modelo generativo).

## Casos de uso

- Clasificación de notificaciones bancarias en el móvil: el modelo puede etiquetar en el dispositivo si una notificación es financiera legítima o spam, con un FPR bajo (0,0079) que reduce falsos positivos en la bandeja del usuario.
- Extracción de importes en apps de finanzas personales: el NER BIO con Amount Exact Match de 0,8032 permite poblar automáticamente el campo de cantidad en ExpenseFlow sin intervención del usuario.
- Identificación de comercios en transacciones: el Merchant Entity F1 de 0,6814 permite normalizar el nombre del comercio a partir de texto ruidoso de notificaciones o transcripciones de voz.
- Procesamiento de registros de voz para gastos: con Voice Macro-F1 de 0,4476, el modelo puede extraer entidades de transcripciones de voz en hinglish romanizado, útil en asistentes de gastos por voz.
- Despliegue en dispositivos de borde sin GPU: al ocupar 32 MB en INT8 y ejecutarse en CPU con P50 de 57 ms, es viable en móviles y entornos con recursos limitados.
- Filtrado previo en pipelines de datos financieros: puede actuar como primera etapa para descartar notificaciones no relevantes antes de enviar el texto a un modelo mayor, reduciendo coste computacional.
- Anonimización o etiquetado de datasets financieros: el NER permite marcar importes y comercios en corpus de notificaciones para construir conjuntos de entrenamiento o auditoría.

## Benchmarks y rendimiento

Resultados OOD reportados en la model card sobre `eval_hard.jsonl` (n=1.000):

| Metrica | Valor |
|---|---|
| Notification Macro-F1 | 0,5450 |
| Spam FPR | 0,0079 |
| Voice Macro-F1 | 0,4476 |
| Amount Exact Match | 0,8032 |
| Merchant Entity F1 | 0,6814 |
| Latencia CPU P50 | 57,03 ms |
| Latencia CPU P95 | 60,68 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el artefacto INT8 ocupa 32 MB, por lo que en GPU requeriría menos de 100 MB de memoria.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU y despliegue en borde, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (RTX 4090, RTX 3060, etc.), aunque su diseño apunta a CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto); no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un encoder ONNX de este tipo.
- Latencia y throughput estimados: P50 de 57,03 ms y P95 de 60,68 ms en CPU según la model card; no se especifica el hardware exacto de medida ni el throughput.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: la model card no incluye comparaciones con otros modelos y no se declara licencia ni pipeline. Como referencia estructural, el backbone `microsoft/MiniLM-L12-H384-uncased` es un encoder de ~33 M parámetros con contexto de hasta 512 tokens, comparable en tamaño a otros encoders compactos como DistilBERT o MiniLM-L6, pero no hay métricas publicadas de este modelo frente a ellos en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| anish595/indic-fin-edge-v2-onnx | ~33 M (backbone) | No disponible | No disponible | ONNX INT8 | Doble cabecera, NER BIO, 32 MB |
| microsoft/MiniLM-L12-H384-uncased | ~33 M | 512 tokens | MIT (según el modelo original) | PyTorch/safetensors | Backbone base, sin cabeceras financieras |
| Alternativas de NER financiero | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables en la información disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; es un riesgo relevante para producción.
- Métricas moderadas: Notification Macro-F1 de 0,5450 y Voice Macro-F1 de 0,4476 indican rendimiento limitado en evaluación OOD, especialmente en voz.
- Merchant Entity F1 de 0,6814 implica errores frecuentes en la identificación de comercios.
- Riesgo de alucinación no aplica en sentido generativo (es un encoder), pero sí de clasificación errónea y extracción incorrecta de entidades.
- Cobertura lingüística restringida a inglés e hindi/hinglish romanizado; no se declara soporte de otros idiomas.
- Longitud de contexto no confirmada en la model card; se asume la del backbone (512 tokens), pero no está verificado.
- Repositorio sin descargas ni likes y con tamaño reportado de 0.0 GB, lo que sugiere un artefacto poco validado por la comunidad.
- No se especifica el hardware exacto de las mediciones de latencia, por lo que los tiempos P50/P95 pueden no ser reproducibles.
- No se declara pipeline en Hugging Face, lo que dificulta la integración automática con `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/anish595/indic-fin-edge-v2-onnx
- Backbone base: https://huggingface.co/microsoft/MiniLM-L12-H384-uncased
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
