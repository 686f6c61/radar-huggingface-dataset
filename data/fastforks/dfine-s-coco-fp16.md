# fastforks/dfine-s-coco-fp16

## Resumen

dfine-s-coco-fp16 es una conversión a float16 del modelo de detección de objetos D-FINE (variante small, entrenada sobre COCO), publicada por el proyecto fastforks. No es un modelo nuevo ni un reentrenamiento: es una reempaquetación del checkpoint original de ustc-community/dfine-small-coco en la que las capas BatchNorm se pliegan dentro de las convoluciones o capas lineales previas y los pesos se convierten a precisión de 16 bits, reduciendo el tamaño del fichero de 41,5 MB a 24,1 MB.

El modelo base D-FINE es un detector de objetos de la familia DETR con refinamiento de distribución (Distribution Fitting, de ahí el nombre), diseñado para ofrecer un buen equilibrio entre precisión y coste computacional en tareas de detección. Esta versión fp16 mantiene la misma arquitectura y los mismos pesos (salvo el redondeo a media precisión), por lo que su utilidad es puramente práctica: despliegue más ligero y menor huella de memoria.

Es relevante para desarrolladores que necesitan ejecutar un detector COCO en entornos con recursos limitados o que quieren integrar el modelo en el ecosistema fastforks, que aporta un runner propio con soporte de kernels y modo portable. La licencia Apache-2.0 facilita su uso comercial, aunque conviene verificar las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector DETR con refinamiento de distribución), variante small |
| Parametros totales | no disponible (el repo pesa 0,1 GB; el fichero de pesos 24,1 MB en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | float16 (con 76 de 410 tensores flotantes en fp16 y el resto en float32) |
| Idiomas soportados | no disponible (modelo de detección de objetos, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (dfine-s-coco-fp16.safetensors, 24.148.260 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es D-FINE, un detector de objetos de la familia DETR que introduce un mecanismo de refinamiento de distribución para mejorar la localización de las cajas. El modelo base es la variante small entrenada sobre el conjunto COCO; esta conversión no altera la arquitectura, las claves ni las formas de los tensores, solo la precisión numérica y el plegado de BatchNorm.

El proceso de conversión, realizado con la herramienta fastforks (tools/fp16_autokeep.py y convert_fp16.py), pliega 99 capas BatchNorm en la convolución o capa lineal precedente en float32 mediante la fórmula estándar de folding, y después convierte a float16 solo los tensores que no sufren cambios significativos. Se mantienen en float32 las estadísticas de normalización, los embeddings de posición y token, los tensores 0-d y 1-d, las matrices con riesgo de desbordamiento (|x| > 65504 o error relativo > 1e-3) y un conjunto amplio de tensores del backbone y del decoder que el runner de fastforks computa en float32. La verificación indica que el fichero cargado en CUDA en float16 produce tensores byte a byte idénticos a los del original float32 casteado, lo que garantiza equivalencia funcional.

## Capacidades

- Detección de objetos en imágenes sobre las 80 clases de COCO.
- Localización de cajas delimitadoras y clasificación de instancias.
- Inferencia en precisión mixta (fp16/fp32) con equivalencia numérica verificada respecto al original.
- Integración con el runner de fastforks en modo portable y modo kernels.
- No incluye generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking ni de funcionalidades de audio.

## Casos de uso

- Detección de objetos en tiempo real en aplicaciones de visión por computador: el modelo, al ser la variante small y estar en fp16, reduce el coste de memoria y permite desplegarse en GPUs de gama media para tareas de conteo o localización de objetos en flujos de vídeo.
- Preprocesado en pipelines de análisis de imágenes: usar las cajas detectadas como entrada para etapas posteriores (reconocimiento, seguimiento, segmentación) en sistemas de inspección visual.
- Prototipado rápido de sistemas de detección: al pesar solo 24,1 MB, es sencillo de versionar, distribuir y cargar en entornos de desarrollo sin infraestructura pesada.
- Despliegue en dispositivos con memoria limitada: la reducción de 41,5 MB a 24,1 MB facilita su inclusión en contenedores o entornos edge donde el espacio es restrictivo.
- Integración en el ecosistema fastforks: equipos que ya usan el runner de fastforks pueden incorporar este checkpoint sin cambios en el código de carga, aprovechando el modo kernels.
- Evaluación y comparación de precisión fp16 frente a fp32: útil para validar que la conversión no degrada la calidad en un caso concreto antes de adoptarla en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero de pesos ocupa 24,1 MB, por lo que la huella de memoria es mínima incluso con activaciones.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el proceso de conversión y verificación se realizó en CUDA.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.), e incluso en entornos con poca VRAM.
- Opciones de despliegue: runner de fastforks (modo portable y modo kernels); no se indica soporte para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| dfine-s-coco-fp16 (este) | no disponible (24,1 MB en fp16) | no aplica | Apache-2.0 | safetensors | Variante fp16 con BatchNorm plegado |
| ustc-community/dfine-small-coco | no disponible (41,5 MB en float32) | no aplica | Apache-2.0 | safetensors | Modelo base original en float32 |
| Otras variantes D-FINE (medium, large) | no disponible | no aplica | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: hereda todas las limitaciones del D-FINE small original, incluida su precisión acotada frente a variantes mayores.
- El redondeo a float16 puede introducir diferencias numéricas mínimas en tensores no verificados; la verificación del autor cubre los tensores que el runner de fastforks computa, no necesariamente todos los flujos de uso posibles.
- Solo detecta las 80 clases de COCO; no es un modelo de propósito general ni admite vocabulario abierto.
- No soporta texto, código, razonamiento ni tareas multimodales generativas.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí puede producir detecciones falsas positivas o cajas imprecisas en escenas complejas, como cualquier detector.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos COCO subyacentes.
- El proyecto fastforks no está afiliado a los autores originales del modelo.
- La fecha de creación del repo (2026-12-07) es posterior a la de esta ficha; verificar la vigencia de los enlaces.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/dfine-s-coco-fp16
- Modelo base: https://huggingface.co/ustc-community/dfine-small-coco
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Herramienta de conversión fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
