# fastforks/film

## Resumen

FILM (Frame Interpolation for Large Motion) es un modelo de interpolación de fotogramas de vídeo presentado por Reda et al. en ECCV 2022. Este repositorio, publicado por el usuario `fastforks`, no aloja pesos propios: es una model card que describe la variante `film_net` con los pesos Style (la configuración publicada por defecto) tal como los porta el proyecto `dajes/frame-interpolation-pytorch`. El modelo genera el fotograma intermedio entre dos imágenes RGB consecutivas en un instante `timestep` arbitrario (0.5 por defecto).

La relevancia de esta ficha radica en que el repositorio documenta una implementación optimizada (backend `portable` y backend `kernels`) con mediciones detalladas de latencia, memoria y precisión numérica frente al código original, verificadas frente a referencias del código original con una tolerancia máxima de diferencia absoluta de 5e-05 en CPU float32. El modelo está entrenado sobre Vimeo-90K (triplets/septuplets) y soporta resoluciones de entrada desde 64x64 hasta 1988x2880, con padding a múltiplos de 64.

La arquitectura es una red piramidal de 7 niveles con un extractor de características compartido entre niveles, flujos residuales bidireccionales y un decodificador tipo U-Net. El modelo está etiquetado como experimental y su licencia es Apache-2.0, con uso comercial permitido según la evidencia de licencia recogida en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red piramidal de 7 niveles con extractor convolucional compartido, flujos residuales bidireccionales y decodificador tipo U-Net (film_net, variante Style) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de dos imágenes RGB) |
| Tipos de cuantizacion | fp32, fp16 (según las pruebas documentadas); no se mencionan cuantizaciones enteras |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (PyTorch); los pesos no se alojan en el repositorio, se descargan desde el enlace del autor y se verifican por SHA-256 |
| Variante | `film@1` (film-net-style-fp32.pt) |
| Tamano de entrada | cualquier H x W >= 64, con padding a múltiplo de 64 |
| Backends | `portable`, `kernels` |
| Tarea | interpolation (pipeline: image-to-image) |
| Tier | experimental |

## Arquitectura y entrenamiento

FILM emplea una pirámide de imágenes de 7 niveles construida a partir de los dos fotogramas de entrada. Un subárbol convolucional extractor de características es compartido por todos los niveles, de modo que los niveles gruesos se benefician de muestras de entrenamiento finas. Sobre esa pirámide se estima una pirámide de flujo residual en ambas direcciones con un predictor compartido por los niveles gruesos. En los 5 niveles más finos se deforman (warp) tanto las imágenes como las características de ambos fotogramas al instante `timestep` solicitado, y un decodificador tipo U-Net produce el fotograma intermedio. El modelo se entrena para predecir el fotograma central; otros instantes se obtienen como fotogramas centrales de fotogramas centrales.

El entrenamiento utiliza Vimeo-90K (septuplets y triplets para interpolación de fotogramas), según la configuración `film_net-Style.gin` del repositorio `google-research/frame-interpolation`. La model card no documenta el número exacto de tokens ni de iteraciones, ni si hubo etapas de ajuste fino con RLHF/DPO (no aplica a un modelo de visión). La innovación técnica destacable es la combinación de un extractor compartido entre niveles con flujos residuales bidireccionales, que permite manejar movimiento grande entre fotogramas sin aumentar proporcionalmente el coste computacional.

## Capacidades

- Interpolación de fotogramas de vídeo entre dos imágenes RGB consecutivas en un instante arbitrario `timestep` (0.5 por defecto; 0 devuelve el primer fotograma, 1 el segundo).
- Manejo de movimiento grande gracias a la pirámide de 7 niveles y a los flujos residuales bidireccionales.
- Salida en RGB en el rango [0, 1].
- Soporte de resoluciones variables: cualquier H x W >= 64 con padding a múltiplo de 64; probado hasta 1988x2880 en fp16 sobre una RTX 5060 Ti de 16 GB.
- Dos backends de ejecución: `portable` (PyTorch) y `kernels` (kernels optimizados del proyecto fastforks).
- Compatibilidad con `torch.compile` y exportación a TensorRT (ONNX + engine).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión para interpolación.

## Casos de uso

