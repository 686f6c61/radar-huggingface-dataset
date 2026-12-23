# alejandrocordon/sile-enhance-models

## Resumen

`sile-enhance-models` es un repositorio de modelos Core ML publicados por el usuario `alejandrocordon` que la aplicación Sile utiliza para mejorar fotografías mediante superresolución x4 completamente en dispositivo (iOS 17 o superior). El paquete incluye dos niveles de calidad: `alta`, basado en Real-HAT-GAN x4 (un transformer de atención híbrida con variante GAN para superresolución del mundo real), y `maxima`, basado en VOSR-1.4B one-step, un transformer de difusión generativo de 1.400 millones de parámetros que se muestrea en un solo paso.

El interés del repositorio radica en que empaqueta un pipeline de superresolución generativa moderna (encoder VAE de Qwen-Image, extractor de características DINOv2-L/14, DiT de 1.4B cuantizado a int8 y decoder VAE) como cuatro etapas Core ML independientes, ejecutables sin servidor de inferencia. Todos los archivos heredan la licencia Apache 2.0 de los proyectos upstream (HAT, VOSR, DINOv2, Qwen-Image y Wan 2.1).

El repositorio ocupa 1,8 GB y no registra descargas ni valoraciones en el momento de la consulta. No es un modelo de lenguaje: es un conjunto de modelos de imagen a imagen orientados a la restauración y el reescalado de fotografías de baja resolución o comprimidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos variantes: Real-HAT-GAN x4 (Hybrid Attention Transformer con discriminador GAN) y VOSR-1.4B one-step (DiT generativo de un paso con encoder/decoder VAE y features DINOv2) |
| Parametros totales | 1.4B en la variante `maxima` (DiT); no disponible para `alta` (Real-HAT-GAN) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen); tile de entrada 128x128 en `alta` y 512x512 en `maxima` |
| Tipos de cuantizacion | `alta`: fp16; `maxima`: DiT en int8 por canal (cómputo fp16), resto de etapas en fp16 |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | Apache 2.0 (heredada de los proyectos upstream) |
| Formato de pesos | Core ML (`.mlmodelc` empaquetado en zip), más `manifest.json` y `VOSR14B_latent_norm.json` |

## Arquitectura y entrenamiento

La variante `alta` proviene de XPixelGroup/HAT (Hybrid Attention Transformer), en su variante GAN para superresolución x4 del mundo real. Procesa la imagen por mosaicos de 128x128 píxeles RGB y produce salida de 512x512; las fotografías grandes se procesan mosaico a mosaico. Los pesos se distribuyen en fp16 (`RealHATGAN_x4_t128_fp16.mlmodelc.zip`, 39 MB).

La variante `maxima` proviene de cswry/VOSR, un modelo de superresolución generativo solo de visión, entrenado desde cero para restauración y muestreado en un único paso. Se ejecuta como cuatro etapas Core ML en orden: `vaeenc` (encoder VAE 2D de Qwen-Image, procedente del VAE de Wan 2.1, que convierte un mosaico 512x512 en un latente 16x64x64 normalizado con `VOSR14B_latent_norm.json`), `dino` (DINOv2 ViT-L/14 con bloques 0-17, entrada 448x448 normalizada con estadísticas ImageNet, que produce tokens 1x1024x1024), `dit` (transformer de difusión de 1.4B con pesos int8 por canal y cómputo fp16) y `vaedec` (decoder VAE 2D de Qwen-Image que reconstruye el mosaico 512x512). El mosaico de baja resolución de 128x128 se reescala a 512x512 antes de las etapas 1 y 2. El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; se trata de modelos de visión y esos datos no se detallan en la model card.

## Capacidades

- Superresolución x4 de imágenes: entrada 128x128 RGB, salida 512x512 por mosaico.
- Restauración de fotografías de baja resolución o comprimidas (reducción de artefactos y recuperación de detalle plausible).
- Procesamiento por mosaicos para fotografías de mayor tamaño que el tile de entrada.
- Ejecución 100 % en dispositivo en iOS 17 o superior mediante Core ML, sin envío de imágenes a servidores.
- Dos niveles de calidad seleccionables (`alta` y `maxima`) con distinto compromiso entre tamaño de descarga, velocidad y fidelidad generativa.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de texto.
- No incorpora modo de visión para comprensión de imágenes: es estrictamente un modelo de imagen a imagen.

## Casos de uso

