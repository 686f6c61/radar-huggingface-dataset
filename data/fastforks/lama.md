# fastforks/lama

## Resumen

LaMa (Large-Mask inpainting) es un modelo de restauración de imágenes desarrollado originalmente por Suvorov et al. y presentado en WACV 2022. Resuelve el problema de la eliminación de objetos y el relleno de huecos grandes en imágenes (inpainting) mediante convoluciones en el dominio de la frecuencia, lo que le otorga un campo receptivo global desde la primera capa. El repositorio `fastforks/lama` no contiene pesos: es una model card de integración que permite a la librería fastforks descargar los pesos originales de `big-lama` (51 M de parámetros) desde repositorios de terceros y verificarlos mediante SHA-256.

La relevancia actual del modelo radica en su robustez ante máscaras grandes: a diferencia de los inpainting basados en GAN o difusión, LaMa mantiene coherencia estructural en regiones amplias sin necesidad de un proceso iterativo costoso, lo que lo hace adecuado para pipelines de restauración en producción. La integración de fastforks añade backends optimizados (`portable` y `kernels`) y soporte de tiles para imágenes de gran resolución, con latencias de 21-38 ms por imagen de 512x512 en una RTX 5060 Ti.

El modelo está pensado para tareas de restauración e image-to-image, con licencia Apache-2.0 sobre el código y uso comercial permitido según la evidencia de licencia recogida en la model card. No es un modelo generativo de texto ni un LLM: es una red convolucional de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN encoder-decoder con 18 bloques residuales FFC (Fast Fourier Convolution) |
| Parametros totales | 51 M (variante `big-lama`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); entrada H x W >= 16, padding a múltiplo de 8 |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels); TensorRT fp16 |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache-2.0 (código y pesos `big-lama`) |
| Formato de pesos | checkpoint `.ckpt` (PyTorch) descargado desde `smartywu/big-lama`; no se alojan pesos en el repo |
| Pipeline | image-to-image |
| Backends | `portable`, `kernels` |
| Salida | imagen RGB en [0, 1] a escala `model.scale` x la entrada |
| Soporte de tiles | sí, mediante `tile=` (solapamiento, estilo ComfyUI) |

## Arquitectura y entrenamiento

LaMa emplea un encoder de tres convoluciones con stride, seguido de 18 bloques residuales FFC y un decoder de convolución transpuesta. La rama global de cada bloque FFC convoluciona en el dominio de la frecuencia, de modo que el modelo obtiene un campo receptivo de imagen completa ya desde el primer bloque; esto es lo que le permite rellenar máscaras extensas sin perder coherencia global. La variante `big-lama` es el mejor modelo publicado por los autores.

El entrenamiento se realizó sobre Places365-Challenge (8 M imágenes de escenas, 365 categorías), usando aproximadamente 4,5 M imágenes en el caso de `big-lama`, con máscaras aleatorias anchas y de caja propias de LaMa y recortes de 256x256 (según la sección 4 del paper y el README original). El modelo funciona a resoluciones superiores a la de entrenamiento. No se documenta en la información disponible el uso de RLHF/DPO (no aplica a este tipo de modelo) ni detalles adicionales de composición del dataset.

La integración de fastforks verifica los pesos contra el SHA-256 `fccb7adffd53` (prefijo de 12 dígitos hex) y ofrece paridad numérica con el código original: en CPU float32 la diferencia máxima es <= 1e-05; en GPU float16 la diferencia media es <= 0,002 y el p99 <= 0,01 sobre la salida.

## Capacidades

- Inpainting de máscaras grandes: rellena regiones indicadas con `mask=` (valor distinto de cero = zona a rellenar) manteniendo el resto de la imagen sin cambios.
- Restauración de imágenes con eliminación de objetos y reconstrucción de estructuras.
- Procesamiento a resoluciones arbitrarias (probado hasta 3000x4000 en fp16 sobre RTX 5060 Ti 16 GB, con 5,1 GiB de memoria pico asignada y 6,8 GiB reservada).
- Ejecución por tiles para imágenes de gran tamaño mediante `tile=`, con solapamiento para evitar costuras.
- Backends alternativos: `portable` (PyTorch) y `kernels` (kernels optimizados), con aceleración de hasta 1,8x frente al código original y 1,2x frente a portable en 512x512.
- Compatibilidad con `torch.compile` y TensorRT (fp16) para despliegue optimizado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de image-to-image.

