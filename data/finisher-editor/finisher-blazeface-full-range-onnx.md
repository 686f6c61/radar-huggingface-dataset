# finisher-editor/finisher-blazeface-full-range-onnx

## Resumen

Finisher BlazeFace Full Range ONNX es una conversión no oficial a ONNX del detector de rostros BlazeFace Full Range de Google, distribuido por la comunidad LiteRT. El modelo original es un detector de caras de tipo anchor-based pensado para ejecutarse en dispositivos móviles, y aquí se ofrece en formato ONNX (opset 17) en precisión fp32 para su uso en entornos de escritorio y servidor. El autor es `finisher-editor`, que lo integra en el plugin `@finisher/reframe` del proyecto Finisher para seguir rostros y mantener a las personas dentro del encuadre cuando cambia la relación de aspecto de un vídeo.

La relevancia de esta versión es práctica: elimina la dependencia de TensorFlow Lite para quien necesite inferencia con ONNX Runtime, manteniendo los pesos numéricamente equivalentes al modelo original (diferencias máximas por debajo de 1e-4 en las cajas y 1.5e-5 en las puntuaciones). El modelo procesa imágenes de 192 × 192 píxeles en formato NHWC y emite 2.304 anchors con cajas, seis puntos de referencia faciales y puntuaciones. Es una herramienta muy ligera (unos 2 MB de pesos) y de licencia Apache-2.0.

Se trata, en suma, de una pieza de visión por computador de propósito específico (detección de rostros), no de un modelo generativo. Su valor está en la portabilidad del formato y en la trazabilidad de la conversión, documentada con hashes y verificaciones reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de rostros anchor-based (BlazeFace, CNN ligera) |
| Parametros totales | no disponible (peso del archivo ONNX: 2.073.075 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 192 × 192 × 3) |
| Tipos de cuantizacion | fp32 (conversión verificada desde fp16 del original) |
| Idiomas soportados | no aplica / no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), `model.onnx` |

## Arquitectura y entrenamiento

BlazeFace Full Range es una red neuronal convolucional ligera diseñada por Google para detección de rostros en tiempo real en dispositivos móviles dentro del ecosistema MediaPipe. El modelo produce detecciones sobre una rejilla de 48 × 48 celdas con un anchor por celda, es decir, 2.304 predicciones, cada una con coordenadas de caja (centro, ancho y alto en píxeles de entrada) y seis puntos de referencia faciales. La salida incluye también una puntuación por anchor (pre-sigmoid). La entrada es una imagen RGB de 192 × 192 píxeles normalizada como `(v - 127.5) / 127.5`.

Según la model card de Google, el modelo se entrenó y evaluó con imágenes consensuadas de personas capturadas con cámaras de smartphones mediante una aplicación de realidad aumentada; no se nombra un dataset concreto. No hubo datos de entrenamiento propios de Finisher. La conversión a ONNX se realizó con `tf2onnx` 1.17.0, renombrando las entradas y salidas y explicitando el tamaño de cada paso de escalado; los pesos se almacenan en fp32 aunque el original los guarda en media precisión. La conversión se ejecutó dos veces en procesos independientes y produjo los mismos bytes, y se validó numéricamente contra el modelo de TensorFlow Lite.

## Capacidades

- Detección de rostros en una imagen completa ("full range"), no limitada a un recorte.
- Localización de hasta 2.304 anchors con caja (centro, ancho, alto) y seis landmarks faciales por detección.
- Salida de puntuaciones pre-sigmoid para filtrar detecciones por umbral.
- Funciona sobre imágenes de cualquier proporción: la card indica que la forma de la imagen se conserva con relleno negro alrededor.
- Inferencia sobre entrada fija de 192 × 192 RGB normalizada.
- No incluye en el grafo la decodificación de anchors ni la unión de cajas solapadas (NMS o equivalentes), que deben implementarse fuera del modelo.

## Casos de uso

- Reencuadre automático de vídeo (`@finisher/reframe`): seguir rostros cuadro a cuadro para mantener a las personas dentro del encuadre cuando el vídeo cambia de formato, aprovechando la salida rápida y ligera del detector.
- Detección de rostros en pipelines de procesamiento por lotes: usar ONNX Runtime para clasificar y filtrar imágenes antes de otras etapas (recorte, anonimización, análisis demográfico no identificativo).
- Preprocesado para sistemas de videollamada o retransmisión: localizar caras sobre fotogramas de 192 × 192 para aplicar recortes, filtros de privacidad o máscaras faciales.
- Aplicaciones de privacidad y anonimización: detectar caras antes de aplicar desenfoque o pixelado en servicios de subida de contenido.
- Automatización de edición fotográfica: localizar rostros en importaciones masivas para centrar recortes o aplicar ajustes por cara.
- Componente embebido en aplicaciones de escritorio con ONNX Runtime: gracias a su tamaño (unos 2 MB), puede integrarse sin añadir una dependencia de TFLite.
- Investigación y evaluación de modelos de detección facial en formato ONNX: útil como línea base reproducible con hashes y verificación numérica documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en el formato habitual (MMLU, HumanEval, GSM8K, etc.), porque no es un modelo de lenguaje. La model card aporta una validación numérica frente al modelo original de TFLite y cifras agregadas de recuerdo y precisión publicadas por Google.

