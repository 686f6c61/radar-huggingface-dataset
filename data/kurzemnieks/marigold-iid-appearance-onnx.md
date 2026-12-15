# kurzemnieks/marigold-iid-appearance-onnx

## Resumen

Marigold IID Appearance v1-1 es un modelo de descomposición intrínseca de imágenes (intrinsic image decomposition) desarrollado por el grupo PRS de la ETH Zürich (Bingxin Ke, Kevin Qu, Tianfu Wang, Nando Metzger, Shengyu Huang, Bo Li, Anton Obukhov y Konrad Schindler). A partir de una única fotografía estima tres propiedades de apariencia: albedo (reflectancia difusa), rugosidad (roughness) y metalicidad (metallicity), lo que permite separar la iluminación de los materiales de la escena.

Esta ficha corresponde a una exportación a ONNX en fp16 realizada por el usuario kurzemnieks para el compositor gratuito ReComp, que ejecuta los grafos con ONNX Runtime (DirectML en Windows). No se ha reentrenado ni modificado nada: los pesos son los originales de `prs-eth/marigold-iid-appearance-v1-1` (revisión `e7280a0a0fc5a0df0b36050882b3d8b77da22fd9`, variante fp16) convertidos de formato.

El modelo deriva de Stable Diffusion 2 de Stability AI, adaptado mediante la metodología Marigold para tareas de análisis de imagen en lugar de generación. Su relevancia práctica está en pipelines de renderizado, composición y edición de imagen donde se necesita estimar materiales y albedo de forma rápida y ligera (86 ms por fotograma a 1 paso en una RTX 5090 con DirectML).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión (derivada de Stable Diffusion 2) con VAE encoder/decoder; exportada como tres grafos ONNX independientes |
| Parametros totales | No disponible de forma explícita; el grafo `unet.onnx` ocupa 1,73 GB en fp16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen); entrada con alto y ancho libres, múltiplos de 8 |
| Tipos de cuantizacion | Solo fp16 (grafos ONNX en fp16, opset 17) |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | ONNX (fp16, opset 17): `vae_encode.onnx` 68 MB, `unet.onnx` 1,73 GB, `vae_decode.onnx` 99 MB |

## Arquitectura y entrenamiento

El modelo es una adaptación de Stable Diffusion 2 al paradigma Marigold: en lugar de generar imágenes, se reutiliza el UNet de difusión como estimador de propiedades de imagen. La exportación ONNX descompone la inferencia en tres grafos: un `vae_encode` que convierte la imagen RGB (escala -1..1) en un latente 1x4xhxw (ya multiplicado por 0,18215); un `unet` que recibe el latente de imagen concatenado con los latentes objetivo (12 canales en total) y un timestep, y predice v-prediction para los dos latentes objetivo (8 canales); y un `vae_decode` que reconstruye las salidas (el ÷ 0,18215, el clip a -1..1 y el cambio a 0..1 están dentro del grafo).

El UNet se trazó con un tamaño de latente de 81 x 96 (no múltiplo de 8) para que los bloques de up-sampling tomen su tamaño de salida de los tensores skip, permitiendo cualquier `h` y `w`. La atención se exporta como operaciones ONNX planas (fusionarla con el transformer optimizer de ONNX Runtime no cambió la velocidad en DirectML). El embedding CLIP de prompt vacío (1x2x1024) está incrustado como constante en `unet.onnx`, por lo que no se necesita text encoder. La inferencia usa DDIM con espaciado *trailing* y v-prediction entre 1 y 4 pasos (1 es el más estable), con timesteps `round(arange(1000, 0, -1000/n)) - 1` y betas escaladas-lineales de SD2 (0,00085 a 0,012, 1000 pasos). No se dispone de datos sobre el conjunto de entrenamiento ni sobre el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Estimación de albedo (target 0): salida sRGB codificada en rango 0..1, pensada para decodificarse a lineal en pipelines scene-linear.
- Estimación de material (target 1): rugosidad en el canal R y metalicidad en el canal G, ambos lineales en 0..1; el canal B no se usa.
- Entrada de imagen única (image-to-image) con alto y ancho libres en múltiplos de 8.
- Inferencia en 1 a 4 pasos de DDIM; 1 paso es la opción más estable.
- Consistencia temporal para vídeo: usar el mismo ruido gaussiano en todos los fotogramas de un plano reduce el parpadeo.
- Ejecución con ONNX Runtime (DirectML en Windows) y fijación de dimensiones libres por nombre (`H`, `W`, `h`, `w`, `n`).
- No dispone de generación de texto, tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Composición de imagen (ReComp y similares): el modelo es el backend de descomposición del compositor gratuito ReComp, que lo ejecuta con ONNX Runtime/DirectML; permite separar albedo y materiales para recomponer escenas con nueva iluminación.
- Relighting en pipelines de render: al obtener albedo y material por separado, se puede reiluminar una fotografía sin volver a capturarla, útil en previsualización de producto o arquitectura.
- Edición de materiales en postproducción: modificar rugosidad o metalicidad de una superficie (por ejemplo, convertir un acabado mate en metálico) actuando directamente sobre los canales R y G del target de material.
- Procesado de vídeo con coherencia temporal: reutilizando el mismo ruido por plano y 1 paso de DDIM se obtiene una descomposición estable a 86 ms por fotograma a 768 x 432 en RTX 5090, apta para vídeo de corta duración.
- Integración en herramientas de escritorio sin Python: los grafos ONNX permiten incrustar la inferencia en aplicaciones nativas vía ONNX Runtime, sin dependencias de diffusers ni de PyTorch.
- Prototipado de investigación en descomposición intrínseca: la exportación reproduce el pipeline de diffusers 0.43 (`MarigoldIntrinsicsPipeline`) con una diferencia media de 0,0008 a 0,0012 y máxima de 0,065 en fp16, lo que sirve como referencia reproducible.
- Aumento de datos sintéticos: generar pares imagen/albedo/material para entrenar modelos de visión o de renderizado inverso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proporcionados son de velocidad y fidelidad de la exportación:

