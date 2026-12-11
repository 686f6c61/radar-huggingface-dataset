# anan19990108/mobilenetv4-conv-small-int8

## Resumen

MobileNetV4 Conv Small INT8 es una conversión cuantizada a INT8 del checkpoint `mobilenetv4_conv_small.e2400_r224_in1k` de la librería timm, entrenado originalmente por Ross Wightman sobre ImageNet-1k. El modelo realiza clasificación de imágenes en 1.000 clases a partir de recortes RGB de 224 × 224 píxeles. Lo publica el usuario anan19990108 como artefacto listo para despliegue en entornos de borde, con pesos en tres formatos: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm.

La relevancia de esta ficha no está en la arquitectura en sí (MobileNetV4 Conv Small es un modelo convolucional compacto ya conocido), sino en el trabajo de conversión: cuantización post-entrenamiento con ecualización de canales y normalización RGB entera, más una validación de precisión y latencia sobre tres runtimes distintos en hardware Qualcomm. El autor reporta una caída de precisión de apenas 0,54 puntos de Top-1 al pasar de FP32 a INT8 sobre ImageNetV2 MatchedFrequency.

El modelo no incluye pesos en safetensors ni GGUF; el repositorio está pensado exclusivamente para inferencia cuantizada en producción. El tamaño del repo aparece como 0.0 GB en Hugging Face, lo que sugiere que los binarios son muy pequeños (coherente con un MobileNetV4 Conv Small).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (MobileNetV4 Conv Small, familia MobileNetV4) |
| Parametros totales | no disponible (el checkpoint base es un modelo compacto; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (post-training quantization); checkpoint base en FP32 para comparación |
| Idiomas soportados | no aplica (clasificación de imágenes ImageNet-1k) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`), TFLite (`tflite/model.tflite`), contexto QNN (`qnn/linux-aarch64-htp/context.bin`) |

## Arquitectura y entrenamiento

El modelo base es MobileNetV4 Conv Small, una red convolucional diseñada para eficiencia en dispositivos de borde, entrenada por Ross Wightman sobre ImageNet-1k y distribuida a través de timm. La conversión de anan19990108 aplica tres transformaciones: ecualización de canales, normalización RGB entera (la normalización queda embebida en el grafo) y cuantización post-entrenamiento a INT8 usando 400 fotos de calibración.

El pipeline de conversión genera tres artefactos con contratos de entrada distintos: ONNX y QNN nativo consumen bytes NCHW sin signo, mientras que TFLite consume bytes NHWC con signo. La salida son 1.000 puntuaciones que deben ordenarse de forma descendente, resolviendo empates por ID de clase. El autor documenta el contrato de entrada y salida en `config.json`. No se menciona entrenamiento adicional, RLHF ni ajuste fino: es una conversión pura del checkpoint original.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k a partir de recortes RGB de 224 × 224.
- Devuelve Top-5 con IDs de clase, etiquetas y probabilidades cuantizadas.
- Inferencia en CPU mediante ONNX Runtime y LiteRT.
- Inferencia acelerada en el HTP de Qualcomm mediante el execution provider QNN de ONNX Runtime, el delegado QNN de LiteRT o el runtime nativo QNN (QAIRT).
- Normalización RGB integrada en el grafo, lo que simplifica el preprocesado en el dispositivo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un clasificador de visión puro.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles y de borde: el modelo cabe en el HTP de un QCS8550 y ofrece latencias p95 de 0,64–1,89 ms, adecuado para preprocesado en tiempo real de flujos de cámara.
- Etiquetado automático de catálogos de producto: con 1.000 clases ImageNet se puede prefiltrar y enrutar imágenes hacia clasificadores más específicos, reduciendo coste de anotación manual.
- Moderación de contenido de primera pasada: descartar categorías irrelevantes antes de enviar la imagen a un modelo mayor o a revisión humana.
- Detección de presencia de objetos cotidianos en cámaras de seguridad doméstica: el clasificador identifica personas, animales o vehículos entre las clases ImageNet con latencia sub-milisegundo en HTP.
- Aplicaciones de accesibilidad: descripción básica de escenas a partir de las etiquetas Top-5 para usuarios con discapacidad visual, integrada en apps móviles.
- Prototipado rápido en investigación de eficiencia: sirve como baseline cuantizado para comparar pipelines de conversión (ONNX vs. TFLite vs. QNN nativo) sobre el mismo checkpoint FP32.
- Filtrado previo en pipelines de visión por computador: reducir el número de imágenes que llegan a modelos más caros (p. ej. detectores o VLMs) descartando las que no pertenecen a clases de interés.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre subconjuntos de ImageNetV2, comparando FP32 con las tres rutas INT8 (ONNX, TFLite y QNN nativo, que dan resultados idénticos):

| Conjunto de evaluación | Imágenes | FP32 | ONNX / TFLite / Nativo |
|---|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 59,85% / 81,92% | 59,31% / 81,14% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 68,94% / 89,36% | 68,45% / 88,75% |
| ImageNetV2 TopImages (subconjunto no usado) | 3869 | 79,22% / 95,37% | 79,32% / 95,17% |

Latencia p95 en Linux sobre HTP de Qualcomm (incluye decodificación JPEG, redimensionado, inferencia y ranking Top-5):

| Runtime HTP | Modelo p95 | Default Qualcomm p95 |
|---|---:|---:|
| ONNX Runtime | 0,704 ms | 1,097 ms |
| TFLite | 0,643 ms | 0,894 ms |
| QNN nativo | 1,891 ms | 2,522 ms |

La comparación con el pipeline por defecto de Qualcomm (AI Hub con cuantización INT8 estándar) usa el mismo checkpoint FP32 y las mismas 400 fotos de calibración, con 4 ejecuciones por brazo, 10 warmups y 500 JPEGs por ejecución. El autor no publica resultados en MMLU, HumanEval ni GSM8K porque el modelo no realiza esas tareas.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible en la información proporcionada; por el tamaño del repo (0.0 GB) y la naturaleza del modelo, el uso de memoria es muy reducido, pero el autor no publica cifras.
- GPU recomendadas: no aplica para el caso principal; el modelo está orientado a CPU y al HTP de Qualcomm. Para la ruta ONNX en GPU no se documentan requisitos.
- Consumer GPU: no se documenta soporte explícito; el foco son CPU y aceleradores Qualcomm.
- Despliegue: ONNX Runtime (CPU y execution provider QNN), LiteRT (CPU y delegado QNN), runtime nativo QNN (QAIRT 2.47.0) sobre Linux aarch64 y QCS8550 HTP.
- Latencia: p95 de 0,643 ms (TFLite), 0,704 ms (ONNX Runtime) y 1,891 ms (QNN nativo) en el hardware de referencia.
- Throughput: no disponible explícitamente; a partir de las latencias p95 se puede estimar del orden de 500–1.500 inferencias por segundo por hilo en HTP, pero el autor no lo publica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileNetV4 Conv Small INT8 (este) | no disponible | 224 × 224 RGB | 59,31% Top-1 en ImageNetV2 MatchedFrequency (INT8) | Apache 2.0 | ONNX, TFLite, QNN |
| timm/mobilenetv4_conv_small.e2400_r224_in1k (base) | no disponible | 224 × 224 RGB | 59,85% Top-1 en ImageNetV2 MatchedFrequency (FP32) | Apache 2.0 | safetensors (timm) |
| MobileNetV3 Small (referencia de la familia) | no disponible | 224 × 224 RGB | no disponible en esta información | Apache 2.0 | timm, TFLite, ONNX |
| EfficientNet-B0 (referencia de la familia) | no disponible | 224 × 224 RGB | no disponible en esta información | Apache 2.0 | timm, TFLite, ONNX |

La comparación más directa es contra el checkpoint base en FP32, que pierde 0,54 puntos de Top-1 al cuantizarse. Frente a otras familias (MobileNetV3, EfficientNet) no se aportan cifras en la información disponible, por lo que no se puede establecer una comparación numérica rigurosa.

## Limitaciones y advertencias

- Solo clasifica las 1.000 clases de ImageNet-1k; no reconoce categorías fuera de ese vocabulario ni proporciona descripciones en lenguaje natural.
- Precisión absoluta moderada: 59,31% Top-1 en ImageNetV2 MatchedFrequency, insuficiente para aplicaciones que requieran alta exactitud sin un modelo de segunda etapa.
- La cuantización INT8 introduce una pérdida de precisión de 0,54 puntos de Top-1 y 0,78 de Top-5 en el conjunto principal; en el subconjunto Threshold0.7 la caída es de 0,49 / 0,61 puntos.
- Contratos de entrada distintos por formato (NCHW sin signo en ONNX/QNN, NHWC con signo en TFLite); un error en el orden o el signo de los bytes produce predicciones inválidas sin aviso.
- El contexto QNN está compilado para QCS8550 HTP con QAIRT 2.47.0 y Linux aarch64; no es portable a otros SoC o versiones de runtime sin recompilar.
- No se documentan sesgos específicos, pero al entrenarse sobre ImageNet-1k hereda los sesgos de etiquetado y representación de ese dataset.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos con alta confianza en imágenes fuera de distribución.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del checkpoint base de timm y de ImageNet para el uso concreto.
- No se publican métricas de calibración de las probabilidades cuantizadas; el autor solo indica que son "quantized probabilities", sin detallar el esquema exacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/mobilenetv4-conv-small-int8
- Modelo base en Hugging Face: https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k
- Model card del base (commit fijado): https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k/blob/331fb803779522b685cf942e15f914fb6741c1eb/README.md
- Pesos fijados del base: https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k/resolve/331fb803779522b685cf942e15f914fb6741c1eb/model.safetensors
- Licencia del repositorio: https://huggingface.co/anan19990108/mobilenetv4-conv-small-int8/blob/main/LICENSE
- Checksums: https://huggingface.co/anan19990108/mobilenetv4-conv-small-int8/blob/main/SHA256SUMS
- Detalles de medición: https://huggingface.co/anan19990108/mobilenetv4-conv-small-int8/blob/main/evaluation/results.json
- Contrato de entrada y salida: https://huggingface.co/anan19990108/mobilenetv4-conv-small-int8/blob/main/config.json
