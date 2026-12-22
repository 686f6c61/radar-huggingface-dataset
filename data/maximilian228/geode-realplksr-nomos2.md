# Maximilian228/Geode-RealPLKSR-Nomos2

## Resumen

Geode-RealPLKSR-Nomos2 es un modelo de superresolución de imágenes (upscaling x4) derivado de `Phips/4xNomos2_realplksr_dysample`, creado por Philip Hofmann (Phhofm) y republicado por Maximilian228 en un formato optimizado para la aplicación Geode, orientada a ejecución en dispositivos móviles Android. El modelo emplea la arquitectura RealPLKSR (Partial Large Kernel CNNs for Efficient Super-Resolution, arXiv:2404.11848) con un módulo de sobremuestreo DySample (arXiv:2308.15085) como salida x4, tal y como los definen las librerías neosr y spandrel, con 7,4 millones de parámetros y unos 15 MB en fp16.

La relevancia de esta versión concreta radica en su empaquetado: los pesos originales en `.safetensors` se han redondeado a fp16 y reordenado para su carga directa en CPU, GPU (OpenCL) y NPU (Hexagon con unidad matricial) de teléfonos Android, sin reentrenamiento ni cuantización por debajo de 16 bits. El resultado es un upscaler que puede ampliar fotografías 2x o 4x en el propio dispositivo, varias a la vez, desde la galería, justo después de capturar una imagen o a través de la API local de Geode.

La ficha describe las características técnicas del modelo, sus capacidades, casos de uso realistas, requisitos de hardware y limitaciones, con especial atención a las métricas de fidelidad y velocidad medidas por el autor en hardware móvil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RealPLKSR (Partial Large Kernel CNNs) con salida x4 mediante DySample |
| Parametros totales | 7,4 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | fp16 (redondeo a 16 bits, sin cuantizacion por debajo) |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `realplksr_f16.bin` + `geode.json` (empaquetado propio de Geode); original en `.safetensors` |

## Arquitectura y entrenamiento

El modelo se basa en RealPLKSR, una red convolucional diseñada para superresolución eficiente mediante núcleos grandes parciales (Partial Large Kernel), y utiliza DySample como módulo de sobremuestreo x4. La arquitectura está definida según las convenciones de neosr y spandrel, con 7,4 millones de parámetros. No se ha realizado ningún reentrenamiento ni ajuste fino respecto al checkpoint original: la única modificación es de formato, consistente en redondear los tensores a fp16 (round to nearest, todos los valores dentro del rango de fp16) y reordenar los pesos de las convoluciones en el orden (salida, fila, columna, entrada) para su carga en el motor NPU.

El empaquetado se generó con `tools/pack_upscale.py` del repositorio de Geode a partir del `.safetensors` original. La fidelidad respecto al checkpoint original en PyTorch fp32 se midió con PSNR sobre la salida x4 (ambas salidas limitadas a 0..1): 85,5 dB en la imagen `klein00` (512x512) y 84,8 dB en `photo00` (512x340) usando el primer motor en CPU; 84,8 dB y 84,5 dB en GPU OpenCL (Adreno 830); 80,5 dB en NPU con el primer motor; y 79,2 dB con el motor NPU en Snapdragon 8 Elite. Como referencia, la misma red en PyTorch fp16 se sitúa a 38-47 dB del fp32. El modelo no divide la imagen en tiles normalizados de forma independiente: cada GroupNorm ve la imagen completa, de modo que el resultado es consistente en cualquier tamaño de imagen.

## Capacidades

- Superresolución de imágenes x2 y x4 en el dispositivo (fotografías y dibujos).
- Procesamiento por lotes de varias imágenes a la vez desde la galería del teléfono.
- Integración con la API local de Geode para flujos automatizados.
- Ejecución en CPU, GPU (OpenCL) y NPU (Hexagon con unidad matricial) según el dispositivo.
- Dos variantes de empaquetado: `fp16/` para cualquier teléfono y `NPU/` para teléfonos cuyo motor NPU de Geode sea compatible (la app lo verifica previamente con un modelo pequeño).
- Consistencia de resultado independiente del tamaño de imagen (sin normalización por tiles).
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Ampliación de fotografías en el móvil justo después de capturarlas: el modelo permite generar una versión 2x o 4x de la imagen recién tomada directamente en el dispositivo, sin subirla a la nube, gracias a su tamaño reducido (15 MB en fp16) y a su ejecución en NPU/GPU.
- Procesamiento por lotes desde la galería: Geode puede ampliar varias imágenes a la vez; el modelo mantiene resultados consistentes en cualquier tamaño de imagen al no normalizar por tiles.
- Automatización vía API local de Geode: aplicaciones o scripts en el propio teléfono pueden invocar el upscaler para integrar la ampliación en flujos de trabajo (por ejemplo, preparación de imágenes para impresión o publicación).
- Mejora de imágenes de baja resolución para compartir en redes o mensajería: el modelo reconstruye detalle en fotografías comprimidas o de cámaras de baja resolución antes de su difusión.
- Preparación de material visual para impresión de pequeño formato: la salida x4 sobre una imagen de 512x512 genera 2048x2048, suficiente para impresiones de tamaño moderado.
- Digitalización y restauración ligera de fotos antiguas o escaneadas: el upscaler x4 puede mejorar la resolución percibida de escaneos de baja calidad antes de archivarlos o compartirlos.
- Integración en pipelines de visión por computador en el borde: como preprocesado para modelos de reconocimiento que se benefician de mayor resolución de entrada, ejecutándose íntegramente en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (PSNR/SSIM sobre conjuntos como Set5, Set14, Urban100 o DIV2K) en la información disponible. El autor sí proporciona métricas de fidelidad frente al checkpoint original y tiempos de ejecución en hardware móvil:

| Metrica | Valor |
|---|---|
| PSNR vs. original fp32 (CPU, klein00 512x512) | 85,5 dB |
| PSNR vs. original fp32 (CPU, photo00 512x340) | 84,8 dB |
| PSNR vs. original fp32 (GPU OpenCL Adreno 830, klein00) | 84,8 dB |
| PSNR vs. original fp32 (GPU OpenCL Adreno 830, photo00) | 84,5 dB |
| PSNR vs. original fp32 (NPU, primer motor, klein00) | 80,5 dB |
| PSNR vs. original fp32 (motor NPU, Snapdragon 8 Elite, klein00) | 79,2 dB |
| Referencia: PyTorch fp16 vs. fp32 | 38-47 dB |

Tiempos medidos en RedMagic con Snapdragon 8 Elite, pantalla encendida, x4 de una imagen de 512x512 (salida 2048x2048), ejecución en caliente:

| Ruta de ejecución | Tiempo |
|---|---|
| Motor NPU | 1,2 s |
| Primer motor, NPU | 9,4 s |
| Primer motor, GPU | 13,1 s |
| Primer motor, CPU (8 hilos) | ~25 s (estimado a partir de 16,4 s para 512x340) |

## Requisitos de hardware

- VRAM/RAM estimada: el modelo ocupa unos 15 MB en fp16; el consumo de memoria en inferencia depende del tamaño de la imagen de entrada y de la salida x4 (una entrada de 512x512 genera una salida de 2048x2048).
- GPU recomendadas: en el entorno objetivo son SoC móviles con GPU Adreno (medido en Adreno 830) o NPU Hexagon con unidad matricial (Snapdragon 8 Elite). No se proporcionan datos para GPU de escritorio.
- Cabe en cualquier teléfono Android mediante la carpeta `fp16/`; la carpeta `NPU/` requiere un dispositivo cuyo motor NPU sea compatible con Geode (la app lo comprueba con un modelo pequeño antes de usarla).
- Opciones de despliegue: aplicación Geode (motores CPU, GPU OpenCL y NPU) y su API local. El checkpoint original puede cargarse en PyTorch, neosr o spandrel; no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imagen.
- Latencia y throughput: 1,2 s (motor NPU), 9,4 s (primer motor NPU), 13,1 s (GPU) y ~25 s (CPU, 8 hilos) para ampliar 512x512 a 2048x2048 en Snapdragon 8 Elite.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Geode-RealPLKSR-Nomos2 (este) | 7,4 M | x4 (y x2 en la app) | CC BY 4.0 | Hugging Face (Maximilian228) | Empaquetado fp16 para CPU/GPU/NPU móvil; sin reentrenamiento |
| Phips/4xNomos2_realplksr_dysample | 7,4 M | x4 | CC BY 4.0 | Hugging Face (Phips) | Checkpoint original en `.safetensors`; mismo rendimiento de red |
| RealPLKSR (referencia de arquitectura) | No disponible | x4 | No disponible | Paper arXiv:2404.11848 | Arquitectura base; no es un checkpoint concreto comparable |

No se dispone de datos de rendimiento de otros upscalers (por ejemplo, Real-ESRGAN o SwinIR) en la información proporcionada, por lo que no se incluye comparación cuantitativa con ellos.

## Limitaciones y advertencias

- El modelo está diseñado para superresolución de fotografías e imágenes; no es un modelo de lenguaje ni de propósito general.
- Al ser una conversión fp16 del checkpoint original, la fidelidad es alta (79-85 dB de PSNR frente al fp32) pero no exacta; el redondeo introduce diferencias mínimas.
- La variante `NPU/` solo funciona en dispositivos cuyo motor NPU sea compatible con Geode; en el resto debe usarse `fp16/`.
- El rendimiento en CPU es notablemente más lento (~25 s para 512x512 a 2048x2048) que en NPU (1,2 s).
- No se han publicado evaluaciones sobre conjuntos de benchmark estandar ni análisis de sesgos o artefactos; el comportamiento en imágenes muy degradadas o fuera de dominio no está documentado.
- La licencia CC BY 4.0 permite uso comercial, pero exige atribución a Philip Hofmann (Phhofm) y a `Phips/4xNomos2_realplksr_dysample`, enlace a la licencia e indicación de que los archivos fueron modificados (conversión a fp16 y reordenación).
- No se especifican restricciones de uso adicionales ni idiomas (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-RealPLKSR-Nomos2
- Modelo base: https://huggingface.co/Phips/4xNomos2_realplksr_dysample
- Aplicación Geode: https://geode.tifu.xyz
- Paper RealPLKSR: https://arxiv.org/abs/2404.11848
- Paper DySample: https://arxiv.org/abs/2308.15085
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode
