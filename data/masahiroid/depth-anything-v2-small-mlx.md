# masahiroid/depth-anything-v2-small-mlx

## Resumen

depth-anything-v2-small-mlx es una conversión no oficial a MLX de Depth-Anything-V2-Small, un modelo de estimación de profundidad monocular desarrollado originalmente por TikTok y el equipo de Hugging Face. El modelo emplea un backbone DINOv2-Small junto con un cuello de tipo DPT (reassemble/fusion) y cuenta con 24.784.705 parámetros. Su propósito es predecir un mapa de profundidad denso a partir de una única imagen RGB.

La relevancia de esta conversión radica en que permite ejecutar el modelo de forma nativa en el ecosistema MLX de Apple (chips Apple Silicon), sin depender de PyTorch. Dado que la arquitectura DINOv2 + DPT no está soportada por mlx-vlm, el autor la reimplementó desde cero en un archivo Python incluido (`depth_anything_mlx.py`). Los pesos se distribuyen en float16 y la inferencia se realiza con una entrada fija de 518x518 en formato NHWC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2-Small (backbone) + cuello DPT-style reassemble/fusion |
| Parametros totales | 24.784.705 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float16 (pesos almacenados en fp16); no se documentan otras cuantizaciones |
| Idiomas soportados | en, ja (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Entrada | Imagen RGB 518x518 fija, formato NHWC |
| Framework | MLX (implementacion propia en `depth_anything_mlx.py`) |
| Modelo base | depth-anything/Depth-Anything-V2-Small-hf |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Depth-Anything-V2 en su variante Small: un backbone DINOv2-Small que extrae características visuales y un cuello de tipo DPT que reensambla y fusiona mapas de características multiescala para producir un mapa de profundidad denso. La entrada es una imagen RGB de 518x518 píxeles en orden de canales NHWC (a diferencia de NCHW usado en PyTorch/Core ML), normalizada con media [0.485, 0.456, 0.406] y desviación [0.229, 0.224, 0.225].

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens o imágenes, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables a un modelo de visión). La conversión a MLX fue reimplementada desde cero, ya que mlx-vlm no soporta esta arquitectura. Los pesos se almacenan en float16 y, según el autor, la salida en fp16 presenta una similitud coseno de 1.0000001 y un MAE relativo del 0,08 % frente a la referencia en PyTorch fp32 sobre una imagen de validación de COCO.

## Capacidades

- Estimación de profundidad monocular densa a partir de una única imagen RGB.
- Generación de mapas de profundidad por píxel con resolución de salida 518x518.
- Ejecución nativa en MLX sobre hardware Apple Silicon.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento, no soporta tool calling ni agentes.
- No soporta resolución dinámica: la entrada debe ser exactamente 518x518.
- Capacidades multilingües no aplican (modelo puramente visual).

## Casos de uso

- Realidad aumentada en dispositivos Apple: el modelo puede estimar profundidad en tiempo real desde la cámara de un iPhone o Mac con chip Apple Silicon, aprovechando la ejecución nativa en MLX para insertar objetos virtuales con oclusión correcta.
- Reconstrucción 3D y fotogrametría ligera: a partir de mapas de profundidad por imagen se pueden generar nubes de puntos o mallas aproximadas para escaneo de objetos o espacios en aplicaciones de escritorio.
- Edición fotográfica con desenfoque selectivo: el mapa de profundidad permite aplicar efecto bokeh o desenfoque de fondo en postprocesado sin necesidad de hardware dedicado.
- Navegación asistida para robots o drones de bajo coste: con 24,8 M de parámetros y fp16, el modelo cabe en dispositivos embebidos con Apple Silicon y puede alimentar bucles de evitación de obstáculos.
- Segmentación guiada por profundidad: usar el mapa como entrada auxiliar para separar primer plano y fondo en pipelines de segmentación o matting.
- Prototipado rápido en investigación: al ser una conversión MLX con código incluido, permite experimentar con Depth-Anything-V2 en macOS sin configurar entornos PyTorch/CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (como NYUv2, KITTI o DIODE) en la información disponible. El único dato de rendimiento proporcionado es la comparación de precisión frente a la referencia PyTorch fp32:

| Precisión | Similitud coseno | MAE relativo |
|---|---|---|
| MLX fp32 | 1.0 | 1.1e-6 |
| MLX fp16 (esta release) | 1.0000001 | 0.08 % |

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 24,8 M de parámetros en fp16, el peso de los pesos ronda los 50 MB; el consumo total de memoria es muy reducido (por debajo de 1 GB en inferencia).
- GPU recomendadas: cualquier chip Apple Silicon (serie M1, M2, M3, M4) con soporte MLX. No está pensado para GPUs NVIDIA/AMD, ya que usa el framework MLX.
- Cabe en hardware consumer: sí, en cualquier Mac con Apple Silicon e incluso en iPhone/iPad compatibles con MLX.
- Opciones de despliegue: MLX (librería oficial) con el script `depth_anything_mlx.py` incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/Entrada | Framework | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depth-anything-v2-small-mlx | 24,8 M | Imagen 518x518 fija | MLX | Apache 2.0 | Hugging Face (comunidad) |
| depth-anything/Depth-Anything-V2-Small-hf | 24,8 M | Imagen (resolución dinámica) | PyTorch | Apache 2.0 | Hugging Face (oficial) |
| Depth-Anything-V2-Base (referencia) | No disponible en la información | Imagen | PyTorch | Apache 2.0 | Hugging Face (oficial) |

La diferencia principal frente al modelo base oficial es el framework de ejecución (MLX frente a PyTorch) y la restricción de resolución fija a 518x518. En precisión, la conversión fp16 mantiene una fidelidad prácticamente idéntica a la referencia fp32 (MAE relativo del 0,08 %).

## Limitaciones y advertencias

- Es una conversión no oficial de la comunidad; no cuenta con el respaldo de los autores originales de Depth-Anything.
- La entrada está restringida a 518x518 fijos en formato NHWC; no soporta resolución dinámica, lo que limita su uso en imágenes de alta resolución sin redimensionado previo.
- No es cargable con mlx-vlm; requiere el archivo `depth_anything_mlx.py` incluido en el repositorio.
- Solo funciona en el ecosistema MLX (Apple Silicon); no es portable a CUDA ni a otros frameworks sin conversión adicional.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí puede producir mapas de profundidad imprecisos en escenas con texturas repetitivas, superficies transparentes o reflexivas, o iluminación adversa, como es habitual en estimación monocular.
- La licencia Apache 2.0 permite uso comercial, pero al ser una conversión comunitaria conviene verificar la procedencia de los pesos y el código incluido (el autor publica un `SECURITY.md` con auditoría mediante model-audit-lite).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una release reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/depth-anything-v2-small-mlx
- Modelo base oficial: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
- MLX (framework): https://github.com/ml-explore/mlx
- Herramienta de auditoría del autor: https://github.com/masahiroid/model-audit-lite
