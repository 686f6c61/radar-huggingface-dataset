# fastforks/repvit-m1-5-dist-450e-in1k-fp16

## Resumen

repvit-m1-5-dist-450e-in1k-fp16 es una conversión a float16 del modelo de clasificación de imágenes `timm/repvit_m1_5.dist_450e_in1k`, publicada por el proyecto fastforks. No es un modelo nuevo ni reentrenado: es el mismo checkpoint de RepViT (arquitectura híbrida de convoluciones y atención inspirada en ViT, optimizada para eficiencia en dispositivos móviles) con las capas BatchNorm plegadas en las convoluciones y lineales precedentes y la mayoría de los tensores convertidos a float16. El resultado pesa 46,6 MB frente a los 59,1 MB del original en float32.

El modelo base fue entrenado por el equipo de timm con destilación (sufijo `dist`) durante 450 épocas sobre ImageNet-1k, y está pensado para clasificación de imágenes en entornos con recursos limitados. La conversión de fastforks reduce el peso y el coste de memoria de inferencia sin cambiar los nombres de las claves ni las formas de los tensores, manteniendo intactos los tensores enteros y los que float16 degradaría de forma perceptible.

Su relevancia es práctica: ofrece una versión más ligera y lista para desplegar de un backbone de clasificación móvil con licencia Apache-2.0, útil para pipelines de visión en CPU, GPU de gama baja o dispositivos edge. No incluye pesos GGUF, ni pipeline declarado, ni datos de benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepViT (bloques de convolución con token mixer y channel mixer, estilo ViT reparametrizado) |
| Parametros totales | no disponible (el repo indica 580 tensores de punto flotante en el original, sin recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | float16 (con 43 de 580 tensores de punto flotante en float16; el resto se mantiene en float32) |
| Idiomas soportados | no aplica (clasificación de imágenes ImageNet-1k, sin etiquetas de idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`repvit-m1-5-dist-450e-in1k-fp16.safetensors`, 46.646.328 bytes) |

## Arquitectura y entrenamiento

El modelo base es RepViT m1.5, una arquitectura de visión que combina bloques con token mixer (convolución depthwise reparametrizable) y channel mixer (convolución 1x1 o lineal), organizados en cuatro etapas con downsampling intermedio. La variante `dist_450e_in1k` fue entrenada con destilación de un teacher sobre ImageNet-1k durante 450 épocas. El checkpoint original de timm está en float32 y ocupa 59.126.912 bytes.

La conversión de fastforks realiza dos operaciones: primero pliega 131 capas BatchNorm en la convolución o capa lineal anterior en float32 con la fórmula `w' = w * gamma / sqrt(var + eps)`, `b' = (b - mean) * gamma / sqrt(var + eps) + beta`, y elimina los tensores BatchNorm del fichero (quedan listados en los metadatos `fastforks_folded_bn`); después convierte a float16 solo los tensores que no degradan la salida. Se mantienen en float32 las estadísticas de normalización, embeddings de posición y token, tensores 0-d y 1-d, matrices con valores fuera de rango float16 (|x| > 65504) o error relativo superior a 1e-3, y todos los tensores bajo `head.` y determinadas rutas de `stages.*` que el runner de fastforks computa en float32. La herramienta `tools/fp16_autokeep.py` verifica que cada plegado deja los tensores bit-idénticos en modo portable y de kernels, y conserva la copia más pequeña entre la plegada y la no plegada en float16 (esta última sería de 58,0 MB).

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k (etiquetas estándar de ImageNet).
- Extracción de features de imagen mediante el backbone RepViT, útil para transfer learning y tareas de visión aguas abajo.
- Inferencia en float16 con pesos parcialmente en float32, apta para CPU y GPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de texto, audio ni vídeo.
- No dispone de modo thinking ni de generación autoregresiva.

## Casos de uso

- Clasificación de imágenes en producción con restricciones de memoria: el fichero de 46,6 MB y el uso parcial de float16 permiten cargar el modelo en dispositivos con poca VRAM o RAM, clasificando imágenes en las 1000 clases de ImageNet.
- Backbone para transfer learning: se puede congelar o afinar el extractor RepViT para tareas de clasificación con pocas clases (por ejemplo, control de calidad industrial o clasificación de productos), sustituyendo la cabeza `head.` por una capa lineal nueva.
- Preprocesado y filtrado en pipelines de datos: usar el modelo para etiquetar automáticamente grandes lotes de imágenes y descartar o enrutar las que no interesan antes de un modelo mayor.
- Visión en dispositivos edge: al ser un modelo móvil y ligero, encaja en Raspberry Pi, Jetson Nano o móviles con runtime de ONNX o similar, siempre que se valide la conversión float16 en el runtime destino.
- Servicio de inferencia en CPU: para APIs de clasificación de baja latencia donde no hay GPU disponible, el menor tamaño del checkpoint reduce el tiempo de carga y la huella de memoria.
- Baseline y comparación de arquitecturas: sirve como referencia reproducible de RepViT m1.5 en float16 para experimentos de eficiencia y precisión frente al original en float32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de accuracy top-1/top-5 ni latencias para esta conversión; solo documenta el proceso de plegado y conversión y los tamaños de fichero.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint ocupa 46,6 MB y el modelo es un clasificador de imágenes pequeño, por lo que cabe holgadamente en cualquier GPU con al menos 1 GB de memoria libre.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o profesional (A100, H100) es sobredimensionada; el modelo está pensado para CPU y edge.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales, e incluso en iGPU y CPUs.
- Opciones de despliegue: la librería declarada es `fastforks`; también puede cargarse con timm si se respetan los nombres de claves y los tensores plegados, o exportarse a ONNX para runtimes de inferencia. No hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| repvit-m1-5-dist-450e-in1k-fp16 (este) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (fastforks) |
| timm/repvit_m1_5.dist_450e_in1k (original float32) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |
| Otras variantes RepViT de timm (m0.9, m2.3, etc.) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |

La comparación con alternativas de la misma categoría (MobileNetV3, EfficientNet-B0, etc.) no está disponible en la información proporcionada; no se han publicado métricas de accuracy ni latencia para esta conversión.

## Limitaciones y advertencias

- Es una conversión de pesos, no un modelo reentrenado: hereda los sesgos y limitaciones del checkpoint original de timm, incluidos los sesgos de las clases de ImageNet.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de la distribución de ImageNet.
- El modelo solo clasifica en las 1000 clases de ImageNet-1k; no es un modelo de propósito general ni de texto.
- La conversión float16 puede introducir diferencias numéricas frente al original en algunos tensores; el autor documenta que mantiene en float32 los tensores sensibles, pero no publica una comparación de precisión top-1 frente al original.
- El proyecto fastforks no está afiliado a los autores del modelo base; la responsabilidad de validar la conversión en el runtime de destino recae en el usuario.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del checkpoint original de timm y de los datos de entrenamiento (ImageNet-1k) para el caso de uso concreto.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el pipeline no está declarado; no hay garantía de mantenimiento ni de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/repvit-m1-5-dist-450e-in1k-fp16
- Modelo base: https://huggingface.co/timm/repvit_m1_5.dist_450e_in1k
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Herramienta de conversión: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Script de conversión: `tools/convert_fp16.py` del repositorio fastforks (commit `2d336cac4`)
