# fastforks/geocalib

## Resumen

GeoCalib es un modelo de calibración de cámara a partir de una única imagen RGB, desarrollado originalmente por Veicht et al. (ECCV 2024) en el CVG de la Universidad de Cambridge. El repositorio `fastforks/geocalib` no aloja pesos: es una tarjeta de modelo de un envoltorio (fastforks) que descarga los pesos originales de los autores, los valida por SHA-256 y ofrece dos backends de ejecución (`portable` y `kernels`).

La arquitectura combina una red MSCAN-L que predice campos de perspectiva por píxel (vectores "up" y latitud con confianzas) y un optimizador Levenberg-Marquardt diferenciable que ajusta la longitud focal y la dirección de la gravedad (roll y pitch) a esas predicciones. Como salida devuelve intrínsecos `[3, 3]`, gravedad, roll, pitch, FoV vertical y sus incertidumbres.

Su relevancia para desarrolladores es práctica: ofrece una alternativa de inferencia hasta 11,9x más rápida que el código original (8,91 ms frente a 106 ms en 1080x1920 con backend `kernels`, RTX 5060 Ti) con la misma precisión reportada, y un consumo de memoria pico de 235 MiB en ese modo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MSCAN-L (predictor de campos de perspectiva por píxel) + optimizador Levenberg-Marquardt diferenciable |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de cualquier H x W >= 32, con padding a múltiplo de 32) |
| Tipos de cuantizacion | no disponible (el repositorio reporta fp16 y fp32 en los benchmarks) |
| Idiomas soportados | no disponible (modelo de imagen; no procesa texto) |
| Licencia | CC-BY-4.0 para los pesos; Apache-2.0 para el código original |
| Formato de pesos | no disponible en la tarjeta (descarga de `geocalib-pinhole.tar` desde las releases del repositorio de los autores) |

## Arquitectura y entrenamiento

La red MSCAN-L predice, para cada píxel, un vector de dirección "up" y una latitud, junto con sus confianzas. Sobre esas predicciones, un optimizador Levenberg-Marquardt diferenciable ajusta los parámetros de cámara: longitud focal y dirección de la gravedad (roll y pitch). El resultado es un modelo de calibración de una sola imagen que, además de los intrínsecos, estima la orientación vertical de la escena y el campo de visión vertical, con incertidumbres asociadas.

Los datos de entrenamiento son OpenPano: recortes en perspectiva de aproximadamente 2.800 panoramas públicos de 360 grados procedentes de PolyHaven, HDRMaps, AmbientCG y BlenderKit. No se reportan en la tarjeta detalles sobre RLHF/DPO, número de tokens, ni cronología de entrenamiento. La referencia técnica es el artículo de ECCV 2024 de Veicht et al.

El envoltorio `fastforks` añade kernels optimizados para el backend `kernels`, carga en 0,34 s (frente a 1,80 s del código original), y soporta `torch.compile` y exportación a TensorRT/ONNX, aunque en los benchmarks el backend `kernels` es el que ofrece la menor latencia.

## Capacidades

- Calibración de cámara a partir de una sola imagen RGB: devuelve intrínsecos `[3, 3]`, dirección "up" en el marco de la cámara, roll, pitch y campo de visión vertical.
- Estimación de incertidumbre: `roll_uncertainty`, `pitch_uncertainty`, `vfov_uncertainty`.
- Entrada de cualquier resolución con H y W >= 32 (con padding a múltiplo de 32); probado hasta 3000x4000 en fp16.
- Dos backends de ejecución: `portable` (PyTorch) y `kernels` (kernels optimizados).
- Exportación a ONNX/TensorRT y compatibilidad con `torch.compile`.
- No es un modelo de texto: no genera lenguaje, no admite tool calling, no tiene modo de razonamiento, ni capacidades multilingües o de audio.

## Casos de uso

- Reconstrucción 3D y fotogrametría: obtener intrínsecos y dirección de la gravedad de una única foto para inicializar o validar la pose de la cámara en pipelines de estructura-por-movimiento.
- Rectificación de imagen y corrección de perspectiva: usar roll y pitch estimados para alinear verticales y horizontales en fotos de arquitectura o escenas urbanas antes de su publicación o de análisis posteriores.
- Mejora de flujos de visión por computador en producción: sustituir estimadores lentos (originales ~106 ms en 1080x1920) por el backend `kernels` (8,91 ms) para procesar lotes de imágenes en pipelines de inferencia.
- Aumento de datos y generación sintética consistente con la cámara: emplear los intrínsecos y la orientación estimados para re-renderizar, aplicar transforms de cámara o generar pares de datos de entrenamiento coherentes.
- Verificación de calidad en captura móvil: detectar fotos tomadas con horizontes inclinados o ángulos anómalos a partir de roll, pitch y su incertidumbre, y guiar al usuario a rehacer la captura.
- Análisis de imágenes aéreas o de dron: estimar el FoV vertical y la orientación de la cámara en las que se requiere recuperar parámetros de sensor cuando los EXIF no están disponibles.
- Integración en herramientas de edición y composición: alinear elementos superpuestos en una imagen (por ejemplo, inserción de gráficos o anuncios) ajustándose a la perspectiva real del fondo.

## Benchmarks y rendimiento

Calibración sobre LaMAR2k (imágenes a tamaño original, 1440x1920; AUC de error a 5 grados, protocolo del artículo de GeoCalib). Se muestra la primera fila del informe; los datos adicionales de LaMAR2k están truncados en la información disponible.

