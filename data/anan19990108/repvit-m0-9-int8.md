# anan19990108/repvit-m0-9-int8

## Resumen

RepViT M0.9 INT8 es una versión cuantizada a 8 bits del clasificador de imágenes RepViT-M0.9, desarrollado originalmente por el equipo de Timm/THU-MIG y adaptado aquí por el usuario anan19990108. El modelo clasifica recortes RGB de 224x224 píxeles en las 1.000 clases de ImageNet y se distribuye en tres formatos de despliegue (ONNX, TFLite y contexto QNN) orientados a inferencia en hardware Qualcomm Hexagon Tensor Processor (HTP).

La relevancia de esta ficha no está en la arquitectura del modelo base, sino en el trabajo de cuantización: el autor aplica entrenamiento consciente de cuantización (QAT) con replay de activaciones, ecualización de canales, reparametrización de despliegue y promediado de checkpoints en código entero, logrando una pérdida de precisión inferior a 1 punto porcentual en Top-1 y Top-5 respecto al modelo FP32. El resultado son latencias p95 de 0,934 ms (TFLite) a 2,578 ms (nativo QNN) en placa Linux con QCS8550.

El modelo es de propósito muy específico: clasificación de imágenes en el borde (edge), sin generación de texto, sin capacidades multimodales más allá de la visión y sin soporte conversacional. Su valor es la eficiencia medida en HTP con aritmética W8A8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepViT (Vision Transformer con bloques de cuello de botella reparametrizados), variante M0.9 |
| Parametros totales | no disponible (el modelo base RepViT-M0.9 es de escala "0.9", sin cifra exacta en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes, entrada 224x224) |
| Tipos de cuantizacion | INT8 (W8A8, pesos y activaciones de 8 bits, sesgos y acumuladores INT32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN (context.bin); el modelo base original en safetensors |
| Entrada | RGB 224x224, NCHW (ONNX/nativo) o NHWC con signo (TFLite); normalización media/std interna |
| Salida | logits cuantizados para 1.000 clases ImageNet |
| Tarea | image-classification |

## Arquitectura y entrenamiento

El modelo base es RepViT-M0.9, una variante de la familia RepViT que combina la estructura de bloques de RepVGG (reparametrización de convoluciones en inferencia) con el diseño de un Vision Transformer ligero. La versión destilada `dist_450e_in1k` fue entrenada por destilación sobre ImageNet-1k durante 450 épocas. La model card no detalla el número de tokens ni la composición del dataset más allá de ImageNet-1k.

El proceso de cuantización documentado incluye: reparametrización de despliegue, ecualización de canales, promediado de cabezas clasificadoras, corrección de sesgo solo en entrenamiento, QAT con replay de activaciones y promediado de checkpoints en código entero. La calibración usó 400 imágenes en la línea base PTQ de Qualcomm AI Hub, mientras que esta versión empleó datos adicionales de entrenamiento y selección. Las operaciones neuronales se ejecutan íntegramente en HTP con W8A8; el decodificado JPEG, recorte, empaquetado y ranking se ejecutan en CPU.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224x224.
- Inferencia cuantizada INT8 con aritmética W8A8 en HTP de Qualcomm.
- Tres formatos de despliegue: ONNX (ONNX Runtime CPU y QNN EP), TFLite (LiteRT CPU y delegado QNN) y contexto QNN nativo.
- Top-5 estable con ranking determinista en los ejemplos incluidos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta generación de texto, código, matemáticas ni audio.
- Capacidades multilingües: no aplica (no procesa lenguaje).

## Casos de uso

- Clasificación de imágenes en dispositivos móviles y embebidos: el modelo cabe en el HTP de un QCS8550 y ejecuta inferencias en menos de 3 ms p95 en formato nativo, lo que permite clasificación en tiempo real en cámaras o wearables.
- Preprocesado en pipelines de visión por computador: usar la etiqueta Top-5 como señal previa para módulos de detección o segmentación, reduciendo el espacio de búsqueda antes de etapas más costosas.
- Moderación de contenido visual en el borde: clasificación rápida de recortes para filtrar categorías ImageNet antes de enviar imágenes a un servidor, reduciendo ancho de banda y latencia.
- Indexado y etiquetado automático de fototecas: generar etiquetas Top-1/Top-5 para grandes volúmenes de imágenes con un coste energético bajo gracias a la aritmética INT8 en HTP.
- Control de calidad industrial: clasificación de piezas o productos en líneas de fabricación con latencias sub-3 ms, adecuado para inspección en tiempo real.
- Despliegue en robótica de bajo consumo: percepción visual básica en plataformas con SoC Qualcomm, donde el contexto QNN precompilado evita el coste de compilación en el dispositivo.
- Benchmark de cuantización: servir como referencia reproducible para comparar pipelines QAT frente a PTQ por defecto en HTP, dado que la model card publica métricas y hashes de medición.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (comparación FP32 frente a INT8, mismo recorte bilineal de 224 píxeles):

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | INT8 Top-1 / Top-5 |
|---|---:|---|---|
| mf | 10.000 | 67,18% / 87,27% | 66,43% / 86,80% |
| Threshold0.7, disjunto | 3.902 | 75,47% / 93,75% | 74,83% / 93,77% |
| TopImages, confirmación | 3.869 | 84,23% / 97,47% | 83,28% / 97,21% |

Cada split cumple el límite de pérdida de 1 punto porcentual en Top-1 y Top-5. No se midió la validación completa de ImageNet-1k.

Latencia p95 en placa Linux (QCS8550, núcleo CPU 7, 500 JPEGs por ejecución, 10 calentamientos, orden ABBABAAB; incluye decodificado JPEG en memoria hasta Top-5, excluye E/S de fichero e inicialización):

| Runtime Linux | Default p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,604 | 1,312 | 18,2% |
| tflite | 1,153 | 0,934 | 19,0% |
| nativo | 3,110 | 2,578 | 17,1% |

En el conjunto diagnóstico de 500 imágenes, este modelo obtuvo 71,2% / 93,4% Top-1/Top-5, frente al 42,8% / 69,6% (ONNX/nativo) y 42,2% / 70,2% (TFLite) de la referencia PTQ por defecto. El autor advierte que la comparación de latencia usa presupuestos de calibración y entrenamiento desiguales.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para inferencia en CPU y en HTP de Qualcomm, no en GPU convencional.
- GPU recomendadas: no disponibles; el despliegue documentado es en QCS8550 HTP (Linux aarch64) y en CPU con ONNX Runtime 1.26.0 o LiteRT 2.1.2.
- Cabe en hardware de borde: sí, en SoC Qualcomm con HTP; también en CPU de escritorio mediante ONNX Runtime o TFLite.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), LiteRT/TFLite (CPU y delegado QNN), QNN nativo con qnn-net-run y QAIRT 2.47.0.
- Latencia estimada: 0,934 ms p95 (TFLite) a 2,578 ms p95 (nativo) en QCS8550 con las condiciones de medición descritas.
- Dependencias del SDK: RUNTIME_DIR debe contener qnn-net-run, lib/libQnnHtp.so y las librerías de runtime/DSP correspondientes; estos componentes del SDK no se incluyen en el repositorio.
- Versión de contexto QNN: exclusivamente QAIRT 2.47.0.260601114230 en QCS8550 HTP Linux aarch64.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| RepViT M0.9 INT8 (este) | escala 0.9, no disponible exacto | 224x224 | ONNX, TFLite, QNN | Apache-2.0 | Cuantizado W8A8, métricas medidas en QCS8550 |
| timm/repvit_m0_9.dist_450e_in1k | escala 0.9, no disponible exacto | 224x224 | safetensors | Apache-2.0 | Modelo base FP32 de referencia |
| Baseline PTQ por defecto (Qualcomm AI Hub, reconstruido por el autor) | mismo checkpoint | 224x224 | ONNX, TFLite | no disponible | Referencia PTQ con 400 imágenes de calibración; precisión inferior según el autor |

