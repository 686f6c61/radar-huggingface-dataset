# Lusqueta/openvitro-sd15-inpaint-int8

## Resumen

Openvitro SD1.5 Inpaint INT8 es una conversión cuantizada del modelo Stable Diffusion 1.5 Inpainting (Runway, Stability AI y CompVis), publicada por el usuario Lusqueta bajo el identificador `Lusqueta/openvitro-sd15-inpaint-int8`. Su propósito es ejecutar inpainting guiado por texto directamente en dispositivos Android dentro de la aplicación Openvitro, sin depender de servidores externos. Para ello, el autor parte de una conversión ONNX en fp16 y aplica cuantización dinámica int8 a los módulos `unet` y `text_encoder`, manteniendo los codificadores y decodificadores VAE en fp32.

El resultado es un repositorio de 1,4 GB distribuido en cuatro grafos ONNX independientes (text encoder, UNet, VAE encoder y VAE decoder) con entradas y salidas en fp32, lo que permite integrarlo en runtimes ONNX embebidos sin necesidad de infraestructura GPU dedicada. El modelo no incorpora reentrenamiento alguno: hereda íntegramente los pesos y la arquitectura de Stable Diffusion 1.5 Inpainting, por lo que su calidad depende del modelo original y de la degradación introducida por la cuantización.