- Conversión de vídeo de baja tasa de fotogramas a alta tasa (por ejemplo, de 24 a 60 fps): el modelo genera los fotogramas intermedios a partir de pares consecutivos, con latencia de 160 ms por fotograma 1080x1920 usando el backend `kernels` sobre RTX 5060 Ti.
- Restauración de vídeo antiguo o grabado a baja cadencia: al interpolar fotogramas intermedios se suaviza el movimiento y se reduce el efecto de salto entre fotogramas, aprovechando la capacidad de manejar movimiento grande.
- Slow-motion de material deportivo o cinematográfico: la interpolación a `timestep` arbitrario permite generar cámara lenta sin necesidad de grabar a alta velocidad, manteniendo coherencia en escenas con movimiento rápido.
- Postproducción y efectos visuales: generación de fotogramas intermedios para ajustar la duración de planos o para rellenar huecos en secuencias con fotogramas perdidos.
- Procesamiento por lotes en pipelines de vídeo: el modelo se puede integrar en un pipeline de PyTorch o TensorRT para procesar secuencias completas, con un coste de preparación de 203 s para construir el engine de TensorRT y 41,1 s para la primera llamada con `torch.compile`.
- Aplicaciones de visión por computador que requieren aumentación temporal: generación de pares o triplets sintéticos para entrenar otros modelos de vídeo, aprovechando que el modelo está entrenado sobre Vimeo-90K y generaliza a DAVIS 2017 con PSNR de 27,63 en 480p.
- Demostraciones interactivas en GPU de consumo: con 1826 MiB de memoria pico asignada en el backend `kernels` a 1080x1920, cabe en tarjetas de 8 GB o superiores para resoluciones moderadas.

## Benchmarks y rendimiento

### Precisión en DAVIS 2017

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels | TensorRT |
|---|---|---|---|---|---|---|---|
| `film` | DAVIS 2017 480p, 180 triplets, PSNR / SSIM | 27,63 / 0,8105 | 27,46 / 0,8092 | 27,63 / 0,8105 | 27,63 / 0,8105 | 27,63 / 0,8104 | no disponible |
| `film` | DAVIS 2017, primer triplet por vídeo a 1080p (90), PSNR | no disponible | no disponible | 28,71 | no disponible | no disponible | 28,71 |

### Velocidad y memoria (interpolación sintética 1080x1920, RTX 5060 Ti 16 GB)

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Aceleración kernels vs portable | Memoria pico asignada/reservada original (MiB) | Portable (MiB) | Kernels (MiB) |
|---|---|---|---|---|---|---|---|---|
| `film` | 464 | 381 | 160 | 2,9x | 2,4x | 2953 / 3556 | 2397 / 2720 | 1826 / 2332 |

### Arranque y primera llamada

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `film` | 0,29 | 0,32 (480x854) | 0,33 (480x854) | 0,95 | 0,25 (480x854) | 0,07 (480x854) |

### torch.compile y TensorRT (1080x1920)

| Modelo | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Preparación compile (s) | Preparación ONNX + engine (s) | Memoria pico portable (MiB) | Compile (MiB) | Kernels (MiB) | TensorRT (MiB) |
|---|---|---|---|---|---|---|---|---|---|---|
| `film` | 381 | 332 | 189 | 160 | 41,1 | 203 | 2397 / 2720 | 2666 / 3192 | 1826 / 2332 | 2658 / 2658 |

Las mediciones se realizaron sobre NVIDIA GeForce RTX 5060 Ti (sm_120), torch 2.14.1+cu130, con distintas revisiones de fastforks entre el 14 y el 18 de noviembre de 2026. La memoria pico corresponde al asignador de PyTorch.

## Requisitos de hardware

