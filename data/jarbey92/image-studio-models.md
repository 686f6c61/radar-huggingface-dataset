# jarbey92/image-studio-models

## Resumen

`jarbey92/image-studio-models` es un repositorio de conversiones a ONNX de dos modelos oficiales de Real-ESRGAN para superresolución x4: `dibujo.onnx` (RealESRGAN_x4plus_anime_6B, orientado a ilustraciones y dibujos) y `foto.onnx` (RealESRGAN_x4plus, orientado a fotografías). Lo publica el usuario jarbey92 y no está afiliado ni respaldado por los autores originales de Real-ESRGAN.

El problema que resuelve es disponer de pesos de Real-ESRGAN en formato ONNX con SHA-256 documentado, listos para inferencia con ONNX Runtime sin depender de PyTorch ni de BasicSR. Es relevante para pipelines de tratamiento de imagen en producción (frontend, backend sin GPU o motores de inferencia heterogéneos) donde interesa un artefacto portable y verificable.

No son modelos propios ni reentrenados: los pesos provienen de las releases oficiales del repositorio xinntao/Real-ESRGAN, con arquitectura RRDBNet (6 bloques para `dibujo`, 23 bloques para `foto`), escala x4, entrada RGB float32 NCHW en rango 0..1 y dimensiones de lote, alto y ancho dinámicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (según BasicSR, reescrita sin depender del paquete), 6 bloques en `dibujo.onnx` y 23 bloques en `foto.onnx` |
| Parametros totales | No disponible de forma explícita; los ficheros pesan 17 939 969 bytes (`dibujo.onnx`) y 67 051 644 bytes (`foto.onnx`) en fp32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Tipos de cuantizacion | No disponible; los ONNX se exportan en float32 sin cuantización ni poda |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | BSD-3-Clause (Copyright (c) 2021, Xintao Wang) |
| Formato de pesos | ONNX (opset 17), dos ficheros: `dibujo.onnx` y `foto.onnx` |
| Entrada / salida | Entrada `input`, salida `output`; RGB float32 NCHW, rango nominal 0..1; salida sin recortar; escala x4; lote, alto y ancho dinámicos |
| Tamaño del repositorio | 0,1 GB |
| Librería | onnx |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

Arquitectura RRDBNet según la implementación de BasicSR, reescrita en el repositorio de conversión sin dependencia del paquete. `dibujo.onnx` corresponde a `RealESRGAN_x4plus_anime_6B.pth` (6 bloques RRDB) y `foto.onnx` a `RealESRGAN_x4plus.pth` (23 bloques RRDB). Los pesos cargados son `params_ema` (o `params`) en modo estricto, sobre redes de escalado x4.

Las conversiones se realizaron con torch 2.14.1 y onnx 1.23.0 mediante `torch.onnx.export` (exportador clásico, `dynamo=False`) con opset 17. No hay reentrenamiento, cuantización ni poda, y cada modelo se validó con `onnx.checker`. Los pesos originales proceden de las releases oficiales de xinntao/Real-ESRGAN (v0.2.2.4 para el modelo anime y v0.1.0 para el modelo fotográfico). No se documenta en la ficha el volumen de tokens ni la composición del dataset de entrenamiento (los datasets originales de Real-ESRGAN no se detallan aquí).

## Capacidades

- Superresolución x4 de imágenes RGB en formato float32 NCHW (rango 0..1).
- Dos variantes especializadas: `dibujo.onnx` para dibujos, ilustraciones y estilos animados; `foto.onnx` para fotografías.
- Dimensiones de entrada dinámicas en lote, alto y ancho, lo que permite procesar lotes variables sin recompilar el grafo.
- Capacidad de generación de detalle sintético en zonas degradadas (superresolución con reconstrucción perceptiva).
- No incluye tool calling, agentes, visión multimodal, audio ni capacidades de lenguaje.
- Compatibilidad con ONNX Runtime y otros motores de ejecución ONNX (no se detallan en la model card).

## Casos de uso

- Restauración de fotos antiguas o de baja resolución: `foto.onnx` amplía x4 fotografías degradadas; útil en aplicaciones de archivo personal o digitalización de documentos fotográficos donde se acepta reconstrucción perceptiva.
- Escalado de ilustraciones y material de cómic: `dibujo.onnx`, con su variante de 6 bloques, reduce coste de cómputo manteniendo calidad en líneas y colores planos típicos de ilustración.
- Pipelines de generación de imagen con upscaling final: integrar `foto.onnx` como etapa de postprocesado tras modelos text-to-image para llevar salidas de 512 px a 2048 px.
- Aplicación web o de escritorio con ONNX Runtime: la entrada dinámica y el operador estándar de convolución permiten desplegar en navegador (onnxruntime-web) o en backend sin PyTorch.
- Procesado por lotes en servidores sin GPU: dado el tamaño reducido (18 MB el modelo de dibujo y 67 MB el fotográfico en fp32), cabe en memoria de CPU y puede ejecutarse con ONNX Runtime CPU.
- Verificación de integridad en cadena de suministro: los SHA-256 documentados de los ONNX y de los pesos originales permiten auditar artefactos descargados en entornos de producción.
- Ampliación de cartelería o diseños vectoriales rasterizados: usar `dibujo.onnx` para llevar activos rasterizados a tamaños de impresión, revisando antes texto y rostros que la red puede alterar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente una comparación interna no formal con Real-ESRGAN-ncnn-vulkan (fp16) sobre casos sintéticos con una RTX 3050, con un objetivo de 40 dB de PSNR en x4 que se cumple salvo `foto` en un fotograma de vídeo degradado (39,97 dB). No se aporta imagen de referencia ni métricas comparativas adicionales.

