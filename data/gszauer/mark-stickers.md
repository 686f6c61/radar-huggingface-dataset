# gszauer/Mark-Stickers

## Resumen

Mark-Stickers es un clasificador de texto de etiqueta unica desarrollado por el usuario gszauer para seleccionar uno de 32 stickers o la clase explicita "none" asociados a las peticiones completadas del asistente Mark. El modelo parte de BERT-Tiny (`google/bert_uncased_L-2-H-128-A-2`) y se ha afinado en Hugging Face para clasificar trazas de conversacion que incluyen razonamiento, llamadas a herramientas y resultados.

Con 4.369.408 parametros totales y un encoder de anchura 128, la arquitectura es un transformer BERT de 2 capas que lee las 33 primeras coordenadas del vector CLS final como logits de clase, sin cabeza de clasificacion adicional. La longitud de secuencia esta limitada a 512 tokens (incluyendo CLS y SEP), con un truncado especifico que conserva hasta 254 WordPieces iniciales y 255 finales. Se distribuye en safetensors y ONNX, con una version int8 para CPU.

Es relevante por su enfoque de despliegue local y ligero: el modelo clasifica peticiones completas de un asistente conversacional con un coste computacional minimo, y la revision de diciembre de 2026 actualiza la seleccion de stickers para peticiones recientes de Mark manteniendo los 33 IDs de etiqueta y el tokenizer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Tiny (transformer encoder de 2 capas, anchura 128), sin cabeza de clasificacion adicional |
| Parametros totales | 4.369.408 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (incluyendo CLS y SEP); truncado especifico: hasta 254 WordPieces iniciales y 255 finales |
| Tipos de cuantizacion | ONNX full precision y ONNX int8 (8 bits, CPU) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (`onnx/model.onnx`, `onnx/model_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es un BERT-Tiny con encoder de anchura 128 y dos capas, derivado de `google/bert_uncased_L-2-H-128-A-2`. A diferencia de un clasificador convencional, no anade cabeza de clasificacion: usa un readout sin parametros que lee las 33 primeras coordenadas del vector CLS final como logits de clase (ID 0 = none, IDs 1-32 = stickers). Todos los pesos del encoder fueron entrenables.

El reentrenamiento reanudo desde un checkpoint previo de stickers. Se incorporaron 14.000 turnos procedentes de un corpus privado de Mark, cada uno de una conversacion distinta, excluyendo IDs de conversacion e inputs ya presentes en el dataset original. Las etiquetas fueron asignadas por GPT-6.2 Sol con las reglas originales. Se realizaron dos ajustes: uno con 10.000 ejemplos nuevos y 12.000 ejemplos originales muestreados aleatoriamente, y otro similar con 2.000 muestras adicionales de rondas recientes de registro y correccion. Cada ajuste se ejecuto durante 4 epocas con AdamW; el primero con LR pico de 0,00005 y el segundo con 0,00003. La validacion combinaba 1.500 turnos nuevos y 8.303 turnos originales, ponderando el score (media de accuracy y macro F1) al 75% para los nuevos y 25% para los originales. Gano la epoca 3 del primer ajuste.

## Capacidades

- Clasificacion de texto de etiqueta unica en 33 clases: 32 stickers y una clase "none".
- Procesamiento de trazas de conversacion completas: razonamiento, llamadas a herramientas, resultados de herramientas y marcadores de asistente.
- Preprocesado determinista incluido (`sticker_text.py`) que replica exactamente el tratamiento de entrenamiento.
- Salida de logits [batch, 33] con softmax disponible (calibracion no medida independientemente).
- Ejecucion local sin dependencia de servicios externos.
- Exportacion ONNX para inferencia en CPU sin la clase Python del modelo.
- Compatibilidad con text-embeddings-inference y endpoints.
- Soporte de tokenizer uncased incluido en el repositorio.
- No soporta vision, audio, tool calling ni generacion de texto (es un clasificador).

## Casos de uso

- Seleccion de stickers en un asistente conversacional: dado un turno completo de Mark con su razonamiento y llamadas a herramientas, el modelo devuelve el ID del sticker apropiado (o none) en una sola pasada, con coste minimo.
- Enrutamiento de respuestas en produccion: integrar el clasificador tras la generacion de la respuesta visible para decidir si se adjunta un sticker y cual, usando la traza completa como entrada.
- Clasificacion de peticiones en pipelines de agentes: al finalizar una cadena multi-paso con llamadas a herramientas, usar el modelo para categorizar el resultado en una de 33 clases operativas.
- Procesado por lotes en CPU: con la exportacion ONNX int8, clasificar grandes volumenes de trazas historicas sin GPU, util para analisis retroactivo de conversaciones.
- Filtrado y moderacion ligera: identificar rapidamente peticiones que no corresponden a ninguna categoria ("none") para descartarlas o derivarlas.
- Evaluacion offline de reglas de etiquetado: comparar las predicciones del modelo con las reglas originales para auditar la calidad del dataset `gszauer/Mark-Sticker-Classifier`.
- Despliegue embebido en entornos con recursos limitados: 4,3 millones de parametros permiten ejecutar el modelo en dispositivos sin GPU, con el tokenizer y el helper de preprocesado incluidos en el repo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona metricas de validacion interna (accuracy y macro F1 ponderados) pero no proporciona valores numericos concretos. La velocidad en dispositivo no fue medida; solo se verifico la carga de los grafos ONNX en ONNX Runtime.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (4,3 M de parametros, repo de 0,1 GB); aun menor con ONNX int8.
- GPU recomendadas: cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) es sobrada; tambien puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer y en CPU sin aceleracion.
- Opciones de despliegue: transformers con `trust_remote_code=True`, ONNX Runtime (full precision o int8), text-embeddings-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponibles (no se benchmarkeo la velocidad en dispositivo).

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia del modelo base, BERT-Tiny (`google/bert_uncased_L-2-H-128-A-2`) es un transformer de 2 capas y 128 de anchura con ~4,4 M de parametros y licencia Apache 2.0; Mark-Stickers lo reutiliza y afina para clasificacion en 33 clases. No se han encontrado comparativas publicadas con otros clasificadores de stickers.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no hay soporte para otros idiomas.
- La calibracion de las probabilidades de salida (softmax) no se ha medido de forma independiente.
- El truncado a 512 tokens puede perder informacion en trazas muy largas, aunque se conservan inicio y final.
- Requiere un preprocesado estricto (`sticker_text.py`): usar el tokenizer y el recorte correctos es imprescindible para reproducir el comportamiento de entrenamiento.
- El corpus de entrenamiento es privado y las etiquetas fueron generadas por GPT-6.2 Sol, lo que puede introducir sesgos del etiquetador.
- Las peticiones programadas solo de harness fueron excluidas del entrenamiento; el modelo puede comportarse de forma no esperada con ese tipo de entradas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion.
- Al ser un clasificador de 33 clases, no genera texto ni razona; su uso en produccion debe limitarse a la tarea de seleccion de sticker.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gszauer/Mark-Stickers
- Dataset: https://huggingface.co/datasets/gszauer/Mark-Sticker-Classifier
- Modelo base: https://huggingface.co/google/bert_uncased_L-2-H-128-A-2
- Checkpoint previo: https://huggingface.co/gszauer/Mark-Stickers/tree/f9196eea0d03c84708b90feb70c598193e3f30bd