Validación de la conversión (ONNX Runtime frente a TensorFlow Lite):

| Imagen y salida | maxAbsDiff | maxAbsRef | Límite |
|---|---:|---:|---:|
| `astronaut.boxes` | 7.63e-05 | 87.51 | 0.05 |
| `astronaut.scores` | 8.58e-06 | 9.074 | 0.01 |
| `empty.boxes` | 4.58e-05 | 79.24 | 0.05 |
| `empty.scores` | 9.54e-06 | 13.63 | 0.01 |
| `noise.boxes` | 8.01e-05 | 96.15 | 0.05 |
| `noise.scores` | 1.1e-05 | 11.85 | 0.01 |
| `tall.boxes` | 7.63e-05 | 87.6 | 0.05 |
| `tall.scores` | 1.19e-05 | 16.9 | 0.01 |
| `wide.boxes` | 9.16e-05 | 102.6 | 0.05 |
| `wide.scores` | 1.43e-05 | 18.19 | 0.01 |

Cifras de Google citadas en la card (para el modelo original):

| Métrica | Valor |
|---|---|
| Recuerdo medio por grupo de tono de piel | 98 % a 100 % |
| Recuerdo medio en 17 regiones del mundo | 96,7 % a 100 % |
| Precisión media (rango alto) | 99 % a 100 % |
| Precisión media (rango bajo) | 88,1 % a 89,6 % |

## Requisitos de hardware

- VRAM estimada: el modelo pesa aproximadamente 2 MB en fp32; la memoria de trabajo está dominada por los tensores de entrada y salida (entrada de 192 × 192 × 3 y salidas de 2.304 × 16 y 2.304 × 1), del orden de unos pocos MB en total.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU con muy baja latencia. Cualquier GPU con soporte ONNX Runtime (CUDA, DirectML, etc.) es válida, incluidas RTX 3060, RTX 4090, A100 o H100, aunque son sobredimensionadas para esta carga.
- Cabe en cualquier GPU de consumo e incluso en dispositivos de borde; también en CPU y en móviles mediante ONNX Runtime Mobile.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS, Mobile), OpenCV DNN, TensorRT, vLLM no aplica, llama.cpp/Ollama no aplican.
- Latencia y throughput: no se publican cifras; por tamaño y arquitectura se espera inferencia de milisegundos por imagen en CPU moderna, pero no hay dato verificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| BlazeFace Full Range (ONNX, este repo) | no disponible (~2 MB en disco) | 192 × 192 × 3 | Apache-2.0 | ONNX | Conversión no oficial, verificada numéricamente |
| MediaPipe FaceDetector BlazeFace Full Range (TFLite original) | no disponible (~1 MB en disco) | 160 × 192 × 3 según Google | Apache-2.0 | TFLite | Modelo de referencia de Google; requiere runtime TFLite |
| RetinaFace | no disponible | variable | MIT / otras según implementación | ONNX / PyTorch / etc. | Mayor precisión, mayor coste computacional; no disponible en esta información |
| MTCNN | no disponible | variable | MIT / otras según implementación | TensorFlow / ONNX | Detección en cascada más lenta; no disponible en esta información |

## Limitaciones y advertencias

- Alcance de detección: caras a hasta unos 5 metros, de al menos un 5 % del ancho y alto de la imagen, al menos un 70 % dentro del encuadre y no vistas desde atrás.
- Usos fuera de alcance declarados por Google: vigilancia, reconocimiento de identidad, conteo de multitudes y decisiones sobre la vida humana.
- Es una conversión no oficial: Google no la ha fabricado, revisado ni respaldado.
- La decodificación de anchors y la unión de cajas solapadas (NMS) no están en el grafo; quien integre el modelo debe implementarlas.
- El repositorio de origen no incluye archivos LICENSE ni NOTICE; la licencia Apache-2.0 se toma de la card y del PDF de Google.
- No está claro el idioma, porque no aplica a este tipo de modelo; no se han publicado datos de sesgo más allá de las métricas por tono de piel y región.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso o mantenimiento comunitario.
- Riesgo de alucinación: no procede en el sentido de generación de texto, pero sí existe riesgo de detecciones falsas y de fallos con caras parciales, de perfil o mal iluminadas.
- Precisión limitada a la arquitectura original; no se ha verificado el rendimiento con imágenes fuera del dominio de entrenamiento publicadas por Google.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finisher-editor/finisher-blazeface-full-range-onnx
- Modelo original de referencia: https://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Full-Range
- Commit upstream citado: `6bc74b6a14695b84caafcfb763b14ee633f02f60`
