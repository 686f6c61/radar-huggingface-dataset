# kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot

## Resumen

Kandinsky-ImageSR-2.0-W4A8-ConvRot es la variante cuantizada a 4 bits del transformer de superresolución Kandinsky ImageSR 2.0, desarrollada por el equipo de kandinskylab. Se trata de un modelo de image-to-image especializado en restauración y reescalado de imágenes: mantiene la resolución de entrada (×1) o aplica factores de escala ×2 y ×4, con ocho niveles de "creatividad" (0–8) que controlan cuánta información nueva genera el modelo durante el proceso.

La relevancia de esta versión concreta reside en la compresión: frente al transformer original en BF16, esta variante aplica pesos de 4 bits con la técnica ConvRot en las proyecciones de atención y feed-forward, y activaciones INT8 dinámicas en los backends acelerados de Comfy Kitchen. El resultado es un fichero Safetensors de 2,28 GB (2,13 GiB) que reduce el pico de VRAM asignada de aproximadamente 11 GiB a unos 5,7–6 GiB en una H100, a cambio de un incremento de latencia de entre el 29 % y el 30 % según el factor de escala.

El modelo conserva las tablas de modulación originales, el condicionamiento sin texto (zero-text conditioning) y el VAE BF16 de FLUX.1-schnell, que se carga por separado. Está pensado para integrarse en flujos de trabajo de ComfyUI y en pipelines de Python mediante la librería `kandinsky-image-sr`, y su licencia MIT (con el VAE bajo Apache-2.0) facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para superresolucion (image-to-image), basado en Kandinsky ImageSR 2.0 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | W4A8: pesos de 4 bits (ConvRot) en proyecciones de atencion y feed-forward, activaciones INT8 dinamicas; existe tambien INT8 ConvRot y GGUF Q8_0 en el mismo repositorio de autor |
| Idiomas soportados | no disponible (modelo sin condicionamiento de texto) |
| Licencia | MIT (transformer y pipeline); VAE FLUX.1-schnell bajo Apache-2.0 |
| Formato de pesos | Safetensors (2,28 GB / 2,13 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión para superresolución que opera como pipeline image-to-image dentro de `diffusers`. Esta variante W4A8 no reentrena el modelo: cuantiza el transformer original de Kandinsky ImageSR 2.0 aplicando pesos de 4 bits con ConvRot en las capas de atención y feed-forward, y activaciones INT8 dinámicas en los backends acelerados de Comfy Kitchen (con backend Triton para ConvRot). Mantiene intactas las tablas de modulación precalculadas ("baked modulation tables"), el condicionamiento zero-text y el VAE BF16 de FLUX.1-schnell, que el loader descarga desde el modelo original.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO, ya que se trata de un modelo de imagen y la model card no detalla el proceso de entrenamiento del modelo base. La innovación técnica destacable es la propia cuantización ConvRot W4A8, que permite ejecutar el transformer en GPUs con menos VRAM manteniendo una calidad visual cercana a BF16, con diferencias apreciables solo en texturas finas como rotulación y pelaje.

## Capacidades

- Superresolución de imágenes con factores ×1 (restauración a resolución de entrada), ×2 y ×4.
- Restauración de detalle y reducción de artefactos en imágenes de baja calidad a su resolución original.
- Control de "creatividad" en ocho niveles (0–8) para modular cuánta información sintetiza el modelo.
- Procesamiento por tiles con solapamiento configurable (el ejemplo de rendimiento usa 25 % de solapamiento).
- Integración nativa con ComfyUI mediante nodo propio y flujo de trabajo de ejemplo incluido.
- Integración con Python mediante la librería `kandinsky-image-sr` y `load_quantized_pipeline`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual sin condicionamiento de texto.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modo ×1 recupera detalle sin cambiar el tamaño, útil para digitalizar archivos fotográficos con el nivel de creatividad bajo para no alterar el contenido original.
- Reimpresión y ampliación de material gráfico: el factor ×4 permite preparar imágenes para impresión a mayor tamaño, con control del nivel de creatividad para equilibrar fidelidad y síntesis de detalle.
- Preparación de assets para pipelines de diseño: integrado en ComfyUI, se puede encadenar con otros nodos para ampliar imágenes generadas antes de pasarlas a etapas de composición o edición.
- Mejora de miniaturas y capturas en aplicaciones web: el bajo consumo de VRAM (unos 5,7–6 GiB en H100) permite desplegarlo en GPUs de gama media para ampliar imágenes subidas por usuarios.
- Restauración de material de archivo audiovisual: procesamiento por tiles de fotogramas o imágenes clave con solapamiento para evitar costuras visibles en escenas con texturas repetitivas.
- Ampliación de imágenes en flujos de e-commerce: escalado ×2 de fotos de producto con creatividad moderada para mantener fidelidad en logos y texto, prestando atención a las limitaciones documentadas en rotulación.
- Prototipado e investigación en superresolución: al ser MIT y estar cuantizado, sirve como base para experimentos académicos con requisitos de VRAM reducidos.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (H100 80 GB HBM3, PyTorch 2.10.0+cu128, Comfy Kitchen 0.2.42, atención nativa de PyTorch y backend Triton ConvRot; entrada 1024 × 1024, creatividad 4, 25 % de solapamiento; mediana de tres llamadas tras warm-up, excluyendo exportación de imagen y carga del modelo):

| Escala | BF16 (tiempo) | W4A8 ConvRot (tiempo) | BF16 pico VRAM | W4A8 pico VRAM |
|---|---:|---:|---:|---:|
| ×1 | 0,34 s | 0,44 s | 10,97 GiB | 5,71 GiB |
| ×2 | 2,91 s | 3,78 s | 11,04 GiB | 5,77 GiB |
| ×4 | 8,13 s | 10,52 s | 11,22 GiB | 5,96 GiB |

En la ejecución W4A8 a ×4, el allocator de PyTorch reservó 7,06 GiB. No se han publicado resultados de benchmarks de calidad (PSNR, SSIM, LPIPS) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,7–6,0 GiB de pico asignado en H100 según escala; reserva del allocator de 7,06 GiB en ×4. Sustancialmente inferior a los ~11 GiB del BF16.
- GPU recomendadas: H100 80 GB (mediciones oficiales); por el nivel de VRAM, es viable en GPUs consumer de gama alta con 8 GB o más, aunque el rendimiento depende del backend, el tamaño de salida y la VRAM disponible (así lo advierte la model card).
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y superiores; la model card no publica mediciones específicas en estas tarjetas.
- Opciones de despliegue: ComfyUI (nodo propio con extra `convrot`), Python con `kandinsky-image-sr[convrot]` y `load_quantized_pipeline`, backend Triton ConvRot en Comfy Kitchen. Existe también una variante GGUF Q8_0 para otros entornos.
- Latencia: 0,44 s (×1), 3,78 s (×2) y 10,52 s (×4) en H100 con las condiciones descritas; entre un 29 % y un 30 % más lento que BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-W4A8-ConvRot | no disponible | no aplica | ×4 en 10,52 s, 5,96 GiB pico (H100) | MIT (VAE Apache-2.0) | Hugging Face, ComfyUI, Python |
| Kandinsky-ImageSR-2.0 (BF16) | no disponible | no aplica | ×4 en 8,13 s, 11,22 GiB pico (H100) | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-INT8-ConvRot | no disponible | no aplica | no disponible | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-GGUF (Q8_0) | no disponible | no aplica | no disponible | MIT | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de otros modelos de superresolución.

## Limitaciones y advertencias

- Las texturas finas pueden diferir respecto a BF16, especialmente en rotulación y pelaje, según advierte la propia model card.
- El modelo no acepta condicionamiento de texto: no se puede guiar la ampliación con instrucciones en lenguaje natural.
- El VAE se carga por separado desde FLUX.1-schnell y está bajo licencia Apache-2.0, distinta de la MIT del transformer; hay que verificar el cumplimiento de ambas licencias en uso comercial.
- El rendimiento en GPUs consumer no está medido oficialmente y depende del backend, el tamaño de salida y la VRAM disponible.
- El procesamiento por tiles con solapamiento puede producir costuras visibles si el solapamiento es insuficiente en imágenes con patrones repetitivos.
- No se han publicado métricas de calidad objetivas (PSNR, SSIM, LPIPS) que permitan cuantificar la pérdida frente a BF16.
- Posibles sesgos heredados del dataset de entrenamiento del modelo base, no documentados en la información disponible.
- Riesgo de alucinación visual: en niveles de creatividad altos el modelo puede sintetizar detalles inexistentes en la imagen original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Modelo original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Variante GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Comfy Kitchen: https://github.com/Comfy-Org/comfy-kitchen
- VAE FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
