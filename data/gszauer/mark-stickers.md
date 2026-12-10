# gszauer/Mark-Stickers

## Resumen

Mark-Stickers es un clasificador de texto de etiqueta unica desarrollado por gszauer que asigna una de 32 pegatinas (stickers) mas una clase explicita "none" a cada peticion completada de un usuario. El modelo parte de BERT-Tiny (google/bert_uncased_L-2_H-128_A-2) y se ha afinado para leer las primeras 33 coordenadas del vector CLS final como logits de clase, sin anadir una cabeza de clasificacion adicional. Con 4.369.408 parametros totales, es un modelo extremadamente ligero pensado para ejecucion local.

El modelo resuelve un problema muy concreto: dada una traza de conversacion de un asistente llamado Mark (incluyendo razonamiento, llamadas a herramientas y resultados), predecir que sticker representa mejor la accion completada. No es un modelo generativo ni de proposito general, sino un componente especializado dentro de un pipeline mayor. Su relevancia radica en su eficiencia: con una ventana de 512 tokens y un encoder de solo 128 dimensiones, puede desplegarse en CPU o en dispositivos con recursos muy limitados.

La licencia Apache 2.0 y la disponibilidad de pesos en safetensors y ONNX (incluida una version INT8) lo hacen directamente integrable en produccion. El modelo solo soporta ingles y su rendimiento debe interpretarse como acuerdo con un profesor automatico (GPT-6.2 Sol) sobre un corpus nativo concreto, no como precision en transcripciones arbitrarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Tiny (transformer encoder, 2 capas, hidden 128) |
| Parametros totales | 4.369.408 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (incluyendo CLS y SEP) |
| Tipos de cuantizacion | FP32 (safetensors/ONNX) e INT8 (ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx, model_int8.onnx) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder BERT-Tiny con 2 capas y dimension oculta de 128. La innovacion arquitectonica principal es la ausencia de cabeza de clasificacion: se leen directamente las primeras 33 coordenadas del vector CLS final como logits de las 33 clases (0 = none, 1-32 = stickers). Todos los pesos del encoder fueron entrenables. El archivo de modelado personalizado implementa esta lectura sin parametros adicionales, y los grafos ONNX funcionan sin la clase Python.

El entrenamiento se realizo sobre el dataset gszauer/Mark-Sticker-Classifier (revision 68ddf3185ff3323aa0590e6c03638ed47d2146c3), con etiquetas fuente generadas por GPT-6.2 Sol. Los splits contienen 149.462 turnos de entrenamiento, 8.303 de validacion y 8.303 de test, manteniendo conversaciones y entradas tokenizadas compartidas juntas para evitar fugas. La validacion selecciono la epoca 5. El preprocesado (implementado en sticker_text.py) toma el texto entre el primer marcador de asistente y el marcador de eco, conserva hasta 254 WordPieces iniciales y 255 finales ajustados a limites de palabra, con un [SEP] interno. Se uso el tokenizador uncased incluido.

## Capacidades

- Clasificacion de texto de etiqueta unica en 33 clases (32 stickers mas "none").
- Procesamiento de trazas de conversacion que incluyen razonamiento, llamadas a herramientas y resultados de herramientas.
- Manejo de secuencias largas mediante truncamiento asimetrico (254 tokens iniciales + 255 finales).
- Inferencia en CPU mediante ONNX Runtime, incluida una version INT8.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Asistente personal local: clasificar cada peticion completada de un asistente para mostrar el sticker adecuado en la interfaz, aprovechando su bajo coste computacional y ejecucion en CPU.
- Etiquetado automatico de interacciones: procesar transcripciones de un asistente para categorizar acciones (notas, calendario, archivos) en paneles de analitica o registros de actividad.
- Enrutamiento ligero de flujos: usar la clase predicha para decidir que vista o componente mostrar tras una accion (por ejemplo, "calendar" frente a "notes"), con latencia minima al ser un modelo de 4,3 M de parametros.
- Despliegue en dispositivos de borde: integrar la version ONNX INT8 en navegador o movil para clasificar localmente sin enviar trazas a un servidor, aunque el autor no ha medido rendimiento en esos entornos.
- Filtrado de ruido en pipelines: identificar la clase "none" para descartar peticiones que no merecen un sticker, reduciendo llamadas a componentes posteriores.
- Prototipado rapido de interfaces conversacionales: validar el diseno de un sistema de feedback visual basado en stickers antes de invertir en un modelo mayor.
- Investigacion sobre clasificacion de trazas: servir como baseline ligero para experimentos de clasificacion de conversaciones con herramientas, gracias a su licencia permisiva y su reducido tamano.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test retenido (acuerdo con el profesor GPT-6.2 Sol en el corpus nativo de Mark):

