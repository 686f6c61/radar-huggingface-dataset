# Hawkynt/mediadroid-models

## Resumen

MediaDroid Models es una colección de pesos preconvertidos para MediaDroid, un reproductor multimedia para Android que reproduce películas y series desde almacenamiento local y recursos de red compartidos. El repositorio no contiene un modelo de lenguaje ni un modelo generativo de propósito general: agrupa redes de interpolación de fotogramas (RIFE 4.25 lite, DAIN, XVFI) y de superresolución (RealSR), empaquetadas en formatos optimizados para dispositivos móviles como TFLite, ONNX y ncnn. El autor es Hawkynt, desarrollador del propio reproductor MediaDroid.

La relevancia de esta ficha es distinta a la de un modelo de lenguaje: aquí el interés está en el despliegue de redes neuronales de visión por computador en Android, con conversiones verificadas numéricamente, comprobaciones de integridad por SHA-256 y una integración que activa cada modelo solo si un autotest determina que el dispositivo es lo bastante rápido. Los modelos grandes (`dain/`, `xvfi/`, `flavr/`, `cain/`, `realsr/`) no se incluyen en el APK y se descargan bajo demanda.

El tamaño total del repositorio es de 0,6 GB y las descargas registradas son 44. No hay información sobre arquitecturas transformer, parámetros de lenguaje, contexto ni idiomas: se trata de un paquete de artefactos de inferencia para visión, no de un modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales de interpolación de fotogramas (RIFE 4.25 lite, DAIN, XVFI-Net) y superresolución (RealSR); no es un transformer |
| Parametros totales | No disponible de forma agregada; RIFE 4.25 lite ~29 MB en TFLite y ~72 MB en ONNX; DAIN ~51 MB en cuatro redes; XVFI ~11 MB en pesos float16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | float32 (RIFE TFLite/ONNX), float16 (XVFI); la conversión a float16 de RIFE se descartó por resultados incorrectos |
| Idiomas soportados | No disponible (modelos de visión, sin procesamiento de lenguaje) |
| Licencia | `mit-apache-and-xvfi-research`; componentes MIT (RIFE/Practical-RIFE, DAIN, dain-ncnn-vulkan) y XVFI solo para investigación y educación |
| Formato de pesos | TFLite, ONNX (opset 17), ncnn (`.param` + `.bin`) |

## Arquitectura y entrenamiento

El repositorio agrupa varias redes independientes. RIFE 4.25 lite es una red de interpolación de fotogramas que recibe dos imágenes (`img0`, `img1`) y produce el fotograma intermedio en t = 0,5; la entrada es 1×640×768×3 en NHWC float32 en rango [0,1] para TFLite y NCHW para ONNX, con resolución 576p ampliada a múltiplo de 128. Los pesos originales (`flownet.pkl`, licencia MIT de Practical-RIFE) se cargaron como tensores en una red reescrita a partir de la arquitectura publicada, se exportaron a ONNX y se convirtieron con onnx2tf; en la conversión se usan tamaños en lugar de factores de escala, la rejilla identidad y el plano temporal son constantes, y el padding del warp se implementa con coordenadas fijadas y relleno de ceros. Frente a PyTorch, la salida TFLite difiere en 0,00008 de media y solo el 0,08 % de los valores difieren en más de 1/255.

DAIN (Depth-Aware Video Frame Interpolation, CVPR 2019) se distribuye tal como lo convirtió nihui para ncnn en dain-ncnn-vulkan, con cuatro redes (`depthnet`, `flownet`, `ctxnet`, `interpolation`) que emplean capas propias de DAIN (`dain.Correlation`, `dain.OpticalFlowWarp`, `dain.DepthFlowProjection`, `dain.FilterInterpolation`) implementadas en CPU y Vulkan. XVFI-Net (ICCV 2021) usa pesos entrenados en Vimeo con escala de módulo 2 y un nivel más grueso, con bloques (`extract`, `context`, `bottom`, `flow1`, `flow2`, `flow3`, `refine`) exportados a ncnn mediante un script propio, incluyendo warp inverso y reversión complementaria de flujo con pesos gaussianos. No se documentan datos de entrenamiento propios, RLHF ni DPO: son pesos de terceros reconvertidos.

## Capacidades

- Interpolación de fotogramas de vídeo: genera el fotograma intermedio entre dos consecutivos (RIFE en t = 0,5; DAIN y XVFI con flujos y profundidad).
- Interpolación consciente de profundidad con DAIN, que estima mapas de profundidad y flujos ópticos para manejar oclusiones.
- Interpolación de flujo grueso a fino con XVFI-Net, orientada a movimiento complejo y grandes desplazamientos.
- Superresolución de vídeo mediante RealSR (incluido en el repositorio como `realsr/`).
- Ejecución en Android con backend CPU y Vulkan (ncnn) y TFLite.
- Verificación de integridad de cada archivo descargado mediante SHA-256.
- Activación condicionada por autotest de rendimiento del dispositivo.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni capacidades multilingües.

## Casos de uso

