# anan19990108/yolov8l-cls-int8-onnx-tflite-qnn

## Resumen

`anan19990108/yolov8l-cls-int8-onnx-tflite-qnn` es un paquete de artefactos de inferencia para el modelo de clasificación de imágenes YOLOv8l en su variante `cls`, derivado del checkpoint oficial de Ultralytics. El modelo original predice las 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224 píxeles. Este repositorio no publica pesos en FP32 ni safetensors, sino tres artefactos cuantizados a INT8: un `model.onnx` (36,16 MiB), un `model.tflite` (36,20 MiB) y un contexto compilado `context.bin` (36,03 MiB) para el backend HTP de Qualcomm en Linux AArch64.

El interés del paquete es de despliegue en el borde: ofrece los mismos pesos INT8 empaquetados para ONNX Runtime con el Execution Provider QNN, para LiteRT/TFLite con el delegado QNN y para el runtime nativo QNN sobre el SoC Qualcomm ID 603 con QAIRT 2.47.0. El autor documenta una pérdida de precisión inferior a un punto porcentual frente a FP32 en las tres distribuciones de ImageNetV2 evaluadas, y latencias p95 de entre 1,562 ms y 3,368 ms por imagen en la placa Linux de referencia.

Es relevante ahora porque cubre un nicho poco habitual: clasificación de imágenes cuantizada a INT8 con artefactos listos para aceleradores NPU de Qualcomm, con receta de calibración determinista y transformaciones de grafo publicadas para reconstruir los binarios. El repo ocupa 0,1 GB y tiene 39 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOv8l en configuración de clasificación (`cls`), red convolucional de Ultralytics; topología exacta de capas no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 224 × 224 RGB) |
| Tipos de cuantización | INT8 (PTQ, calibración determinista documentada en `examples/rebuild`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`), TFLite (`tflite/model.tflite`), contexto QNN compilado (`qnn/linux-aarch64-htp/context.bin`) |
| Número de clases | 1.000 (ImageNet) |
| Tamaño de entrada | 224 × 224, RGB |
| Tamaño de los artefactos | 36,16 MiB (ONNX), 36,20 MiB (TFLite), 36,03 MiB (context.bin) |
| Runtime probado | ONNX Runtime QNN EP, LiteRT/TFLite QNN delegate, QNN nativo |
| Plataforma objetivo | Linux AArch64, Qualcomm SoC ID 603, QAIRT 2.47.0 |
| Python recomendado | 3.12 |

## Arquitectura y entrenamiento

El modelo base es el checkpoint oficial de clasificación `yolov8l-cls.pt` de Ultralytics (release v8.4.0), una red convolucional de la familia YOLOv8 adaptada a clasificación de imagen única en lugar de detección. El repositorio no detalla el número de capas, los canales por etapa ni el esquema de entrenamiento del checkpoint original; esa información debe consultarse en la documentación de Ultralytics. Tampoco se documenta el número de tokens o imágenes de entrenamiento, la composición del dataset ni si hubo ajuste fino posterior.

La aportación técnica de este paquete es la cadena de cuantización y compilación. El autor publica transformaciones de grafo y una receta de calibración determinista en `examples/rebuild/README.md`, junto con los hashes del checkpoint en `config.json`. Los tres artefactos INT8 se generan a partir del mismo checkpoint y se validan contra FP32 sobre recortes RGB idénticos. El `config.json` define etiquetas, preprocesado, layouts de tensores y codificaciones de probabilidad. No se documenta decodificación especulativa, atención lineal ni otras innovaciones de inferencia más allá del empaquetado para NPU.

## Capacidades

- Clasificación de imagen única en 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224.
- Predicción de las 1.000 clases en los tres runtimes INT8 (ONNX, TFLite y nativo QNN), según la tabla de precisión del autor.
- Ejecución en CPU mediante los ejemplos en Python (`examples/classify.py`) y en NPU HTP mediante el ejemplo nativo (`examples/run-native.sh`).
- Salida de las cinco etiquetas con mayor puntuación y sus probabilidades en el ejemplo de Python.
- Exportación de la entrada nativa en bruto (`--write-native-input rgb.raw`) y lectura de puntuaciones nativas (`--read-native-scores`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión, no un modelo generativo.
- No se documentan capacidades de detección, segmentación ni visión-lenguaje; el paquete es exclusivamente de clasificación.

## Casos de uso

- Clasificación en el borde sobre SoC Qualcomm: el `context.bin` compilado para HTP permite ejecutar la inferencia en la NPU del SoC ID 603 con QAIRT 2.47.0, liberando la CPU para el preprocesado y el ranking. Es adecuado porque el autor reporta 3,368 ms p95 por imagen en el runtime nativo.
- Filtrado previo en pipelines de cámara: con entradas de 224 × 224 y latencias p95 de 1,562 ms (TFLite QNN delegate) a 2,061 ms (ONNX QNN EP), el modelo sirve para descartar o etiquetar fotogramas antes de etapas más costosas.
- Servicio de clasificación de imágenes en Linux AArch64: el paquete incluye ejemplos de Python para CPU y para el backend QNN, de modo que se puede levantar un endpoint de clasificación top-5 sin reentrenar ni recalibrar.
- Validación de cuantización en CI: al publicar transformaciones de grafo, receta de calibración determinista y hashes en `config.json`, el repositorio permite reproducir los binarios INT8 y comparar su precisión frente a FP32 en un pipeline de integración continua.
- Prototipado de aplicaciones móviles con LiteRT: el `model.tflite` de 36,20 MiB se integra con el delegado QNN en Linux y sirve como base para medir el impacto de INT8 antes de portar a otros targets.
- Auditoría de precisión en dominios desplazados: las tablas de ImageNetV2 (MatchedFrequency, Threshold0.7 y TopImages) permiten estimar la caída esperada de top-1 y top-5 al pasar de FP32 a INT8 antes de desplegar en producción.
- Benchmarking de runtimes NPU: el autor documenta un protocolo ABBABAAB con diez calentamientos y 500 imágenes por ejecución, reutilizable para comparar ONNX QNN EP, TFLite QNN delegate y QNN nativo en la misma placa.

## Benchmarks y rendimiento

Precisión top-1 / top-5 sobre recortes RGB idénticos, según la model card (medido el 2026-12-10):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10.000 | 66,70% / 86,99% | 66,51% / 86,07% | 66,51% / 86,17% | 66,51% / 86,07% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3.902 | 74,94% / 93,31% | 74,91% / 92,52% | 74,88% / 92,57% | 74,91% / 92,52% |
| ImageNetV2 TopImages (confirmación disjunta final) | 3.869 | 83,51% / 97,08% | 83,46% / 96,59% | 83,48% / 96,67% | 83,46% / 96,59% |

Latencia Linux, JPEG a top-5, p95 (mediana de cuatro mediciones p95 por brazo; orden ABBABAAB, diez calentamientos y 500 imágenes por ejecución; incluye decodificación JPEG en memoria, redimensionado/recorte, empaquetado, inferencia HTP y ranking; excluye lecturas de fichero e inicialización):

| Runtime | p95 JPEG a top-5 | p95 de referencia | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 2,061 ms | 2,225 ms | 7,36% |
| TFLite QNN delegate | 1,562 ms | 1,669 ms | 6,41% |
| QNN nativo | 3,368 ms | 3,745 ms | 10,07% |

El autor advierte de que estas mediciones no sustituyen al benchmark oficial de validación de ImageNet, que el solapamiento con el conjunto de entrenamiento es desconocido y que el consumo de potencia, el comportamiento térmico y el uso de memoria no se han medido. Los detalles de evaluación, las auditorías de precisión y las sumas de verificación de los artefactos están en `evaluation/results.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los artefactos ocupan entre 36,03 MiB y 36,20 MiB en disco; no se publica el pico de memoria en ejecución.
- GPU recomendadas: no aplica. El paquete está orientado a NPU HTP de Qualcomm (SoC ID 603) y a CPU; no se documenta soporte para GPU NVIDIA o AMD.
- Cabe en hardware de consumo: no disponible como dato explícito. El tamaño de los artefactos (≈36 MiB) es compatible con dispositivos de borde, pero el autor solo valida Linux AArch64 con SoC Qualcomm ID 603 y QAIRT 2.47.0.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, runtime nativo QNN (`examples/run-native.sh`), y ejecución en CPU mediante `examples/classify.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de visión.
- Latencia y throughput: p95 de 2,061 ms (ONNX QNN EP), 1,562 ms (TFLite QNN delegate) y 3,368 ms (QNN nativo) por imagen JPEG a top-5 en la placa Linux de referencia. El throughput no se publica de forma explícita.
- Requisitos de software: Python 3.12, `huggingface_hub` actualizado, `requirements.txt` del paquete, QAIRT 2.47.0 para el contexto nativo.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Contexto | Precisión documentada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este paquete (YOLOv8l cls INT8) | no disponible | 224 × 224 RGB | no aplica | 66,51% / 86,07% top-1/top-5 en ImageNetV2 MatchedFrequency (ONNX) | AGPL-3.0 | ONNX, TFLite y contexto QNN en Hugging Face |
| Checkpoint oficial YOLOv8l-cls (FP32) | no disponible | 224 × 224 RGB | no aplica | 66,70% / 86,99% en la misma evaluación (referencia del autor) | AGPL-3.0 | Release de Ultralytics v8.4.0 |
| Otros clasificadores ImageNet cuantizados a INT8 | no disponible | variable | no aplica | no disponible | variable | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (por ejemplo, otras variantes de YOLOv8 cls, ResNet o ViT cuantizados) en parámetros, contexto o rendimiento. La única comparación documentada es interna: FP32 frente a los tres runtimes INT8 del propio paquete.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y sobre el uso en red; para uso comercial conviene revisar la licencia de Ultralytics y el texto completo en `LICENSE`.
- El modelo está derivado del checkpoint oficial de Ultralytics y las modificaciones específicas del clasificador quedan sujetas a AGPL-3.0; los términos de Ultralytics pueden añadir restricciones.
- Riesgo de sesgo y alucinación: no se documenta ningún análisis de sesgos. Al ser un clasificador de 1.000 clases de ImageNet, hereda los sesgos de etiquetado y de dominio de ese conjunto.
- Dominio limitado: solo clasifica recortes RGB de 224 × 224 en las 1.000 clases de ImageNet; no detecta, segmenta ni localiza objetos, y no genera texto.
- Precisión: la evaluación se hizo sobre ImageNetV2, no sobre el conjunto oficial de validación de ImageNet; el solapamiento con el conjunto de entrenamiento es desconocido, según el propio autor.
- Caída de precisión por cuantización: inferior a un punto porcentual en top-1 y top-5 en las tres distribuciones evaluadas, pero medida solo en esos subconjuntos.
- Plataforma: el contexto nativo está compilado para Linux AArch64, SoC Qualcomm ID 603 y QAIRT 2.47.0; fuera de esa combinación no está validado.
- No se han medido potencia, comportamiento térmico ni uso de memoria, datos relevantes para despliegues en dispositivos con presupuesto energético ajustado.
- Idiomas: no aplica, pero el repositorio no declara metadatos de idioma; la ficha de Hugging Face los marca como no disponibles.
- Repositorio con 39 descargas y 0 likes: no hay evidencia de adopción ni de mantenimiento continuado más allá de la actualización del 2026-12-15.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/yolov8l-cls-int8-onnx-tflite-qnn
- Descarga ONNX: https://huggingface.co/anan19990108/yolov8l-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/yolov8l-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolov8l-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint oficial YOLOv8l-cls (Ultralytics): https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8l-cls.pt
- Licencia de Ultralytics: https://www.ultralytics.com/license
- Receta de reconstrucción y calibración: `examples/rebuild/README.md` dentro del repositorio
- Resultados de evaluación: `evaluation/results.json` dentro del repositorio
- Configuración del paquete: `config.json` dentro del repositorio