| Variante | Dataset | Metrica | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels | torch.compile | TensorRT |
|---|---|---|---|---|---|---|---|---|---|
| `geocalib-pinhole` | LaMAR2k (2000 imágenes) | AUC@5° roll / pitch / vFoV (%) | 92,6 / 76,8 / 41,6 | — | 92,6 / 76,8 / 41,6 | 92,6 / 76,8 / 41,6 | 92,6 / 76,8 / 41,6 | — | 92,6 / 76,8 / 41,6 |

Latencia y memoria en 1080x1920 (calibración sintética, RTX 5060 Ti 16 GB, sm_120):

| Modo | Tiempo (ms) | Memoria pico asignada / reservada (MiB) |
|---|---|---|
| Original | 106 | 502 / 558 |
| Portable | 53,9 | 299 / 340 |
| Kernels | 8,91 | 235 / 312 |

Otras medidas reportadas: en 480x640, `portable` 47,9 ms (251/294 MiB) y `kernels` 48,5 ms (219/276 MiB); en 3000x4000, el modelo se ejecutó en `portable` fp16 con 0,5 GiB asignados en pico. Arranque y primera llamada para `geocalib-pinhole`: carga 1,80 s (original), 0,37 s (portable), 0,34 s (kernels); primera llamada 0,84 s (original), 1,16 s (portable), 0,44 s (kernels).

## Requisitos de hardware

- Memoria: el informe indica 235 MiB asignados / 312 MiB reservados en pico con el backend `kernels` a 1080x1920 en RTX 5060 Ti 16 GB; en `portable` 299 / 340 MiB. Para entrada 3000x4000, 0,5 GiB asignados / 0,6 GiB reservados en `portable` fp16.
- GPU: el informe está medido en RTX 5060 Ti 16 GB (sm_120). Cabe en GPUs de consumo con poca VRAM; no se aportan cifras para A100/H100.
- Backends de despliegue: PyTorch (`portable`), `kernels` (de `fastforks/kernel-libs`), `torch.compile`, ONNX y TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de calibración).
- Preparación: compilación con `torch.compile` ~28,4 s de primera llamada en frío; build de ONNX + engine TensorRT ~29,1 s (en 1080x1920) y ~42,9 s (en 1920x1440).
- Latencia: 8,91 ms con `kernels` frente a 53,9 ms `portable` y 106 ms original en 1080x1920.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos de calibración de cámara de una sola imagen (por ejemplo, DeepCalib, Perspective Fields o la versión original de GeoCalib como implementación de referencia). El único punto de comparación documentado es el propio código original de los autores frente a los backends `portable` y `kernels` del envoltorio:

| Implementacion | Tiempo 1080x1920 | Precisión LaMAR2k (roll/pitch/vFoV) | Licencia |
|---|---|---|---|
| Código original (1dedb29f94fc) | 106 ms | 92,6 / 76,8 / 41,6 | Apache-2.0 (código), CC-BY-4.0 (pesos) |
| `portable` | 53,9 ms | 92,6 / 76,8 / 41,6 | Apache-2.0 / CC-BY-4.0 |
| `kernels` | 8,91 ms | 92,6 / 76,8 / 41,6 | Apache-2.0 / CC-BY-4.0 |

## Limitaciones y advertencias

- El repositorio `fastforks/geocalib` no contiene pesos: cualquier uso descarga `geocalib-pinhole.tar` de las releases de cvg/GeoCalib y valida el SHA-256 (`86d6aeacd8bb`), por lo que la disponibilidad del artefacto depende de los autores originales.
- La licencia de pesos es CC-BY-4.0 y el código Apache-2.0; la tarjeta advierte de que es un paquete de uso en investigación y recomienda revisar los textos de licencia antes de cualquier otro uso.
- No se dispone de métricas de sesgo, alucinación en el sentido lingüístico, ni de cobertura geográfica o de dominios más allá de OpenPano; el modelo asume escenas con verticalidad razonable (horizonte, gravedad) y puede degradar en imágenes aéreas, muy inclinadas o con distorsiones no modeladas.
- Solo se reporta precisión con el AUC a 5 grados; el FoV vertical (41,6 % en LaMAR2k) es sustancialmente menos fiable que roll (92,6 %) y pitch (76,8 %). Es conveniente usar las incertidumbres devueltas como filtro.
- En los benchmarks la exportación a TensorRT solo acelera el predictor de campos (entrada 416x320) y se mantiene el ajuste de cámara en modo eager; no se ha medido mejora de latencia por esa vía.
- No se especifica el número de parámetros ni la arquitectura de cuantización, por lo que no es posible estimar un tamaño de pesos exacto.
- Solo se evalúa el variante `geocalib-pinhole`; variantes para otros modelos de lente o sensores no están documentadas en la tarjeta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/geocalib
- Código del envoltorio: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernel-libs
- Código original de GeoCalib: https://github.com/cvg/GeoCalib (commit `1dedb29f94fc`)
- Descarga de pesos: https://github.com/cvg/GeoCalib/releases/download/v1.0/geocalib-pinhole.tar
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/calibration/models/geocalib/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Licencia de código original: https://github.com/cvg/GeoCalib/blob/1dedb29f94fc11b896c5f572005978aeebccd67f/LICENSE
- README original: https://github.com/cvg/GeoCalib/blob/1dedb29f94fc11b896c5f572005978aeebccd67f/README.md
- Artículo: Veicht et al., "GeoCalib: Learning Single-Image Calibration with Geometric Optimization", ECCV 2024 (enlace directo no disponible en la información proporcionada)
