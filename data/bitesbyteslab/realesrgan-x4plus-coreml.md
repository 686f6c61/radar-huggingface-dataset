# BitesBytesLab/RealESRGAN-x4plus-CoreML

## Resumen

RealESRGAN-x4plus-CoreML es una conversión a Core ML del modelo Real-ESRGAN x4plus (RRDBNet, 16,70 M de parámetros) realizada por BitesBytesLab, orientada a superresolución ciega 4x sobre Apple Silicon (iOS 18+ / macOS 15+). El objetivo es ejecutar el modelo de forma nativa en la Neural Engine (ANE) de los chips Apple, con pesos en FP16 puro y sin operaciones que rompan la residencia en ANE.

La relevancia de esta conversión radica en el proceso de endurecimiento del grafo: se sustituyen concatenaciones multicanal por concatenaciones incrementales de dos vías, se mantiene el pipeline de fusión por defecto de Core ML para plegar los escalados residuales en las convoluciones, y se saca el padding por reflexión fuera del grafo para evitar que la ANE divida la ejecución. El resultado declarado es un 99,81 % de residencia en ANE en iPhone 17 Pro (1026 de 1028 operaciones), con 37,38 ms por tile de 128x128 a 512x512.

El modelo se distribuye como paquete Core ML precompilado y como mlpackage sin compilar, con licencia BSD-3-Clause. No es un modelo de lenguaje: es un modelo de imagen a imagen para reescalado 4x, pensado para integrarse en aplicaciones iOS y macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (Real-ESRGAN), 23 bloques RRDB, 351 capas Conv2d 3x3 |
| Parametros totales | 16,70 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | FP16 puro (unica variante distribuida); se descartan INT8 y LUT8 por perdida de fidelidad |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | BSD-3-Clause |
| Formato de pesos | Core ML: `.mlmodelc` precompilado (34,11 MB) y `.mlpackage` (34,10 MB), MLProgram FP16 |

## Arquitectura y entrenamiento

El modelo subyacente es RealESRGAN_x4plus (v0.1.0), una red RRDBNet con 23 bloques RRDB y 351 convoluciones 3x3, originalmente entrenada por xinntao para superresolución ciega 4x. Esta ficha no aporta datos sobre el dataset de entrenamiento, el número de tokens o pasos, ni sobre el uso de RLHF/DPO, por lo que esos detalles no están disponibles.

La conversión a Core ML introduce varias decisiones técnicas destacables. Primero, se traza estáticamente con entrada 128x128 y salida 512x512 manteniendo `PassPipeline.DEFAULT`, de modo que Core ML pliega los 69 escalados residuales `* 0.2` internos de los RDB en los pesos de `conv5` (quedan 25 operaciones `mul` en todo el grafo). Segundo, las concatenaciones de 3, 4 y 5 vías dentro de `ResidualDenseBlock` se reescriben como concatenaciones incrementales de dos vías para evitar problemas del compilador de ANE con `concat` multivía, sin coste adicional de operaciones ni latencia (276 operaciones `concat` en total). Tercero, el padding por reflexión (`pre_pad` / `tile_pad`) se gestiona en el host y no dentro del grafo, para que la ANE no se divida por `pad(mode="reflect")`. Cuarto, la salida se acota explícitamente con `torch.clamp(out, 0.0, 1.0) * 255.0` para evitar constantes `fp16(inf)` en el MIL y se exporta como `ImageType(RGB)` para ejecución sin copias sobre `CVPixelBuffer`.

El estudio de cuantización incluido en la model card concluye que FP16 puro es la opción correcta: INT8 lineal sobre convoluciones 3x3 corrompe la salida en la ANE del A19 Pro, y la paletización LUT por grupos falla la compilación en ANE y corrompe el indexado de MPSGraph en Metal. En barridos PTQ con LUT8 por tensor, la SNR de pesos se queda en 42,2 dB frente a los 73,7 dB de FP16, con caídas de PSNR de 7 a 15 dB y sin ganancia de latencia en ANE (60,7 ms frente a 60,6 ms), porque el modelo está limitado por cómputo y activaciones (unos 8.200 FLOPs/Byte en `conv5`).

