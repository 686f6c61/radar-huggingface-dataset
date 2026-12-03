# LlamaPal/SPAN-Upscaler-MNN

## Resumen

SPAN-Upscaler-MNN es un par de modelos de superresolución de imagen (factores 2x y 4x) basados en la arquitectura SPAN (Swift Parameter-free Attention Network), distribuidos en formato MNN 3.6.2 con precisión FP16 para su ejecución offline en Android. Lo publica el autor LlamaPal bajo licencia Apache 2.0, y está pensado como componente de mejora fotográfica dentro de la aplicación LlamaPal Studio. El modelo no es un modelo de lenguaje: es un modelo image-to-image de reescalado y restauración de detalle.

La relevancia de esta ficha es acotada: se trata de una conversión de formato, no de un entrenamiento original. El autor indica explícitamente que los pesos proceden de un modelo ONNX upstream alojado en el repositorio notaneimu/onnx-image-models, y que todo el crédito corresponde a los autores originales de SPAN. El repositorio tiene un tamaño declarado de 0.0 GB, cero descargas y un like en el momento de la consulta, lo que sugiere un artefacto recién publicado y de difusión muy limitada.

SPAN se caracteriza por eliminar los parámetros de atención adicionales mediante un mecanismo de atención sin parámetros (parameter-free attention), lo que reduce el coste computacional frente a transformers de restauración de imagen más pesados. Al estar empaquetado en MNN FP16, el objetivo declarado es la inferencia en dispositivos móviles Android sin conexión a red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SPAN (Swift Parameter-free Attention Network) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | FP16 (MNN 3.6.2) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | MNN (Alibaba MNN 3.6.2, FP16) |
| Pipeline | image-to-image |
| Factores de escala | 2x y 4x |
| Plataforma objetivo | Android (offline) |
| Tamano del repo | 0.0 GB (declarado) |

## Arquitectura y entrenamiento

La arquitectura es SPAN, una red de superresolución de imagen que sustituye los bloques de atención con parámetros por un mecanismo de atención sin parámetros entrenables adicionales. Este diseño busca un equilibrio entre calidad de reconstrucción y coste de cómputo, lo que la hace adecuada para inferencia en hardware móvil. El modelo se distribuye en dos variantes, 2x y 4x, que cubren distintos factores de ampliación.

No se dispone de información sobre el dataset de entrenamiento, el número de imágenes o iteraciones, ni sobre si se aplicaron técnicas de destilación o ajuste fino posteriores. El autor indica únicamente que la conversión se realizó desde el ONNX upstream de notaneimu/onnx-image-models a MNN 3.6.2 en FP16. No hay evidencia en la información disponible de un proceso de entrenamiento propio por parte de LlamaPal; se trata de una conversión de formato con posible pérdida de precisión respecto al original en FP32.

## Capacidades

- Superresolución de imagen con factor de escala 2x.
- Superresolución de imagen con factor de escala 4x.
- Mejora de detalle y restauración de imágenes de baja resolución en un solo paso (single image super-resolution).
- Ejecución offline en Android mediante el runtime MNN.
- Inferencia en FP16, orientada a reducir el uso de memoria y acelerar el cómputo en GPU móvil.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No dispone de capacidades multilingües ni de generación de texto.
- No se documentan modos especiales (thinking, visión multimodal, audio) más allá del reescalado de imagen.

## Casos de uso

- Mejora de fotos en galería Android: el modelo 2x permite ampliar capturas de baja resolución antes de mostrarlas o compartirlas, ejecutándose en local gracias al runtime MNN y sin enviar imágenes a un servidor.
- Restauración de miniaturas y avatares: el 4x resulta adecuado para reconstruir carátulas, iconos o fotos de perfil pequeñas que se van a mostrar en pantallas de alta densidad, donde el reescalado bilineal produce artefactos visibles.
- Preprocesado para pipelines de OCR o visión: ampliar recortes de texto o regiones de interés antes de pasarlos a un modelo de reconocimiento puede mejorar la legibilidad, siempre que se valide el efecto real sobre la tarea final.
- Digitalización de documentos y fotos antiguas: el 2x y el 4x permiten aumentar la resolución de escaneos de baja calidad en un flujo offline dentro de una app de escaneo.
- Mejora previa a la impresión: ampliar imágenes pequeñas antes de imprimirlas en tamaños mayores, con la ventaja de que todo el procesamiento ocurre en el dispositivo.
- Integración en apps de edición fotográfica: como paso opcional del pipeline de edición (recorte, ampliación, ajuste), aprovechando que el formato MNN está pensado para despliegue móvil y no requiere backend.
- Prototipado de restauración de imagen en Android: sirve como referencia para medir latencia y consumo en dispositivos concretos antes de comprometerse con una arquitectura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de PSNR, SSIM, LPIPS ni comparaciones cuantitativas con otros upscalers, y tampoco se aportan datos de latencia o consumo en dispositivos Android concretos.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser un modelo de imagen en FP16 y orientado a móvil, la huella de memoria es reducida, pero no se publica una cifra concreta.
- GPU recomendadas: no disponible. El destino declarado es la GPU móvil de dispositivos Android a través de MNN; no se indican modelos de GPU de escritorio compatibles.
- Compatibilidad con GPU de consumo: no confirmada. No hay información sobre ejecución en RTX 4090, RTX 3090 u otras GPU de consumo mediante MNN u otro runtime.
- Opciones de despliegue: runtime Alibaba MNN 3.6.2 (formato nativo). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Factores | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPAN-Upscaler-MNN (este) | SPAN | 2x, 4x | MNN FP16 | Apache 2.0 | Hugging Face, repo de 0.0 GB |
| Upstream ONNX (notaneimu/onnx-image-models) | SPAN u otras | no disponible | ONNX | no disponible | Hugging Face |
| Real-ESRGAN | GAN (RRDB) | 2x, 4x | PyTorch, ONNX, NCNN | BSD-3-Clause (variantes) | Amplia |
| SwinIR | Transformer (Swin) | 2x, 3x, 4x, 8x | PyTorch | Apache 2.0 | Amplia |

La comparación cuantitativa con Real-ESRGAN o SwinIR no es posible con la información disponible, ya que no se publican métricas. La ventaja diferencial de esta variante es el empaquetado MNN FP16 listo para Android, frente a alternativas que requieren conversión adicional.

## Limitaciones y advertencias

- Artefacto de conversión, no un modelo entrenado por el publicador: el crédito y la responsabilidad sobre la calidad de los pesos corresponden a los autores upstream.
- Ausencia total de benchmarks: no hay evidencia publicada de calidad (PSNR, SSIM, LPIPS) que permita comparar con alternativas.
- Posible pérdida de precisión por la conversión a FP16 respecto al ONNX original; no se documenta una evaluación del impacto.
- Riesgo de artefactos típicos de superresolución: sobreenfoque, halos, texturas inventadas y alucinación de detalle en caras o texto, especialmente con el factor 4x.
- Sin información sobre sesgos: no se documenta la composición del dataset de entrenamiento ni posibles sesgos en la reconstrucción de rostros o escenas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo upstream y de los datos de entrenamiento originales, no documentada aquí.
- Repositorio con cero descargas y un único like: no hay validación comunitaria ni informes de uso en producción.
- Soporte limitado al runtime MNN y a Android; no se documenta compatibilidad con otros frameworks ni con servidores.
- El tamaño declarado del repositorio (0.0 GB) no permite estimar el peso real de los ficheros; verificar antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LlamaPal/SPAN-Upscaler-MNN
- Modelo ONNX upstream: https://huggingface.co/notaneimu/onnx-image-models
- Alibaba MNN (runtime): https://github.com/alibaba/MNN
- Repositorio de referencia de SPAN: no disponible en la información proporcionada.