- Reproducción de vídeo con interpolación en tiempo real en Android: MediaDroid usa RIFE 4.25 lite para duplicar la tasa de fotogramas de contenido local o de red, activándolo solo si el autotest confirma que el dispositivo es suficientemente rápido.
- Mejora de vídeo de baja tasa de fotogramas en dispositivos de gama alta: los modelos DAIN y XVFI, descargados bajo demanda, permiten interpolación de mayor calidad en equipos con NPU o GPU potentes.
- Restauración y ampliación de resolución de vídeo antiguo o comprimido: RealSR se emplea para superresolución dentro del reproductor, con descarga separada del APK.
- Integración en pipelines de posprocesado de vídeo fuera de Android: los artefactos ONNX (RIFE, opset 17) y ncnn (DAIN, XVFI) pueden ejecutarse en servidores o estaciones de trabajo con ONNX Runtime o ncnn.
- Evaluación de conversiones TFLite/ONNX: el repositorio sirve como referencia reproducible para verificar la fidelidad numérica de conversiones de redes de visión (diferencia media de 0,00008 en RIFE).
- Desarrollo de reproductores y apps multimedia: los SHA-256 publicados y la estructura de descarga bajo demanda son un patrón reutilizable para distribuir modelos grandes en aplicaciones móviles.
- Investigación en interpolación de fotogramas: XVFI se distribuye explícitamente para investigación y educación, útil para comparar métodos coarse-to-fine frente a RIFE o DAIN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento medido es una latencia: en un Galaxy S20 (Snapdragon 865), un fotograma intermedio con RIFE 4.25 lite tarda aproximadamente 1,7 s en CPU, la unidad más rápida para esta red en ese dispositivo, muy lejos del tiempo real. No se aportan cifras de throughput ni de latencia para DAIN, XVFI o RealSR.

## Requisitos de hardware

- VRAM estimada: no disponible; son modelos pequeños (RIFE ~29 MB TFLite, DAIN ~51 MB, XVFI ~11 MB) y el consumo de memoria en inferencia no se documenta.
- GPU recomendadas: no se especifican modelos de escritorio; el destino principal son SoC móviles con NPU y GPU potentes. En el caso medido, Snapdragon 865 ejecuta RIFE en CPU en ~1,7 s por fotograma.
- Compatibilidad con GPU de consumo: no disponible; no hay datos para RTX 4090, A100 o H100.
- Opciones de despliegue: TFLite (RIFE), ONNX Runtime (RIFE, opset 17), ncnn con backend CPU y Vulkan (DAIN, XVFI); integración nativa en la app Android MediaDroid.
- Latencia y throughput: solo el dato de ~1,7 s por fotograma en Snapdragon 865 con RIFE en CPU; el resto no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MediaDroid Models (RIFE 4.25 lite) | Interpolación de fotogramas | ~29 MB TFLite / ~72 MB ONNX | TFLite, ONNX | MIT (componente) | Hugging Face, integrado en MediaDroid |
| Practical-RIFE (hzwer) | Interpolación de fotogramas | Pesos PyTorch (`flownet.pkl`) | PyTorch | MIT | GitHub |
| dain-ncnn-vulkan (nihui) | Interpolación con profundidad | ~51 MB | ncnn | MIT | GitHub |
| XVFI (JihyongOh) | Interpolación coarse-to-fine | ~11 MB en esta conversión | PyTorch original, ncnn aquí | Investigación y educación | GitHub, Hugging Face |

La comparativa se limita a los proyectos de origen, ya que no se proporcionan datos de benchmarks que permitan comparar calidad o velocidad entre ellos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso en esos términos es inadecuado.
- La licencia es compuesta: MIT y Apache para los componentes, pero XVFI queda restringido a investigación y educación, lo que impide su uso comercial.
- RIFE 4.25 lite tarda ~1,7 s por fotograma en un Snapdragon 865 en CPU, por lo que no es apto para interpolación en tiempo real en dispositivos de gama media o baja.
- La conversión a float16 de RIFE produjo resultados incorrectos y no se ofrece; solo están disponibles float32 para RIFE y float16 para XVFI.
- No hay información sobre sesgos, alucinaciones o limitaciones idiomáticas porque el modelo no procesa lenguaje.
- Los modelos grandes se descargan bajo demanda y dependen de la verificación SHA-256; una descarga corrupta o manipulado debe rechazarse.
- No se documentan métricas de calidad perceptual (PSNR, SSIM, LPIPS) ni comparaciones frente a otros interpoladores.
- La fecha de creación del repositorio (2026-11-03) y la de actualización (2026-11-06) deben tratarse con cautela si se contrastan con el resto de la información.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hawkynt/mediadroid-models
- Repositorio MediaDroid: https://github.com/Hawkynt/MediaDroid
- Practical-RIFE: https://github.com/hzwer/Practical-RIFE
- dain-ncnn-vulkan: https://github.com/nihui/dain-ncnn-vulkan
- ncnn: https://github.com/Tencent/ncnn
- XVFI: https://github.com/JihyongOh/XVFI
- Licencia XVFI: https://huggingface.co/Hawkynt/mediadroid-models/blob/main/LICENSE-XVFI
