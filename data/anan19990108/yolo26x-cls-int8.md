# anan19990108/yolo26x-cls-int8

## Resumen

YOLO26X classification INT8 es una versión cuantizada a 8 bits del clasificador de imágenes YOLO26X de Ultralytics, adaptada para su despliegue en dispositivos de borde y aceleradores Qualcomm Hexagon (HTP). El modelo toma imágenes RGB de 224×224 y devuelve logits enteros para las 1.000 clases de ImageNet, en lugar de probabilidades, preservando el orden del Top-5 incluso con puntuaciones muy bajas. Lo publica el usuario anan19990108 sobre el checkpoint oficial `yolo26x-cls.pt` v8.4.0.

La relevancia de esta ficha está en que se distribuye en tres formatos listos para producción (ONNX QDQ, TFLite y contexto QNN nativo), con la misma precisión que el modelo FP32 dentro de un margen de un punto porcentual en ImageNetV2. Es un ejemplo de cuantización W8A8 real con validación en hardware, no solo una conversión de pesos.

El tamaño del repositorio es de 0,2 GB y cada artefacto pesa en torno a 28,8 MiB, lo que permite integrarlo en pipelines de inferencia en CPU, GPU o NPU sin apenas huella de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN de clasificación (familia YOLO26, clasificador) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (visión, entrada 224×224) |
| Tipos de cuantización | INT8 (W8A8, pesos y activaciones), sesgo y acumulación INT32 |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (QDQ), TFLite, contexto QNN (`context.bin`) |
| Entrada | RGB NHWC, UINT8 (ONNX/QNN) o INT8 con desplazamiento −128 (TFLite) |
| Salida | Logits enteros (UINT8 o INT8 según runtime), 1.000 clases |
| Tamaño por artefacto | ~28,8 MiB (ONNX 28,92 MiB; TFLite 28,97 MiB; QNN 28,81 MiB) |
| Modelo base | Ultralytics/YOLO26 (`yolo26x-cls.pt`, v8.4.0) |

## Arquitectura y entrenamiento

El modelo es un clasificador convolucional de la familia YOLO26X, derivado del checkpoint oficial de Ultralytics `yolo26x-cls.pt` (release v8.4.0, SHA-256 `ee88a0c7...724386`). No se ha reentrenado: la contribución consiste en cuantización post-entrenamiento a INT8 con calibración, generando tres grafos equivalentes (ONNX QDQ, TFLite y contexto QNN para HTP). Las activaciones y pesos corren como W8A8 en el acelerador Hexagon, mientras que la decodificación JPEG, el resize/crop y el ranking del Top-5 se ejecutan en el host.

Una innovación destacable es que el modelo elimina la Softmax terminal y devuelve logits enteros en lugar de probabilidades. Esto evita la pérdida de resolución numérica en las colas de la distribución y conserva el orden del Top-5 en puntuaciones pequeñas. La decodificación se hace como `(code − zero_point) × scale`, y los empates se rompen por ID de clase ascendente. El contexto QNN está compilado para un SoC concreto (SoC ID 603, QAIRT 2.47, Linux AArch64), por lo que no es portable a otro hardware sin recompilar. No se documenta la composición exacta del dataset de calibración ni si hubo ajuste fino tras la cuantización.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a resolución 224×224.
- Inferencia cuantizada INT8 con precisión cercana a FP32 (diferencia inferior a 1 punto porcentual en Top-1 y Top-5).
- Ejecución en tres runtimes: ONNX Runtime con QNN Execution Provider, TFLite con delegado QNN y QNN nativo sobre Hexagon HTP.
- Backends de CPU para ONNX y TFLite mediante los scripts de ejemplo incluidos.
- Salida de logits enteros con escalas y zero points documentados en `config.json`, lo que permite posprocesado determinista en el host.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador visual.
- No dispone de capacidades multilingües ni de modalidad de audio.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles y de borde: los artefactos de ~28,8 MiB y la cuantización INT8 permiten ejecutar el modelo en smartphones con NPU Hexagon sin superar presupuestos de memoria ajustados.
- Moderación de contenido visual en pipelines de subida: clasificar automáticamente imágenes entrantes en categorías ImageNet antes de aplicar reglas de negocio, con latencia p95 por debajo de 2 ms en HTP.
- Etiquetado automático de grandes volúmenes de imágenes: usar el modelo como preetiquetador en flujos de anotación, aprovechando el Top-5 con orden preservado incluso en puntuaciones bajas.
- Verificación de dominio en producción: comprobar que las imágenes que llegan a un sistema cumplen la distribución esperada (por ejemplo, detectar entradas fuera de dominio comparando la distribución de logits).
- Despliegue en cámaras IP y sistemas embebidos Linux AArch64: el contexto QNN nativo está validado para QAIRT 2.47 sobre HTP, lo que facilita la integración en firmware de dispositivos con SoC Qualcomm.
- Benchmarking de cuantizadores y runtimes: al incluir tres formatos equivalentes y métricas de latencia comparadas, sirve como referencia para evaluar el impacto de la cuantización W8A8 en un clasificador real.
- Filtrado previo en pipelines de visión más complejos: usar el clasificador como etapa rápida de descarte antes de modelos más costosos (detección, segmentación o modelos multimodales).

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre ImageNetV2 con recortes RGB idénticos, prediciendo las 1.000 clases:

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 68,87% / 88,25% | 68,59% / 88,12% | 68,74% / 88,14% | 68,59% / 88,12% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 76,50% / 94,16% | 76,42% / 94,13% | 76,47% / 94,00% | 76,42% / 94,13% |
| ImageNetV2 TopImages (confirmación final disjunta) | 3869 | 84,91% / 97,34% | 84,78% / 97,39% | 84,85% / 97,36% | 84,78% / 97,39% |

