# hajiqasim358/nextcut-frame-models

## Resumen

NextCut frame models es un repositorio de modelos ONNX empaquetados por hajiqasim358 para el editor de vídeo NextCut, orientado a interpolación de frames en dispositivos móviles. No es un modelo de lenguaje, sino un conjunto de tres redes de visión por computador: dos modelos de interpolación de frames (RIFE 4.25 lite y EMA-VFI small) y un modelo de superresolución (Real-ESRGAN general-x4v3). El objetivo es generar cámara lenta fluida y mejorar fotogramas de clips de foto directamente en el teléfono.

Los modelos se han convertido a ONNX desde los pesos PyTorch originales publicados por sus autores (opset 20 para interpolación, opset 17 para superresolución) y se han verificado frente a las implementaciones de referencia. El repositorio ocupa 0,2 GB en total y no requiere GPU dedicada: están pensados para ejecutarse en CPU/NPU móvil mediante ONNX Runtime.

Su relevancia radica en que agrupa en un único paquete con licencias permisivas (MIT, Apache-2.0 y BSD-3-Clause) tres componentes de visión clásicos que normalmente se distribuyen por separado, facilitando su integración en pipelines de edición de vídeo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales convolucionales y de atención para interpolación de frames (RIFE, EMA-VFI) y superresolución (Real-ESRGAN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; modelo de visión) |
| Tipos de cuantizacion | no disponible (se distribuyen en float32 ONNX) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT (RIFE), Apache-2.0 (EMA-VFI), BSD-3-Clause (Real-ESRGAN); campo `license` del repo: other |
| Formato de pesos | ONNX (opset 20 para interpolación, opset 17 para superresolución) |

Detalle por fichero:

| Fichero | Modelo | Resolución de trabajo | Licencia |
|---|---|---|---|
| `rife_lite_640x384.onnx` | RIFE 4.25 lite (Practical-RIFE, hzwer) | 640x384 | MIT |
| `ema_small_t_960x544.onnx` | EMA-VFI small, tiempo arbitrario (MCG-NJU) | 960x544 | Apache-2.0 |
| `realesr_general_x4v3.onnx` | Real-ESRGAN realesr-general-x4v3 (xinntao) | 4x, cualquier tamaño | BSD-3-Clause |

Entradas y salidas de los modelos de interpolación: `img0`, `img1` float32 [1,3,H,W] RGB en rango 0..1 y `t` float32 [1,1,1,1]; salida `frame` float32 [1,3,H,W]. Entrada y salida de superresolución: `input` float32 [1,3,H,W] RGB 0..1, salida `output` float32 [1,3,4H,4W].

## Arquitectura y entrenamiento

RIFE (Real-Time Intermediate Flow Estimation) estima flujos intermedios entre dos frames para sintetizar el fotograma correspondiente a un instante `t`. La variante lite reduce el coste computacional para ejecución en tiempo real en móvil. EMA-VFI emplea atención inter-frame para extraer movimiento y apariencia de forma eficiente, y soporta tiempos arbitrarios `t` en el intervalo entre los dos frames. Real-ESRGAN general-x4v3 es una red de superresolución ciega entrenada con datos sintéticos puros para escalar 4x imágenes del mundo real.

No se dispone de información sobre el número de parámetros, volumen de datos de entrenamiento, composición del dataset ni procesos de ajuste (RLHF/DPO no aplican a modelos de visión). La conversión a ONNX se realizó desde los pesos oficiales de los autores y se validó contra PyTorch: para Real-ESRGAN se reporta una diferencia máxima de 4e-6 y se incluye el SHA-256 del peso original (`realesr-general-x4v3.pth`: 8dc7edb9ac80ccdc30c3a5dca6616509367f05fbc184ad95b731f05bece96292). Los checksums y tamaños de todos los ficheros están en `catalog.json`.

## Capacidades

- Interpolación de frames entre dos imágenes consecutivas para generar fotogramas intermedios en un instante `t`.
- Generación de cámara lenta (slow motion) a partir de vídeo con tasa de frames original.
- Interpolación con tiempo arbitrario mediante EMA-VFI (no limitada a puntos medios).
- Superresolución 4x de imágenes mediante Real-ESRGAN general-x4v3, con soporte de cualquier tamaño de entrada.
- Procesado por tiles de 128 píxeles en el caso de Real-ESRGAN para limitar el uso de memoria en móvil.
- Ejecución en ONNX Runtime sobre CPU/NPU de teléfono.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Cámara lenta en editor de vídeo móvil: insertar frames intermedios entre fotogramas consecutivos con RIFE o EMA-VFI para reproducir a menor velocidad sin saltos, usando el instante `t` para controlar la posición del frame sintetizado.
- Estabilización perceptiva de clips a baja tasa de frames: interpolar hasta 60 o 120 fps para suavizar el movimiento en grabaciones de móvil antes de exportar.
- Mejora de clips de foto ("AI Enhance"): aplicar Real-ESRGAN por tiles de 128 píxeles sobre cada fotograma de un clip de imagen fija para aumentar resolución 4x antes de exportar.
- Restauración de material de archivo o de baja resolución: usar Real-ESRGAN general-x4v3 para escalar fotogramas de vídeo antiguo o comprimido en un pipeline offline.
- Integración en apps de edición multiplataforma: al estar en ONNX, el mismo grafo se ejecuta en Android, iOS o escritorio mediante ONNX Runtime sin reentrenar ni reconvertir.
- Generación de contenido para redes sociales: combinar interpolación y superresolución para producir clips cortos en cámara lenta a mayor resolución a partir de material grabado a 30 fps.
- Pipelines de postproducción por lotes: procesar secuencias de frames con RIFE lite (640x384) para previsualizaciones rápidas y con EMA-VFI small (960x544) para renders de mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,2 GB, por lo que cada modelo ONNX es de decenas de MB y cabe holgadamente en memoria de móvil.
- GPU recomendadas: no se especifican; el caso de uso declarado es ejecución en teléfono (CPU/NPU) mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: sí, cualquier GPU con soporte ONNX Runtime (CUDA, DirectML, CoreML) puede ejecutar los grafos; no se dan cifras de VRAM.
- Opciones de despliegue: ONNX Runtime (móvil y escritorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput: no disponibles. Se indica que RIFE lite está pensado para tiempo real en móvil y que Real-ESRGAN se ejecuta por tiles de 128 píxeles para controlar memoria, pero sin cifras medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución / escala | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NextCut frame models (este repo) | Interpolación + superresolución | 640x384, 960x544, 4x | ONNX | MIT / Apache-2.0 / BSD-3-Clause | Hugging Face, 0 descargas |
| Practical-RIFE (hzwer) | Interpolación | configurable | PyTorch | MIT | GitHub |
| EMA-VFI (MCG-NJU) | Interpolación con tiempo arbitrario | configurable | PyTorch | Apache-2.0 | GitHub |
| Real-ESRGAN (xinntao) | Superresolución | 4x (general-x4v3) | PyTorch | BSD-3-Clause | GitHub |

La diferencia principal frente a los proyectos originales es el empaquetado en ONNX listo para móvil y la verificación numérica frente a PyTorch; los modelos subyacentes son los mismos pesos publicados por los autores.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni multilingües.
- La interpolación puede producir artefactos en oclusiones, movimientos rápidos no lineales, cambios de iluminación bruscos o texto en pantalla.
- RIFE lite trabaja a 640x384 y EMA-VFI small a 960x544; entradas de mayor resolución deben redimensionarse o trocearse, con posible pérdida de detalle.
- Real-ESRGAN general-x4v3 puede alucinar texturas en zonas de bajo detalle o introducir halos en bordes; conviene revisar resultados en material crítico.
- El campo `license` del repositorio es `other`, con nombre `mit-apache-2.0-and-bsd-3-clause`: cada fichero se rige por la licencia de su modelo original (MIT, Apache-2.0 o BSD-3-Clause), por lo que hay que respetar la licencia correspondiente al fichero usado.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de uso en producción ni soporte del autor más allá de la model card.
- No se publican parámetros, benchmarks ni latencias medidas; el rendimiento real en dispositivo debe validarse por el integrador.
- Los pesos se distribuyen en float32 ONNX; no se ofrecen versiones cuantizadas (int8, fp16) en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/hajiqasim358/nextcut-frame-models
- Practical-RIFE (RIFE): https://github.com/hzwer/Practical-RIFE
- Licencia RIFE: https://github.com/hzwer/Practical-RIFE/blob/main/LICENSE
- EMA-VFI: https://github.com/MCG-NJU/EMA-VFI
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
