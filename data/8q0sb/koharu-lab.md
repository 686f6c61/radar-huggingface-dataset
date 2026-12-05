# 8q0sb/koharu-lab

## Resumen

koharu-lab es un repositorio consolidado de modelos públicos publicado por el usuario 8q0sb bajo licencia MIT. No se trata de un modelo de lenguaje generativo único, sino de un monorepo que agrupa checkpoints, pesos y artefactos auxiliares asociados al proyecto perennialtech/koharu, una herramienta de código abierto orientada al procesamiento de manga (inpainting de viñetas, detección de texto y manipulación de fuentes). El repositorio centraliza lo que antes eran varios repositorios separados del mismo autor.

El contenido principal son los checkpoints del generador `LaMaHaloGenerator` para tareas de inpainting en manga, junto con un encoder ConvNeXt-Small preentrenado en IN22k, características VGG16 congeladas y 14 fuentes japonesas de manga con licencia OFL. También incluye pesos archivados de un adaptador BF16 (`AnimaDualMaskLLLite`) y shards opacos de latentes del VAE de Qwen-Image, ambos en modo solo lectura.

Es relevante para desarrolladores que trabajen en pipelines de restauración y edición de manga, ya que concentra en un único punto de descarga los artefactos de entrenamiento e inferencia del ecosistema koharu. El repositorio ocupa 54,3 GB y los pesos se distribuyen en formato ONNX; no hay información sobre parámetros, contexto ni idiomas, ya que no es un modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoints de inpainting: `LaMaHaloGenerator`, encoder ConvNeXt-Small, adaptador `AnimaDualMaskLLLite`, VAE de Qwen-Image) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (se citan pesos BF16 en el adaptador archivado) |
| Idiomas soportados | No disponible (incluye 14 fuentes japonesas de manga) |
| Licencia | MIT |
| Formato de pesos | ONNX (repositorio); BF16 para el adaptador archivado |

## Arquitectura y entrenamiento

El repositorio no documenta una arquitectura de modelo de lenguaje. Los artefactos corresponden a componentes de un pipeline de visión por computador para manga: un generador de inpainting `LaMaHaloGenerator` (basado en la familia LaMa, con extensión "Halo"), un encoder ConvNeXt-Small inicializado con pesos IN22k y características VGG16 congeladas usadas probablemente como pérdida perceptual. El adaptador archivado `AnimaDualMaskLLLite` es un módulo BF16 de enmascaramiento dual, y los shards de latentes provienen del VAE de Qwen-Image.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelos). Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. Los exports de producción en ONNX y TensorRT-RTX se alojan en un repositorio separado (`8q0sb/koharu-onnx`).

## Capacidades

- Inpainting de viñetas de manga mediante el generador `LaMaHaloGenerator`.
- Extracción de características visuales con encoder ConvNeXt-Small preentrenado en IN22k.
- Cálculo de pérdidas perceptuales con características VGG16 congeladas.
- Enmascaramiento dual mediante el adaptador `AnimaDualMaskLLLite` (archivado, solo lectura).
- Manipulación de latentes del VAE de Qwen-Image a través de shards BF16 (archivado, solo lectura).
- Renderizado de texto japonés de manga con 14 fuentes OFL incluidas.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo conversacional.

## Casos de uso

- Restauración de páginas de manga: usar `LaMaHaloGenerator` para rellenar regiones enmascaradas (bocadillos, ruido, marcas) preservando el trazo original, aprovechando que el checkpoint está entrenado específicamente sobre dominios de manga.
- Limpieza de texto para traducción: combinar el inpainting con el adaptador de enmascaramiento para eliminar el texto japonés original antes de insertar la traducción, manteniendo la composición de la viñeta.
- Rotulación con tipografías auténticas: emplear las 14 fuentes OFL japonesas incluidas para reconstruir bocadillos con aspecto nativo tras la traducción.
- Investigación en modelos de inpainting: el encoder ConvNeXt-Small IN22k y las características VGG16 congeladas sirven como inicialización reproducible para experimentos de restauración de imágenes.
- Integración en pipelines de escaneo y digitalización: los exports ONNX permiten desplegar el inpainting en entornos de producción sin depender de PyTorch, facilitando su inclusión en herramientas de edición de manga.
- Reutilización de latentes de Qwen-Image: los shards BF16 archivados permiten a investigadores reproducir experimentos de manipulación latente sin regenerar los latentes desde cero.
- Base para herramientas de código abierto: al estar bajo MIT, el repositorio puede incorporarse en aplicaciones comerciales de edición de manga o cómics.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio (54,3 GB) sugiere que no todos los artefactos se cargan simultáneamente.
- GPU recomendadas: no disponibles. Al tratarse de exports ONNX y TensorRT-RTX, se espera compatibilidad con GPU NVIDIA, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada; el uso de TensorRT-RTX sugiere GPUs con soporte RTX, pero no hay datos de VRAM por checkpoint.
- Opciones de despliegue: ONNX Runtime y TensorRT-RTX (mencionados en la model card); los exports de producción están en el repositorio `8q0sb/koharu-onnx`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|
| koharu-lab (`LaMaHaloGenerator`) | Inpainting de manga | MIT | ONNX | Hugging Face |
| LaMa (original, Samsung AI) | Inpainting general | Apache 2.0 | PyTorch | GitHub / Hugging Face |
| Stable Diffusion inpainting | Inpainting generativo | CreativeML OpenRAIL-M | Safetensors | Hugging Face |
| MAT (Mask-Aware Transformer) | Inpainting de alta resolución | MIT (según implementación) | PyTorch | GitHub |

No se dispone de datos de rendimiento comparativo (PSNR, SSIM, FID) en la información proporcionada para establecer una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto ni generación conversacional; cualquier expectativa en ese sentido es incorrecta.
- La model card no documenta sesgos, tasas de alucinación ni evaluación de calidad del inpainting.
- Los artefactos de `archive/anima-decensor/` están marcados como solo lectura y podrían no ser compatibles con versiones futuras del pipeline.
- El repositorio mezcla pesos de entrenamiento, checkpoints y shards opacos; no hay garantía de que todos los artefactos sean utilizables de forma independiente.
- La licencia MIT permite uso comercial, pero los pesos de Qwen-Image subyacentes a los shards pueden estar sujetos a sus propias condiciones; conviene verificar antes de redistribuir.
- No se especifican idiomas soportados más allá de las fuentes japonesas incluidas.
- El tamaño del repositorio (54,3 GB) implica costes de descarga y almacenamiento considerables; no se ofrece información sobre descargas parciales o selección de subcarpetas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/8q0sb/koharu-lab
- Exports de producción ONNX / TensorRT-RTX: https://huggingface.co/8q0sb/koharu-onnx
- Proyecto principal en GitHub: https://github.com/perennialtech/koharu
- Monorepo de modelos en GitHub: https://github.com/perennialtech/koharu-lab
