# HerRei/localsr-models

## Resumen

LocalSR models es una colección de cuatro modelos de superresolución de imagen (upscaling 4x) desarrollados por Hermes Reisner (HerRei) para su aplicación LocalSR, una herramienta gratuita de reescalado de fotos y vídeo en local. La colección incluye dos variantes para fotografía (Photo S y Photo M) y dos variantes especializadas para anime (Anime S) e ilustración (Illustration S), todas basadas en la arquitectura PULSE y optimizadas para ejecutarse íntegramente en la Neural Engine de Apple, además de CPU e iGPU.

El objetivo del proyecto es ofrecer upscalers pequeños (0,62M a 2,03M de parámetros) entrenados sobre datos con licencia limpia (CC0, dominio público y CC BY del dataset Phips/lucid-cc0-v2-hc) que mantengan velocidades de inferencia competitivas incluso en equipos sin NPU. Photo S iguala o supera la velocidad de SPAN NomosUni, mientras que Photo M es entre 5 y 11 veces más rápido que modelos mucho mayores como NomosWebPhoto o Real-ESRGAN.

Los modelos se distribuyen en safetensors, ONNX (fp32 y fp16) y Core ML, con pesos bajo licencia CC BY 4.0 y código MIT. El repositorio tiene un tamaño de 37,8 GB y acumula 889 descargas y 2 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PULSE (red de superresolución, variantes 64x8 y 96x12) |
| Parámetros totales | 0,62M (Photo S, Anime S, Illustration S); 2,03M (Photo M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | fp32 y fp16 (exportaciones ONNX); Core ML para Neural Engine |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | cc-by-4.0 (pesos); código MIT |
| Formato de pesos | safetensors, ONNX (fp32 y fp16), Core ML |

## Arquitectura y entrenamiento

Los modelos emplean la arquitectura PULSE, una red de superresolución diseñada para ser lo bastante pequeña como para ejecutarse en la Neural Engine de Apple. Las variantes 64x8 (Photo S, Anime S, Illustration S) tienen 0,62M de parámetros y las 96x12 (Photo M) alcanzan 2,03M. El nombre de cada fichero indica la escala (4x), el propósito, la red (PULSE) y su tamaño en canales x bloques.

El entrenamiento se realizó sobre el dataset Phips/lucid-cc0-v2-hc, compuesto por datos CC0, de dominio público y CC BY. Las variantes Anime S e Illustration S se entrenaron con degradaciones específicas del dominio (fotogramas recodificados, cadenas de reposteo y escaneos) y una mezcla de pérdidas 0,70 GAN / 0,30 L1 con cabezas phase-flattened. Photo M incorpora un régimen de desenfoque de lente en las degradaciones de entrenamiento, lo que explica su mejor rendimiento en fotos de cámara reales. No se especifica el número total de tokens ni pasos de entrenamiento, ni si se aplicó RLHF o DPO (no aplicable en un modelo de imagen).

## Capacidades

- Superresolución de imagen 4x para fotografías, anime e ilustración.
- Ejecución íntegra en Neural Engine de Apple (Core ML), CPU e iGPU mediante ONNX Runtime DirectML.
- Exportaciones ONNX en fp32 (precisión numérica de 3e-6 frente a PyTorch) y fp16 (al menos 73 dB PSNR frente a fp32).
- Variantes experimentales de vídeo de Photo S en la release v1.
- Integración con chaiNNer, ONNX Runtime y DirectML.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de imagen).

## Casos de uso

- Mejora de fotos personales en local: Photo S permite reescalar lotes de fotos cotidianas a 4x en 188 ms por megapíxel de entrada en una M1 Pro, ideal para bibliotecas fotográficas grandes sin subir datos a la nube.
- Restauración de fotos de cámara con desenfoque: Photo M está diseñado para fotos de cámara suaves y con ruido, con un régimen de desenfoque de lente en el entrenamiento que mejora los resultados en RealSR y DRealSR.
- Upscaling de anime y animación cel: Anime S está entrenado con degradaciones de fotogramas recodificados y cadenas de reposteo, adecuado para limpiar capturas de anime y animación vintage.
- Vectorización y arte lineal: Illustration S está pensado para arte vectorial, impresiones, line art y rellenos planos, manteniendo bordes nítidos.
- Procesado por lotes en equipos antiguos: Photo S mantiene tiempos de 9,1 s/Mpx en un portátil de 2017 con i7-8550U (CPU) y 22,3 s/Mpx en un Mac mini de 2012, lo que permite upscaling en segundo plano sin NPU.
- Integración en pipelines de imagen con chaiNNer o ONNX Runtime: las exportaciones ONNX fp32/fp16 permiten incorporar los modelos en flujos de trabajo existentes en Windows con DirectML.
- Upscaling de vídeo experimental: las variantes de vídeo de Photo S en la release v1 permiten probar superresolución de vídeo en local.

## Benchmarks y rendimiento

