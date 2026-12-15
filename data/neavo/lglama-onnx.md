# neavo/LGLaMa-ONNX

## Resumen

LGLaMa-ONNX es una versión cuantizada y exportada a ONNX del modelo de inpainting dreMaz/AnimeMangaInpainting (`lama_large_512px.ckpt`), desarrollada por el autor neavo para su uso dentro de la cadena de traducción de imágenes de LinguaGacha. Su propósito concreto es la eliminación de texto en viñetas de manga e imágenes de videojuegos (image inpainting), un paso previo necesario antes de volver a rotular con el texto traducido.

El modelo se distribuye como un único archivo ONNX de Opset 18 (85,14 MB / 81,20 MiB) sin operadores propietarios, ejecutable tanto sobre WebGPU como sobre CPU mediante onnxruntime. La arquitectura subyacente es la red LaMa de inpainting de gran máscara (512 px) con unidades de Fourier, reconstruida sin pérdidas y cuantizada en precisión mixta QDQ int8 (U8S8 per-channel) para reducir el coste computacional sin degradar apreciablemente la calidad.

Su relevancia radica en que ofrece un inpainting de calidad fotograma a fotograma con un tamaño de repositorio muy reducido (0,1 GB), ejecutable en navegador o en CPU de gama media, y con una licencia MIT permisiva que facilita su integración en pipelines de traducción de cómics y videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LaMa (Large Mask Inpainting) con unidades de Fourier, exportada a ONNX Opset 18 / IR v9 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | Precisión mixta QDQ: FP32 en primer y último conv 7×7 y en los 108 conv 1×1 de frecuencia; U8S8 per-channel QDQ en 115 convoluciones espaciales 3×3 y 2×2 del decodificador |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT (heredada de dreMaz/AnimeMangaInpainting) |
| Formato de pesos | ONNX (archivo único `model.onnx`, 85.140.158 bytes, SHA-256 `9c1c6ef2c6f680ed3646d75d24b3b345e9717fe97dfc0e53459f64f087a9423c`) |

## Arquitectura y entrenamiento

El modelo parte de los pesos originales de `lama_large_512px.ckpt` de dreMaz/AnimeMangaInpainting, una red LaMa de inpainting diseñada para rellenar máscaras grandes en imágenes. La exportación a ONNX se realizó desde cero aplicando transformaciones matemáticamente equivalentes para simplificar el grafo: plegado estático de 72 grupos `Add(Conv, Conv) → BatchNormalization`, reescritura de 36 unidades `FourierUnit` con RFFT/IRFFT 2D sin transposiciones y concatenación por bloques de partes real e imaginaria, conversión de 3 `ConvTranspose(3×3, stride 2)` del decodificador a `Conv(2×2, pads=[0,0,1,1]) + DepthToSpace(2, CRD)` y eliminación de rellenos nulos redundantes.

La cuantización es de precisión mixta y estática: se mantienen en FP32 el primer y el último conv 7×7 y los 108 conv 1×1 de la rama de frecuencia (`convg2g`), mientras que las 115 convoluciones espaciales y las del decodificador se cuantizan a U8S8 per-channel con QDQ. Se aplicó un equilibrio bidireccional de canales (Bi-Directional SmoothQuant), calibración con percentil 70 sobre recortes reales de manga de distintas imágenes y fusión de puntos cero en `Conv+ReLU`. No hay información sobre el entrenamiento original (número de tokens, dataset o técnicas de ajuste) en la documentación proporcionada.

## Capacidades

- Inpainting de imágenes: rellena regiones marcadas por una máscara binaria en imágenes RGB, con entrada y salida normalizadas en `[0.0, 1.0]`.
- Eliminación de texto en manga: caso de uso principal, borra rótulos y onomatopeyas de viñetas para permitir su retraducción.
- Eliminación de texto en capturas de videojuegos: pensado para la cadena de traducción de LinguaGacha.
- Entrada dinámica: admite lotes y dimensiones variables, siempre que alto y ancho sean múltiplos de 64 (validado de 64×64 a 1024×1024, incluidas formas rectangulares).
- Ejecución multiplataforma: un único archivo ONNX estándar sin operadores propietarios, ejecutable en WebGPU y CPU.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling ni agentes; es exclusivamente un modelo de imagen a imagen.

## Casos de uso

- Traducción de manga: el modelo recibe cada viñeta con una máscara sobre los bocadillos de texto y devuelve la imagen limpia, lista para insertar el texto traducido. Su ventana de trabajo de 512 px y la calidad medida (PSNR global 30,20 dB frente al FP32) lo hacen adecuado para este flujo.
- Localización de videojuegos: eliminación de texto incrustado en capturas de pantalla antes de aplicar tipografías traducidas, aprovechando que el modelo está entrenado sobre datos de anime y manga.
- Herramientas de escritorio con traducción automática: integración en LinguaGacha o en utilidades similares que procesan páginas completas por lotes, con la ventaja de un único archivo ONNX de 85 MB.
- Aplicaciones web en el navegador: ejecución vía WebGPU con onnxruntime-web, donde el 99,8 % del tiempo de GPU se dedica al cálculo del modelo y los 193 nodos `QuantizeLinear` se ejecutan en el proveedor WebGPU.
- Procesamiento en CPU de bajo consumo: con un Ryzen 7 H 255 (2W × 4T) la inferencia sobre 63 recortes baja de 25,39 s a 12,90 s (1,97×) y el pico de RSS del proceso se reduce en 420 MB (de 1603 MB a 1182 MB).
- Limpieza de marcas de agua o anotaciones en imágenes: cualquier tarea de relleno de regiones en ilustraciones donde se disponga de una máscara binaria, siempre que las dimensiones sean múltiplos de 64.

