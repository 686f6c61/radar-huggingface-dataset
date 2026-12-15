# fastforks/anycalib

## Resumen

AnyCalib es un modelo de calibración de cámara a partir de una única imagen RGB, desarrollado por Tirado-Garín y Civera (ICCV 2025) y empaquetado por el proyecto fastforks. Resuelve el problema de estimar los parámetros intrínsecos de una cámara (fx, fy, cx, cy y campo de visión vertical) sin necesidad de patrones de calibración, secuencias de vídeo ni información de profundidad, lo que lo hace útil para reconstrucción 3D, fotogrametría y pipelines de visión por computador donde solo se dispone de una instantánea.

La arquitectura se basa en un backbone DINOv2 ViT-L/14 con un decodificador DPT ligero que predice un rayo por píxel en coordenadas tangentes sobre la esfera unitaria, seguido de un ajuste lineal y un refinamiento de Gauss-Newton para obtener las intrínsecas del modelo de cámara seleccionado. El repositorio de Hugging Face es únicamente una model card: no aloja pesos, sino que fastforks descarga los checkpoints originales de los autores y los verifica mediante SHA-256.

El modelo está marcado como experimental, con licencia Apache-2.0 en código y pesos, y ofrece dos backends de ejecución (`portable` y `kernels`) con soporte para torch.compile y TensorRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-L/14 con decodificador DPT ligero (predicción de rayos por píxel + ajuste lineal + Gauss-Newton) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada H x W >= 32, múltiplo de 32) |
| Tipos de cuantizacion | fp16, fp32 (TensorRT en fp16 por defecto) |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | PyTorch (.pt); exportable a ONNX y TensorRT |
| Pipeline | image-feature-extraction |
| Libreria | fastforks |
| Variantes | `anycalib-pinhole@1` |
| Entrada | Una imagen RGB |
| Salida | Intrínsecas `[3, 3]`, vfov; gravedad, roll y pitch donde el modelo los estima |
| Backends | `portable`, `kernels` |

## Arquitectura y entrenamiento

AnyCalib emplea un backbone DINOv2 ViT-L/14 preentrenado sobre LVD-142M (el conjunto curado de imágenes web de DINOv2, no publicado) y lo afina sobre el split de perspectiva OpenPano (OP_p), compuesto por recortes en perspectiva de panoramas de 360 grados públicos de PolyHaven, HDRMaps, AmbientCG y BlenderKit. El decodificador DPT ligero produce un rayo por píxel expresado en coordenadas tangentes sobre la esfera unitaria mediante convex upsampling. A partir de esos rayos, un ajuste lineal seguido de refinamiento de Gauss-Newton estima las intrínsecas del modelo de cámara elegido.

La variante `anycalib-pinhole` devuelve las intrínsecas de pinhole (fx, fy, cx, cy) y el campo de visión vertical; no estima gravedad en esta variante. El modelo acepta entradas de cualquier tamaño H x W >= 32, rellenadas a múltiplos de 32, y se ha probado hasta 3000x4000 en fp16 sobre una RTX 5060 Ti de 16 GB con 1,0 GiB de memoria pico asignada.

## Capacidades

- Calibración de cámara a partir de una única imagen RGB.
- Estimación de intrínsecas pinhole: fx, fy, cx, cy.
- Estimación del campo de visión vertical (vfov).
- Predicción de un rayo por píxel en coordenadas tangentes sobre la esfera unitaria.
- Estimación de gravedad, roll y pitch en las variantes que lo soportan (no en `anycalib-pinhole`).
- Soporte de entradas de resolución arbitraria (H x W >= 32, múltiplo de 32).
- Exportación a ONNX y TensorRT; compatibilidad con torch.compile.
- Dos backends de ejecución: `portable` y `kernels`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión).

## Casos de uso