Hold-out sellado con 99 fotos DIV2K (copias web), evaluado una sola vez. Menor LPIPS y DISTS es mejor.

| Modelo | Parámetros | PSNR-Y | LPIPS | DISTS |
|---|---|---|---|---|
| Photo S | 0,62M | 28,40 | 0,259 | 0,148 |
| Photo M | 2,03M | 28,40 | 0,245 | 0,139 |
| SPAN NomosUni | 2,24M | 26,97 | 0,276 | 0,159 |
| NomosWebPhoto RealPLKSR | 7,4M | 25,78 | 0,249 | 0,137 |
| Real-ESRGAN x4plus | 16,7M | 26,22 | 0,242 | 0,128 |

Fotos de cámara real (RealSR y DRealSR, métrica A-FINE, menor es mejor):

| Modelo | Parámetros | RealSR | DRealSR |
|---|---|---|---|
| Photo S | 0,62M | 70,8 | 69,1 |
| Photo M | 2,03M | 65,1 | 67,2 |
| NomosWebPhoto RealPLKSR | 7,4M | 58,6 | 70,2 |
| Real-ESRGAN x4plus | 16,7M | 39,5 | 40,0 |

Velocidad (segundos por megapíxel de entrada, menor es mejor):

| Modelo | i7-8550U (CPU) | UHD 620 (iGPU) | Mac mini 2012 (CPU) |
|---|---|---|---|
| Photo S | 9,1 | 15,0 | 22,3 |
| SPAN NomosUni | 10,1 | 15,5 | 22,1 |
| Photo M | 25,1 | 48,5 | 58,9 |
| NomosWebPhoto RealPLKSR | 200,8 | 340,9 | 317,1 |
| Real-ESRGAN x4plus | 272,1 | 462,5 | 554,0 |

En Neural Engine (M1 Pro): Photo S 188 ms/Mpx, Photo M 485 ms/Mpx, Anime S e Illustration S ~188 ms/Mpx.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; por tamaño (2,5 MB y 8,1 MB de pesos) cabe en cualquier GPU consumer.
- GPU recomendadas: Neural Engine de Apple (M1 Pro y superiores), CPU x86, iGPU Intel UHD 620; no se mencionan GPU dedicadas concretas.
- Cabe en GPU consumer: sí, con margen amplio dado el tamaño reducido de los pesos.
- Opciones de despliegue: Core ML (Neural Engine), ONNX Runtime, DirectML, chaiNNer; la app LocalSR como integración de referencia.
- Latencia y throughput: 188 ms/Mpx (Photo S en M1 Pro), 485 ms/Mpx (Photo M en M1 Pro); en CPU, 9,1 s/Mpx (Photo S en i7-8550U).

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Photo S | 0,62M | Fotos cotidianas, lotes | CC BY 4.0 | HF + LocalSR |
| Photo M | 2,03M | Fotos de cámara suaves | CC BY 4.0 | HF + LocalSR |
| SPAN NomosUni | 2,24M | Uso general (Quick previo de LocalSR) | no disponible | LocalSR |
| NomosWebPhoto RealPLKSR | 7,4M | Fotos web (Best Quality previo) | no disponible | LocalSR |
| Real-ESRGAN x4plus | 16,7M | Fotos generales | no disponible | Público |

Photo S supera a SPAN en LPIPS y DISTS con 1,4 dB más de fidelidad. Photo M iguala a NomosWebPhoto en LPIPS y DISTS con 2,6 dB más de fidelidad y una cuarta parte de los parámetros. Real-ESRGAN obtiene el mejor DISTS pero con 2,2 dB menos de fidelidad y un coste computacional muy superior.

## Limitaciones y advertencias

- Los modelos están especializados por dominio: usar Anime S o Illustration S en fotos reales (o viceversa) degrada la calidad.
- Real-ESRGAN sigue siendo claramente superior en A-FINE en fotos suaves y con ruido, pese a su mayor coste.
- El hold-out de calidad es limitado (99 fotos DIV2K) y cada fichero se evalúa en su propio punto de operación, por lo que la fidelidad no está igualada entre modelos.
- La licencia CC BY 4.0 exige atribución; el código es MIT.
- No se especifican sesgos ni limitaciones idiomáticas (no aplica a modelo de imagen).
- Las variantes de vídeo son experimentales.
- No hay información sobre el número de pasos de entrenamiento ni la composición exacta del dataset más allá de la referencia a Phips/lucid-cc0-v2-hc.

## Enlaces

- Hugging Face: https://huggingface.co/HerRei/localsr-models
- Informe técnico (PDF): localsr-models-report.pdf (referenciado en la model card)
- Release v2 (Anime & Illustration): https://github.com/HerRei/localsr-models/releases/tag/v2
- Release v1 (Photo): https://github.com/HerRei/localsr-models/releases/tag/v1
- App LocalSR: https://github.com/HerRei/local-upscale
- Dataset: Phips/lucid-cc0-v2-hc
