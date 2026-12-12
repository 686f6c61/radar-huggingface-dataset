# inYourOwnBrowser/imagegrains-2.0-onnx

## Resumen

ImageGrains 2.0 ONNX es una exportación autocontenida a formato ONNX de los pesos preentrenados oficiales de ImageGrains 2.0, un modelo de segmentación de instancias diseñado específicamente para granos sedimentarios (gravas fluviales, cantos, guijarros y clastos). El objetivo es derivar distribuciones de tamaño de partícula (D16, D50, D84) y morfometría de grano a partir de imágenes. Lo publica el usuario inYourOwnBrowser y se distribuye bajo licencia CC-BY-4.0.

La particularidad de esta versión es que está empaquetada para ejecutarse íntegramente en el navegador mediante `onnxruntime-web`, con backends WebGPU y WebAssembly, sin subir imágenes a ningún servidor. El repositorio incluye cuatro variantes: dos basadas en Cellpose-SAM (FP16, INT8 sin escala FP32 y FP4 con tabla de consulta) y una U-Net FP32 mucho más ligera orientada a dispositivos móviles o previsualización rápida.

El modelo resuelve un problema de nicho en geociencia: la caracterización granulométrica automatizada de sedimentos gruesos, que tradicionalmente requiere trabajo de campo o análisis de laboratorio. Su relevancia actual radica en que demuestra que un pipeline de segmentación de instancias con precisión cercana a PyTorch puede ejecutarse de forma local en el navegador, lo que facilita su uso en campo con dispositivos modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cellpose-SAM (variantes CP-SAM) y U-Net (variante ligera); exportación ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP32 (U-Net), FP16, INT8 sin escala FP32, FP4 E2M1 con LUT |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX autocontenido (un único binario `.onnx` por variante, sin ficheros de datos externos) |

## Arquitectura y entrenamiento

El modelo original ImageGrains 2.0 emplea una arquitectura Cellpose-SAM para segmentación de instancias, con una variante U-Net más ligera. Las exportaciones ONNX incluyen el grafo completo de inferencia y se empaquetan en binarios únicos de menos de 620 MB. La variante FP4 emplea una tabla de consulta (LUT) con operaciones `Gather` + `Mul` para la desquantización, mientras que la INT8 prescinde de la escala FP32 para reducir el peso. La U-Net FP32 es una red convolucional clásica de 25,3 MiB.

No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO, dado que se trata de un modelo de visión supervisado. El pipeline de inferencia incluye seguimiento de flujo Euler con umbrales concretos (`flowThreshold = 0.45`, `cellprobThreshold = 0.0`, `minSize = 30`, `maxGrainAreaFraction = 0.40`).

## Capacidades

- Segmentación de instancias de granos sedimentarios: gravas fluviales, cantos, guijarros y clastos.
- Cálculo de distribuciones de tamaño de partícula (D16, D50, D84) a partir de las máscaras segmentadas.
- Extracción de morfometría de grano.
- Ejecución 100% en el navegador mediante `onnxruntime-web` con backends WebGPU y WASM.
- Cuatro variantes con distintos compromisos entre tamaño de descarga, memoria y velocidad.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Sin capacidades multilingües ni de audio.

## Casos de uso

- Caracterización granulométrica en campo: un geólogo puede cargar una fotografía de sedimentos en una aplicación web y obtener D16, D50 y D84 sin conexión a un servidor, usando la variante INT8 en un portátil estándar con 2 GB de RAM WASM.
- Análisis de morfometría de clastos en laboratorio: la variante FP16 con WebGPU permite procesar imágenes de alta resolución con precisión de segmentación equivalente a PyTorch (PQ 0.6521 frente a 0.6424).
- Aplicaciones educativas de sedimentología: la U-Net FP32 de 25,3 MiB se carga en 0,91 s y procesa teselas de 256×256 en 0,76 s, adecuada para demostraciones interactivas en dispositivos móviles.
- Monitorización de cauces fluviales: integración en una web app de campo para estimar distribuciones de tamaño de partícula en imágenes de lecho de río, con la variante FP4 para conexiones lentas o con cuota de caché limitada.
- Procesamiento por lotes en el navegador: la U-Net FP32 es unas 43 veces más rápida por tesela que la FP16 en WASM, útil para previsualización rápida de grandes conjuntos de imágenes antes de un análisis fino con CP-SAM.
- Investigación reproducible sin infraestructura: al ejecutarse íntegramente en cliente, se elimina la necesidad de GPU en servidor y se facilita la validación por parte de revisores que solo disponen de un navegador.

## Benchmarks y rendimiento

Evaluación sobre 40 imágenes de test reservadas de ImageGrains 2.0, con `onnxruntime-web@1.31.1` y el pipeline `webGrainy`:

| Modelo / referencia | PQ vs GT | F1@0.5 | AP@0.5 | D50 med APE | D50 mean APE | PQ vs PyTorch | Fallos catastroficos (PQ < 0.20) |
|---|---:|---:|---:|---:|---:|---:|---:|
| PyTorch U-Net (cp3) | 0.5282 | 0.6162 | 0.4713 | 9.26% | 27.47% | 1.0000 | 2 / 40 |
| `ig2_unet_fp32.onnx` | 0.5397 | 0.6348 | 0.4920 | 9.44% | 24.38% | 0.9298 | 2 / 40 |
| PyTorch CP-SAM (cp4) | 0.6424 | 0.7575 | 0.6233 | 4.42% | 14.52% | 1.0000 | 0 / 40 |
| `ig2_cpsam_fp16.onnx` | 0.6521 | 0.7655 | 0.6314 | 2.87% | 8.91% | 0.9327 | 0 / 40 |
| `ig2_cpsam_int8_wo_fp32scale.onnx` | 0.6529 | 0.7667 | 0.6328 | 2.88% | 8.91% | 0.9334 | 0 / 40 |
| `ig2_cpsam_fp4_e2m1_lut.onnx` | 0.6520 | 0.7660 | 0.6324 | 2.79% | 8.97% | 0.9218 | 0 / 40 |

Rendimiento en WASM (tesela de 256×256):

| Variante | Tamano bruto (Brotli) | Carga WASM | RAM WASM pico | Velocidad WASM |
|---|---:|---:|---:|---:|
| `ig2_cpsam_int8_wo_fp32scale.onnx` | 301.6 MiB (255.6 MiB) | 3.12 s | 2.081 MB | 14.5 s |
| `ig2_cpsam_fp4_e2m1_lut.onnx` | 174.8 MiB (156.6 MiB) | 9.12 s | 3.708 MB | 14.3 s |
| `ig2_cpsam_fp16.onnx` | 588.8 MiB (444.3 MiB) | 4.55 s | 3.837 MB | 32.4 s |
| `ig2_unet_fp32.onnx` | 25.3 MiB (23.4 MiB) | 0.91 s | 696 MB | 0.76 s |

## Requisitos de hardware

- Inferencia en navegador: no requiere GPU dedicada; funciona con WebGPU o WebAssembly.
- RAM WASM estimada: 696 MB para la U-Net FP32, 2.081 MB para la CP-SAM INT8, 3.708 MB para la FP4 y 3.837 MB para la FP16.
- GPU recomendadas: cualquier GPU compatible con WebGPU y `shader-f16` para la variante FP16; en CPU, la variante INT8 es la más equilibrada en memoria.
- Cabe en GPU de consumo: sí, al ejecutarse en el navegador del cliente; no requiere A100 ni H100.
- Opciones de despliegue: `onnxruntime-web` (WebGPU/WASM), con el pipeline `webGrainy` en TypeScript; también puede servirse desde CDN de Hugging Face.
- Latencia y throughput: según tabla anterior; la U-Net FP32 procesa una tesela de 256×256 en 0,76 s en WASM, frente a 14,5 s de la CP-SAM INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión (PQ) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ImageGrains 2.0 ONNX (CP-SAM INT8) | no disponible | no aplica | 0.6529 | CC-BY-4.0 | Hugging Face |
| PyTorch CP-SAM (cp4) | no disponible | no aplica | 0.6424 | según Cellpose | Repositorio Cellpose |
| PyTorch U-Net (cp3) | no disponible | no aplica | 0.5282 | según Cellpose | Repositorio Cellpose |
| Cellpose-SAM genérico | no disponible | no aplica | no disponible | según Cellpose | Repositorio Cellpose |

## Limitaciones y advertencias

- Modelo de visión especializado en sedimentos gruesos; no es un modelo de lenguaje y no procesa texto.
- El rendimiento se ha validado solo sobre 40 imágenes de test de ImageGrains 2.0; puede degradarse en condiciones de iluminación, escala o composición distintas.
- La variante FP4 consume más RAM WASM (3.708 MB) que la INT8 (2.081 MB) pese a descargar menos, por la materialización de pesos FP16 durante la desquantización.
- La U-Net FP32 tiene una precisión notablemente inferior (PQ 0.5397, D50 APE medio 24,38%) y 2 fallos catastróficos de 40; no es adecuada para análisis cuantitativo fino.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí de segmentaciones espurias en imágenes fuera de distribución.
- Licencia CC-BY-4.0 permite uso comercial con atribución; no se especifican restricciones adicionales.
- No se dispone de información sobre sesgos demográficos ni geográficos del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inYourOwnBrowser/imagegrains-2.0-onnx
- Pesos FP16: https://huggingface.co/inYourOwnBrowser/imagegrains-2.0-onnx/resolve/main/ig2_cpsam_fp16.onnx
- Pesos INT8: https://huggingface.co/inYourOwnBrowser/imagegrains-2.0-onnx/resolve/main/ig2_cpsam_int8_wo_fp32scale.onnx
- Pesos FP4: https://huggingface.co/inYourOwnBrowser/imagegrains-2.0-onnx/resolve/main/ig2_cpsam_fp4_e2m1_lut.onnx
- Pesos U-Net FP32: https://huggingface.co/inYourOwnBrowser/imagegrains-2.0-onnx/resolve/main/ig2_unet_fp32.onnx
- Dataset de test IG2: https://zenodo.org/records/17866827
- Documentación de onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
- Paquete npm onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
