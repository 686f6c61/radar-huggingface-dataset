# lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B

## Resumen

Kandinsky-ImageSR-2.0-Prune-2.7B es una versión podada y destilada del modelo de superresolución Kandinsky ImageSR 2.0 desarrollado por kandinskylab. Se trata de un modelo de difusión de un solo paso (one-step diffusion) que actúa como upscaler de imágenes: mejora una imagen a su tamaño original (×1) o la amplía ×2 y ×4, redibujando detalle fino perdido (piel, pelo, pelaje, follaje, ladrillo, tela) en un único paso del transformer por tesela. El autor de esta variante, lvladikov, ha reducido el modelo manteniendo 12 de las 20 cabezas de atención y la mitad de la capa feed-forward en cada uno de los 50 bloques del transformer, y después lo ha "curado" mediante destilación de conocimiento para reproducir el comportamiento del original.

El resultado es un modelo que ocupa 4,45 GB de pesos en memoria de GPU frente a los 8,01 GB del original (un 44 % menos), con un transformer un 32 % más rápido por tesela y un 16 % más rápido por imagen completa. La fidelidad se mantiene dentro de 0,3 dB de PSNR respecto al original, con un detalle fino ligeramente superior en ×2 y ×4. Se distribuye bajo licencia MIT y con soporte para ComfyUI mediante nodos personalizados, tanto en PyTorch (NVIDIA, Apple MPS, CPU) como en Apple MLX.

La relevancia actual del modelo reside en que permite ejecutar un upscaler de alta calidad en GPUs de consumo con 8-12 GB de VRAM gracias a una versión int8 adicional de 2,17 GB, y en Apple Silicon mediante MLX, democratizando una tarea de restauración de imagen que hasta ahora requería hardware de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión de un solo paso (one-step diffusion), basada en Kandinsky ImageSR 2.0; 50 bloques con 12 de 20 cabezas de atención y mitad de feed-forward |
| Parametros totales | 2,7 B (según el primer release de kandinskylab); 2,1 B según el recuento del último release |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | bfloat16 (principal); int8 (versión específica de 2,17 GB) |
| Idiomas soportados | no disponible (modelo de imagen, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 7,8 GB); integración diffusers |

## Arquitectura y entrenamiento

El modelo base Kandinsky ImageSR 2.0 es un modelo de difusión de un solo paso construido sobre un transformer de 50 bloques. La variante podada conserva en cada bloque 12 de las 20 cabezas de atención originales y la mitad de las neuronas de la capa feed-forward, lo que reduce los pesos del transformer de 8,01 GB a 4,45 GB. Tras la poda, el modelo se sometió a un proceso de destilación de conocimiento ("healing") para que el modelo reducido reprodujera el comportamiento del original, manteniendo la fidelidad dentro de 0,3 dB de PSNR.

El pipeline es el del modelo original: procesa la imagen por teselas de 1024 px, con un VAE compartido (FLUX.1 VAE) idéntico en ambas versiones, y ofrece tres modos de operación (×1, ×2, ×4). La inferencia es determinista en un solo paso del transformer por tesela. El autor indica que está construido sobre el release oficial del 28 de noviembre de 2026. No se dispone de información sobre la composición exacta del dataset de entrenamiento ni sobre el número de tokens o imágenes utilizadas en la destilación.

## Capacidades

- Superresolución de imágenes con factores ×1 (mejora a tamaño original), ×2 y ×4.
- Restauración de detalle fino: piel, pelo, pelaje, follaje, ladrillo, tela y superficies complejas.
- Redibujado convincente de información perdida en imágenes pequeñas o suaves.
- Inferencia determinista de un solo paso por tesela (one-step diffusion).
- Procesamiento por teselas de 1024 px, lo que permite escalar a resoluciones muy altas (hasta 8192 × 8192 en los ejemplos).
- Integración con ComfyUI mediante nodos personalizados para PyTorch (NVIDIA, Apple MPS, CPU) y Apple MLX.
- Versión int8 para GPUs con 8-12 GB de VRAM.
- No soporta tool calling, agentes ni capacidades lingüísticas (es un modelo de imagen).

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modelo redibuja piel, pelo y texturas de forma convincente en un solo paso, adecuado para digitalización de archivos fotográficos.
- Ampliación de imágenes para impresión: con salidas de hasta 8192 × 8192 y modos ×2/×4, permite preparar material gráfico para impresión de gran formato a partir de originales pequeños.
- Mejora de imágenes en pipelines de comercio electrónico: aumentar la resolución de fotos de producto manteniendo fidelidad (PSNR dentro de 0,3 dB del original) sin retoques manuales.
- Restauración de material de archivo y patrimonio digital: el modo ×1 mejora imágenes a su tamaño original sin ampliarlas, útil para limpiar escaneos suaves o comprimidos.
- Postprocesado en flujos de generación de imagen: integrado en ComfyUI, puede encadenarse tras modelos generativos para ampliar y restaurar las salidas antes de entrega final.
- Despliegue en estaciones de trabajo Apple Silicon: la versión MLX permite ejecutar el upscaler en Macs sin GPU NVIDIA, gracias a los nodos proporcionados.
- Uso en GPUs de consumo: la versión int8 (2,17 GB, unos 2 GB menos de VRAM) permite ejecutar el modelo en GPUs con 8-12 GB de VRAM para tareas de restauración en local.

