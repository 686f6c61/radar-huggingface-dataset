# Libroka/deepfillv2

## Resumen

DeepFill v2 (Places2) en formato ONNX es una exportación estática del modelo de inpainting de imagen libre (free-form) propuesto en el paper *Free-Form Image Inpainting with Gated Convolution* (Yu et al., 2019). Lo publica el usuario Libroka en Hugging Face a partir de la reimplementación en PyTorch de nipponjo, que a su vez convierte los pesos oficiales de Places2 de la implementación en TensorFlow de Jiahui Yu.

El modelo resuelve la tarea de rellenar regiones arbitrarias de una imagen (máscaras binarias de cualquier forma) generando contenido visualmente coherente con el contexto. Su innovación principal es el uso de convoluciones con compuerta (Gated Conv), que permiten al modelo aprender dinámicamente qué píxeles son válidos y cuáles deben reconstruirse, evitando artefactos típicos de las convoluciones parciales.

La relevancia práctica de esta ficha radica en el formato: es un único fichero ONNX de 17,3 MB con formas fijas de 512×512, sin ejes dinámicos y con preprocesado y postprocesado integrados en el grafo, de modo que puede ejecutarse en CPU, en onnxruntime-web (WASM y WebGPU) y completamente en el navegador. No requiere GPU ni framework de deep learning en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepFill v2 / Gated Convolution II (encoder-decoder con convoluciones con compuerta y bloques de contexto) |
| Parametros totales | no disponible (fichero ONNX de 17.348.318 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada fija 512×512) |
| Tipos de cuantizacion | FP32 (no se distribuyen variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other (hereda las condiciones de uso de los repositorios upstream; orientado a investigación y uso personal) |
| Formato de pesos | ONNX (opset 17, simplificado con onnxsim, formas estáticas) |

## Arquitectura y entrenamiento

DeepFill v2 es una red generadora de tipo encoder-decoder con dos componentes característicos: convoluciones con compuerta (Gated Convolution), que multiplican una rama de features por una máscara aprendida para decidir qué información propagar, y bloques de contexto (contextual attention) que copian parches relevantes del resto de la imagen. El modelo se entrenó originalmente en PyTorch/TensorFlow sobre Places2 para inpainting de forma libre, y se describe en el paper de Yu et al. (2019, arXiv:1806.03589).

La exportación ONNX envuelve al generador con el pre y postprocesado: la red interna espera entradas escaladas a [-1, 1] y un tensor de 5 canales (`image_masked + ones + mask`), pero el grafo ONNX expone directamente `image` [1,3,512,512] en [0,1] y `mask` [1,1,512,512] binaria, y devuelve la imagen ya compuesta (`out = image * (1 - mask) + inpainted * mask`). Se exportó con `torch.onnx.export` (exportador legacy, opset 17) y se simplificó con onnxsim, sin ejes dinámicos; las dimensiones están fijadas a 512×512. Se restringieron los operadores a los soportados por onnxruntime-web (WASM y WebGPU), excluyendo `ExtractImagePatches`, para garantizar ejecución íntegra en el navegador. No se documentan en la información disponible detalles de RLHF/DPO ni composición exacta del dataset de entrenamiento más allá de Places2.

## Capacidades

- Inpainting de imagen de forma libre con máscaras binarias arbitrarias.
- Composición automática del resultado: los píxeles fuera de la máscara permanecen inalterados.
- Inferencia en CPU con onnxruntime Python y en navegador con onnxruntime-web (WASM y WebGPU).
- Entrada y salida en espacio RGB [0,1] NCHW con tamaño fijo 512×512.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades de visión general, audio nithinking mode.
- Multilingüismo no aplica: no procesa texto.

## Casos de uso

- Eliminación de objetos en fotografías de usuario: se aplica una máscara sobre el objeto no deseado y el modelo reconstruye el fondo con coherencia de contexto; funciona bien en escenarios tipo Places2 (paisajes, interiores, escenas naturales).
- Herramienta de edición en el navegador: gracias a la ejecución con onnxruntime-web WASM/WebGPU, se puede integrar en una webapp de retoque sin enviar la imagen al servidor, reduciendo costes y problemas de privacidad.
- Relleno de regiones ocultas en pipelines de visión por computadora: por ejemplo, tapar logos, marcas de agua o zonas censuradas antes de entrenar otros modelos.
- Restauración de imágenes con áreas dañadas o faltantes: se usa el modelo para completar huecos simples en 512×512 previo redimensionado del recorte.
- Generación de datos sintéticos para aumentación: se enmascaran regiones aleatorias de imágenes de entrenamiento y se generan variantes para robustecer clasificadores.
- Prototipado educativo de inpainting: al ser un ONNX pequeño (~17 MB) con contrato de entrada sencillo, sirve para demostrar inpainting en un cuaderno o en una demo web sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: la inferencia en FP32 de un grafo de ~17 MB de pesos supone menos de 1 GB de memoria de trabajo; en la práctica funciona en CPU con pocos cientos de MB. Cifra exacta no disponible.
- GPU recomendadas: no disponibles. Dado el tamaño, cualquier GPU con soporte ONNX Runtime (e.g., RTX 3060/4090, A100, H100) puede ejecutarlo; no hay datos de rendimiento específicos.
- Cabe en GPU consumer: sí, con amplio margen (no se especifica throughput ni latencia).
- Opciones de despliegue: onnxruntime (CPU/CUDA), onnxruntime-web (WASM y WebGPU). No hay ficheros GGUF para llama.cpp ni para Ollama al tratarse de un modelo de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de fichas comparables en la información proporcionada. Alternativas de inpainting (LaMa, MAT, AOT-GAN, Stable Diffusion inpainting) no se han medido ni documentado aquí, por lo que no se ofrece comparación cuantitativa.

## Limitaciones y advertencias

- Resolución fija 512×512 sin ejes dinámicos: imágenes mayores requieren redimensionado y recorte manual.
- Formato ONNX estático: no admite procesamiento por lotes ni otras resoluciones.
- Licencia "other": hereda las condiciones de los repositorios upstream (nipponjo/deepfillv2-pytorch y JiahuiYu/generative_inpainting), orientadas a investigación y uso personal. Las condiciones exactas para uso comercial deben verificarse en los repositorios originales antes de desplegar en producción.
- Riesgo de reconstrucciones visualmente plausibles pero incorrectas: el modelo genera contenido sintético en la máscara, no recupera la información original.
- Calidad dependiente de la máscara: máscaras muy grandes o de formas inusuales pueden degradar el resultado.
- No es un modelo de lenguaje: no maneja texto, tool calling ni idiomas.
- Sesgos: al entrenarse sobre Places2, su dominio está sesgado hacia escenas naturales y datos de esa base de datos; no se documenta análisis de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/Libroka/deepfillv2
- Paper: https://arxiv.org/abs/1806.03589
- Reimplementación PyTorch y conversión de pesos: https://github.com/nipponjo/deepfillv2-pytorch
- Implementación original en TensorFlow: https://github.com/JiahuiYu/generative_inpainting/tree/v2.0.0
- Convertidor ONNX simplicado: https://github.com/da2ce7/onnx-simplifier
