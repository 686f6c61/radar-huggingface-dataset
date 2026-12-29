# flowcraft-wm/wan-vae-minecraft-128-224

## Resumen

`wan-vae-minecraft-128-224` es un VAE (autoencoder variacional) para vídeo basado en `AutoencoderKLWan` de Wan 2.2 TI2V-5B, publicado por flowcraft-wm. No es un modelo generativo completo, sino el componente de codificación/decodificación latente de un world model de Minecraft: el encoder se mantiene idéntico al del modelo público de Wan y solo se ha ajustado (fine-tuning) el decoder sobre vídeo de gameplay de Minecraft a resolución 128×224 (alto x ancho).

Su relevancia práctica está en la reconstrucción de detalle fino: el decoder ajustado reproduce con más nitidez elementos pequeños de la interfaz y del juego, como la mirilla (crosshair), y mejora la reconstrucción frente al decoder público de Wan. Sobre 65 fotogramas de ocho episodios reservados alcanza 32,44 dB de PSNR y 0,892 de SSIM, frente a 29,25 dB y 0,854 del decoder público.

Forma parte del proyecto FlowCraft, un world model autorregresivo de vídeo para Minecraft de horizonte largo. Sus latentes son los utilizados en el dataset `flowcraft-wm/minecraft-latents-128-224-v2`, por lo que es un componente de infraestructura para pipelines de entrenamiento e inferencia de modelos de mundo sobre Minecraft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AutoencoderKLWan (VAE de vídeo de Wan 2.2 TI2V-5B, con decoder ajustado) |
| Parametros totales | 704.688.668 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (resolución de entrenamiento 128×224; clips de 65 fotogramas en evaluación) |
| Tipos de cuantizacion | no disponible; pesos publicados en safetensors, uso recomendado en float32 |
| Idiomas soportados | no disponible (modelo de visión/vídeo, no textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería diffusers); tamaño del repo 2,8 GB |

## Arquitectura y entrenamiento

El modelo es un VAE de vídeo `AutoencoderKLWan` extraído del subdirectorio `vae` de `Wan-AI/Wan2.2-TI2V-5B-Diffusers`. El encoder no se modifica: produce exactamente los mismos latentes que el VAE público. Solo se ajusta el decoder, con el objetivo de mejorar la reconstrucción de vídeo de Minecraft a 128×224.

El ajuste se realizó sobre el dataset de Minecraft del proyecto Video Pre-Training de OpenAI (minerl), con vídeo RGB reconstruido de forma independiente de las acciones. La configuración indica `finetune: decoder`, precisión bfloat16 con AMP, batch size 12, learning rate 1e-5, betas (0,9; 0,999), weight decay 0 y hasta 150.000 pasos; la mejor métrica se registró en el paso 42.500 con `val/loss` = 0,66245. La función de pérdida combina L1 (peso 3,0), KL (peso 3e-6) y LPIPS con red VGG sobre fotogramas (peso 3,0), sin pérdida temporal (peso 0,0) y sin GAN. La evaluación usa 512 clips de validación y 1024 de test, con ventana de evaluación de prefijo y `eval_pred_len_fr` de 60 fotogramas.

## Capacidades

- Codificación y decodificación de vídeo en espacio latente para el VAE de Wan 2.2 TI2V-5B.
- Reconstrucción de vídeo de gameplay de Minecraft a 128×224, con mejor definición de detalles pequeños (mirilla, elementos de interfaz).
- Compatibilidad directa con los latentes del dataset `flowcraft-wm/minecraft-latents-128-224-v2`.
- Integración con la librería diffusers mediante `AutoencoderKLWan`.
- No incluye generación de texto, razonamiento, tool calling, capacidades de agente ni multilingüismo: es un componente de visión/vídeo.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Entrenamiento de world models de Minecraft: usar el VAE para codificar clips de gameplay a latentes 128×224 y alimentar un modelo autorregresivo como FlowCraft, aprovechando que el encoder es idéntico al público y los latentes son interoperables.
- Evaluación de modelos de mundo: decodificar predicciones latentes a vídeo RGB para medir PSNR, SSIM y LPIPS frente al vídeo real, con la ventaja de un decoder ajustado al dominio.
- Investigación en compresión de vídeo para juegos: estudiar la tasa de compresión y la fidelidad de reconstrucción de un VAE sobre contenido con HUD y texturas de baja resolución.
- Reconstrucción de clips de demostración: convertir clips de Minecraft a latentes y reconstruirlos para inspección visual o generación de datasets sintéticos.
- Pipeline de aumento de datos: generar variantes reconstruidas de fotogramas de Minecraft manteniendo la estructura de la interfaz para entrenar otros modelos de visión.
- Integración en herramientas de edición o visualización de latentes: cargar el VAE en diffusers para decodificar tensores latentes almacenados y visualizar secuencias.

