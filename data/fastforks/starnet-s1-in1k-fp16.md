# fastforks/starnet-s1-in1k-fp16

## Resumen

`fastforks/starnet-s1-in1k-fp16` es una conversión a precisión mixta (FP16) del checkpoint `timm/starnet_s1.in1k`, un modelo de visión por computador de la familia StarNet entrenado por los autores del artículo "Rewrite the Stars" y distribuido a través de la librería `timm`. No es un modelo de lenguaje: es un backbone de visión convolucional pensado para tareas de clasificación de imágenes (ImageNet-1k) y, por extensión, para servir de extractor de características en pipelines de visión.

El modelo original pesa 11,54 MB en `safetensors` y esta conversión lo reduce a 5,78 MB manteniendo vectores y tensores sensibles a la precisión en FP32. La conversión se realizó sin reentrenamiento, mediante un script que pliega 35 capas BatchNorm en las capas adyacentes y redondea el resto a FP16. La validación reportada por el autor indica que, en una RTX 5060 Ti cargando el checkpoint original en CUDA FP16, esta copia produce tensores de salida y resultados golden idénticos en los modos "portable" (169 tensores, 1 llamada golden) y "kernels" (202 tensores, 2 llamadas golden).

Es relevante ahora por su tamaño extremadamente reducido (menos de 6 MB), lo que lo hace adecuado para despliegues en dispositivos con recursos muy limitados o para reducir el coste de descarga y almacenamiento en entornos con muchos modelos. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional StarNet (backbone de visión, variante s1) |
| Parametros totales | No disponible (peso del checkpoint: 5,78 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 con vectores y tensores sensibles en FP32 (precisión mixta) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | timm/starnet_s1.in1k |
| Libreria | fastforks |
| Tamano del repo | 0,0 GB (reportado por Hugging Face) |

## Arquitectura y entrenamiento

StarNet es una arquitectura convolucional de visión presentada en el artículo "Rewrite the Stars" (ma-xu/Rewrite-the-Stars). La variante `s1` corresponde a la configuración más pequeña de la familia, entrenada sobre ImageNet-1k (`in1k`) para clasificación de imágenes. El checkpoint original fue entrenado por los autores del artículo y distribuido por `timm`.

Esta ficha corresponde a una conversión de precisión, no a un entrenamiento nuevo. El proceso aplicado por FastForks consiste en: (1) plegar 35 capas BatchNorm en las capas convolucionales adyacentes usando la misma aritmética que el loader de inferencia; (2) comprobar qué pliegues funcionan en ambos modos CUDA (portable y kernels) y conservar el checkpoint exacto más pequeño; (3) redondear a FP16 los tensores restantes, dejando en FP32 los vectores y los tensores sensibles a la precisión. El script de conversión (`convert_fp16.py`) utiliza metadatos BatchNorm propios de FastForks y requiere un loader compatible de FastForks; para uso general se recomienda el checkpoint original.

## Capacidades

- Clasificación de imágenes sobre las 1.000 clases de ImageNet-1k (tarea para la que fue entrenado el modelo base).
- Extracción de características visuales para tareas downstream (detección, segmentación, recuperación de imágenes) usando el backbone congelado o fine-tuning.
- Inferencia en FP16 en GPU CUDA con resultados idénticos al checkpoint original cargado en FP16, según la validación del autor.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni visión generativa: es exclusivamente un modelo discriminativo de visión.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en el borde: con menos de 6 MB de pesos, el modelo cabe en microcontroladores con NPU o en dispositivos móviles para clasificar imágenes en local sin conexión.
- Filtrado previo en pipelines de datos: usar el modelo como clasificador rápido para etiquetar o descartar imágenes en un dataset antes de pasarlas a un modelo mayor, reduciendo el coste computacional.
- Extracción de embeddings para búsqueda visual: emplear las características intermedias del backbone para construir índices de recuperación de imágenes por similitud en catálogos pequeños o medianos.
- Prototipado de modelos de visión: servir como baseline ligero en experimentos de fine-tuning sobre datasets propios de clasificación con pocas clases.
- Control de calidad en líneas de producción: clasificación binaria o multiclase de imágenes de cámara en entornos industriales donde el presupuesto de memoria y latencia es muy ajustado.
- Módulo de visión en sistemas embebidos: integrar el backbone en aplicaciones de robótica o domótica que requieren detección de objetos o escenas con un consumo de memoria mínimo.
- Reducción de huella de almacenamiento: en registries con cientos de modelos, sustituir el checkpoint original por esta versión FP16 reduce a la mitad el espacio ocupado sin pérdida de precisión en inferencia CUDA FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una validación de equivalencia numérica frente al checkpoint original en una RTX 5060 Ti:

| Modo | Tensores | Llamadas golden | Resultado |
|---|---:|---:|---|
| portable | 169 | 1 | Tensores y salidas golden idénticos al original en CUDA FP16 |
| kernels | 202 | 2 | Tensores y salidas golden idénticos al original en CUDA FP16 |

No se proporcionan métricas de precisión (top-1, top-5) sobre ImageNet-1k ni latencias medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP16, dado que el checkpoint pesa 5,78 MB y la variante `s1` es la más pequeña de la familia StarNet.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA FP16; el autor validó en una RTX 5060 Ti. También es viable en GPUs de gama baja (GTX 1650, RTX 3050) y en aceleradores integrados.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer con CUDA, y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el checkpoint está en `safetensors` y requiere un loader compatible con FastForks para aprovechar los metadatos BatchNorm plegados; para uso general se recomienda el checkpoint original de `timm`, desplegable con PyTorch, ONNX Runtime o TensorRT.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/starnet-s1-in1k-fp16 | 5,78 MB (FP16) | No aplica | Clasificación de imágenes (ImageNet-1k) | Apache-2.0 | Hugging Face |
| timm/starnet_s1.in1k | 11,54 MB (checkpoint original) | No aplica | Clasificación de imágenes (ImageNet-1k) | Apache-2.0 | Hugging Face / timm |
| Otras variantes StarNet (s0, s2, s3, s4) | No disponible en la información | No aplica | Clasificación de imágenes (ImageNet-1k) | Apache-2.0 | timm |

La comparativa se limita a la familia StarNet porque la información proporcionada no incluye datos de modelos alternativos de visión de tamaño comparable. No se dispone de métricas de precisión para comparar rendimiento entre variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado solo con ImageNet-1k, hereda los sesgos de ese dataset (predominio de clases occidentales, sesgos de género y etnia en las etiquetas).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en imágenes fuera de la distribución de ImageNet-1k.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene ventana de contexto; su dominio es exclusivamente visual y las etiquetas son las 1.000 clases de ImageNet-1k en inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no hay restricciones adicionales documentadas.
- Caveat de producción: el script de conversión y los metadatos BatchNorm plegados son específicos de FastForks; usar este checkpoint con un loader genérico puede producir resultados incorrectos. Para producción con frameworks estándar (PyTorch, ONNX, TensorRT) se recomienda el checkpoint original `timm/starnet_s1.in1k`.
- El repositorio reporta 0 descargas y 0 likes, y un tamaño de repo de 0,0 GB, lo que sugiere que el artefacto puede no estar completamente subido o indexado; conviene verificar la integridad del archivo antes de usarlo.
- La validación de equivalencia se realizó en una única GPU (RTX 5060 Ti) y con una versión concreta de PyTorch (2.14.1+cu130); no hay garantía de equivalencia en otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/starnet-s1-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/starnet_s1.in1k
- Repositorio del artículo "Rewrite the Stars": https://github.com/ma-xu/Rewrite-the-Stars
- Repositorio de FastForks: https://github.com/kleinicke/fastforks
- Script de conversión FP16: https://github.com/kleinicke/fastforks/blob/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools/fp16_autokeep.py
- Checkpoint original (safetensors): https://huggingface.co/timm/starnet_s1.in1k/resolve/e3fbe6d1e24b6293fa6e7b897f380bd62f77e01f/model.safetensors