| Evaluacion | Resultado documentado |
|---|---|
| PSNR objetivo (x4, sintetico) | 40 dB |
| `dibujo.onnx` | Cumple el objetivo (sin cifra detallada) |
| `foto.onnx` | 39,97 dB en un fotograma de video degradado; resto de casos cumple |
| Comparativa externa | Solo frente a Real-ESRGAN-ncnn-vulkan fp16 en sintetico con RTX 3050 |

## Requisitos de hardware

- VRAM estimada: no publicada. Por tamaño de red en fp32 (18 MB y 67 MB de pesos), la memoria dominada por activaciones depende de la resolución de entrada; el modelo `dibujo` (6 bloques) es sensiblemente más ligero por píxel que `foto` (23 bloques).
- GPU recomendadas: no se especifican en la model card; la única referencia es una RTX 3050 empleada para comparaciones sintéticas.
- ¿Cabe en GPU de consumo?: sí, los dos ficheros son de tamaño reducido (17,9 MB y 67 MB) y son aptos para GPU de consumo, aunque no hay datos publicados de memoria máxima por resolución.
- Opciones de despliegue: ONNX Runtime (CPU/GPU) es la vía directa; el repositorio no detalla soporte en vLLM, Ollama ni TGI (orientados a LLM, no aplicables aquí). Se puede usar cualquier backend compatible con opset 17.
- Latencia y throughput: no disponibles. Se recomienda procesar imágenes grandes por mosaicos, según indica la model card.

## Comparativa con modelos similares

| Modelo | Parametros / tamaño | Escala | Formato | Licencia | Entrada |
|---|---|---|---|---|---|
| `jarbey92/image-studio-models` (`dibujo.onnx`) | 17,9 MB en fp32, RRDBNet 6 bloques | x4 | ONNX opset 17 | BSD-3-Clause | RGB float32 NCHW |
| `jarbey92/image-studio-models` (`foto.onnx`) | 67,0 MB en fp32, RRDBNet 23 bloques | x4 | ONNX opset 17 | BSD-3-Clause | RGB float32 NCHW |
| Real-ESRGAN original (`RealESRGAN_x4plus_anime_6B.pth`) | 17,9 MB (peso `.pth`) | x4 | PyTorch | BSD-3-Clause | tensor RGB |
| RealESRGAN-ncnn-vulkan | No disponible | x4 | ncnn | No disponible en esta ficha | imagen estándar (Vulkan) |
| RealESRGAN_x4plus.pth (v0.1.0) | 67,0 MB (peso `.pth`) | x4 | PyTorch | BSD-3-Clause | tensor RGB |

Las variantes son equivalentes en pesos a sus homólogas en PyTorch; la diferencia práctica es el formato de despliegue (ONNX frente a PyTorch o ncnn) y la ausencia de reentrenamiento.

## Limitaciones y advertencias

- La red inventa detalle: puede alterar texto, rostros y texturas finas, por lo que conviene revisar manualmente el resultado en aplicaciones sensibles.
- Procesa solo RGB: la transparencia (canal alfa) debe tratarse por separado.
- Las imágenes grandes requieren troceado en mosaicos y pueden mostrar uniones visibles.
- La salida no se recorta; hay que limitarla en el rango 0..1 antes de convertir a entero de 8 bits.
- No hay reentrenamiento ni ajuste sobre datos propios; el comportamiento depende íntegramente de los pesos originales de Real-ESRGAN.
- Existe una única referencia de rendimiento (comparación sintética con RTX 3050) y sin imagen de referencia, por lo que no mide calidad real de restauración.
- Licencia: BSD-3-Clause aplicada al repositorio original; las releases de Real-ESRGAN no incluyen una licencia separada para los pesos y la model card indica que se asume la del repositorio. Las condiciones de los datos de entrenamiento originales no están verificadas y cada usuario debe evaluarlas.
- Esta publicación no está afiliada ni respaldada por los autores de Real-ESRGAN.
- Otra versión de las herramientas de exportación puede producir hashes distintos de los documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jarbey92/image-studio-models
- Repositorio oficial de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Licencia BSD-3-Clause completa: https://huggingface.co/jarbey92/image-studio-models/blob/main/LICENSE
- Ficheros ONNX: `dibujo.onnx` (17 939 969 bytes, SHA-256 `e5b61615359c54a20bc7cff6309c20ef4d2543a5b19ac54a04fedbebf4868258`) y `foto.onnx` (67 051 644 bytes, SHA-256 `91c54c6bc1edaf9ac7b1f21c7ebd00aad11e93face8a4e086f57e95adc50320c`)
