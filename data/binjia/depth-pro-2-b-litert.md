# Binjia/depth-pro-2-b-litert

## Resumen

Depth Pro 2 B LiteRT es una conversión a formato LiteRT (TFLite) del modelo Depth Pro 2 B de Apple, un estimador de profundidad monocular de una sola imagen. El artefacto ha sido publicado por el usuario Binjia y no por Apple, por lo que debe considerarse una conversión de terceros de los pesos upstream de Apple (revisión `85e67fdfb7f5b36a6f6c4495e6789d331b1d8a04`). El modelo resuelve la predicción de profundidad inversa normalizada por distancia focal a partir de una imagen RGB, con aplicaciones en fotografía computacional, realidad aumentada y reconstrucción 3D.

La relevancia de esta conversión radica en que empaqueta los pesos en FP16 con entrada, ejecución y salida en FP32 dentro de un único artefacto LiteRT de unos 194 MB, lo que permite desplegar el modelo en entornos móviles y de borde compatibles con LiteRT sin depender de PyTorch. Se ofrecen dos exportaciones con resoluciones fijas (504 × 896 y 720 × 960) y orientación vertical (portrait), con relleno por el borde derecho hasta múltiplo de 32 píxeles y recorte posterior de la predicción.

La licencia es la Apple Machine Learning Research Model License, que restringe el uso a investigación científica no comercial y desarrollo académico. No se dispone de información sobre número de parámetros, longitud de contexto ni idiomas soportados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Depth Pro 2 B de Apple; arquitectura exacta no documentada en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | Pesos FP16 con entrada, ejecución y salida FP32 (según model card) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apple-machine-learning-research-model-license (uso no comercial, investigación y desarrollo académico) |
| Formato de pesos | LiteRT / TFLite (dos artefactos: 504 × 896 y 720 × 960) |
| Entrada | Imagen RGB normalizada con ImageNet, formato NCHW: `[1,3,896,504]` o `[1,3,960,720]` |
| Salida | Profundidad inversa normalizada por focal: `[1,896,504]` o `[1,960,720]` |
| Tamano de artefacto | 194.392.512 bytes (504 × 896) y 194.888.128 bytes (720 × 960) |
| Tamano del repo | 0,4 GB |
| Modelo base | apple/DepthPro2-B |
| Revision upstream | `85e67fdfb7f5b36a6f6c4495e6789d331b1d8a04` |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base Depth Pro 2 B más allá de que se trata de un estimador de profundidad monocular de una sola imagen. La conversión replica el comportamiento de la implementación PyTorch de Apple (`ml-depth-pro-2`), aplicando relleno por el borde derecho hasta un múltiplo de 32 píxeles y recortando la predicción a las dimensiones declaradas. Los artefactos omiten el estimador de longitud focal presente en el modelo original, por lo que la salida es profundidad inversa normalizada por focal, no profundidad métrica directa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de profundidad). La validación de la conversión se realizó comparando contra la implementación PyTorch de Apple en imágenes verticales y horizontales, usando ejecución LiteRT en CPU y ejecución Metal FP32 totalmente delegada.

## Capacidades