- VRAM estimada para inferencia a 1080x1920: 1826 MiB asignados / 2332 MiB reservados con el backend `kernels` en fp16; 2397 / 2720 MiB con `portable`; 2658 MiB con TensorRT.
- VRAM para resolución 1988x2880 en fp16 (portable): 13,0 GiB pico asignado, 15,3 GiB reservado, probado en RTX 5060 Ti de 16 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de las pruebas), RTX 4090, A100, H100. No se documentan mediciones en A100 ni H100.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti de 16 GB a resoluciones altas; a 1080x1920 el consumo pico de 1826 MiB permite tarjetas de 8 GB o superiores.
- Opciones de despliegue: PyTorch (backend `portable`), kernels optimizados del proyecto fastforks (backend `kernels`), `torch.compile`, TensorRT (vía exportación ONNX + engine). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia: 160 ms por fotograma 1080x1920 con `kernels`, 381 ms con `portable`, 189 ms con TensorRT fp16, 464 ms con el código original.
- Throughput: no disponible de forma explícita; a partir de la latencia de 160 ms se puede estimar en torno a 6,25 fotogramas por segundo a 1080x1920 con `kernels` en RTX 5060 Ti.
- Tiempo de arranque: 0,29-0,33 s de carga del modelo; primera llamada de 0,07 s con `kernels` a 480x854.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precisión DAVIS 2017 480p (PSNR / SSIM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FILM `film@1` (esta ficha) | no disponible | dos imágenes RGB, H x W >= 64 | 27,63 / 0,8105 (portable) | Apache-2.0 | pesos enlazados desde el autor, no alojados en el repo |
| Código original `dajes/frame-interpolation-pytorch` | no disponible | dos imágenes RGB | 27,63 / 0,8105 (fp32) | Apache-2.0 | repositorio GitHub público |
| `google-research/frame-interpolation` (implementación original de los autores) | no disponible | dos imágenes RGB | no disponible en la información proporcionada | no disponible en la información proporcionada | repositorio GitHub público |

La comparativa se limita a las tres implementaciones de FILM documentadas en la model card. No se dispone de datos de otros modelos de interpolación de fotogramas (como RIFE, DAIN o Super SloMo) en la información proporcionada, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- El repositorio es solo una model card: no contiene pesos. Cualquier uso requiere descargar los pesos desde el enlace del autor y verificar su SHA-256 (`f810cada26d0` como prefijo del hash completo).
- El modelo está etiquetado como tier `experimental`; no se garantiza estabilidad de API ni de resultados entre versiones.
- La model card advierte de que el código original es un paquete de uso en investigación ("research-use package") y recomienda revisar las cadenas de licencia originales antes de cualquier otro uso, aunque la licencia declarada del repositorio es Apache-2.0 y el uso comercial figura como permitido.
- Riesgo de artefactos en escenas con oclusiones severas, cambios de iluminación bruscos o movimiento no rígido extremo: no se documentan métricas específicas para estos casos.
- La precisión en DAVIS 2017 480p es de 27,63 dB de PSNR, lo que implica errores visibles en contenido de alta frecuencia; no es adecuado para aplicaciones que exijan reconstrucción fiel sin revisión humana.
- El modelo solo interpola entre dos fotogramas; no genera fotogramas fuera del intervalo [0, 1] ni extrapola movimiento.
- No soporta texto, audio ni otros idiomas: es exclusivamente un modelo de imagen.
- Las mediciones de rendimiento se han realizado únicamente sobre RTX 5060 Ti (sm_120); el comportamiento en otras arquitecturas de GPU no está documentado.
- El padding a múltiplos de 64 puede introducir bordes artificiales en resoluciones que no sean múltiplo de 64; no se documenta el efecto en la calidad de salida.
- La primera llamada con TensorRT requiere 203 s de preparación (construcción del engine ONNX), lo que puede no ser aceptable en despliegues con arranque frecuente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/film
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original (dajes/frame-interpolation-pytorch, commit 33bf477ea2c6): https://github.com/dajes/frame-interpolation-pytorch
- Pesos `film_net_fp32.pt` (release v1.0.2): https://github.com/dajes/frame-interpolation-pytorch/releases/download/v1.0.2/film_net_fp32.pt
- Repositorio de los autores (google-research/frame-interpolation): https://github.com/google-research/frame-interpolation
- Documentación de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- `card.toml` con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/interpolation/models/film/card.toml
- Evidencia de licencia (LICENSE de dajes): https://github.com/dajes/frame-interpolation-pytorch/blob/33bf477ea2c65a2ed1b5f2280ee1f02be06910e8/LICENSE
- Release v1.0.2 de dajes: https://github.com/dajes/frame-interpolation-pytorch/releases/tag/v1.0.2
- README de google-research/frame-interpolation (datasets): https://github.com/google-research/frame-interpolation/blob/69f8708f08e62c2edf46a27616a4bfcf083e2076/README.md