## Capacidades

- Superresolución ciega 4x de imágenes: entrada 128x128, salida 512x512 por tile.
- Procesamiento por tiles con padding por reflexión gestionado en el host.
- Ejecución nativa en Apple Neural Engine con pesos FP16 y operaciones 4D compatibles con ANE.
- Entrada y salida como `ImageType(RGB)` con contrato de E/S fijo: `input_image` (1, 3, 128, 128) con `scale = 1/255.0` y `bias = [0, 0, 0]`; `output_image` (1, 3, 512, 512) acotada a [0, 255].
- Ejecución sin copias mediante `outputBackings` con `IOSurface + Metal` y `CVPixelBuffer` 32BGRA (tasa de acierto declarada del 100 %, 8 de 8).
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de imagen a imagen.

## Casos de uso

- Mejora de fotos en aplicaciones iOS: el modelo reescala capturas de cámara o imágenes de la fototeca 4x por tiles de 128x128, con 37,38 ms por tile en iPhone 17 Pro, lo que permite procesar en el dispositivo sin subir imágenes a la nube.
- Digitalización de documentos: la model card cita pruebas con escaneos reales de documentos; el modelo puede mejorar la resolución de escaneos antes de OCR, manteniendo el procesamiento local por privacidad.
- Restauración de imágenes antiguas o de baja resolución en macOS: al ejecutarse en ANE con 34,11 MB de peso compilado, cabe en aplicaciones de escritorio con requisitos de memoria reducidos.
- Preprocesado para visión por computador: ampliar recortes pequeños (por ejemplo, matrículas o rostros en imágenes de vigilancia) 4x antes de pasarlos a un detector, aprovechando la ventana de 128x128 por tile.
- Edición y diseño en apps nativas: integración mediante `MLModel(contentsOf:)` para aumentar la resolución de miniaturas o recursos gráficos antes de mostrarlos en pantalla.
- Procesamiento por lotes en servidores Mac: despliegue en macOS 15+ sobre Apple Silicon para pipelines de mejora de imagen donde la latencia por tile y la recarga en caché (50,8 ms) son aceptables.
- Prototipado de pipelines de superresolución en iOS: el paquete `.mlpackage` sin compilar permite inspeccionar y reexportar el grafo antes de integrarlo en producción.

## Benchmarks y rendimiento

Datos declarados en la model card (no se han verificado de forma independiente):

| Metrica | Valor |
|---|---|
| Residencia en ANE (iPhone 17 Pro, A19 Pro) | 99,81 % (1026/1028 operaciones; 0 en GPU) |
| Latencia por tile 128x128 a 512x512 (ANE) | 37,38 ms |
| Latencia por tile (GPU) | 151,88 ms (4,06x mas lenta) |
| Latencia por tile (CPU/BNNS) | 199,97 ms (5,35x mas lenta) |
| Recarga en cache | 50,8 ms |
| Tamano compilado | 34,11 MB |
| Pico global de activacion (351 convs) | 68,94 (body.17.rdb3.conv4), 0 NaN/Inf |
| SNR de pesos FP16 | 73,7 dB |
| PSNR medio FP16 | 55,96 dB |
| PSNR documentos no vistos (doc1 / doc2) | 58,80 / 59,74 dB |
| PSNR gradiente suave | 47,85 dB |
| PSNR checkerboard 2px | 47,84 dB |
| Latencia caliente en ANE de Mac | 60,6 ms |

Comparativa de cuantización incluida en la model card (frente a PyTorch FP32):

