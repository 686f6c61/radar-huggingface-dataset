# Biogoly/ComfyUI-SeedVR2-LongVideo

## Resumen
ComfyUI-SeedVR2-LongVideo es un conjunto de workflows y nodos personalizados para ComfyUI orientados al escalado de vídeo de larga duración mediante SeedVR2, con interpolación de fotogramas opcional mediante RIFE y conservación del audio original. Lo desarrolla el usuario Biogoly y se distribuye como repositorio espejo de GitHub en Hugging Face, con licencia MIT. El repositorio no contiene pesos de modelo: su tamaño es de 0,0 GB y los pesos de SeedVR2, RIFE y H3 se descargan por separado.

El problema que resuelve es el procesamiento de clips largos en memoria limitada: divide el vídeo en ventanas temporales solapadas, las procesa por lotes y recompone el resultado, con soporte opcional de dos GPU en paralelo. La versión actual es la v2.3, que añade guía por referencia y ajustes de refinado de movimiento y caras pequeñas. El workflow por defecto duplica ancho, alto y tasa de fotogramas: un clip de 1920 × 1080 a 24 fps pasa a 3840 × 2160 a 48 fps.

Es relevante porque permite flujos de restauración y reescalado de vídeo reproducibles dentro de ComfyUI, comparables entre presets (SeedVR2 frente a H3 Regen2K), con control explícito de solapamiento, dimensiones de trabajo y megapíxeles máximos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto de workflows y nodos personalizados para ComfyUI; no es un modelo con pesos propios) |
| Parametros totales | no disponible (los presets mencionan SeedVR2 3B INT8 y H3, con pesos descargados aparte) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (preset SeedVR2 3B INT8); no disponible para el resto |
| Idiomas soportados | en (inglés, según metadatos) |
| Licencia | MIT |
| Formato de pesos | no aplica (el repositorio contiene workflows JSON, documentación y medios; los pesos son descargas separadas) |

## Arquitectura y entrenamiento
No se trata de un modelo de lenguaje ni de un modelo con arquitectura propia publicada en esta ficha: es un paquete de workflows de ComfyUI que orquesta modelos externos. El pipeline divide el vídeo en fragmentos temporales solapados (ventanas de fotogramas, por ejemplo 33 fotogramas con 8 de solapamiento), aplica SeedVR2 por lotes y recompone la secuencia; opcionalmente interpola fotogramas con RIFE y vuelve a insertar la pista de audio original con FFmpeg. La v2.3 incorpora guía por referencia opcional, refinado de caras pequeñas y de movimiento, y ejecución en dos GPU.

No se proporcionan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, porque el repositorio no entrena modelos. Los nodos v2 comparten herramientas de temporización, solapamiento, interpolación y audio; el preset H3 (Regen2K) es opcional y requiere el nodo ComfyUI-H3-Video-Upsampler.

## Capacidades
- Escalado de vídeo de larga duración por lotes solapados con SeedVR2, con control de `scale`, `max_megapixels`, `chunk_seconds` y `overlap_frames`.
- Interpolación de fotogramas nativa con RIFE para aumentar la tasa de fotogramas (por ejemplo, de 24 a 48 fps).
- Duplicación configurable de resolución y FPS: 1920 × 1080 a 24 fps produce 3840 × 2160 a 48 fps con el preset por defecto.
- Conservación del audio original en el archivo final.
- Guía por referencia opcional (v2.3) para escenas con seguimiento, multitudes y texturas en movimiento.
- Refinado opcional de caras pequeñas y de movimiento (v2.2).
- Ejecución en una GPU o restauración paralela en dos GPU (multi-GPU).
- Preset alternativo H3 Regen2K con refinado de caras pequeñas opcional (2 megapíxeles, tres pasos).
- Compatibilidad con ComfyUI 0.46.0, VideoHelperSuite 1.7.9 y FFmpeg.
- No incluye generación de texto, razonamiento, código, tool calling ni capacidades de agentes.