| Metrica | Valor |
|---|---|
| Diferencia media frente a diffusers 0.43 (fp16, 3 fotogramas, 1/2/4 pasos) | 0,0008 a 0,0012 |
| Diferencia maxima frente a diffusers 0.43 | 0,065 |
| Latencia por fotograma a 768 x 432, RTX 5090 con DirectML, 1 paso | 86 ms |
| Latencia por fotograma a 768 x 432, RTX 5090 con DirectML, 4 pasos | 153 ms |
| Memoria GPU maxima a 768 x 648 | ~9 GB |

## Requisitos de hardware

- VRAM estimada: ~9 GB de pico a 768 x 648 según el autor; el repo pesa 1,9 GB (68 MB + 1,73 GB + 99 MB en fp16 más ficheros auxiliares).
- GPU recomendadas: RTX 5090 con DirectML es la única configuración medida por el autor (86 ms a 1 paso, 153 ms a 4 pasos a 768 x 432). Cualquier GPU con soporte DirectML o CUDA y al menos ~9 GB de VRAM debería poder ejecutar los grafos; no hay datos medidos en otras GPU.
- Cabe en GPU de consumo: sí, en tarjetas con ~9 GB de VRAM o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090); no se han publicado mediciones en estas.
- Opciones de despliegue: ONNX Runtime (DirectML en Windows, CUDA o CPU en otras plataformas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 86 ms/fotograma a 1 paso y 153 ms/fotograma a 4 pasos en RTX 5090 con DirectML a 768 x 432; throughput no publicado.
- Advertencia de DirectML: una sesión que ha ejecutado primero un tamaño menor puede fallar al ejecutar uno mayor (el texto de la model card se corta en ese punto); conviene fijar las dimensiones por nombre o crear sesiones separadas por resolución.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marigold IID Appearance v1-1 ONNX (este) | UNet 1,73 GB fp16 + VAE 167 MB | Imagen, H y W libres múltiplos de 8 | 86 ms/fotograma a 768 x 432 en RTX 5090 (1 paso) | CreativeML Open RAIL++-M | Hugging Face (ONNX) |
| prs-eth/marigold-iid-appearance-v1-1 | Pesos originales (diffusers, fp16/fp32) | Imagen, pipeline `MarigoldIntrinsicsPipeline` | Diferencia de 0,0008-0,0012 frente a esta exportación | CreativeML Open RAIL++-M | Hugging Face |
| Marigold (depth, CVPR 2024) | Misma base SD2 adaptada | Imagen, estimación de profundidad | No disponible en esta información | CreativeML Open RAIL++-M | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos de descomposición intrínseca en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Stable Diffusion 2 hereda las restricciones de uso de la licencia.
- Riesgo de alucinación: no aplica en el sentido de texto, pero la estimación de albedo y material es probabilística y puede producir artefactos en superficies ambiguas o iluminación extrema; no hay evaluación publicada de precisión.
- Limitaciones de resolución: alto y ancho deben ser múltiplos de 8; el flujo recomendado redimensiona el lado largo a 768 y rellena con repetición de borde. El UNet se trazó a 81 x 96 y hay un fallo conocido en DirectML en `up_blocks.1/Concat` para tamaños no múltiplos de 8 si el trazado se hace a múltiplos de 8.
- Consistencia temporal: en vídeo, usar ruido distinto por fotograma provoca parpadeo; se recomienda el mismo ruido por plano.
- Restricciones de licencia: CreativeML Open RAIL++-M permite uso comercial y redistribución, pero impone las restricciones de uso del Attachment A (usos ilícitos, explotación de menores, desinformación, datos personales dañinos, difamación, decisiones automatizadas que perjudiquen derechos legales, discriminación, explotación de vulnerabilidades, consejo médico, predicciones de justicia/inmigración/asilo). Al redistribuir hay que incluir las restricciones como término exigible, entregar la licencia a los usuarios e indicar los cambios realizados.
- Salidas: el licenciante no reclama derechos sobre las salidas, pero el usuario es responsable de ellas.
- Producción: el texto de la model card está cortado en la advertencia sobre DirectML, por lo que puede haber más caveats no visibles; conviene revisar el README completo antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kurzemnieks/marigold-iid-appearance-onnx
- Modelo base: https://huggingface.co/prs-eth/marigold-iid-appearance-v1-1
- Paper Marigold (arXiv 2505.09358): https://arxiv.org/abs/2505.09358
- Paper Repurposing Diffusion-Based Image Generators for Monocular Depth Estimation (CVPR 2024): no disponible en la información proporcionada
- Licencia CreativeML Open RAIL++-M: fichero `LICENSE` en el repositorio
- ReComp (compositor gratuito que usa estos grafos): no disponible en la información proporcionada
