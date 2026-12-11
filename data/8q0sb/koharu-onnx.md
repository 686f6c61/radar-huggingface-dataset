# 8q0sb/koharu-onnx

## Resumen

Koharu ONNX es una colección de exportaciones a formato ONNX de los modelos que utiliza el proyecto Koharu, una herramienta de código abierto dedicada al procesamiento de manga. El repositorio, publicado por el usuario 8q0sb, no contiene pesos entrenados desde cero, sino grafos ONNX derivados de pesos upstream fijados por commit, listos para ejecutarse mediante ONNX Runtime o TensorRT-RTX. Su relevancia radica en que permite desplegar un pipeline completo de análisis y edición de páginas de manga (detección de texto y bocadillos, segmentación de layout, inpainting) sin depender de PyTorch en producción, con aceleración específica para GPUs NVIDIA.

El paquete cubre cuatro componentes: un detector RT-DETRv2 de texto y bocadillos, una red de layout RF-DETR Seg 2XL, y dos variantes de inpainting basadas en Big-LaMa (una de ellas con un detector de halos). Las exportaciones están verificadas contra los modelos PyTorch originales y documentan con precisión las diferencias numéricas introducidas por la cuantización selectiva (FP16 en atención, BF16/FP16 en inpainting) y por las limitaciones de TensorRT (ausencia de FFT nativa, resuelta con matrices DFT constantes por forma fija).

El tamaño total del repositorio es de 8,1 GB. La información disponible no especifica parámetros totales agregados, idiomas soportados ni pipeline de Hugging Face, y la licencia figura como "other", lo que obliga a revisar las licencias individuales de cada peso upstream antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 (deteccion), RF-DETR Seg 2XL (layout), Big-LaMa FFCResNet + HaloDetectorUNet (inpainting) |
| Parametros totales | no disponible (agregado); LaMa-halo: 51,37 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32 (ONNX Runtime), FP16 en atencion (layout-highres), BF16/FP16 mixto (lama-manga), FP16 con DFT y blend en FP32 (lama-halo) |
| Idiomas soportados | no disponible (procesa imagen, no texto) |
| Licencia | other (pesos upstream: Apache-2.0, MIT; ver NOTICE) |
| Formato de pesos | ONNX (grafos exportados; TensorRT-RTX para algunos componentes) |

## Arquitectura y entrenamiento

El repositorio agrupa exportaciones de tres familias de modelos. El detector `comic-text-and-bubble-detector` es un RT-DETRv2 (`RTDetrV2ForObjectDetection` de transformers 4.57.6) que recibe imágenes RGB de 640x640 sin normalización y emite 300 consultas con logits para tres clases (bubble, text_bubble, text_free) y cajas normalizadas. El modelo de layout `koharu-layout-highres` es un RF-DETR Seg 2XL que opera a 1920x1920 con normalización ImageNet, produce logits para cinco clases (text, onomatopoeia, bubble, panel, background), cajas, características espaciales y de consulta, y una cabeza de máscara separada que genera logits de 480x480 por consulta retenida.

Los modelos de inpainting derivan de Big-LaMa. `lama-manga` es el generador FFCResNet original exportado a formas fijas (512x512, 512x768, 768x512, 768x768); como TensorRT no soporta FFT, las FourierUnit se sustituyen por productos con matrices DFT constantes por forma, lo que obliga a un archivo por resolución. `lama-halo` añade un `HaloDetectorUNet` previo que detecta halos de texto exterior de 1 a 6 px con umbrales desacoplados (thr_pre 0,60, thr_comp 0,65) y aplica un bloqueo monocromo determinista sobre los píxeles pintados. Las exportaciones se realizaron con torch 2.15.0, onnx 1.23.2 y onnxscript 0.7.2, y se verificaron con onnxruntime 1.31.1 contra los modelos PyTorch upstream.

## Capacidades

- Detección de texto y bocadillos en páginas de cómic/manga con RT-DETRv2, distinguiendo bocadillo, texto en bocadillo y texto libre.
- Segmentación de layout de página con cinco clases (texto, onomatopeya, bocadillo, panel, fondo) y máscaras por instancia.
- Inpainting de regiones enmascaradas con Big-LaMa en cuatro resoluciones fijas.
- Detección y tratamiento de halos de texto exterior antes del inpainting (variante lama-halo).
- Ejecución mediante ONNX Runtime (CPU o CUDA) y TensorRT-RTX para los grafos preparados.
- Atención acelerada con `com.microsoft.MultiHeadAttention` en FP16 con acumulación FP32 en CUDA (flash attention).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: son modelos puramente visuales.

## Casos de uso

- Traducción automática de manga: el detector de texto y bocadillos localiza las regiones textuales, el layout las clasifica y el inpainting las borra antes de superponer la traducción. El pipeline completo se ejecuta sin PyTorch en producción.
- Limpieza de páginas escaneadas: `lama-halo` elimina texto exterior y halos con bloqueo monocromo, útil para restaurar páginas antes de reimprimir o archivar.
- Indexación y búsqueda de cómics: la segmentación de layout permite extraer paneles y bocadillos como regiones independientes para su catalogación o para alimentar sistemas de OCR posteriores.
- Preprocesado para OCR: el detector RT-DETRv2 aísla texto libre y texto en bocadillo, reduciendo falsos positivos del OCR al limitar la región de análisis.
- Edición asistida de manga por aficionados: sustitución de onomatopeyas o rótulos manteniendo el estilo del dibujo gracias al inpainting consciente de halos.
- Despliegue en GPU de consumo: los grafos TensorRT-RTX caben en una RTX 3080 con latencias de 125 ms (layout), 22,6 ms (lama-halo 512x512) y 49 ms (lama-manga 768x768), lo que permite procesar páginas en lotes en estaciones de trabajo modestas.
- Investigación en visión para cómic: los grafos ONNX verificados numéricamente sirven como referencia reproducible para comparar detectores o técnicas de inpainting.