Latencia en Linux (JPEG a Top-5, p95, orden ABBABAAB, diez calentamientos, 500 imágenes por ejecución, núcleo 7, mediana de cuatro p95 por brazo):

| Runtime | p95 candidato | p95 referencia | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 2,409 ms | 2,564 ms | 6,03% |
| TFLite QNN delegate | 1,666 ms | 1,742 ms | 4,32% |
| QNN nativo | 4,816 ms | 5,087 ms | 5,32% |

Las mediciones incluyen decodificación JPEG en memoria, resize/crop, empaquetado, inferencia en HTP y ranking; excluyen lecturas de fichero e inicialización. No se proporcionan datos de consumo, temperatura ni memoria. El autor advierte que no son resultados oficiales de validación de ImageNet y que se desconoce el solapamiento con el conjunto de entrenamiento original.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para inferencia en CPU, NPU o GPU con aproximadamente 28,8 MiB de pesos.
- GPU recomendadas: no se documentan; el foco es HTP (Qualcomm Hexagon) y backends de CPU. Cualquier GPU con soporte de ONNX Runtime o TFLite puede ejecutarlo, pero no hay cifras publicadas.
- Cabe en GPU de consumo: sí, por tamaño (menos de 30 MiB de pesos), aunque no se han publicado latencias en RTX 4090, A100 o H100.
- Despliegue: ONNX Runtime (con QNN Execution Provider), TFLite (con delegado QNN), QNN nativo (QAIRT 2.47, Linux AArch64, SoC ID 603) y backends de CPU para ONNX/TFLite.
- Latencia: p95 de 1,666 ms (TFLite QNN), 2,409 ms (ONNX QNN EP) y 4,816 ms (QNN nativo) en el hardware de referencia Linux.
- Throughput: no disponible.
- El contexto QNN es específico del SoC y la versión de SDK; para otro hardware hay que recompilar.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión ImageNetV2 (Top-1) | Licencia | Formatos |
|---|---|---|---|---|---|
| YOLO26X-cls INT8 (este) | no disponible | 224×224 | 68,59%–68,87% (FP32/ONNX) | AGPL-3.0 | ONNX, TFLite, QNN |
| YOLO26X-cls FP32 (base) | no disponible | 224×224 | 68,87% | AGPL-3.0 | PyTorch (.pt) |
| Otros clasificadores INT8 de la familia YOLO | no disponible | 224×224 | no disponible | AGPL-3.0 | ONNX, TFLite |
| Clasificadores ImageNet cuantizados de propósito general (p. ej. MobileNet/EfficientNet INT8) | no disponible | 224×224 | no disponible | variable | ONNX, TFLite |

No se han publicado comparativas directas con otros clasificadores en la información disponible; los datos de la tabla proceden de la model card y del checkpoint base.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en servicios en red obliga a liberar el código fuente derivado; revisar implicaciones antes de producción.
- Los resultados de precisión son sobre ImageNetV2 y no constituyen validación oficial de ImageNet; se desconoce el solapamiento con el conjunto de entrenamiento original.
- El contexto QNN está compilado para un SoC concreto (SoC ID 603) y QAIRT 2.47; no es portable sin recompilación.
- La salida son logits enteros, no probabilidades; un posprocesado incorrecto (por ejemplo, aplicar Softmax sobre los códigos) produce resultados erróneos.
- Los empates en logits deben romperse por ID de clase ascendente; ignorarlo puede alterar el orden del Top-5.
- No hay datos de consumo energético, temperatura ni memoria publicados.
- No se documentan sesgos específicos del clasificador; al heredar las 1.000 clases de ImageNet, arrastra los sesgos de esa taxonomía y de los datos de entrenamiento originales.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas en clases visualmente próximas o imágenes fuera de dominio.
- El modelo no procesa texto, audio ni vídeo de forma nativa; solo imágenes individuales de 224×224.
- Los scripts de ejemplo usan backends de CPU; el rendimiento en HTP requiere el runtime QNN compatible instalado por el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolo26x-cls-int8
- ONNX: https://huggingface.co/anan19990108/yolo26x-cls-int8/resolve/main/onnx/model.onnx
- TFLite: https://huggingface.co/anan19990108/yolo26x-cls-int8/resolve/main/tflite/model.tflite
- Contexto QNN: https://huggingface.co/anan19990108/yolo26x-cls-int8/resolve/main/qnn/linux-aarch64-htp/context.bin
- Configuración con etiquetas y tensores: https://huggingface.co/anan19990108/yolo26x-cls-int8/blob/main/config.json
- Detalles de evaluación: https://huggingface.co/anan19990108/yolo26x-cls-int8/blob/main/evaluation/results.json
- Instrucciones de reconstrucción: https://huggingface.co/anan19990108/yolo26x-cls-int8/blob/main/examples/rebuild/README.md
- Checkpoint base YOLO26X-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26x-cls.pt
- Repositorio Ultralytics: https://github.com/ultralytics