No se dispone de comparación con otras familias (MobileNetV3, EfficientNet-Lite) en la información proporcionada.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet; no generaliza a categorías fuera de ese vocabulario.
- No se midió la validación completa de ImageNet-1k; las métricas provienen de subconjuntos de ImageNetV2 con posible solapamiento de preentrenamiento desconocido.
- La comparación de precisión frente a la línea base PTQ usa presupuestos de calibración y entrenamiento desiguales, por lo que no es una comparación controlada.
- El contexto QNN está ligado a una versión concreta de QAIRT (2.47.0.260601114230) y al SoC QCS8550; no es portable a otros chips o versiones de SDK sin recompilación.
- El repositorio no incluye los componentes del SDK de Qualcomm (qnn-net-run, libQnnHtp.so, librerías DSP), necesarios para el despliegue nativo.
- No soporta texto, agentes, tool calling ni razonamiento; no debe evaluarse como modelo de lenguaje.
- Licencia Apache-2.0 permite uso comercial, pero las etiquetas WordNet tienen su propia licencia recogida en THIRD_PARTY_LICENSES.txt.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- El modelo se creó y actualizó el 2026-12-10 según los metadatos, con un tamaño de repositorio de 0,0 GB reportado (posiblemente impreciso).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/repvit-m0-9-int8
- Modelo base: https://huggingface.co/timm/repvit_m0_9.dist_450e_in1k
- Model card del modelo base (pin): https://huggingface.co/timm/repvit_m0_9.dist_450e_in1k/blob/c073717dd84b5af671dd51b187b99ac55b2af4f0/README.md
- Pesos originales: https://huggingface.co/timm/repvit_m0_9.dist_450e_in1k/resolve/c073717dd84b5af671dd51b187b99ac55b2af4f0/model.safetensors
- Contrato de tensores: config.json (en el repositorio)
- Etiquetas: assets/labels.json (en el repositorio)
- Métricas y hashes: evaluation/results.json (en el repositorio)
- Checksums: SHA256SUMS (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Atribución: NOTICE (en el repositorio)
- Licencias de terceros: THIRD_PARTY_LICENSES.txt (en el repositorio)
