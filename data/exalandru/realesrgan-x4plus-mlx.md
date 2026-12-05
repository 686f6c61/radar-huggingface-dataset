# exalandru/RealESRGAN-x4plus-MLX

## Resumen

RealESRGAN-x4plus-MLX es una conversión no oficial del checkpoint Real-ESRGAN x4plus a formato MLX (float16) para su ejecución nativa en Apple Silicon. El modelo original, desarrollado por Xintao Wang et al. y publicado en 2021 en ICCVW, es un modelo de superresolución ciega (blind super-resolution) que escala imágenes fotográficas por un factor de 4×. Esta conversión la firma el usuario exalandru y se distribuye como parte del ecosistema Quantum Suite (Quantum Image Studio), orientado al escalado de fotografías en dispositivos Mac.

No se trata de un modelo de lenguaje ni de un transformer generativo de texto: es una red convolucional RRDBNet de 16,7 millones de parámetros, diseñada específicamente para image-to-image. Su relevancia actual radica en que permite ejecutar superresolución de alta calidad de forma local en hardware Apple Silicon con un consumo de memoria muy bajo (unos 1,4 GB de pico para una salida de 1024×1024), sin depender de GPUs NVIDIA ni de servicios en la nube.

El repositorio no incluye evaluación de calidad publicada más allá de una comprobación de que la salida es finita y distinta de un redimensionado bicúbico. Es, por tanto, una pieza de infraestructura para aplicaciones concretas más que un modelo con benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (23 bloques densos residual-en-residual, 64 features, 32 canales de crecimiento) |
| Parametros totales | 16,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | ninguno; pesos en float16 sin cuantizar |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | BSD 3-Clause (Copyright (c) 2021 Xintao Wang) |
| Formato de pesos | safetensors (MLX layout, 702 tensores, 33,5 MB) |

## Arquitectura y entrenamiento

La arquitectura es RRDBNet, una red convolucional con 23 bloques residuales densos (residual-in-residual dense blocks), 64 canales de features y 32 canales de crecimiento. El modelo original fue entrenado por los autores de Real-ESRGAN con datos sintéticos puros para simular degradaciones del mundo real (ruido, desenfoque, compresión JPEG, artefactos), lo que le confiere capacidad de superresolución ciega sobre imágenes fotográficas reales. No se dispone en la información proporcionada del número de tokens ni de la composición exacta del dataset de entrenamiento.

Esta conversión concreta no implica reentrenamiento, fine-tuning ni merging. El proceso aplicado es determinista: se parte del state dict oficial en PyTorch (float32, clave `params_ema`), se ordenan los tensores por nombre, se mantienen los nombres, se castea cada tensor de float32 a float16 y se transpone el layout de las convoluciones 4-D de PyTorch `[out, in, kH, kW]` a MLX `[out, kH, kW, in]` sin alterar valores. El resultado son 702 tensores que, tras el mismo casteo y transposición, son idénticos al fichero que la aplicación Quantum ya utilizaba.

## Capacidades

- Superresolución de imágenes fotográficas con factor de escala 4× (entrada → salida de 4 veces las dimensiones).
- Superresolución ciega: maneja degradaciones reales (ruido, desenfoque, compresión) sin conocer el kernel de degradación.
- Procesamiento image-to-image en local sobre Apple Silicon mediante MLX.
- Ejecución en float16 con pesos sin cuantizar, lo que preserva la fidelidad numérica de la conversión.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente visual.
- No tiene capacidades multilingües ni de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá del upscaling.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modelo escala 4× imágenes con degradaciones reales (ruido de escaneo, compresión JPEG), adecuado porque fue entrenado con degradaciones sintéticas que imitan las reales.
- Mejora de miniaturas y assets web: se puede integrar en un pipeline que reciba una imagen pequeña y devuelva una versión 4× para pantallas de alta densidad, con un pico de memoria de ~1,4 GB por salida de 1024×1024.
- Preparación de imágenes para impresión: ampliar crops fotográficos antes de enviarlos a impresión sin recurrir a interpolación bicúbica, que produce resultados más suaves y menos definidos.
- Escalado previo en flujos de visión por computador: aumentar la resolución de recortes de imagen antes de pasarlos a detectores o clasificadores que rinden mejor con más píxeles.
- Procesamiento por lotes en Mac: al ejecutarse en MLX sobre Apple Silicon, permite automatizar el upscaling de colecciones de imágenes en un Mac sin GPU dedicada.
- Aplicaciones de edición fotográfica en escritorio: integrarlo como paso de "mejorar detalle" en herramientas nativas de macOS, aprovechando la carga desde el almacén de modelos compartido de Quantum Suite.
- Restauración de material de archivo digitalizado: aplicar 4× a documentos escaneados o fotografías históricas antes de su catalogación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta una validación funcional: un recorte de 256×256 se escaló a 1024×1024 mediante el motor de la app Quantum, verificando que la salida es finita y distinta de un resize bicúbico. No se incluye ninguna evaluación de calidad (PSNR, SSIM, LPIPS) ni comparación numérica con el modelo original.