- Reconstrucción 3D a partir de una sola imagen: el modelo proporciona las intrínsecas necesarias para inicializar pipelines de Structure-from-Motion o NeRF/3DGS cuando no se dispone de metadatos EXIF ni de patrones de calibración.
- Fotogrametría con imágenes de móvil o dron: estimación de fx, fy, cx, cy y vfov para cámaras desconocidas, útil en levantamientos donde no se registraron los parámetros de la lente.
- Preprocesado en pipelines de visión por computador: normalización de imágenes de fuentes heterogéneas antes de tareas de detección, segmentación o profundidad monocular que asumen una cámara pinhole conocida.
- Realidad aumentada y visión artificial: calibración rápida de la cámara de un dispositivo a partir de un frame para superponer contenido 3D con la perspectiva correcta.
- Edición fotográfica y corrección de perspectiva: el vfov estimado permite corregir distorsiones de perspectiva o simular cambios de lente en postproducción.
- Análisis de imágenes de vigilancia o cámaras IP: estimación de intrínsecas cuando solo se dispone de capturas sueltas y no de la ficha técnica del dispositivo.
- Datasets y benchmarking: generación automática de etiquetas de calibración para conjuntos de imágenes no anotados, o evaluación de métodos de calibración single-image contra las intrínsecas predichas.

## Benchmarks y rendimiento

### Precisión en datasets públicos (protocolo GeoCalib, AUC@5 grados %)

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels | TensorRT |
|---|---|---|---|---|---|---|---|
| `anycalib-pinhole` | LaMAR2k, 2000 imágenes, roll / pitch / vfov | – / – / 51.6 | no disponible | – / – / 51.6 | – / – / 51.6 | – / – / 51.5 | no disponible |
| `anycalib-pinhole` | LaMAR2k, cada 10ª imagen (200), roll / pitch / vfov | – / – / 48.5 | – / – / 48.5 | – / – / 48.4 | – / – / 48.5 | – / – / 48.4 | no disponible |
| `anycalib-pinhole` | LaMAR2k, 2000 imágenes a 480x640, vfov | no disponible | no disponible | – / – / 13.0 | no disponible | no disponible | – / – / 13.1 |
| `anycalib-pinhole` | LaMAR2k, cada 40ª imagen a 1080x1920, vfov | no disponible | no disponible | – / – / 7.4 | no disponible | no disponible | – / – / 7.4 |

### Velocidad y memoria (calibración sintética, 1080x1920, RTX 5060 Ti 16 GB, sm_120)

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Aceleración kernels vs portable | Memoria pico original (MiB, alloc/reserved) | Portable | Kernels |
|---|---|---|---|---|---|---|---|---|
| `anycalib-pinhole` | 38.4 | 29.4 | 21.5 | 1.8x | 1.4x | 1343 / 1352 | 705 / 742 | 739 / 812 |

### Arranque y primera llamada

| Modelo | Carga original (s) | Portable (s) | Kernels (s) | Primera llamada original (s) | Portable (s) | Kernels (s) |
|---|---|---|---|---|---|---|
| `anycalib-pinhole` | 4.09 | 1.73 | 1.53 | 0.58 | 0.69 | 0.37 |

### torch.compile y TensorRT (1080x1920)

| Modelo | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Preparación compile (s) | Preparación ONNX+engine (s) | Memoria pico portable (MiB) | Compile | Kernels | TensorRT |
|---|---|---|---|---|---|---|---|---|---|---|
| `anycalib-pinhole` | 29.4 | 25.5 | 12.0 | 21.5 | 16.5 | 116 | 705 / 742 | 719 / 756 | 739 / 812 | 778 / 780 |

A 480x640: portable 29.9 ms, TensorRT 12.4 ms, preparación ONNX+engine 118 s, memoria pico portable 693 / 704 MiB, TensorRT 750 / 768 MiB.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 705 MiB de memoria pico asignada en backend `portable` a 1080x1920 (742 MiB reservada); 739 / 812 MiB en backend `kernels`; 778 / 780 MiB con TensorRT.
- Entrada grande probada: 3000x4000 en fp16 sobre RTX 5060 Ti 16 GB con 1,0 GiB pico asignada y 1,1 GiB reservada.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks); cualquier GPU CUDA con al menos ~1,5 GiB de VRAM libre debería ser suficiente.
- Cabe en GPU consumer: sí, con margen amplio; los benchmarks se ejecutaron en una RTX 5060 Ti de 16 GB.
- Opciones de despliegue: PyTorch (backends `portable` y `kernels`), torch.compile, exportación a ONNX y TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia: 21,5 ms por imagen 1080x1920 con backend `kernels`, 29,4 ms con `portable`, 12,0 ms con TensorRT fp16. Primera llamada: 0,37 s con `kernels`, 0,69 s con `portable`. Carga del modelo: 1,53 s con `kernels`, 1,73 s con `portable`.
- Preparación de optimizaciones: torch.compile tarda 16,5 s en frío; la construcción de ONNX + engine de TensorRT tarda 116 s.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otros modelos de calibración single-image (como GeoCalib, que se cita únicamente como origen del protocolo de evaluación). La model card solo compara la implementación de fastforks con el código original de los autores y con sus propios backends.

| Aspecto | AnyCalib (fastforks) | Código original (javrtg/AnyCalib) |
|---|---|---|
| Backbone | DINOv2 ViT-L/14 + DPT | DINOv2 ViT-L/14 + DPT |
| Licencia | Apache-2.0 | Apache-2.0 (código) / Apache-2.0 (pesos) |
| Pesos incluidos en el repo | No (descarga verificada por SHA-256) | Sí (releases de GitHub) |
| Backends | portable, kernels | PyTorch original |
| Velocidad 1080x1920 | 29,4 ms (portable) / 21,5 ms (kernels) | 38,4 ms |
| Memoria pico | 705 MiB (portable) | 1343 MiB |

## Limitaciones y advertencias

- Modelo marcado como experimental por el propio proyecto; no se recomienda su uso en producción sin validación previa.
- La variante `anycalib-pinhole` no estima gravedad; solo intrínsecas pinhole y campo de visión vertical.
- La precisión en campo de visión vertical sobre LaMAR2k degrada notablemente al reducir la resolución: AUC@5 grados de 51,6 % a resolución nativa frente a 13,0 % a 480x640 y 7,4 % a 1080x1920 en el subconjunto evaluado.
- Los resultados de roll y pitch aparecen como no disponibles en la tabla de precisión para esta variante.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones de intrínsecas incorrectas en imágenes con geometría atípica, distorsiones fuertes no modeladas o escenas sin líneas rectas.
- Licencia Apache-2.0 en código y pesos, con uso comercial permitido según la model card; el proyecto advierte que el paquete de código original es de uso de investigación y recomienda revisar las cadenas de licencia antes de otros usos.
- Los datos de entrenamiento incluyen LVD-142M, que no está publicado, lo que limita la reproducibilidad completa del entrenamiento.
- Los pesos no se alojan en Hugging Face: se descargan de los releases de GitHub de los autores y se verifican por SHA-256, lo que introduce una dependencia externa en el despliegue.
- El rendimiento medido corresponde a una RTX 5060 Ti 16 GB (sm_120) con torch 2.14.1+cu130; en otras GPU los tiempos pueden variar.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/anycalib
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de AnyCalib: https://github.com/javrtg/AnyCalib (commit `027a8497d893`)
- Pesos `anycalib_pinhole.pt`: https://github.com/javrtg/AnyCalib/releases/download/v1.0.0/anycalib_pinhole.pt
- `card.toml` con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/calibration/models/anycalib/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Licencia original: https://github.com/javrtg/AnyCalib/blob/027a8497d893f4b2596f23d6324c05e4b81064ed/LICENSE
- README original: https://github.com/javrtg/AnyCalib/blob/027a8497d893f4b2596f23d6324c05e4b81064ed/README.md