## Casos de uso
- Restauración de grabaciones de vigilancia o deportivas de baja resolución: el pipeline procesa clips largos por ventanas solapadas y duplica resolución y FPS, lo que permite revisar detalles como matrículas o movimientos rápidos sin cargar el vídeo completo en memoria.
- Mejora de material de archivo para edición profesional: un clip de 1280 × 720 pasa a 2560 × 1440 con SeedVR2 y se interpola a doble FPS con RIFE, manteniendo el audio original para el montaje final.
- Escalado de contenido para redes sociales: el preset por defecto convierte 1080p24 en 4K48, adecuado para publicaciones que exigen mayor resolución y fluidez.
- Procesamiento de clips extensos en equipos con VRAM limitada: el ajuste de `overlap_frames` (de 8 a 4) y `chunk_seconds` evita fallos de memoria al dividir ventanas de 33 fotogramas en fragmentos de 29.
- Flujos de trabajo reproducibles en ComfyUI: los workflows versionados (v1.4, v2.0 a v2.3) permiten fijar parámetros de calidad (MP4 CRF 18, dimensiones de trabajo al 70 %) y repetir renders entre proyectos.
- Comparación de métodos de restauración: el repositorio documenta cómo igualar tamaños de salida entre SeedVR2 y H3 (por ejemplo, `scale` a 1,5 con `max_megapixels` a 0) para comparar tiempos de render con la misma carga de píxeles.
- Procesado paralelo en estaciones con dos GPU: la opción multi-GPU de v2.1 y v2.3 reparte la restauración entre dos tarjetas para reducir el tiempo total de render.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma numérica; el repositorio menciona que el preset SeedVR2 3B INT8 requiere gestionar memoria mediante `chunk_seconds`, `overlap_frames` y `max_megapixels`, y que una ventana de 33 fotogramas puede dividirse en 29 si falta memoria.
- GPU recomendadas: no disponible; se documenta soporte de una GPU o de dos GPU en paralelo (dual GPU), sin modelos concretos.
- Cabe en GPU de consumo: no disponible; el uso de un preset de 3B en INT8 y el ajuste de dimensiones de trabajo al 70 % sugiere que está pensado para GPUs con VRAM moderada, pero no se especifican tarjetas.
- Opciones de despliegue: ComfyUI 0.46.0 con nodos nativos de SeedVR2 e interpolación de fotogramas, VideoHelperSuite 1.7.9, FFmpeg y, para H3, ComfyUI-H3-Video-Upsampler. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; se recomienda cronometrar varios lotes de metraje representativo, teniendo en cuenta que un solo lote omite el trabajo repetido en las uniones.

## Comparativa con modelos similares
| Aspecto | SeedVR2 + RIFE (v2.3) | H3 + RIFE (v2.0) | SeedVR2 v1.4 |
|---|---|---|---|
| Tipo | Workflow de escalado y interpolación | Workflow de redibujado Regen2K | Workflow de subgrafo con nodos nativos |
| Salida por defecto | 2× ancho, 2× alto y 2× FPS (1080p24 a 4K48) | Unos 1920 × 1080 desde 1280 × 720 (2 MP, tres pasos) | Tamaño completo, FPS original |
| Enfoque | Preservar detalle de origen; guía por referencia opcional | Redibujado; refinado de caras pequeñas opcional | Proyectos existentes |
| Licencia | MIT | no disponible (pesos y nodo aparte) | MIT |
| Disponibilidad | Workflow JSON en Hugging Face y código en GitHub | Workflow JSON en Hugging Face; requiere ComfyUI-H3-Video-Upsampler | Workflow JSON en Hugging Face |

## Limitaciones y advertencias
- El repositorio no contiene pesos: es necesario descargar SeedVR2, RIFE y, en su caso, H3 por separado, e instalar los nodos personalizados antes de abrir los workflows.
- La restauración de caras puede inventar rasgos en zonas muy desenfocadas; el propio autor recomienda comprobar expresiones y parecido en movimiento.
- Riesgo de parpadeo o texturas inventadas en las uniones entre ventanas solapadas; hay que revisar los puntos de corte al reducir `overlap_frames`.
- Los presets producen tamaños de salida distintos (por ejemplo, 2560 × 1440 con SeedVR2 frente a unos 1920 × 1080 con H3 desde 1280 × 720), por lo que las comparaciones de tiempo deben hacerse a igual tamaño.
- Documentación y metadatos solo en inglés; no hay información sobre sesgos más allá de las advertencias sobre caras.
- Solo se han probado las versiones indicadas (ComfyUI 0.46.0, VHS 1.7.9); otras versiones pueden romper la compatibilidad de los nodos.
- La licencia MIT permite uso comercial, pero los pesos de los modelos externos pueden tener condiciones propias no detalladas aquí.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema poco contrastado.

## Enlaces
- Hugging Face: https://huggingface.co/Biogoly/ComfyUI-SeedVR2-LongVideo
- Workflow SeedVR2 + RIFE v2.3: https://huggingface.co/Biogoly/ComfyUI-SeedVR2-LongVideo/resolve/main/workflows/SeedVR2_LongVideo_RIFE_v2.3.json?download=true
- Código fuente en GitHub: https://github.com/biogoly/ComfyUI-SeedVR2-LongVideo/tree/5e55dc2664d9670a85ab88e366a1b83c000a259e
- Changelog: https://huggingface.co/Biogoly/ComfyUI-SeedVR2-LongVideo/blob/main/CHANGELOG.md
- Video comparativo de escalado: https://huggingface.co/Biogoly/ComfyUI-SeedVR2-LongVideo/resolve/main/media/seedvr2-v2.3-upscale.mp4
- Video de caras en segundo plano: https://huggingface.co/Biogoly/ComfyUI-SeedVR2-LongVideo/resolve/main/media/seedvr2-background-faces.mp4
- Imagen comparativa de escalado: https://huggingface.co/Biogoly/ComfyUI-SeedVR2-LongVideo/resolve/main/media/seedvr2-v2.3-upscale.png
- Imagen comparativa de caras: https://huggingface.co/Biogoly/ComfyUI-SeedVR2-LongVideo/resolve/main/media/seedvr2-background-faces.png
- VideoHelperSuite: https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite
