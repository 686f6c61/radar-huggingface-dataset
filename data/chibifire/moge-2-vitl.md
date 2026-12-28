# chibifire/moge-2-vitl

## Resumen

MoGe-2 ViT-L es un modelo de estimación de geometría monocular que, a partir de una sola imagen RGB, predice un mapa de puntos métrico, profundidad, una máscara de validez y los parámetros intrínsecos de la cámara. Está desarrollado por el equipo de MoGe de Microsoft (paper arXiv:2507.02546, repositorio `microsoft/MoGe`) y esta ficha corresponde a una copia no oficial publicada por el usuario `chibifire`, que reproduce los pesos originales de `Ruicheng/moge-2-vitl` del 10 de junio de 2025.

La relevancia de esta copia concreta radica en que el pipeline de Pixal3D (TencentARC) referencia explícitamente `Ruicheng/moge-2-vitl` en su `inference.py` para la estimación de cámara, por lo que esta réplica sirve como espejo estable de esos pesos. La arquitectura se basa en un Vision Transformer de tamano grande (ViT-L) con unos 1.305 millones de parámetros en el fichero `model.pt` (1,3 GB), y la variante publicada aquí es la que no incluye predicción de normales de superficie.

No se dispone de información sobre longitud de contexto, idiomas soportados ni cuantizaciones publicadas en la información proporcionada; el modelo es una red de visión pura sin componente de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L) para geometría monocular |
| Parametros totales | 1.305.030.700 bytes en `model.pt` (tamano del checkpoint; numero exacto de parametros no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de imagen, sin texto) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch), 1,3 GB; SHA-256 `3eefd4abb2102f38f12b2d1992e5ff15e4923e5431c67dd494afe157e0111cd5` |

## Arquitectura y entrenamiento

MoGe-2 emplea un backbone ViT-L que procesa una única imagen y produce, en una sola pasada, un mapa de puntos métrico, profundidad, máscara de validez e intrínsecos de cámara. La innovación principal descrita en el paper (arXiv:2507.02546) es la obtención de escala métrica precisa junto con detalles finos de geometría, frente a enfoques anteriores que solo recuperaban profundidad relativa o requerían calibración adicional. Esta versión concreta excluye la cabeza de normales de superficie.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. El checkpoint original fue publicado el 10 de junio de 2025 y esta copia mantiene `model.pt` byte a byte idéntico al original.

## Capacidades

- Estimación de mapa de puntos métrico a partir de una sola imagen.
- Predicción de profundidad (depth map).
- Generación de máscara de validez de la predicción.
- Estimación de intrínsecos de cámara (parámetros de la cámara).
- Variante sin normales de superficie (la versión con normales es otra checkpoint).
- Integración con el paquete `moge` mediante `MoGeModel.from_pretrained`.
- No soporta tool calling, agentes, texto ni capacidades multilingües.

## Casos de uso

- Reconstrucción 3D a partir de una imagen: el modelo devuelve un mapa de puntos métrico que puede convertirse directamente en malla o nube de puntos para pipelines de fotogrametría de una sola vista.
- Estimación de cámara en Pixal3D: el `inference.py` de Pixal3D (TencentARC) invoca explícitamente `Ruicheng/moge-2-vitl` para obtener los intrínsecos, por lo que esta copia sirve como espejo para reproducir ese pipeline.
- Realidad aumentada: la profundidad métrica y los intrínsecos permiten anclar objetos virtuales con escala correcta sobre una imagen o fotograma.
- Robótica móvil y navegación: estimación de profundidad monocular para obstáculos y distancia a superficies cuando no hay sensor LiDAR disponible.
- Generación de contenido 3D: entrada para modelos de generación de mallas o escenas que necesitan una nube de puntos inicial con escala real.
- Procesamiento de vídeo: aplicar el modelo fotograma a fotograma para obtener profundidad y movimiento de cámara aproximados en secuencias.
- Control de calidad en visión por computador: la máscara de validez permite filtrar regiones donde la predicción geométrica no es fiable antes de usar el resultado aguas abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un ViT-L de ~1,3 GB en pesos, la inferencia en fp32 requiere aproximadamente 5-6 GB de VRAM contando activaciones para resoluciones moderadas; en fp16/bf16 se reduce a unos 3-4 GB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: NVIDIA A100, H100 o RTX 4090 para procesar lotes o resoluciones altas; RTX 3080/4080 suficientes para imágenes individuales.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en fp16 para una imagen a la vez.
- Opciones de despliegue: el paquete oficial `moge` (`MoGeModel.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoGe-2 ViT-L (esta copia) | ~1,3 GB en checkpoint | no aplica | Profundidad, mapa de puntos, cámara | MIT | Hugging Face (`chibifire/moge-2-vitl`) |
| MoGe-2 ViT-L con normales | no disponible | no aplica | Lo anterior + normales | MIT (según upstream) | Hugging Face (`Ruicheng/moge-2-vitl`) |
| Depth Anything V2 | no disponible | no aplica | Profundidad relativa | no disponible en la información | Hugging Face |
| Metric3D v2 | no disponible | no aplica | Profundidad métrica | no disponible en la información | Hugging Face |

Los datos de los modelos alternativos no provienen de la información proporcionada y se incluyen solo como referencia de categoría; no se dispone de cifras comparativas de rendimiento.

## Limitaciones y advertencias

- Es una copia no oficial: la procedencia y la integridad del fichero están verificadas por SHA-256, pero el mantenimiento y las actualizaciones dependen del usuario `chibifire`, no de Microsoft.
- Esta variante no predice normales de superficie; si el pipeline las necesita, hay que usar el checkpoint correspondiente del repositorio original.
- Es un modelo de visión pura: no procesa texto, no tiene ventana de contexto y no soporta instrucciones en lenguaje natural.
- La estimación de escala métrica puede degradarse en escenas sin referencias de escala fiables o con condiciones de iluminación extremas (comportamiento esperado en modelos monoculares; no se documentan métricas concretas en la información disponible).
- Riesgo de alucinación geométrica en regiones ocluidas o texturas repetitivas; la máscara de validez debe usarse para filtrar esas zonas.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda conservar el aviso de copyright y verificar los términos del fichero `LICENSE` incluido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de esta copia concreta.

## Enlaces

- Hugging Face (esta copia): https://huggingface.co/chibifire/moge-2-vitl
- Modelo original: https://huggingface.co/Ruicheng/moge-2-vitl/tree/39c4d5e957afe587e04eec59dc2bcc3be5ecd968
- Paper: https://arxiv.org/abs/2507.02546
- Código oficial: https://github.com/microsoft/MoGe
- Pixal3D: https://github.com/TencentARC/Pixal3D