## Benchmarks y rendimiento

Los datos publicados proceden de 63 recortes reales de manga (`repair.INPUT_EDGE = 768`), evaluados con `onnxruntime==1.32.0` y `onnxruntime-ep-webgpu==0.6.0` frente al modelo FP32 original:

| Metrica | Valor |
|---|---|
| PSNR global (máscara interna, relativo a FP32) | 30,20 dB (WebGPU: 30,30 dB) |
| PSNR mediano | 32,90 dB |
| MAE | 2,60 / 255 |
| Aceleración CPU (63 recortes, Ryzen 7 H 255, 2W×4T) | 1,97× (25,39 s → 12,90 s) |
| Aceleración CPU end-to-end (6 páginas, fase `prepare`) | 1,79× (29,57 s → 16,55 s) |
| Reducción de RSS pico (CPU) | 420 MB (1603 MB → 1182 MB) |
| Cobertura WebGPU | 193/193 nodos `QuantizeLinear` en `WebGpuExecutionProvider`, 99,8 % del tiempo en GPU |
| Validación de robustez | 9 tamaños dinámicos de 64×64 a 1024×1024 y máscaras extremas (negras, blancas, todo ceros, todo unos): 0 NaN/Inf |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) porque no aplican a un modelo de inpainting.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 85,14 MB; con activaciones y buffers de inferencia el consumo es del orden de unos cientos de MB, aunque el autor no publica una cifra exacta de VRAM.
- GPU recomendadas: cualquier GPU compatible con WebGPU; el autor valida con `onnxruntime-ep-webgpu >= 0.6.0`, sin especificar modelos concretos (A100, H100, RTX 4090, etc. no se mencionan).
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo actual, ya que el modelo completo ocupa menos de 100 MB en disco y la cuantización int8 reduce aún más los requisitos.
- Despliegue: onnxruntime (CPU), onnxruntime-ep-webgpu (WebGPU), onnxruntime-node >= 1.32.0 para Node.js. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: en CPU, 12,90 s para 63 recortes (Ryzen 7 H 255, 2W×4T), aproximadamente 0,2 s por recorte; en WebGPU el rendimiento es equivalente al del modelo FP32 original, con el 99,8 % del tiempo en GPU. No se publican cifras absolutas de latencia en WebGPU.
- Requisito de versión: `onnxruntime >= 1.32.0`; con la 1.31.x faltan los kernels WebGPU de `QuantizeLinear` y se produce un retorno frecuente a CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Notas |
|---|---|---|---|---|
| LGLaMa-ONNX (este) | LaMa ONNX QDQ int8 | 85,14 MB | MIT | WebGPU + CPU, entrada dinámica múltiplo de 64 |
| dreMaz/AnimeMangaInpainting (FP32 original) | LaMa PyTorch | no disponible | MIT | Modelo base; mayor peso y sin exportación ONNX |
| LaMa oficial (lama_large_512px) | LaMa PyTorch | no disponible | no disponible | Referencia de arquitectura; sin cuantización ni formato ONNX |

No se dispone de datos de benchmarks comparativos con otros modelos de inpainting en la información proporcionada.

## Limitaciones y advertencias

- Resolución de trabajo: la arquitectura original está pensada para 512 px; las entradas deben tener alto y ancho múltiplos de 64, lo que obliga a redimensionar o recortar imágenes de otro tamaño.
- Dominio especializado: el modelo está orientado a manga, anime y videojuegos; su comportamiento en fotografías reales no está documentado.
- Calidad de reconstrucción: el PSNR de 30,20 dB frente al FP32 implica una pérdida de fidelidad medible en la región reparada, perceptible en tramas finas o degradados.
- Riesgo de artefactos: el inpainting puede generar texturas inconsistentes en máscaras muy grandes o sobre fondos complejos; no se documentan salvaguardas específicas.
- Dependencia de versión: con `onnxruntime < 1.32.0` o sin `onnxruntime-ep-webgpu >= 0.6.0` el rendimiento en WebGPU se degrada por falta de kernels de `QuantizeLinear`.
- Licencia: MIT, permisiva para uso comercial, pero heredada del modelo base; conviene verificar las condiciones del repositorio original.
- Sesgos: no se documentan sesgos específicos, si bien el entrenamiento en datos de anime y manga puede sesgar el resultado hacia ese estilo visual.
- Sin información de entrenamiento: no se detallan el dataset, el número de pasos ni el proceso de ajuste del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neavo/LGLaMa-ONNX
- Modelo base: https://huggingface.co/dreMaz/AnimeMangaInpainting
- Proyecto LinguaGacha: https://github.com/neavo/LinguaGacha