## Benchmarks y rendimiento

| Metrica | Este modelo | Oficial | Ratio |
|---|---|---|---|
| Pesos del transformer en GPU | 4,45 GB | 8,01 GB | 0,56× |
| Transformer, una tesela de 1024 px | 0,098 s | 0,144 s | 0,68× |
| Imagen 2048 × 2048 → 8192 × 8192 (×4, 121 teselas) | 28,6 s | 34,1 s | 0,84× |
| Detalle fino ×1 / ×2 / ×4 (oficial = 1,00) | 0,97 / 1,05 / 1,09 | 1,00 | igual en ×1, más en ×2 y ×4 |
| PSNR ×1 / ×2 / ×4 | 32,8 / 28,4 / 25,3 dB | 32,8 / 28,5 / 25,6 dB | dentro de 0,3 dB |

Mediciones realizadas en una NVIDIA H200 con PyTorch en bfloat16, ejecutado como lo hacen los nodos de ComfyUI. El detalle fino se mide como relación del detalle de luminancia más fino respecto al modelo oficial sobre 16 escenas de prueba desde 512 px. El PSNR se calcula sobre los 16 originales reducidos por 2 o 4 y reampliados.

## Requisitos de hardware

- VRAM estimada: 4,45 GB para los pesos del transformer en bfloat16; aproximadamente 2 GB menos con la versión int8 (2,17 GB de archivo).
- GPU recomendadas: NVIDIA H200 (usada en las mediciones), A100, H100 para máximo rendimiento; RTX 4090 y GPUs con 8-12 GB de VRAM para la versión int8.
- Cabe en GPU de consumo: sí, especialmente con la versión int8 en GPUs de 8-12 GB de VRAM.
- Soporte Apple Silicon mediante Apple MLX, además de PyTorch con backend MPS y CPU.
- Opciones de despliegue: ComfyUI con nodos personalizados incluidos en el repositorio (PyTorch y Apple MLX); integración diffusers.
- Latencia y throughput: 0,098 s por tesela de 1024 px en H200; 28,6 s para una imagen de 2048 × 2048 ampliada a 8192 × 8192 (121 teselas) en H200.

## Comparativa con modelos similares

| Modelo | Parametros | Pesos en GPU | Licencia | Notas |
|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-Prune-2.7B | 2,7 B (2,1 B según recuento reciente) | 4,45 GB (2,17 GB int8) | MIT | Podado y destilado; ×1, ×2, ×4; ComfyUI PyTorch y MLX |
| Kandinsky-ImageSR-2.0 (oficial) | 2,7 B (2,1 B según recuento reciente) | 8,01 GB | MIT | Modelo original de kandinskylab; misma calidad de referencia |
| SeedVR2-1.4B (podado por lvladikov) | 1,4 B | 2,69 GB | no disponible en la información | SeedVR2-7B de ByteDance reducido de 36 a 6 bloques y destilado; 2,69 GB frente a 15,35 GB del original |

## Limitaciones y advertencias

- Un modelo podado no es un checkpoint estándar: sus bloques más estrechos no encajan en los loaders del modelo oficial, por lo que en ComfyUI requiere nodos personalizados incluidos en el repositorio.
- El detalle fino en ×1 es ligeramente inferior al oficial (0,97 frente a 1,00), aunque la diferencia es pequeña.
- El PSNR en ×4 es 0,3 dB inferior al oficial (25,3 frente a 25,6 dB), dentro del margen declarado pero no idéntico.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre riesgos de alucinación visual (generación de detalle inexistente) más allá de lo que implica un modelo generativo de superresolución.
- No hay datos publicados sobre idiomas ni sobre limitaciones específicas de contexto (no aplica a un modelo de imagen).
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base y del VAE (FLUX.1 VAE) para uso comercial en producción.
- Las mediciones de rendimiento se han realizado en una NVIDIA H200; el rendimiento en GPUs de consumo o Apple Silicon puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B
- Modelo base oficial: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Sitio de kandinskylab: https://kandinskylab.ai/
- Model card detallada: DETAILED-README.md (en el repositorio)
- Nodos ComfyUI y workflows: carpeta `comfyui/` del repositorio y https://huggingface.co/lvladikov/ComfyUI-Nodes-and-Workflows/blob/main/LVNodes/README.md
- Modelo previo del mismo autor (SeedVR2-1.4B): https://huggingface.co/lvladikov/SeedVR2-1.4B