## Casos de uso

- Eliminación de objetos en fotografía: se pasa la imagen y una máscara que marque el objeto; el modelo rellena la región con contenido coherente con el contexto global gracias al campo receptivo de imagen completa de las FFC.
- Restauración de fotografías antiguas o dañadas: se enmascaran arañazos, manchas o zonas perdidas y LaMa reconstruye la textura; su entrenamiento en escenas de Places365 le da buen comportamiento en fondos naturales y urbanos.
- Limpieza de marcas de agua o logotipos en imágenes de catálogo: con máscaras ajustadas y ejecución por tiles se procesan lotes de imágenes de alta resolución sin reentrenamiento.
- Preprocesado en pipelines de visión por computador: eliminar personas u obstáculos de imágenes de calle antes de alimentar detectores o segmentadores, reduciendo falsos positivos.
- Edición interactiva en herramientas tipo ComfyUI: la integración con tiles y la latencia de 21-38 ms por 512x512 permiten respuesta casi interactiva en una GPU de consumo.
- Restauración de imágenes médicas o satelitales (con validación previa): el modelo es agnóstico al dominio en inferencia, aunque su entrenamiento en escenas naturales exige evaluar la calidad en dominios alejados antes de producción.
- Relleno de regiones oculares en caras para pipelines de generación: caso documentado en el ecosistema LaMa, útil para corregir artefactos en regiones pequeñas y bien delimitadas.

## Benchmarks y rendimiento

Rendimiento de restauración sintética a 512x512 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | vs portable | Memoria pico asignada/reservada (MiB) original | portable | kernels |
|---|---|---|---|---|---|---|---|---|---|
| `big-lama` | – | 38,0 ms | 26,0 ms | 21,2 ms | 1,8x | 1,2x | 239 / 286 | 219 / 242 | 219 / 284 |

Arranque y primera llamada:

| Modelo | Carga (s) original | portable | kernels | Primera llamada (s) original | portable | kernels |
|---|---|---|---|---|---|---|
| `big-lama` | 0,52 | 0,81 | 0,72 | 0,33 | 0,25 | 0,15 |

`torch.compile` y TensorRT (512x512):

| Modelo | Portable | Compile | TensorRT fp16 | Kernels | Preparación compile (primera llamada en frío) | ONNX + build de engine | Memoria pico asignada/reservada (MiB) portable | compile | kernels | TensorRT |
|---|---|---|---|---|---|---|---|---|---|---|
| `big-lama` | 26,0 ms | 23,4 ms | 33,9 ms | 21,2 ms | 25,9 s | 110 s | 219 / 242 | 312 / 342 | 219 / 284 | 386 / 406 |

Precisión en DIV2K validation (PSNR en Y, SSIM Gaussiano 11x11 sigma 1.5), 25 recortes centrales con dos máscaras cada uno, PSNR RGB enmascarado:

| Variante | Dataset | Original fp32 | Portable | Portable fp32 | Kernels | TensorRT |
|---|---|---|---|---|---|---|
| `big-lama` | DIV2K validation, PSNR RGB enmascarado (dB) | 17,8956 | 17,8946 | 17,8950 | 17,8854 | 17,8854 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni benchmarks de texto: no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada: 219 MiB asignados / 242 MiB reservados en fp16 para 512x512 (backend portable); 219 / 284 MiB con kernels.
- Imágenes grandes: hasta 3000x4000 probado en fp16 con 5,1 GiB pico asignada y 6,8 GiB reservada en una RTX 5060 Ti 16 GB.
- GPU recomendadas: cualquier GPU CUDA con al menos ~1 GiB libre para 512x512; RTX 5060 Ti 16 GB validada oficialmente. Para imágenes de varios megapíxeles se recomienda >= 8-16 GB de VRAM o uso de tiles.
- Cabe en GPU de consumo: sí, incluso en tarjetas con 4-8 GB para resoluciones moderadas; en 512x512 el consumo es inferior a 300 MiB.
- Opciones de despliegue: librería fastforks (backends `portable` y `kernels`), `torch.compile`, TensorRT (ONNX + engine), exportación a ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: 21,2 ms (kernels), 23,4 ms (compile), 26,0 ms (portable) y 33,9 ms (TensorRT fp16) por imagen de 512x512. La primera llamada en frío tarda 0,15-0,33 s según backend; la compilación con `torch.compile` requiere 25,9 s y el build de TensorRT 110 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaMa `big-lama` | 51 M | H x W >= 16, padding a múltiplo de 8 | Inpainting con FFC, campo receptivo global | Apache-2.0 | Pesos en `smartywu/big-lama`; integración fastforks |
| Real-ESRGAN | no disponible en la información | super-resolución x2/x4 | GAN para degradaciones reales | no disponible en la información | Referenciado en benchmarks de la model card |
| Modelos de difusión para inpainting (p. ej. Stable Diffusion inpainting) | no disponible en la información | típicamente 512x512 o 1024x1024 | Difusión latente iterativa | no disponible en la información | Ecosistema amplio |

La comparación cuantitativa directa con Real-ESRGAN no es válida en PSNR según la propia model card, ya que Real-ESRGAN está entrenado para degradaciones reales y no bicúbicas. No se dispone de datos de benchmarks comparativos con modelos de difusión en la información proporcionada.

## Limitaciones y advertencias

- El repositorio `fastforks/lama` no aloja pesos: solo contiene la model card; la descarga y verificación de integridad depende de repositorios de terceros (`smartywu/big-lama`).
- La model card original se describe como paquete de uso de investigación; aunque la licencia registrada es Apache-2.0 y se indica uso comercial permitido, conviene revisar los ficheros de licencia del código original antes de cualquier uso en producción.
- Entrenado en Places365 (escenas naturales y urbanas): el rendimiento puede degradarse en dominios alejados (imágenes médicas, satelitales, microscopía) sin validación previa.
- Riesgo de artefactos o contenido incoherente en máscaras extremadamente grandes o en regiones con estructuras repetitivas complejas.
- Los benchmarks de precisión se limitan a 50 casos de inpainting sobre 25 imágenes de DIV2K validation recortadas a 512; no hay evaluación exhaustiva publicada en la información disponible.
- El modelo no procesa texto ni mantiene conversación: no es adecuado para tareas de NLP, agentes o tool calling.
- En imágenes de gran resolución sin tiles, el consumo de memoria crece con el área; es necesario usar `tile=` para evitar OOM en GPUs de consumo.
- La latencia de TensorRT (33,9 ms) resultó superior a la de kernels (21,2 ms) en el hardware probado, y el build de engine tarda 110 s: evaluar el coste de preparación antes de adoptarlo.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/lama
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de LaMa: https://github.com/advimman/lama (commit `786f5936b27f`)
- Pesos `big-lama` (repositorio del autor de los pesos): https://huggingface.co/smartywu/big-lama
- Fichero de pesos: https://huggingface.co/smartywu/big-lama/resolve/05cb2be7f8dbe6ca7c6e78f4fc827a4b2baaa4a9/big-lama.zip
- Definición de variantes y hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/lama/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Licencia del código original: https://github.com/advimman/lama/blob/786f5936b27fb3dacd2b1ad799e4de968ea697e7/LICENSE
- README del código original: https://github.com/advimman/lama/blob/786f5936b27fb3dacd2b1ad799e4de968ea697e7/README.md
- README del repositorio de pesos: https://huggingface.co/smartywu/big-lama/blob/05cb2be7f8dbe6ca7c6e78f4fc827a4b2baaa4a9/README.md
