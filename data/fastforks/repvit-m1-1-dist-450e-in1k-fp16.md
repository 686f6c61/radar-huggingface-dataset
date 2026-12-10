# fastforks/repvit-m1-1-dist-450e-in1k-fp16

## Resumen

repvit-m1-1-dist-450e-in1k-fp16 es una redistribucion cuantizada a float16 del modelo de clasificacion de imagenes RepViT-M1.1, originalmente publicado por el equipo de timm (Ross Wightman) bajo el identificador `timm/repvit_m1_1.dist_450e_in1k`. El modelo base es una red neuronal convolucional de tipo RepViT (Re-parameterized Vision Transformer), una arquitectura hibrida que combina bloques de atencion por tokens con convoluciones depthwise reparametrizables, disenada para ofrecer la eficiencia de una CNN con parte de la expresividad de un transformer en tareas de vision.

Esta version concreta la ha generado el proyecto fastforks (github.com/kleinicke/fastforks), que aplica dos transformaciones sin reentrenamiento: el plegado (fold) de 77 capas BatchNorm dentro de las convoluciones o capas lineales precedentes, y la conversion selectiva a float16 de 30 de los 328 tensores de punto flotante. El resultado reduce el peso del fichero de 35,5 MB a 27,2 MB manteniendo la equivalencia numerica byte a byte con la version float32 original en los modos portable y kernels del runner de fastforks.

