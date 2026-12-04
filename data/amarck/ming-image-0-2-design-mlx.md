# amarck/Ming-Image-0.2-Design-MLX

## Resumen

Ming-Image-0.2-Design-MLX es un port no oficial del modelo de generación de imágenes inclusiónAI/Ming-Image-0.2-Design, adaptado de forma nativa a MLX para su ejecución en Apple Silicon. Lo desarrolla el usuario independiente amarck y no tiene relación con inclusiónAI, que es el autor original de los pesos. El problema que resuelve es claro: permitir que un modelo de difusión de gran tamaño con capacidades avanzadas de renderizado de texto se ejecute en hardware de Apple sin depender de PyTorch, transformers ni diffusers, usando exclusivamente MLX.

El modelo combina un codificador de texto BailingMoeV2 de 16B parámetros totales con 0,8B activos (MoE con 256 expertos enrutados), un conector Qwen2 de 1,5B, un transformer de difusión de 6B y un decodificador VAE de Qwen-Image que produce imágenes RGBA. La inferencia es pura en MLX y está pensada solo para text-to-image, con resoluciones cuadradas de 1024² o 2048² y 12 pasos por defecto.

Es relevante porque demuestra que un modelo de difusión de esta escala puede ejecutarse en un MacBook con memoria unificada de 32-48 GB con un consumo de memoria de aproximadamente 19 GiB a 1024² y 24 GiB a 2048², muy por debajo de los 65-121 GiB que requiere la implementación PyTorch sobre MPS. Además, mantiene una fidelidad alta respecto al modelo original, incluyendo el renderizado de texto en las imágenes generadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (DiT) con codificador de texto MoE BailingMoeV2 y VAE Qwen-Image RGBA |
| Parametros totales | Codificador de texto: 16B; conector: 1,5B; DiT: 6B |
| Parametros activos | 0,8B en el codificador de texto (MoE con 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Codificador de texto en 8-bit affine (grupo 64); conector, proyecciones, DiT y VAE en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX (repositorio de 32,4 GB; descarga aproximada de 30 GB) |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusión para generación de imágenes compuesto por varias piezas: un codificador de texto BailingMoeV2 con arquitectura Mixture of Experts (16B totales, 0,8B activos, 256 expertos enrutados), un conector basado en Qwen2 de 1,5B, un transformer de difusión de 6B y un decodificador VAE de Qwen-Image que genera imágenes en formato RGBA. En este port, las convoluciones causales 3D del VAE se colapsan exactamente a 2D para fotogramas únicos, lo que permite procesar una sola imagen sin la dimensión temporal.

El port se validó componente a componente contra la implementación original en PyTorch (CUDA A100 BF16, MPS BF16 y una referencia FP32). Los token ids, los position ids del RoPE 3D, el scheduler y el ruido sembrado son exactos (diferencia menor a 5e-7 frente a CUDA). El decodificador VAE alcanza 50-55 dB de PSNR, la velocidad del DiT en el paso 0 tiene coseno mayor o igual a 0,9996 frente a CUDA y el conector supera 0,99999. Las optimizaciones incluyen un kernel Metal fusionado para RMSNorm por cabeza más RoPE de 3 ejes, la eliminación del padding de alineación enmascarado, `mx.compile` y la liberación del codificador de texto tras la codificación. No se dispone de información sobre el dataset de entrenamiento original ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en resoluciones cuadradas de 1024² y 2048².
- Renderizado de texto dentro de la imagen con alta fidelidad: 94,4% de coincidencia exacta OCR a 1024² y 100% a 2048² en la prueba del autor.
- Salida en formato RGBA (canal alfa incluido).
- Generación por lotes mediante archivo de prompts, con liberación del codificador de texto entre codificaciones para mantener el pico de memoria constante.
- Reproducibilidad de semillas con semántica de `torch.manual_seed`, equivalente al ruido inicial de la referencia CUDA.
- No soporta edición de imágenes ni descomposición en capas.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de difusión, no un LLM de propósito general).

## Casos de uso

- Generación de material gráfico para diseño: el modelo está orientado a graphic design y renderiza texto legible dentro de la imagen, lo que permite crear carteles, portadas o mockups con titulares integrados sin postprocesado.
- Prototipado rápido de assets en macOS: un desarrollador puede generar imágenes de 1024² en 17-24 segundos en un M5 Max sin salir del ecosistema Apple ni instalar PyTorch.
- Producción de banners y creatividades con texto: gracias al 100% de coincidencia OCR a 2048², es adecuado para piezas donde el copy debe ser exacto.
- Generación por lotes de imágenes para catálogos o datasets sintéticos: el flag `--prompts-file` permite procesar muchos prompts manteniendo el pico de memoria de una sola imagen.
- Integración en flujos de diseño con transparencia: la salida RGBA facilita la composición sobre fondos en herramientas de diseño.
- Experimentación e investigación en Apple Silicon: sirve como referencia para estudiar la fidelidad de ports MLX frente a CUDA en modelos de difusión de gran escala.
- Generación de ilustraciones cuadradas para redes sociales o documentación técnica a 1024² con 12 pasos.