| Variante | Tamano | SNR pesos | PSNR medio | doc1 / doc2 | checker_2px | Mac ANE caliente |
|---|---:|---:|---:|---:|---:|---:|
| SKM-LUT8 en 23 RRDB | 17,74 MB | 42,2 dB | 46,99 dB | 49,48 / 55,45 dB | 30,09 dB | No disponible |
| Top-2 RRDB FP16 + LUT8 | 19,25 MB | 42,2 dB | 48,75 dB | 49,81 / 55,58 dB | 35,12 dB | 60,7 ms |
| Top-4 RRDB FP16 + LUT8 | 20,58 MB | 42,2 dB | 50,31 dB | 50,47 / 56,52 dB | 34,89 dB | No disponible |
| Top-20 RRDB FP16 + LUT8 | 31,96 MB | 42,2 dB | 52,03 dB | 56,09 / 58,33 dB | 36,14 dB | No disponible |
| FP16 puro (distribuido) | 34,11 MB | 73,7 dB | 55,96 dB | 58,80 / 59,74 dB | 47,84 dB | 60,6 ms |

## Requisitos de hardware

- Ejecución nativa en Apple Neural Engine: requiere iOS 18+ o macOS 15+ y chip Apple Silicon (verificado en iPhone 17 Pro con A19 Pro; la model card menciona también ANE de Mac).
- Tamaño en disco del paquete compilado: 34,11 MB; el paquete sin compilar ocupa 34,10 MB.
- No hay datos de VRAM ni de memoria unificada consumida en inferencia más allá de la métrica `phys_footprint` de la model card, cuyo valor no aparece completo en la información proporcionada.
- Opciones de despliegue: `MLModel(contentsOf:)` con el bundle `.mlmodelc`, o compilación del `.mlpackage` en tiempo de carga; ejecución sin copias con `outputBackings` sobre `CVPixelBuffer` 32BGRA creado con `IOSurface + Metal`.
- No se indican opciones de despliegue en vLLM, llama.cpp, Ollama o TGI: el formato Core ML no es compatible con esos motores.
- Latencia y throughput: 37,38 ms por tile en iPhone 17 Pro ANE; 60,6 ms por tile en ANE de Mac; recarga en caché de 50,8 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RealESRGAN-x4plus-CoreML (este) | 16,70 M | 4x | Tile 128x128 a 512x512 | BSD-3-Clause | Core ML (ANE, iOS 18+/macOS 15+) |
| RealESRGAN_x4plus (original PyTorch) | 16,70 M | 4x | Entrada variable | BSD-3-Clause | PyTorch, pesos `.pth` |
| realesr-general-x4v3 (SRVGGNetCompact) | No disponible | 4x | No disponible | No disponible | Citado en la model card como alternativa de unos 2,5 MB, mas rapida |

La comparativa se limita a los modelos mencionados en la información proporcionada; no hay datos de benchmarks de las alternativas en esta ficha.

## Limitaciones y advertencias

- Es un modelo de imagen a imagen, no un modelo de lenguaje: no admite texto, código, razonamiento ni tool calling.
- La entrada está fija en 128x128 por tile; imágenes mayores exigen tiling en el host con padding por reflexión, lo que añade complejidad de integración.
- La cuantización a INT8 o LUT8 no es viable en ANE según la model card: corrompe la salida en A19 Pro o falla la compilación, por lo que no se puede reducir el tamaño por debajo de 34,11 MB sin perder fidelidad.
- El rendimiento está verificado en un dispositivo concreto (iPhone 17 Pro, A19 Pro); en chips anteriores o en ANE de Mac la latencia puede diferir (60,6 ms por tile en Mac según los datos disponibles).
- Requiere iOS 18+ o macOS 15+ para el formato MLProgram; no funciona en versiones anteriores del sistema.
- Riesgo de artefactos en imágenes con patrones de alta frecuencia: el PSNR en checkerboard 2px es de 47,84 dB, inferior al de documentos (58,80 / 59,74 dB).
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; conviene revisar los términos del modelo original Real-ESRGAN antes de redistribuir.
- No hay datos sobre sesgos, idiomas ni composición del dataset de entrenamiento original en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/BitesBytesLab/RealESRGAN-x4plus-CoreML
- Repositorio original Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