- Estimación de profundidad monocular a partir de una sola imagen RGB.
- Salida de profundidad inversa normalizada por focal: valores mayores indican puntos más cercanos y cero representa distancia infinita.
- Procesamiento de imágenes en orientación vertical y horizontal (validado en ambos casos según la model card).
- Ejecución en entornos LiteRT, incluyendo CPU y delegación a Metal en FP32.
- Dos resoluciones de entrada fijas: 504 × 896 y 720 × 960.
- No incluye estimador de longitud focal, por lo que no produce profundidad métrica absoluta.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Fotografía computacional en móvil: el artefacto LiteRT de ~194 MB puede integrarse en aplicaciones iOS/Android con LiteRT para generar mapas de profundidad y aplicar efectos de desenfoque selectivo (bokeh) por software.
- Realidad aumentada: la predicción de profundidad por imagen permite ocluir objetos virtuales con geometría real en tiempo de ejecución, usando la salida de profundidad inversa para ordenar capas.
- Reconstrucción 3D y escaneo: a partir de la profundidad inversa normalizada por focal se puede derivar una nube de puntos tras recuperar la focal con un estimador externo, útil en pipelines de fotogrametría ligera.
- Segmentación asistida por profundidad: usar el mapa de profundidad como señal auxiliar para separar primer plano y fondo en herramientas de edición de imagen.
- Procesamiento en el borde (edge computing): al ser un artefacto LiteRT con pesos FP16, es adecuado para dispositivos con recursos limitados que no pueden ejecutar PyTorch, como cámaras inteligentes o drones.
- Investigación académica en visión por computador: sirve como referencia reproducible para comparar implementaciones LiteRT frente a PyTorch en tareas de estimación de profundidad, gracias a los hashes SHA-256 publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que la conversión fue verificada contra la implementación PyTorch de Apple en las mismas dimensiones, sin aportar métricas numéricas de error (por ejemplo, AbsRel o delta1).

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto pesa ~194 MB en disco con pesos FP16; la ejecución en FP32 requiere memoria adicional para activaciones, no cuantificada en la información disponible.
- GPU recomendadas: no disponibles. La model card menciona ejecución validada en CPU LiteRT y en Metal con delegación FP32 completa (entornos Apple).
- Compatibilidad con GPU de consumo: no confirmada; al ser LiteRT/TFLite, el despliegue típico es en CPU o aceleradores móviles (GPU/NPU del dispositivo) más que en GPU de escritorio.
- Opciones de despliegue: LiteRT / TensorFlow Lite (interprete estándar y delegados, incluido Metal en FP32 según la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Pro 2 B LiteRT (este) | no disponible | Imagen 504 × 896 o 720 × 960 | LiteRT/TFLite | Apple ML Research Model License (no comercial) | Hugging Face (Binjia) |
| apple/DepthPro2-B | no disponible | Imagen (resolución variable, según implementación PyTorch) | PyTorch | Apple ML Research Model License | Hugging Face (Apple) |
| Depth Anything 3 Small | no disponible | 504 × 896 (usado como referencia en PhotonCamera según la model card) | no disponible | no disponible | no disponible |

La model card menciona que la exportación de 504 × 896 coincide con las dimensiones espaciales usadas por Depth Anything 3 Small en PhotonCamera, pero no aporta datos comparativos de rendimiento entre ambos.

## Limitaciones y advertencias

- Licencia restrictiva: la Apple Machine Learning Research Model License limita el uso a investigación científica no comercial y desarrollo académico; el uso comercial requiere autorización expresa de Apple.
- Conversión de terceros: el artefacto lo publica el usuario Binjia, no Apple; no hay garantía de soporte ni de mantenimiento por parte del autor original.
- Sin estimador de focal: los artefactos omiten el estimador de longitud focal, por lo que la salida es profundidad inversa normalizada, no profundidad métrica en metros.
- Resoluciones fijas: solo se ofrecen dos entradas de tamaño fijo (504 × 896 y 720 × 960) en orientación vertical; otras resoluciones requieren reescalado externo.
- Orientación: la model card describe cada artefacto como "single portrait entry"; el comportamiento en orientaciones distintas debe validarse por el usuario.
- Riesgo de alucinación geométrica: como todo estimador monocular, puede producir profundidades plausibles pero incorrectas en escenas ambiguas, superficies reflectantes o texturas repetitivas.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada; al no haber datos de entrenamiento disponibles, no puede evaluarse su comportamiento en dominios alejados de la distribución.
- Sin benchmarks publicados: no hay métricas de error que permitan comparar objetivamente con alternativas.
- Idiomas: no aplica, pero tampoco se documenta el comportamiento en imágenes con texto u otros elementos culturalmente específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Binjia/depth-pro-2-b-litert
- Modelo base: https://huggingface.co/apple/DepthPro2-B
- Implementación de inferencia upstream: https://github.com/apple-aiml-research/ml-depth-pro-2/tree/aa389cbb0b74341664ed663a0966c859905cd6c0
- Artefacto 504 × 896: https://huggingface.co/Binjia/depth-pro-2-b-litert/blob/main/depth_pro_2_b_504x896_fp16_weights.tflite
- Artefacto 720 × 960: https://huggingface.co/Binjia/depth-pro-2-b-litert/blob/main/depth_pro_2_b_720x960_fp16_weights.tflite
- Licencia: https://huggingface.co/Binjia/depth-pro-2-b-litert/blob/main/LICENSE