- Mejora de fotos antiguas o de baja resolución en la app Sile: el usuario selecciona una imagen y el modelo la reescala x4 en el dispositivo con la variante `alta` (39 MB) o `maxima` (1,7 GB) según el nivel de calidad elegido.
- Restauración de capturas y fotos comprimidas: el pipeline reduce artefactos de compresión JPEG y recupera detalle en texturas, útil para archivos personales que no deben salir del teléfono.
- Procesamiento con privacidad por diseño: al ejecutarse íntegramente en Core ML sobre el dispositivo, encaja en escenarios donde no se permite enviar imágenes a servicios de inferencia externos.
- Ampliación de miniaturas para impresión o visualización en pantallas de alta densidad: el mosaico 512x512 de salida permite reconstruir imágenes mayores mediante procesamiento por bloques.
- Integración en apps iOS nativas: los `.mlmodelc` se cargan directamente con Core ML y el `manifest.json` permite gestionar descargas, versiones mínimas de iOS y verificación SHA-256.
- Evaluación comparativa de superresolución generativa frente a GAN: el repositorio ofrece ambas familias (GAN transformer y difusión de un paso) en el mismo formato, lo que facilita experimentos controlados sobre fidelidad frente a realismo.
- Prototipado de pipelines de restauración de imagen en investigación: las etapas separadas (`vaeenc`, `dino`, `dit`, `vaedec`) permiten inspeccionar latentes y características intermedias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio está orientado a inferencia en dispositivo (Apple Neural Engine/GPU de iPhone) y no publica cifras de memoria.
- GPU recomendadas: no aplica en el sentido habitual; el destino es hardware Apple con Core ML (iPhone con iOS 17 o superior). No se documentan requisitos para GPU de escritorio.
- Cabe en hardware de consumo: sí, en iPhone compatible con iOS 17; la variante `alta` ocupa 39 MB y la `maxima` unos 1,7 GB de descarga.
- Opciones de despliegue: Core ML en iOS 17 o superior; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles; la model card indica únicamente que VOSR es lento en teléfonos y que la app limita el tamaño de entrada para esa variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tile | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Real-HAT-GAN x4 (`alta`) | No disponible | Tile 128x128 -> 512x512 | GAN transformer de superresolución | Apache 2.0 | Core ML, iOS 17+ |
| VOSR-1.4B one-step (`maxima`) | 1.4B (DiT) | Tile 512x512 | Difusión generativa de un paso | Apache 2.0 | Core ML, iOS 17+ |
| HAT original (XPixelGroup) | No disponible | Configurable | Transformer de atención híbrida | Apache 2.0 | PyTorch, código abierto |
| VOSR original (cswry/VOSR) | 1.4B | No disponible | Difusión generativa de un paso | Apache 2.0 | PyTorch, Hugging Face |

La comparativa se limita a los proyectos upstream citados en la model card, ya que no se dispone de datos de benchmarks ni de otros modelos de referencia en la información proporcionada.

## Limitaciones y advertencias

- VOSR es generativo: los rostros y el texto pueden no ser fieles, ya que sintetiza detalle plausible y distintas ejecuciones o el ruido pueden alterar rasgos finos como la expresión facial.
- Real-HAT-GAN es un modelo GAN: afila y sintetiza textura, y los rostros y el texto pequeño pueden salir distorsionados.
- Ninguno de los dos es un modelo de restauración de rostros; no son aptos para uso forense, médico, de identificación ni como evidencia.
- VOSR es grande (unos 1,7 GB de descarga) y lento en teléfonos; la app limita el tamaño de entrada para esa variante.
- Requiere iOS 17 o superior; no se documenta compatibilidad con otras plataformas.
- La licencia Apache 2.0 se hereda de los proyectos upstream; conviene revisar `LICENSES/` y `NOTICE` para conocer las atribuciones y las modificaciones declaradas antes de un uso comercial.
- El repositorio no registra descargas ni valoraciones, por lo que no hay evidencia pública de uso en producción.
- No se documentan sesgos conocidos ni comportamiento multilingüe, al no tratarse de un modelo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/alejandrocordon/sile-enhance-models
- HAT (XPixelGroup): https://github.com/XPixelGroup/HAT
- VOSR (cswry): https://github.com/cswry/VOSR
- VOSR en Hugging Face: https://huggingface.co/CSWRY/VOSR
- DINOv2 (facebookresearch): https://github.com/facebookresearch/dinov2
- Qwen-Image: https://huggingface.co/Qwen/Qwen-Image
- Wan 2.1: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B
- Wan 2.1 (repositorio): https://github.com/Wan-Video/Wan2.1
- Paper HAT (arXiv:2309.05239): https://arxiv.org/abs/2309.05239
- Paper DINOv2 (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
- Paper VOSR (arXiv:2604.03225): https://arxiv.org/abs/2604.03225
- Paper Qwen-Image (arXiv:2508.02324): https://arxiv.org/abs/2508.02324
