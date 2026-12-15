# anan19990108/yolo11s-cls-int8-onnx-tflite-qnn

## Resumen

YOLO11s classification INT8 es un paquete de artefactos de inferencia derivado del checkpoint oficial de clasificación `yolo11s-cls.pt` de Ultralytics, publicado por el usuario anan19990108. El modelo clasifica una recorte RGB de 224 × 224 píxeles en 1.000 clases de ImageNet y se distribuye en tres formatos cuantizados a INT8: ONNX, TFLite y un contexto compilado para el backend HTP de Qualcomm (QAIRT). El objetivo del paquete es facilitar el despliegue en aceleradores Qualcomm bajo Linux AArch64, con comparativas de precisión y latencia frente a referencias en FP32.

Se trata de un modelo de visión pura (image classification) con arquitectura YOLO11s de Ultralytics, cuantizado mediante PTQ por defecto y con transformaciones específicas del grafo del clasificador. El repositorio incluye `config.json` con las etiquetas, el preprocesado y los layouts de tensores, así como ejemplos de ejecución en CPU (ONNX Runtime y LiteRT) y en el HTP nativo de Qualcomm. La licencia es AGPL-3.0, heredada de Ultralytics, lo que condiciona su uso en productos propietarios.

La relevancia actual radica en que ofrece artefactos INT8 listos para producción en SoC Qualcomm con métricas reproducibles: precisión Top-1/Top-5 sobre tres subconjuntos de ImageNetV2 y latencias p95 medidas en placa, con reducciones de entre el 9 % y el 16 % frente a las referencias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11s (clasificación de imágenes, CNN) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada 224 × 224 RGB) |
| Tipos de cuantización | INT8 (pesos y activaciones); sesgos y acumulación INT32 |
| Idiomas soportados | no disponible (modelo de visión, sin texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (6,71 MiB), TFLite (6,70 MiB), QNN context.bin (6,63 MiB) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes basado en la arquitectura YOLO11s de Ultralytics, derivado del checkpoint oficial `yolo11s-cls.pt` (v8.4.0). La red toma un recorte RGB de 224 × 224 y produce puntuaciones sobre 1.000 clases de ImageNet. No se dispone de información sobre el número de tokens, composición del dataset ni si hubo RLHF o DPO; al ser un modelo de visión, estos conceptos no aplican directamente.

La innovación técnica del paquete reside en el proceso de cuantización y despliegue: cuantización PTQ por defecto a INT8, transformaciones específicas del grafo del clasificador (incluida una codificación de atención soportada por el HTP) y la generación de un contexto QNN compilado para el SoC Qualcomm ID 603 con QAIRT 2.47.0. El repositorio incluye una receta determinista de calibración y ejemplos de reconstrucción del grafo para reproducir las mediciones. Los hashes del checkpoint están en `config.json`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con QNN delegate y QNN nativo sobre HTP.
- Ejecución en CPU mediante ONNX Runtime y LiteRT (ejemplo Python que imprime las cinco etiquetas y probabilidades más altas).
- Ejecución nativa en acelerador HTP de Qualcomm en Linux AArch64 (SoC ID 603, QAIRT 2.47.0).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con SoC Qualcomm: el paquete incluye el contexto QNN compilado para el SoC ID 603, lo que permite ejecutar la inferencia directamente en el HTP con latencias p95 inferiores a 1 ms en ONNX QNN EP y TFLite QNN delegate.
- Pipelines de visión en producción con ONNX Runtime: el artefacto `model.onnx` de 6,71 MiB se integra en servicios existentes que ya usan ONNX Runtime con el Execution Provider QNN, sin necesidad de reentrenar ni reconvertir.
- Aplicaciones móviles o embebidas con LiteRT/TFLite: el `model.tflite` de 6,70 MiB se despliega en entornos LiteRT con el delegate QNN, adecuado para apps Android o Linux embebido con aceleración Qualcomm.
- Prototipado y validación en CPU: los ejemplos Python permiten ejecutar la clasificación en CPU y comparar resultados frente a los runtimes acelerados antes de desplegar en hardware.
- Evaluación de cuantización en pipelines de MLOps: el repositorio incluye `evaluation/results.json` con hashes de artefactos y precisión por runtime, útil para validar que la cuantización INT8 se mantiene dentro de un punto porcentual respecto a FP32.
- Sistemas de moderación o filtrado de contenido visual en tiempo real: con latencias p95 de 0,798–0,884 ms (JPEG a top-5) en los runtimes acelerados, el modelo es apto para clasificación de alto throughput en flujos de vídeo o imágenes.
- Reproducción de experimentos de cuantización: la receta determinista de calibración y los ejemplos de reconstrucción del grafo permiten reproducir las mediciones de precisión y latencia publicadas.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos; cada modelo predice las 1.000 clases:

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Native |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 62,50 % / 84,13 % | 62,18 % / 83,51 % | 62,44 % / 83,58 % | 62,18 % / 83,51 % |
| ImageNetV2 Threshold0.7 disjoint subset | 3902 | 71,42 % / 91,11 % | 71,19 % / 90,54 % | 71,40 % / 90,67 % | 71,19 % / 90,54 % |
| ImageNetV2 TopImages final disjoint confirmation | 3869 | 81,05 % / 96,02 % | 80,82 % / 95,63 % | 81,16 % / 95,58 % | 80,82 % / 95,63 % |

Latencia Linux (JPEG a top-5, p95, mediana de cuatro mediciones p95 por brazo, 500 imágenes por ejecución, diez warmups, orden ABBABAAB):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 0,884 ms | 1,049 ms | 15,67 % |
| TFLite QNN delegate | 0,798 ms | 0,881 ms | 9,38 % |
| QNN native | 2,198 ms | 2,503 ms | 12,19 % |

Los tiempos incluyen decodificación JPEG en memoria, recorte, empaquetado, inferencia y ranking; excluyen lecturas de fichero y setup. Las mediciones son del 10 de diciembre de 2026. No son resultados oficiales de validación de ImageNet y el solapamiento con el conjunto de entrenamiento es desconocido. No hay mediciones de potencia, temperatura ni memoria.

## Requisitos de hardware

- VRAM estimada: no disponible; los artefactos pesan entre 6,63 y 6,71 MiB, por lo que la huella de memoria es muy reducida, pero no se publican cifras de VRAM.
- GPU recomendadas: no se especifican GPU de escritorio; el paquete está orientado a SoC Qualcomm con HTP (SoC ID 603) y a ejecución en CPU.
- Cabe en GPU de consumo: no disponible (el paquete no está orientado a GPU de consumo).
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con QNN delegate, QNN nativo sobre HTP en Linux AArch64, y ejecución en CPU con ONNX Runtime y LiteRT.
- Latencia y throughput estimados: p95 de 0,798 ms (TFLite QNN delegate), 0,884 ms (ONNX QNN EP) y 2,198 ms (QNN nativo) para JPEG a top-5 en el hardware probado. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11s classification INT8 (este paquete) | no disponible | no aplica (224 × 224) | Top-1 62,50 % FP32 en ImageNetV2 MatchedFrequency | AGPL-3.0 | Hugging Face |
| YOLO11s classification FP32 (checkpoint oficial Ultralytics) | no disponible | no aplica (224 × 224) | Top-1 62,50 % en el mismo conjunto | AGPL-3.0 | GitHub Ultralytics |
| Alternativas de clasificación de imágenes de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan sesgos del modelo ni del conjunto de evaluación.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación puede producir etiquetas incorrectas con alta confianza en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: el modelo solo procesa recortes RGB de 224 × 224; no maneja texto ni otros idiomas.
- Restricciones de licencia: AGPL-3.0, heredada de Ultralytics; el uso en productos propietarios requiere revisar las condiciones de Ultralytics y las obligaciones de la AGPL.
- Las métricas de precisión no son resultados oficiales de validación de ImageNet y el solapamiento con el conjunto de entrenamiento es desconocido.
- Las mediciones de latencia corresponden a un hardware concreto (SoC Qualcomm ID 603, QAIRT 2.47.0, Linux AArch64) y no son extrapolables a otras plataformas.
- No se publican mediciones de potencia, temperatura ni memoria.
- El contexto QNN compilado está atado a una versión concreta de QAIRT (2.47.0) y al SoC ID 603; otras combinaciones pueden requerir recompilación.
- La comparación de latencia es una comparación auto-reconstruida, no un modelo Qualcomm descargado ni un export ONNX por defecto sin modificaciones.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolo11s-cls-int8-onnx-tflite-qnn
- Descarga ONNX: https://huggingface.co/anan19990108/yolo11s-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/yolo11s-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga QNN context: https://huggingface.co/anan19990108/yolo11s-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint oficial YOLO11s classification: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo11s-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