## Requisitos de hardware

- Memoria unificada recomendada: 4 GB; pico medido ≈ 1,4 GB para una salida de 1024×1024.
- Hardware objetivo: Apple Silicon (MLX); no está pensado para GPU NVIDIA ni CUDA.
- Cabe holgadamente en cualquier Mac con chip de la serie M, incluidos modelos con 8 GB de memoria unificada.
- Despliegue: mediante la librería MLX y el almacén de modelos de Quantum Suite; para PyTorch debe usarse el checkpoint original de Real-ESRGAN.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño en disco: 33,5 MB (safetensors float16).

## Comparativa con modelos similares

| Modelo | Parametros | Factor | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RealESRGAN-x4plus-MLX (esta ficha) | 16,7 M | 4× | safetensors MLX float16 | BSD 3-Clause | Hugging Face (repo de terceros) |
| Real-ESRGAN x4plus original | 16,7 M | 4× | PyTorch .pth float32 | BSD 3-Clause | GitHub releases de xinntao |
| Real-ESRGAN x2plus original | 16,7 M | 2× | PyTorch .pth float32 | BSD 3-Clause | GitHub releases de xinntao |
| Real-ESRGAN general-x4v3 | no disponible | 4× | PyTorch .pth | BSD 3-Clause | GitHub releases de xinntao |

La comparación relevante es frente al checkpoint original: misma arquitectura y mismos pesos, con la diferencia de formato (float16 MLX frente a float32 PyTorch) y de plataforma (Apple Silicon frente a CUDA/CPU). No se dispone de datos de otros modelos de superresolución en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no es un release de los autores de Real-ESRGAN; la responsabilidad de la conversión recae en exalandru.
- El casteo a float16 puede introducir diferencias numéricas menores frente al original en float32, aunque la model card afirma que los tensores son iguales tras el mismo casteo y transposición.
- Solo factor 4×: no permite escalar 2× ni 8× sin recurrir a otros checkpoints.
- Sin evaluación de calidad publicada: no hay PSNR, SSIM ni LPIPS que permitan juzgar la fidelidad frente al original.
- Riesgo de artefactos en imágenes con rostros o texto fino, propios de los modelos de superresolución entrenados con datos sintéticos.
- No apto para tareas de texto, código, razonamiento ni agentes.
- Licencia BSD 3-Clause: permite uso comercial con atribución y sin endoso del autor; debe conservarse el aviso de copyright y el texto de la licencia.
- El tag v0.1.0 del upstream es anterior al fichero LICENSE; la model card usa el texto idéntico de tags posteriores (v0.2.2.4 / v0.2.5.0).
- Dependencia del ecosistema MLX y Quantum Suite: fuera de ese entorno, debe usarse el checkpoint PyTorch original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/exalandru/RealESRGAN-x4plus-MLX
- Repositorio original de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Release v0.1.0 con el checkpoint original: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.1.0
- Descarga directa del checkpoint original: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth
- Paper (ICCVW 2021): Wang, Xie, Dong, Shan, "Real-ESRGAN: Training Real-World Blind Super-Resolution with Pure Synthetic Data"