| Metrica de test | Checkpoint float | ONNX INT8 |
|---|---:|---:|
| Accuracy | 94,70% | 94,59% |
| Macro F1 (clases soportadas) | 92,97% | 92,83% |

F1 por clase (checkpoint float), seleccion de las clases con mas soporte y mas debiles:

| ID | Sticker | Soporte test | F1 float |
|---:|---|---:|---:|
| 0 | none | 207 | 0,742 |
| 17 | found it | 1405 | 0,960 |
| 19 | fixed it | 918 | 0,954 |
| 21 | removed | 695 | 0,986 |
| 23 | files | 174 | 0,751 |
| 24 | tidied | 275 | 0,998 |
| 25 | added up | 563 | 0,979 |
| 26 | counting days | 396 | 0,959 |

Las clases con menor F1 son "none" (0,742) y "files" (0,751). No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (4,3 M de parametros) y aproximadamente 4-5 MB en INT8.
- GPU recomendadas: cualquier GPU moderna; el modelo cabe holgadamente en RTX 4090, A100, H100 y en GPUs de gama baja.
- Cabe en cualquier GPU de consumo e incluso en CPU; no requiere acelerador dedicado.
- Opciones de despliegue: transformers (con trust_remote_code), ONNX Runtime (model.onnx o model_int8.onnx), text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: no disponibles; el autor no ha medido rendimiento en navegador ni en movil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Mark-Stickers | 4,37 M | 512 | Clasificacion 33 clases | Apache 2.0 | HF (safetensors, ONNX) |
| BERT-Tiny (base) | ~4,4 M | 512 | Encoder generico | Apache 2.0 | HF |
| DistilBERT | ~66 M | 512 | Clasificacion/generico | Apache 2.0 | HF |

No se dispone de datos de rendimiento de modelos comparables en la misma tarea especifica de clasificacion de stickers, por lo que la comparativa se limita a tamano, contexto y licencia.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha evaluado en otros idiomas.
- El rendimiento reportado mide acuerdo con un profesor automatico (GPT-6.2 Sol) sobre un corpus nativo concreto, no preferencia humana ni precision en transcripciones no relacionadas.
- La calibracion de las puntuaciones softmax no se ha medido de forma independiente.
- Las clases "none" y "files" presentan F1 notablemente inferior (0,742 y 0,751), lo que puede generar confusiones en produccion.
- Requiere un preprocesado especifico (sticker_text.py) y un formato de entrada concreto; usarlo con otro formato degradara los resultados.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas en entradas fuera de distribucion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de un ecosistema y formato de asistente concretos (Mark).
- El modelo se creo en diciembre de 2026 y no tiene descargas ni likes, por lo que carece de validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gszauer/Mark-Stickers
- Dataset de stickers: https://huggingface.co/datasets/gszauer/Mark-Sticker-Classifier
- Modelo base: https://huggingface.co/google/bert_uncased_L-2_H-128_A-2
- Registro de entrenamiento y evaluacion: evaluation.json (en el repositorio del modelo)