Es relevante para desarrolladores que necesiten un clasificador de imagenes ligero (ImageNet-1k, 1000 clases) desplegable en entornos con recursos limitados, con licencia Apache-2.0 y pesos en safetensors. No es un modelo generativo ni de lenguaje: es exclusivamente un backbone de clasificacion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepViT (CNN hibrida con bloques de atencion por tokens y convoluciones reparametrizables) |
| Parametros totales | no disponible (el fichero pesa 27,2 MB en float16 mixto; el original float32, 35,5 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | float16 selectivo (30 de 328 tensores en fp16; el resto permanece en float32) |
| Idiomas soportados | no disponible (clasificacion de imagenes, no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`repvit-m1-1-dist-450e-in1k-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base RepViT-M1.1 sigue la familia RepViT, que reestructura el bloque de un vision transformer para adoptar decisiones de diseno propias de CNN modernas (convoluciones depthwise, conexiones residuales, estructura por etapas). Incorpora token mixers y channel mixers con convoluciones que pueden reparametrizarse en tiempo de inferencia, lo que reduce el coste computacional sin sacrificar precision. El sufijo `dist_450e_in1k` indica que el checkpoint de timm fue entrenado con destilacion (distillation) durante 450 epocas sobre ImageNet-1k, con la resolucion y receta estandar de timm.

Esta redistribucion no reentrena nada: parte del `model.safetensors` float32 del commit `ff44103` de timm, pliega 77 capas BatchNorm en las capas convolucionales o lineales previas aplicando la formula w' = w * gamma / sqrt(var + eps), b' = (b - mean) * gamma / sqrt(var + eps) + beta, y despues convierte a float16 solo los tensores que no degradan la salida. Quedan en float32 las estadisticas de normalizacion, embeddings, tensores 0-d y 1-d, y cualquier matriz donde float16 introduciria error relativo superior a 1e-3 o desbordamiento. El proceso lo ejecuta `tools/fp16_autokeep.py` y es determinista (SHA-256 del resultado registrado en la model card).

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k (etiquetas estandar de timm).
- Extraccion de caracteristicas visuales (backbone para tareas downstream como deteccion o segmentacion, aunque no se documenta fine-tuning especifico).
- Inferencia en float16 mixto en CUDA con equivalencia byte a byte respecto al original float32 segun la verificacion del autor.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling, function calling ni agentes multi-paso.
- No tiene capacidades multilingues ni modo thinking.
- No procesa audio ni video de forma nativa; solo imagenes.

## Casos de uso

- Clasificacion de imagenes en el borde (edge): el modelo pesa 27,2 MB en float16 y cabe en dispositivos con poca memoria (Raspberry Pi, moviles, microcontroladores con NPU), lo que permite etiquetar fotos localmente sin enviar datos a la nube.
- Moderacion de contenido visual: usar las 1000 clases de ImageNet como filtro rapido para detectar categorias sensibles (armas, contenido explicito aproximado) en pipelines de subida de imagenes, combinado con un segundo clasificador mas fino.
- Pre-etiquetado en anotacion de datasets: generar etiquetas iniciales sobre grandes volumenes de imagenes para que anotadores humanos solo corrijan, reduciendo coste de etiquetado en proyectos de vision.
- Backbone para clasificacion de dominio especifico: partir de los pesos preentrenados en ImageNet-1k y hacer fine-tuning en datasets propios (medicina, industria, retail) con pocas GPU, gracias al tamano reducido y la licencia Apache-2.0.
- Clasificacion en tiempo real en video: procesar frames a alta frecuencia en una GPU consumer o en CPU, ya que el coste por inferencia es bajo comparado con ViT de gran tamano.
- Filtrado y organizacion de fototecas: indexar automaticamente bibliotecas de imagenes por categoria ImageNet para busqueda y deduplicacion aproximada.
- Servicio de inferencia ligero: desplegar en contenedores pequenos o funciones serverless con latencia baja, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la equivalencia numerica entre esta version float16 y el original float32 (verificacion byte a byte en CUDA con RTX 5060 Ti, torch 2.14.1+cu130), no metricas de precision en ImageNet ni latencias.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float16; el fichero de pesos ocupa 27,2 MB y las activaciones son pequenas para resoluciones estandar (224x224).
- GPU recomendadas: cualquier GPU moderna con soporte float16 (RTX 3060 en adelante, A100, H100, L4, T4). Tambien funciona en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer de los ultimos 8 anos, e incluso en iGPU.
- Opciones de despliegue: el runner de fastforks (modo portable y modo kernels), exportacion a ONNX/TensorRT (no documentada en la model card), y carga via timm del modelo base para inferencia estandar en PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| repvit-m1-1-dist-450e-in1k-fp16 (este) | no disponible (27,2 MB fp16 mixto) | Imagen 224x224, 1000 clases | Apache-2.0 | Hugging Face (fastforks) |
| timm/repvit_m1_1.dist_450e_in1k | no disponible (35,5 MB fp32) | Imagen 224x224, 1000 clases | Apache-2.0 | Hugging Face (timm) |
| MobileNetV3-Small (timm) | ~2,5 M | Imagen 224x224, 1000 clases | Apache-2.0 | Hugging Face (timm) |
| EfficientViT / MobileViT (timm) | variable (2-6 M) | Imagen 224x224, 1000 clases | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos de precision comparada entre estos modelos en la informacion proporcionada; la comparativa se limita a tamano, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto, audio ni video; no sirve para tareas de lenguaje.
- Solo 1000 clases de ImageNet-1k; cualquier categoria fuera de ese vocabulario no se reconoce de forma fiable.
- Riesgo de alucinacion en sentido figurado: puede asignar una clase ImageNet con alta confianza a imagenes que no pertenecen a ninguna, sin mecanismo de absteccion.
- Sesgos heredados del dataset ImageNet-1k (desbalance de clases, sesgos geograficos y culturales en las imagenes de entrenamiento).
- La conversion a float16 selectivo esta verificada para el runner de fastforks; otros frameworks pueden no reproducir la equivalencia byte a byte si no aplican el mismo plegado de BatchNorm.
- Licencia Apache-2.0 permite uso comercial, pero el autor de la redistribucion no esta afiliado a los autores originales; conviene citar tanto a timm como a fastforks.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.
- No se documentan limites de resolucion de entrada distintos de 224x224.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/fastforks/repvit-m1-1-dist-450e-in1k-fp16
- Modelo base en timm: https://huggingface.co/timm/repvit_m1_1.dist_450e_in1k/tree/ff441038a42982fff1c8c75be7c794f9ba76db72
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de plegado y conversion: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Script de conversion fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/convert_fp16.py