## Benchmarks y rendimiento

| Metrica | Este decoder | Decoder publico de Wan 2.2 TI2V-5B |
|---|---|---|
| PSNR (65 fotogramas, 8 episodios reservados) | 32,44 dB | 29,25 dB |
| SSIM (65 fotogramas, 8 episodios reservados) | 0,892 | 0,854 |
| val/loss (mejor, paso 42.500) | 0,66245 | no disponible |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 704,7 M de parámetros en float32 los pesos ocupan aproximadamente 2,8 GB, por lo que se necesita algo más de 3 GB de VRAM para cargar el modelo y procesar clips, según la longitud de la secuencia y el batch.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabe en GPUs de consumo como RTX 3060 (12 GB) o superiores, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM, aunque no hay datos oficiales de consumo medido.
- Opciones de despliegue: diffusers (`AutoencoderKLWan.from_pretrained`), con torch en float32 según el ejemplo de la model card. No se documentan soportes para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flowcraft-wm/wan-vae-minecraft-128-224` | 704,7 M | 128×224, clips de 65 fotogramas evaluados | PSNR 32,44 dB, SSIM 0,892 | Apache-2.0 | Hugging Face |
| VAE público de `Wan-AI/Wan2.2-TI2V-5B-Diffusers` | no disponible | resolución nativa de Wan 2.2 TI2V-5B | PSNR 29,25 dB, SSIM 0,854 en el mismo test | Apache-2.0 | Hugging Face |
| Otros VAEs de vídeo para Minecraft | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un VAE ajustado a un dominio muy concreto (Minecraft, 128×224); fuera de ese dominio su decoder no ofrece ventajas sobre el VAE público de Wan y puede degradar la reconstrucción.
- El ajuste es solo del decoder: cualquier cambio en el encoder respecto al VAE público no está cubierto por esta versión.
- Riesgo de artefactos en contenido no visto: el entrenamiento usa gameplay de OpenAI VPT y no cubre texturas, mods u otras resoluciones.
- No hay datos publicados de sesgos, idiomas ni latencia; al ser un modelo de visión/vídeo, no aplican capacidades textuales.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de OpenAI VPT utilizados en el entrenamiento.
- El script de fine-tuning no forma parte de la publicación de código; la reproducibilidad exacta no está garantizada.
- El checkpoint guardado corresponde al paso 42.500, no al máximo de 150.000 pasos configurados.
- El contenido citado de la model card es material de referencia del autor; no debe interpretarse como instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flowcraft-wm/wan-vae-minecraft-128-224
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Documentación de AutoencoderKLWan en diffusers: https://huggingface.co/docs/diffusers/main/en/api/models/autoencoderkl_wan
- Dataset de latentes: https://huggingface.co/datasets/flowcraft-wm/minecraft-latents-128-224-v2
- Organización FlowCraft: https://huggingface.co/flowcraft-wm
- Página del proyecto: https://flowcraft-wm.github.io
- Repositorio Video-Pre-Training de OpenAI: https://github.com/openai/Video-Pre-Training
- Paper citado (FlowCraft, arXiv, ID no disponible): arXiv preprint arXiv:<ARXIV-ID>, 2026
- Resultados de búsqueda web no relacionados con el modelo (mod de Minecraft homónimo en CurseForge): https://www.curseforge.com/minecraft/mc-mods/flowcraft y https://www.curseforge.com/minecraft/mc-mods/flowcraft/files/all
