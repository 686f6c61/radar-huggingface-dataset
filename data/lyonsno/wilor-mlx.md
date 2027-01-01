# lyonsno/wilor-mlx

## Resumen

WiLoR-MLX es una implementación en MLX (el framework de Apple para Apple Silicon) del modelo WiLoR-mini para estimación de pose 3D de manos. Lo desarrolla el usuario lyonsno como port nativo del modelo original de warmshao, y resuelve la inferencia de pose de manos en chips Apple Silicon sin depender de PyTorch en tiempo de ejecución.

La arquitectura combina un backbone ViT-H/16 (1280 dimensiones de embedding, 32 capas, 16 cabezas, 210 tokens), el modelo de mano MANO con 778 vértices y 16 articulaciones mediante Linear Blend Skinning, y una RefineNet de refinamiento multi-escala. El total ronda los 610 millones de parámetros.

Es relevante para desarrolladores que trabajan con visión por computador en Mac: el port MLX reduce la latencia frente a PyTorch MPS (36 ms frente a 50 ms en benchmarks aislados, y cola de distribución mucho más estable en uso en vivo), con pesos en float32 e int4 y licencia MIT para el código y los pesos (aunque MANO tiene licencia aparte del Max Planck Institute).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-H/16 backbone + RefineNet + modelo de mano MANO |
| Parametros totales | ~610M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de 210 tokens: 192 parches + 18 aprendibles) |
| Tipos de cuantizacion | float32 y int4 disponibles; float16 también evaluado |
| Idiomas soportados | no disponible (modelo de visión, sin modalidad de texto) |
| Licencia | MIT (código y pesos); MANO con licencia separada del Max Planck Institute |
| Formato de pesos | safetensors (wilor-mlx.safetensors 2.4 GB, wilor-mlx-int4.safetensors 490 MB) |

## Arquitectura y entrenamiento

El modelo es un port del WiLoR-mini original. El backbone es un ViT-H/16 con dimensión de embedding 1280, 32 capas y 16 cabezas de atención, que procesa 210 tokens (192 parches de imagen más 18 tokens aprendibles). Sobre ese backbone, la RefineNet aplica deconvoluciones multi-escala, muestreo bilineal en rejilla y refinamiento de parámetros MANO. El modelo MANO aporta 778 vértices y 16 articulaciones con Linear Blend Skinning y cadena cinemática.

Los pesos incluidos en este repositorio contienen únicamente el backbone ViT, la RefineNet y embeddings aprendibles; no se empaquetan datos de MANO. La librería `WiLoR.from_pretrained()` descarga los activos de WiLoR-mini original y convierte MANO localmente en la primera ejecución (requiere torch en ese paso inicial; después no). No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo RLHF/DPO (no aplica, no es un modelo de lenguaje).

## Capacidades

- Estimación de pose 3D de manos a partir de recortes de imagen de 256×256.
- Predicción de 21 keypoints 3D por mano (`pred_keypoints_3d`, forma 1×21×3).
- Reconstrucción de malla: 778 vértices por mano (`pred_vertices`, forma 1×778×3).
- Inferencia nativa en Apple Silicon mediante MLX, sin necesidad de PyTorch en tiempo de ejecución.
- Dos variantes de pesos (float32 e int4) con precisión numérica cercana a PyTorch float32.
- Pipeline completo: backbone ViT + MANO + RefineNet de refinamiento.

## Casos de uso

- Seguimiento de manos en vivo en Mac: con latencia p50 de ~36 ms aislada y ~61 ms en ventana de sidecar estable en M4 Max, es adecuado para aplicaciones interactivas de seguimiento en tiempo real.
- Captura de movimiento de manos para animación: los 778 vértices y 16 articulaciones permiten retargeting a rigs de personajes en herramientas de animación.
- Interfaces de realidad aumentada en Apple Silicon: integrable como sidecar nativo sin la sobrecarga de PyTorch MPS.
- Investigación en visión por computador en Mac: reproducción de experimentos WiLoR-mini con la misma precisión numérica (diferencias sub-milímetro frente a PyTorch).
- Sistemas de rehabilitación o análisis ergonómico: seguimiento de posición de dedos y muñeca a partir de vídeo monocular.
- Aplicaciones de producto con despliegue offline: el tamaño int4 (490 MB) facilita distribuir el modelo en apps para Mac sin descargas de 2.4 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión o datasets en la información disponible. Se incluyen a continuación mediciones de latencia del autor:

| Backend y escenario | p50 | p90 | p95 | p99 | FPS |
|---|---|---|---|---|---|
| MLX (wilor-mlx), sidecar estable M4 Max | ~61 ms | ~62 ms | ~63 ms | ~66 ms | no disponible |
| PyTorch MPS 2.5.0, sidecar estable M4 Max | ~85 ms | ~144 ms | ~238 ms | ~427 ms | no disponible |
| MLX aislado, M4 Max | 36 ms | 36 ms | no disponible | no disponible | 28 |
| PyTorch MPS aislado, M4 Max | 50 ms | 51 ms | no disponible | no disponible | 20 |

Impacto de cuantización en M4 Max (aislado):

| Variante | p50 | FPS |
|---|---|---|
| float32 | 36 ms | 28 |
| float16 | 36 ms | 28 |
| int4 | 37 ms | 27 |

Error numérico frente a PyTorch WiLoR-mini en float32:

| Variante | Diferencia máxima en pred_vertices | Diferencia máxima en pred_keypoints_3d |
|---|---|---|
| float32 | 0.006 | 0.006 |
| int4 | 0.061 | 0.059 |

## Requisitos de hardware

- Inferencia nativa exclusivamente en Apple Silicon (MLX); no se indica soporte para GPU NVIDIA ni CPU x86.
- VRAM/memoria unificada: pesos float32 ~2.4 GB; int4 ~490 MB. No se especifica el pico de memoria en ejecución.
- GPUs recomendadas: Apple M4 Max probado; también validado en M2 Pro (80 fotogramas: MLX p50/p90/p95 252/355/418 ms frente a PyTorch MPS 358/490/571 ms).
- No se detallan el resto de chips Apple Silicon (M1, M3, etc.) ni requisitos mínimos.
- Despliegue: librería wilor-mlx 0.3.1 (`WiLoR.from_pretrained()`); no se mencionan otros backends como Ollama, vLLM o llama.cpp.
- La primera ejecución requiere torch para la conversión puntual de MANO; después torch no se usa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lyonsno/wilor-mlx (este) | ~610M | no disponible | MIT (MANO aparte) | Hugging Face + GitHub |
| BasinShapers/wilor-mlx | no disponible (mismos pesos descritos) | no disponible | no disponible | Hugging Face; incluye detector de manos y benchmarks actualizados |
| warmshao/WiLoR-mini (original) | no disponible en la información | no disponible | no disponible | Hugging Face + GitHub; base del port |
| PyTorch WiLoR-mini + MPS | mismo modelo, runtime PyTorch | no disponible | no disponible | GitHub; más lento en Apple Silicon |

## Limitaciones y advertencias

- La licencia MIT cubre el código y los pesos del repositorio, pero el modelo MANO tiene licencia propia del Max Planck Institute: para uso comercial debe revisarse aparte.
- El repositorio no incluye datos de MANO; el primer `from_pretrained()` descarga activos de WiLoR-mini y convierte MANO localmente (requiere torch y red).
- La entrada esperada es un recorte de mano de 256×256×3; no se documenta en la información disponible el detector de mano (solo aparece en el repositorio BasinShapers).
- No hay datos de sesgo ni de alucinación (no es un modelo de lenguaje).
- El modelo solo funciona en Apple Silicon mediante MLX; no hay soporte descrito para otros backends de producción.
- La variante int4 introduce diferencias de hasta 0.061 en vértices y 0.059 en keypoints 3D frente a PyTorch float32: aceptable para seguimiento visual, pero a tener en cuenta para tareas que requieran precisión sub-milimétrica.
- No se han publicado benchmarks de precisión en datasets estándar en la información disponible.

## Enlaces

- [Hugging Face: lyonsno/wilor-mlx](https://huggingface.co/lyonsno/wilor-mlx)
- [GitHub: lyonsno/wilor-mlx](https://github.com/lyonsno/wilor-mlx)
- [Hugging Face: BasinShapers/wilor-mlx](https://huggingface.co/BasinShapers/wilor-mlx)
- [Hugging Face: warmshao/WiLoR-mini](https://huggingface.co/warmshao/WiLoR-mini)
- [GitHub: warmshao/WiLoR-mini](https://github.com/warmshao/WiLoR-mini)
- [MANO hand model (Max Planck Institute)](https://mano.is.tue.mpg.de/)
- [Perceptasia](https://github.com/lyonsno/perceptasia)