## Benchmarks y rendimiento

Rendimiento medido en MacBook Pro M5 Max con 128 GB y 12 pasos:

| Metrica | PyTorch en MPS (BF16) | Este repo (MLX) |
|---|---|---|
| s/paso a 1024² (prompt corto / largo / cabin) | 1,84 / 2,11 / 2,90 | 1,31 / 1,37 / 1,88 |
| Tiempo por imagen 1024² (incluye carga, codificación y decodificación) | 27-37 s | 17-24 s |
| s/paso a 2048² | 12,6 | 8,2 |
| Memoria a 1024² | 65 GiB | ≈ 19 GiB |
| Memoria a 2048² | 121 GiB | ≈ 24 GiB |

Fidelidad y calidad:

| Prueba | Resultado |
|---|---|
| Token ids, position ids RoPE 3D, scheduler, ruido sembrado | Exacto (|Δ| < 5e-7 vs CUDA) |
| Decodificador VAE | 50-55 dB PSNR |
| Velocidad DiT paso 0 | cos ≥ 0,9996 vs CUDA |
| Conector | cos ≥ 0,99999 |
| DiT+VAE MLX vs PyTorch FP32 (12 pasos) | 38-51 dB |
| Codificador de texto 8-bit vs FP32 | cos 0,985-0,995 |
| Renderizado de texto (OCR exact-match) | 94,4% a 1024², 100% a 2048² |

## Requisitos de hardware

- Memoria unificada mínima de 32 GB para 1024²; 48 GB recomendados para 2048².
- Consumo real medido: aproximadamente 19 GiB a 1024² y 24 GiB a 2048².
- Probado en macOS 26 con MLX 0.32.5 sobre un M5 Max; otros chips Apple Silicon deberían funcionar pero no están probados.
- No requiere GPU dedicada; se ejecuta sobre la GPU integrada de Apple Silicon mediante Metal.
- Despliegue mediante el paquete `ming_mlx` incluido en el repositorio (comando `python -m ming_mlx.generate`), con opciones `--resolution`, `--steps`, `--seed`, `--prompts-file` y `--no-compile`.
- Requiere Python 3.10 o superior.
- Latencia estimada: 17-24 s por imagen a 1024² y aproximadamente 8,2 s por paso a 2048² (con limitación térmica en ejecuciones sostenidas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-MLX (este) | 16B texto (0,8B activos) + 6B DiT | no disponible | 1024²/2048² | MIT | MLX, Apple Silicon |
| Ming-Image-0.2-Design (original) | 16B texto (0,8B activos) + 6B DiT | no disponible | 1024²/2048² | MIT | PyTorch, CUDA/MPS |
| Alternativas de difusión para texto en imagen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo text-to-image: no admite edición de imágenes ni descomposición en capas.
- Solo resoluciones cuadradas de 1024² o 2048².
- Solo funciona con CFG 1.0 (el valor por defecto del modelo original).
- Los tokens de consulta aprendidos del codificador de texto pueden enrutarse de forma distinta a PyTorch en algunos empates exactos de score en capas MoE, aunque las características que consume el DiT siguen coincidiendo con FP32 a cos ≥ 0,9997.
- Las imágenes BF16 de 12 pasos de cualquier backend difieren en detalle fino; la trayectoria es caótica y ni siquiera una ejecución FP32 exacta queda por encima de 22-25 dB respecto a una imagen CUDA BF16.
- La prueba de renderizado de texto es de una sola semilla y debe tratarse como canario de regresión, no como benchmark.
- Solo probado en macOS 26 con MLX 0.32.5 y M5 Max; otros chips no están verificados.
- El repositorio tiene 390 descargas y 1 like, lo que indica una validación comunitaria muy limitada.
- Licencia MIT, lo que permite uso comercial, pero el autor del port no ofrece garantías y no está afiliado a inclusiónAI.
- No se dispone de información sobre sesgos del modelo original ni sobre limitaciones idiomáticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/amarck/Ming-Image-0.2-Design-MLX
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Repositorio MLX: https://github.com/ml-explore/mlx
