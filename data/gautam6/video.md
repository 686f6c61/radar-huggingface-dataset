# Gautam6/Video

## Resumen

Gautam6/Video es un repositorio derivado de Wan2.2-TI2V-5B-Diffusers, un modelo generativo de vídeo de tipo text-to-video e image-to-video desarrollado originalmente por Wan-AI (Alibaba) y redistribuido aquí por el usuario Gautam6 bajo licencia Apache 2.0. El repositorio no contiene un modelo nuevo, sino una extensión del modelo base de 5.000 millones de parámetros que añade una capa de gestión adaptativa de memoria y pesos cuantizados en GGUF para ejecutar el modelo en hardware doméstico.

El modelo base destaca por combinar generación de vídeo a 720p y 24 fps con una arquitectura de autoencoder (Wan2.2-VAE) de compresión 16x16x4, y por incluir soporte de texto a imagen mediante generación de un único fotograma. El repositorio añade un script `server.py` que selecciona automáticamente el formato de pesos según la VRAM o RAM disponibles (BF16 original, GGUF Q8_0 o GGUF Q4_K_M con offload a CPU y VAE tiling), lo que reduce la barrera de entrada a GPUs consumer como la RTX 4090.

Es relevante ahora porque la generación de vídeo de alta resolución con modelos abiertos suele requerir hardware de datacenter; esta distribución reduce los requisitos hasta 12 GB de VRAM mediante cuantización GGUF, manteniendo el pipeline de Diffusers y la compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo (Wan2.2-TI2V-5B) con VAE de compresión 16x16x4; la familia Wan2.2 introduce MoE en los modelos A14B/14B, no documentado para la variante 5B |
| Parametros totales | 5B (según nombre del modelo base TI2V-5B); recuento sin verificar |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de difusión, no de contexto textual) |
| Tipos de cuantizacion | BF16 original, GGUF Q8_0 (transformer 5,03 GB), GGUF Q4_K_M (transformer 3,20 GB), GGUF Q4_K_M para el encoder de texto UMT5-XXL (3,40 GB) |
| Idiomas soportados | Inglés (en), chino (zh); la etiqueta del repositorio indica también árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (diffusers) y GGUF |

## Arquitectura y entrenamiento

El modelo base es Wan2.2-TI2V-5B, un modelo de difusión para generación de vídeo e imagen construido sobre un VAE propietario (Wan2.2-VAE) con ratio de compresión 16x16x4, que permite generar vídeo a 720p y 24 fps con un presupuesto de 5B parámetros. Soporta tres modos: text-to-video, image-to-video y texto a imagen de un único fotograma. La familia Wan2.2 introdujo una arquitectura Mixture-of-Experts en los modelos A14B/14B que separa el proceso de denoising por expertos especializados según el timestep, pero la model card no documenta que la variante 5B emplee MoE.

El entrenamiento de la familia Wan2.2 amplió los datos respecto a Wan2.1 en un 65,6 % de imágenes y un 83,2 % de vídeos, e incorporó datos con anotaciones estéticas detalladas (iluminación, composición, contraste, tono de color). No se documentan en la información disponible el número exacto de tokens, la composición del dataset ni si se aplicó RLHF o DPO. El repositorio de Gautam6 añade sobre el modelo base un servidor de inferencia con selección adaptativa de cuantización y soporte GGUF vía Diffusers.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) a 720p y 24 fps.
- Generación de vídeo a partir de una imagen de entrada (image-to-video).
- Generación de imagen única (single-frame, text-to-image) mediante el modo `image`.
- Control estético cinematográfico gracias a datos de entrenamiento con etiquetas de iluminación, composición y tono de color.
- Generación de movimiento complejo y generalización mejorada en semántica y estética respecto a Wan2.1.
- Gestión adaptativa de memoria: selección automática de BF16, GGUF Q8_0 o GGUF Q4_K_M según VRAM/RAM disponibles.
- Soporte de offload a CPU y VAE tiling en el tier de 8-15 GB.
- Idiomas: inglés y chino (etiqueta adicional de árabe en el repositorio).
- Compatibilidad con Diffusers (`WanPipeline`) y endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, audio ni visión multimodal en el sentido de comprensión de imagen.

## Casos de uso