## Benchmarks y rendimiento

| Componente | Metrica | Valor |
|---|---|---|
| koharu-layout-highres (ONNX Runtime, FP16 attn) | Latencia en RTX 3080 | 266 ms (frente a 1.010 ms en FP32) |
| koharu-layout-highres (TensorRT-RTX 1.7.1) | Latencia en RTX 3080 | 125 ms |
| koharu-layout-highres (TensorRT-RTX) | Detecciones conservadas / IoU de mascara vs FP32 en 27 paginas dificiles | 861 de 973, IoU 0,956 (nivel de ruido del dither FP32: 860, 0,957) |
| koharu-layout-highres (ONNX Runtime FP16) | Detecciones alteradas vs FP32 | 107 de 1.007 (el dither invisible +-0,5/255 altera unas 125) |
| lama-halo 512x512 (TensorRT-RTX) | Latencia en RTX 3080 | 22,6 ms |
| lama-halo 768x768 (TensorRT-RTX) | Latencia en RTX 3080 | 54,4 ms |
| lama-halo | rel_l2 | 0,00490-0,00552 (max en recorte real 0,00647, nan = 0) |
| lama-manga 768x768 (TensorRT-RTX) | Latencia en RTX 3080 | 49 ms (frente a 60 ms del port LibTorch BF16) |
| lama-manga 512x512 (TensorRT-RTX) | Latencia en RTX 3080 | 21 ms (frente a 31 ms del port LibTorch BF16) |
| lama-manga | PSNR en pixeles enmascarados vs PyTorch FP32 | 36,1 dB (768x768) y 33,3 dB (512x512); el port LibTorch: 34,2 y 31,3 dB |

No se han publicado resultados de benchmarks en la informacion disponible para el detector RT-DETRv2 de texto y bocadillos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 8,1 GB en disco y el componente más pesado es el layout a 1920x1920, que requiere una GPU con varios GB libres para activaciones.
- GPU recomendadas: RTX 3080 (mediciones oficiales), RTX 4090, A100 y H100 para lotes grandes; TensorRT-RTX requiere GPUs NVIDIA compatibles.
- Cabe en GPU de consumo: sí, al menos en RTX 3080 según las latencias publicadas.
- Opciones de despliegue: ONNX Runtime 1.31.1 (CPU o CUDA), TensorRT-RTX 1.7.1 para los grafos `-tensorrt.onnx` y los de inpainting de forma fija.
- Latencia: 125 ms (layout TensorRT), 266 ms (layout ONNX Runtime), 21-49 ms (lama-manga), 22,6-54,4 ms (lama-halo) en RTX 3080.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koharu ONNX (este repo) | no disponible (LaMa-halo 51,37 M) | Imagen 640x640, 1920x1920, formas fijas 512-768 | 125 ms layout, 21-54 ms inpainting en RTX 3080 | other (upstream Apache-2.0/MIT) | Hugging Face, ONNX |
| ogkalu/comic-text-and-bubble-detector (PyTorch) | no disponible | Imagen 640x640 | no disponible | Apache-2.0 | Hugging Face |
| mayocream/lama-manga (PyTorch) | no disponible | Formas variables | 31-60 ms en RTX 3080 (port LibTorch BF16) | MIT | Hugging Face |
| mayocream/koharu-layout-highres (PyTorch) | no disponible | Imagen 1920x1920 | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- No son modelos de lenguaje: no generan texto, no soportan tool calling ni razonamiento; cualquier expectativa en ese sentido es errónea.
- Los grafos de inpainting están atados a formas fijas (512x512, 512x768, 768x512, 768x768); otras resoluciones requieren nuevas exportaciones.
- La licencia del repositorio es "other"; los pesos upstream tienen licencias Apache-2.0 y MIT, pero es obligatorio revisar `LICENSE` y `NOTICE` de cada componente antes de uso comercial.
- Las métricas de fidelidad se midieron contra PyTorch FP32 en un conjunto limitado (27 páginas difíciles); el comportamiento en dominios distintos (manhwa, cómic occidental, scans de baja calidad) no está documentado.
- Riesgo de detecciones perdidas en páginas con ruido o estilos poco habituales; el propio autor reporta 107 detecciones alteradas de 1.007 en la variante FP16.
- TensorRT-RTX 1.7.1 y onnxruntime 1.31.1 son versiones concretas verificadas; otras versiones pueden alterar resultados.
- El repositorio no incluye pipeline declarado ni idiomas; no hay garantía de mantenimiento (0 descargas, 0 likes en el momento de la consulta).
- No se han publicado sesgos, tasas de alucinación ni evaluaciones multilingües porque el modelo no procesa lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/8q0sb/koharu-onnx
- Proyecto Koharu: https://github.com/perennialtech/koharu
- Pesos del detector: https://huggingface.co/ogkalu/comic-text-and-bubble-detector
- Pesos del layout: https://huggingface.co/mayocream/koharu-layout-highres
- Pesos de inpainting con halos: https://huggingface.co/8q0sb/manga-inpaint-runs
- Pesos de lama-manga: https://huggingface.co/mayocream/lama-manga
- Arquitectura RF-DETR: https://github.com/roboflow/rf-detr
- Arquitectura LaMa: https://github.com/advimman/lama