La relevancia de esta ficha radica en que ejemplifica el patrón de despliegue local de modelos generativos en móvil: cuantización post-entrenamiento, formato ONNX y resolución reducida (hasta aproximadamente 384 px) para contener el coste computacional. Es una pieza de ingeniería de distribución más que una contribución algorítmica, y debe evaluarse con ese marco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 Inpainting (UNet con 9 canales de entrada, VAE y text encoder CLIP), exportada a ONNX |
| Parametros totales | No disponible (el repositorio no publica recuento; el modelo base SD1.5 ronda los 860 M en UNet, si bien este dato no se confirma en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el text encoder CLIP de SD1.5 limita a 77 tokens, dato del modelo base no confirmado en la model card) |
| Tipos de cuantizacion | Cuantización dinámica int8 (pesos uint8) en `unet` y `text_encoder` mediante `onnxruntime.quantization.quantize_dynamic` 1.24.4; `vae_encoder` y `vae_decoder` en fp32; entradas y salidas en fp32 |
| Idiomas soportados | No disponible |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | ONNX (`text_encoder/model.onnx`, `unet/model.onnx`, `vae_encoder/model.onnx`, `vae_decoder/model.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es la de Stable Diffusion 1.5 Inpainting sin modificaciones estructurales: un UNet de difusión que recibe 9 canales (latente ruidoso, máscara y imagen enmascarada), un text encoder CLIP y un VAE con encoder y decoder separados. La model card indica que las entradas y salidas mantienen la misma interfaz que `StableDiffusionInpaintPipeline` de diffusers, lo que facilita la sustitución del pipeline estándar por los grafos ONNX en un runtime embebido.

No hubo entrenamiento nuevo ni ajuste fino. El proceso descrito es puramente de conversión y compresión: partida de la revisión `a612b433` de `RanaLLC/stable-diffusion-v1-5-inpainting-onnx-fp16`, conversión de fp16 a fp32 en todos los módulos y cuantización dinámica int8 de `unet` y `text_encoder` (operadores MatMul, Gemm y Conv). El autor advierte explícitamente que la cuantización degrada la calidad por encima de unos 384 px, lo que constituye la restricción operativa más relevante del artefacto.

## Capacidades

- Inpainting guiado por texto: rellena una región enmascarada de una imagen a partir de una descripción textual, con la interfaz de 9 canales del pipeline de inpainting de SD1.5.
- Generación imagen a imagen: la etiqueta de pipeline es `image-to-image`, por lo que admite flujos de transformación de imagen existente además de la máscara.
- Ejecución local en Android: el formato ONNX y la cuantización int8 están pensados para inferencia en el dispositivo mediante ONNX Runtime.
- Integración con diffusers: las firmas de entrada y salida replican las del `StableDiffusionInpaintPipeline`, lo que simplifica la adaptación del código existente.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modalidades de audio o vídeo: no son capacidades de un modelo de difusión de imagen.
- Capacidades multilingües: no documentadas; el comportamiento del text encoder CLIP con prompts en distintos idiomas no se especifica en la información disponible.

## Casos de uso

- Edición de fotos en Android sin conexión: la aplicación Openvitro usa el modelo para eliminar un objeto o rellenar una zona de una foto a partir de una descripción escrita, ejecutando toda la inferencia en el dispositivo y evitando enviar imágenes a un servidor.
- Prototipado de funciones de retoque en apps móviles: un equipo puede integrar los cuatro grafos ONNX en ONNX Runtime Mobile y validar la experiencia de usuario antes de invertir en un modelo mayor o en infraestructura en la nube.
- Eliminación de marcas de agua o logotipos en imágenes propias: el inpainting con máscara permite sustituir una región concreta por contenido coherente descrito en el prompt, siempre que el uso respete las restricciones de la licencia.
- Restauración de fotografías dañadas: rellenar rasguños o zonas faltantes en escaneos de baja resolución, un escenario donde el límite de 384 px del modelo cuantizado encaja con el tamaño habitual de estos materiales.
- Generación de variantes controladas en pipelines de preprocesado: usar el modelo como paso intermedio para completar regiones enmascaradas antes de alimentar un clasificador o un detector, manteniendo el proceso en local por motivos de privacidad.
- Demostraciones educativas de difusión en el borde: ilustrar en un curso o taller cómo se cuantiza y despliega un modelo de difusión en un móvil, usando los cuatro ficheros ONNX y sus hashes SHA-256 como material verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 1,4 GB, con un UNet de 862,85 MB, un text encoder de 237,88 MB, un VAE encoder de 136,76 MB y un VAE decoder de 198,08 MB; a ello hay que sumar los tensores intermedios en fp32 durante la ejecución.
- GPU recomendadas: no disponibles. El destino declarado es Android con ONNX Runtime, no GPU de escritorio.
- Compatibilidad con GPU de consumo: no confirmada. El tamaño del UNet cuantizado sugiere que podría ejecutarse en GPUs de consumo con suficiente memoria, pero la información proporcionada no lo verifica.
- Opciones de despliegue: ONNX Runtime (incluida la variante móvil para Android); la model card no menciona vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato y cuantización | Resolución recomendada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lusqueta/openvitro-sd15-inpaint-int8 | ONNX, int8 dinámico en UNet y text encoder, VAE en fp32 | Hasta ~384 px según el autor | CreativeML Open RAIL-M | Hugging Face, 0 descargas |
| RanaLLC/stable-diffusion-v1-5-inpainting-onnx-fp16 | ONNX, fp16 | No especificada | CreativeML Open RAIL-M (heredada) | Hugging Face |
| stable-diffusion-v1-5/stable-diffusion-inpainting | Pesos originales (diffusers) | 512 px | CreativeML Open RAIL-M | Hugging Face |

La comparación se limita a la cadena de derivación documentada por el propio autor. No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Degradación por cuantización: el autor indica que por encima de aproximadamente 384 px la calidad se deteriora, lo que limita el uso a resoluciones bajas.
- Sin reentrenamiento: cualquier sesgo o limitación del Stable Diffusion 1.5 original se hereda sin corrección.
- Riesgo de alucinación visual: el inpainting puede generar contenido incoherente con el contexto de la imagen, especialmente con máscaras grandes o prompts ambiguos.
- Idiomas no documentados: no se especifica el comportamiento del text encoder con prompts en castellano u otros idiomas distintos del inglés.
- Restricciones de licencia: CreativeML Open RAIL-M obliga a cumplir las restricciones de uso del párrafo 5 y del anexo A, y a transmitirlas a cualquier usuario posterior del modelo o de sus derivados; conviene revisarlas antes de un uso comercial.
- Metadatos incompletos: el repositorio no publica recuento de parámetros, benchmarks ni requisitos de hardware, y registra 0 descargas y 0 likes, por lo que no hay evidencia de validación por parte de la comunidad.
- Fecha de creación anómala: la model card figura creada el 28 de noviembre de 2026, dato que conviene verificar antes de citar el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lusqueta/openvitro-sd15-inpaint-int8
- Repositorio de la aplicación Openvitro: https://github.com/LucasTrombiniBatista/openvitro
- Conversión ONNX fp16 de partida: https://huggingface.co/RanaLLC/stable-diffusion-v1-5-inpainting-onnx-fp16
- Modelo base original: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-inpainting
- Licencia CreativeML Open RAIL-M: incluida en el repositorio como `LICENSE.txt`