- **Generación de vídeo publicitario rápido en GPU consumer**: con 12 GB de VRAM y el tier GGUF Q4_K_M con offload, un estudio pequeño puede generar clips a 720p/24fps sin infraestructura de datacenter, usando `--mode t2v`.
- **Animación de fotografías fijas**: el modo image-to-video permite animar retratos, paisajes o productos con prompts como "Camera slowly zooms in", útil para marketing y redes sociales.
- **Prototipado de storyboards y previsualización cinematográfica**: las etiquetas estéticas de entrenamiento permiten controlar iluminación y composición, adecuado para agencias que necesitan previsualizar escenas antes de rodar.
- **Generación de imágenes fijas dentro del mismo pipeline de vídeo**: el modo `image` evita desplegar un modelo de difusión separado para thumbnails o keyframes.
- **Investigación académica en difusión de vídeo**: al ser Apache 2.0 y compatible con Diffusers, sirve de base para fine-tuning o experimentos de research con presupuesto limitado.
- **Producción de contenido bilingüe inglés/chino**: prompts en ambos idiomas, relevante para mercados asiáticos y equipos internacionales.
- **Integración en pipelines automatizados de contenido**: el registro de endpoints compatibles y el script `server.py` facilitan servir el modelo como API interna para generación bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo afirma que el modelo es "TOP performance among all open-sourced and closed-sourced models" y "uno de los modelos 720P@24fps más rápidos disponibles", sin cifras concretas.

## Requisitos de hardware

- **VRAM >= 24 GB o RAM >= 30 GB**: tier BF16 original con calidad 100 % (transformer y text encoder completos en safetensors).
- **VRAM/RAM 16-23 GB**: tier GGUF Q8_0 (fidelidad declarada del 99,4 %), transformer de 5,03 GB y encoder UMT5-XXL Q4_K_M de 3,40 GB.
- **VRAM/RAM 8-15 GB (recomendado 12 GB)**: tier GGUF Q4_K_M con transformer de 3,20 GB, encoder Q4_K_M de 3,40 GB, offload a CPU y VAE tiling.
- **GPU recomendadas**: RTX 4090 (24 GB) para BF16; GPUs de 16 GB (RTX 4080, 4070 Ti Super) para Q8_0; GPUs de 12 GB (RTX 3060 12GB, 4070) para Q4_K_M con offload. No se indican A100 ni H100 explícitamente, pero caben en el tier BF16.
- **Opciones de despliegue**: Diffusers (`WanPipeline`), script `server.py` del repositorio, integración documentada con ComfyUI; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo es de difusión, no un LLM).
- **Latencia y throughput**: no disponibles. La model card solo indica que es de los modelos 720p/24fps más rápidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución/fps | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| Gautam6/Video (Wan2.2-TI2V-5B) | 5B | 720p, 24fps | Safetensors, GGUF | Apache 2.0 | T2V + I2V + imagen única; gestión adaptativa de memoria |
| Wan2.2-T2V-A14B | 14B (MoE) | 720p | Safetensors | Apache 2.0 | Text-to-video, requiere más VRAM; MoE |
| Wan2.2-I2V-A14B | 14B (MoE) | 720p | Safetensors | Apache 2.0 | Image-to-video; requiere más VRAM |
| Wan2.1 | No disponible | No disponible | Safetensors | Apache 2.0 | Generación anterior, menos datos de entrenamiento |

No se dispone de datos de benchmarks que permitan comparar rendimiento numérico con los modelos anteriores ni con alternativas de otros proveedores.

## Limitaciones y advertencias

- Es un repositorio de terceros (Gautam6) que redistribuye y envuelve el modelo original de Wan-AI; la calidad y el mantenimiento del script `server.py` dependen del autor individual.
- El recuento de parámetros (5B) procede del nombre del modelo base y está marcado como "sin verificar"; no hay información detallada de la arquitectura de la variante 5B.
- La cuantización Q4_K_M introduce pérdida de calidad no cuantificada en la model card (solo se da el 99,4 % de fidelidad para Q8_0).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base original y de las dependencias (UMT5-XXL tiene su propia licencia).
- No hay datos de sesgos, alucinación ni limitaciones idiomáticas más allá del soporte en inglés, chino y la etiqueta árabe.
- El modelo es de generación de vídeo: riesgos de deepfakes, contenido sintético engañoso y uso indebido deben gestionarse con controles de contenido.
- No se documentan restricciones específicas de contexto ni de longitud de vídeo generado.
- El repositorio ocupa 46,7 GB al incluir múltiples formatos de pesos; la descarga selectiva de tiers requiere filtrar ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gautam6/Video
- Modelo original Wan2.2: https://huggingface.co/Wan-AI/
- GitHub Wan2.2: https://github.com/Wan-Video/Wan2.2
- Informe técnico (arXiv): https://arxiv.org/abs/2503.20314
- Blog de Wan: https://wan.video/welcome
- Sitio web Wan: https://wan.video
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Discord: https://discord.gg/AKNgpMK4Yj
