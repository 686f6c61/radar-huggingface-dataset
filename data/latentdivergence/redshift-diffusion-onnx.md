# latentdivergence/redshift-diffusion-onnx

## Resumen

Redshift Diffusion (ONNX, re-hosted) es una exportación a formato ONNX del modelo Redshift Diffusion, un fine-tune de Stable Diffusion 1.5 creado por Nitrosocke y orientado a la generación de imágenes con estética de render 3D, arte digital y estilo de estudio. El modelo original se basa en la arquitectura de difusión latente de Stable Diffusion 1.5 (UNet, VAE y text encoder CLIP), y esta versión concreta ha sido convertida a ONNX por TheyCallMeHex para su uso con OnnxStack y re-alojada por Latent Divergence.

El repositorio es una copia byte a byte del export original, publicada para que las descargas de la aplicación Latent Studio no dependan de que una cuenta de terceros permanezca en línea. No hay entrenamiento ni conversión nueva por parte del autor del rehost: el valor del artefacto es la disponibilidad estable de los pesos en ONNX con checksums verificables.

Es relevante para desarrolladores que necesitan ejecutar generación texto-a-imagen en CPU mediante ONNX Runtime sin depender de PyTorch, y para quienes integran modelos de difusión en aplicaciones de escritorio o pipelines ligeros. El repo ocupa 4,3 GB en fp32 y la licencia CreativeML Open RAIL-M permite uso comercial con restricciones de uso que viajan con los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + VAE + text encoder CLIP), base Stable Diffusion 1.5 |
| Parametros totales | no disponible (desglose por fichero: UNet ~3,4 GB, text encoder ~492 MB, VAE decoder ~198 MB, VAE encoder ~137 MB en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (tokenizer CLIP con limite estandar de 77 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (los ficheros publicados son fp32) |
| Idiomas soportados | no disponible (el prompt de texto se procesa via CLIP, predominantemente ingles) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | ONNX (unet/model.onnx + model.onnx_data, text_encoder, vae_decoder, vae_encoder, tokenizer) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Stable Diffusion 1.5: un autoencoder variacional (VAE) que comprime imágenes a un espacio latente, una UNet que aplica el proceso de difusión denoising en ese espacio latente y un text encoder CLIP que condiciona la generación a partir del prompt. Redshift Diffusion es un fine-tune de ese modelo base realizado por Nitrosocke, especializado en estética de render 3D y arte digital.

No se dispone de información sobre el dataset de fine-tune, el número de pasos de entrenamiento ni si se aplicaron técnicas de RLHF o preferencias, ya que la model card de este rehost remite a la del modelo original sin detallarlas. La conversión a ONNX fue realizada por TheyCallMeHex con OnnxStack y no registra la revisión upstream exacta del fine-tune utilizada, aunque el audit del 5 de diciembre de 2026 apunta a la revisión `80837fe18df05807861ab91c3bad3693c9342e4c` de `nitrosocke/redshift-diffusion`. Los pesos publicados están en fp32 y no se incluyen variantes cuantizadas.

## Capacidades

- Generación de imágenes texto-a-imagen (text-to-image) con estética de render 3D y arte digital.
- Generación imagen-a-imagen (image-to-image) mediante el VAE encoder incluido.
- Ejecución en CPU con ONNX Runtime, sin dependencia de PyTorch ni de CUDA.
- Integración con OnnxStack y con la aplicación Latent Studio (categoría "Art, 3D render").
- Condicionamiento por prompt de texto mediante tokenizer CLIP (vocab.json y merges.txt incluidos).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de difusión, no un modelo de lenguaje.
- No dispone de modo thinking, visión, audio ni capacidades multimodales más allá del pipeline de difusión estándar.
- Capacidades multilingües: no disponibles; el condicionamiento por texto depende del encoder CLIP de SD 1.5, orientado principalmente al inglés.

## Casos de uso

- Generación de arte conceptual 3D en estudio: el modelo produce imágenes con estética de render 3D que sirven como referencia visual para artistas y diseñadores antes de modelar en herramientas como Blender.
- Aplicaciones de escritorio sin GPU: al estar en ONNX y ejecutarse con ONNX Runtime en CPU, permite incorporar generación de imágenes en apps de escritorio o entornos sin acelerador dedicado.
- Prototipado rápido de assets para videojuegos: variaciones de estilo 3D para moodboards, texturas de referencia o ilustraciones de pitch, con la licencia Open RAIL-M permitiendo uso comercial sujeto a restricciones.
- Pipelines de generación por lotes en servidores sin CUDA: el formato ONNX facilita el despliegue en infraestructura CPU-only o en entornos con aceleradores no NVIDIA mediante proveedores de ejecución de ONNX Runtime.
- Integración en herramientas de Latent Studio: el rehost garantiza descargas estables del modelo dentro de la aplicación, evitando dependencias de cuentas de terceros.
- Investigación sobre exportación ONNX de modelos de difusión: el repo incluye checksums SHA-256 por fichero, útil para validar pipelines de conversión y reproducibilidad.
- Image-to-image para retoque estilizado: usando el VAE encoder incluido se pueden transformar imágenes existentes hacia la estética del fine-tune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; los pesos en fp32 suman aproximadamente 4,3 GB, por lo que la inferencia en GPU requiere al menos ese espacio más memoria para activaciones (estimación orientativa de 6-8 GB en fp32, no confirmada por el autor).
- GPU recomendadas: no especificadas en la model card; por el tamaño del modelo, tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 4090, A100, H100) serían suficientes en fp32, aunque no hay datos oficiales.
- Cabe en GPU de consumo: previsiblemente sí en modelos con 8 GB o más, pero no está confirmado por el autor.
- Opciones de despliegue: ONNX Runtime (CPU o con proveedores de ejecución), OnnxStack, Latent Studio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Redshift Diffusion (ONNX, este repo) | no disponible (UNet ~3,4 GB fp32) | no disponible | ONNX fp32 | CreativeML Open RAIL-M | Hugging Face, rehost |
| Stable Diffusion 1.5 (original) | ~860 M (UNet) | 77 tokens CLIP | safetensors, ckpt | CreativeML Open RAIL-M | Hugging Face, ampliamente disponible |
| Redshift Diffusion (nitrosocke, original) | no disponible | 77 tokens CLIP | safetensors, ckpt | CreativeML Open RAIL-M | Hugging Face |
| TheyCallMeHex/Redshift-Diffusion-ONNX (fuente) | no disponible | no disponible | ONNX | CreativeML Open RAIL-M | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de rendimiento que permitan contrastarlo con otros fine-tunes de SD 1.5. La diferencia principal entre este repo y el de TheyCallMeHex es únicamente la ubicación del rehost; los ficheros son idénticos byte a byte.

## Limitaciones y advertencias

- Hereda los sesgos y limitaciones de Stable Diffusion 1.5 y del fine-tune original; la model card remite a la del modelo de Nitrosocke sin detallarlos.
- Riesgo de alucinación visual y de artefactos propios de los modelos de difusión de la generación SD 1.5, especialmente en anatomía, texto dentro de la imagen y composiciones complejas.
- El condicionamiento por texto está limitado por el tokenizer CLIP de SD 1.5, con prompts cortos y predominantemente en inglés; el soporte multilingüe no está documentado.
- Licencia CreativeML Open RAIL-M: permite uso comercial y redistribución, pero las restricciones de uso del Anexo A vinculan a todo usuario y deben transmitirse con los pesos.
- Los pesos se distribuyen en fp32 (unos 4,3 GB), sin variantes cuantizadas oficiales, lo que limita su uso en hardware muy restringido.
- La revisión upstream del fine-tune no fue registrada por el conversor; solo se apunta a una revisión auditada posteriormente, lo que introduce incertidumbre sobre la correspondencia exacta con el modelo original.
- El rehost no ha sido validado por el autor original ni por el conversor; la responsabilidad de verificar los checksums recae en el usuario (`sha256sum -c checksums.sha256`).
- No hay métricas de rendimiento ni datos de latencia publicados, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/latentdivergence/redshift-diffusion-onnx
- Repo fuente del export ONNX: https://huggingface.co/TheyCallMeHex/Redshift-Diffusion-ONNX
- Modelo original de Nitrosocke: https://huggingface.co/nitrosocke/redshift-diffusion
- Stable Diffusion (CompVis, Stability AI, Runway): no disponible en la informacion proporcionada
- OnnxStack: no disponible en la informacion proporcionada
- Paper o blog del fine-tune: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
