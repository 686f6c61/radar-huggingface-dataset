# HerRei/localsr-models

## Resumen

LocalSR models es una familia de cuatro modelos de superresolución de imagen (upscaling 4x) desarrollada por Hermes Reisner (HerRei), pensada para ejecutarse íntegramente en la Neural Engine de Apple y en CPU/GPU de equipos modestos. Incluye dos variantes para fotografía (Photo S y Photo M) y dos especializadas en dominios sintéticos (Anime S e Illustration S), todas basadas en la arquitectura PULSE y entrenadas exclusivamente con datos de licencia limpia (CC0, dominio público y CC BY) a partir del dataset Phips/lucid-cc0-v2-hc.

El modelo más pequeño de la familia ronda los 0,62 millones de parámetros y 2,5 MB por archivo, mientras que la variante de mayor capacidad (Photo M) alcanza 2,03 millones de parámetros y 8,1 MB. El repositorio de Hugging Face, en cambio, ocupa 37,8 GB e incluye los pesos en safetensors, exportaciones ONNX (fp32 y fp16) y Core ML. La cifra de 20.430.401.088 parámetros reportada en los metadatos del repo no se corresponde con los tamaños declarados en la model card y probablemente refleja el agregado de todos los artefactos empaquetados, no un único modelo.

Su relevancia actual reside en la eficiencia: Photo S iguala o supera en velocidad a SPAN NomosUni y Photo M es entre 5 y 11 veces más rápida que modelos mucho mayores como NomosWebPhoto o Real-ESRGAN, con una calidad competitiva en LPIPS y DISTS. Todo el pipeline de inferencia Core ML se ejecuta en la Neural Engine, lo que permite hacer upscaling en segundo plano sin penalizar el uso general del equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PULSE (red de superresolución 4x; variantes 64x8 y 96x12 en canales x bloques) |
| Parametros totales | 0,62M (Photo S, Anime S, Illustration S); 2,03M (Photo M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión image-to-image) |
| Tipos de cuantizacion | Exportaciones fp32 y fp16 (ONNX); Core ML para Neural Engine; safetensors en precisión original |
| Idiomas soportados | No disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | CC BY 4.0 (pesos); código MIT |
| Formato de pesos | safetensors, ONNX (fp32 y fp16), Core ML |

## Arquitectura y entrenamiento

Los modelos emplean la arquitectura PULSE, una red convolucional de superresolución con escala 4x. Las variantes se denominan por su configuración de canales y bloques: 64x8 para Photo S, Anime S e Illustration S (0,62M parámetros) y 96x12 para Photo M (2,03M parámetros). Las cabezas de las variantes Anime e Illustration usan "phase-flattened heads" y un objetivo combinado de 0,70 GAN / 0,30 L1. El entrenamiento se realizó sobre el dataset Phips/lucid-cc0-v2-hc, compuesto por datos CC0, de dominio público y CC BY, con regímenes de degradación específicos por dominio: blur de lente para Photo M, y cadenas de recompresión, reposts y escaneos para las variantes de anime e ilustración.

La innovación principal es la eficiencia: todas las operaciones de la exportación Core ML se ejecutan en la Neural Engine, y las versiones ONNX fp32 coinciden con PyTorch con un error máximo de 3e-6, mientras que las fp16 alcanzan al menos 73 dB de PSNR frente a la referencia. No se documenta uso de RLHF ni DPO, al tratarse de un modelo de visión supervisado.

## Capacidades

- Superresolución de imagen 4x para fotografías de cámara, anime, animación cel y arte vectorial.
- Upscaling de vídeo (variantes experimentales de Photo S en la release v1).
- Ejecución en Neural Engine de Apple con latencia de 188 ms por megapíxel de entrada (Photo S) y 485 ms (Photo M) en un M1 Pro.
- Ejecución en CPU e iGPU de equipos antiguos sin NPU, con tiempos competitivos frente a modelos mayores.
- Exportaciones multiplataforma: ONNX para chaiNNer, ONNX Runtime y DirectML; Core ML para macOS/iOS.
- Procesamiento por lotes de imágenes (batches) con Photo S.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Restauración de fotos personales en local: Photo M aprende el blur de lente de cámaras reales, lo que la hace adecuada para recuperar detalle en fotos de cámara borrosas sin subirlas a la nube.
- Upscaling por lotes en segundo plano: Photo S, con 188 ms por megapíxel en Neural Engine, permite procesar colecciones enteras mientras el usuario sigue trabajando en el Mac.
- Mejora de fotogramas de anime y animación cel: Anime S está entrenada con degradaciones de recompresión y reposts, típicas de material animado redistribuido en la web.
- Preparación de arte vectorial e ilustración para impresión: Illustration S está optimizada para line art y rellenos planos, útil en flujos de preimpresión.
- Integración en aplicaciones de escritorio: la app LocalSR (código MIT) sirve como referencia para embeber los modelos Core ML en herramientas macOS.
- Despliegue en equipos sin NPU: las versiones ONNX con DirectML permiten upscaling en portátiles antiguos (9,1 s/Mpx en un i7-8550U) sin GPU dedicada.
- Pipelines de vídeo: las variantes experimentales de vídeo de Photo S permiten procesar secuencias manteniendo la coherencia temporal.

## Benchmarks y rendimiento

Conjunto de validación sellado de 99 fotos DIV2K (LPIPS y DISTS más bajo es mejor):

| Modelo | Parametros | PSNR-Y | LPIPS | DISTS |
|---|---|---|---|---|
| Photo S | 0,62M | 28,40 | 0,259 | 0,148 |
| Photo M | 2,03M | 28,40 | 0,245 | 0,139 |
| SPAN NomosUni | 2,24M | 26,97 | 0,276 | 0,159 |
| NomosWebPhoto RealPLKSR | 7,4M | 25,78 | 0,249 | 0,137 |
| Real-ESRGAN x4plus | 16,7M | 26,22 | 0,242 | 0,128 |

Fotos de cámara real (RealSR y DRealSR, A-FINE, más bajo es mejor):

| Modelo | Parametros | RealSR | DRealSR |
|---|---|---|---|
| Photo S | 0,62M | 70,8 | 69,1 |
| Photo M | 2,03M | 65,1 | 67,2 |
| NomosWebPhoto RealPLKSR | 7,4M | 58,6 | 70,2 |
| Real-ESRGAN x4plus | 16,7M | 39,5 | 40,0 |

Rendimiento en CPU/iGPU (segundos por megapíxel de entrada, más bajo es mejor):

| Modelo | i7-8550U (CPU) | UHD 620 (iGPU) | Mac mini 2012 (CPU) |
|---|---|---|---|
| Photo S | 9,1 | 15,0 | 22,3 |
| SPAN NomosUni | 10,1 | 15,5 | 22,1 |
| Photo M | 25,1 | 48,5 | 58,9 |
| NomosWebPhoto RealPLKSR | 200,8 | 340,9 | 317,1 |
| Real-ESRGAN x4plus | 272,1 | 462,5 | 554,0 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para los modelos de 0,62M parámetros; en torno a 1-2 GB para Photo M en fp32. No se publican cifras exactas.
- GPU recomendadas: Neural Engine de Apple (M1 Pro o superior) como vía óptima; GPU integradas Intel UHD 620 mediante DirectML; GPUs dedicadas no son necesarias.
- Cabe en cualquier GPU consumer e incluso en CPU sin aceleración.
- Despliegue: Core ML (Neural Engine), ONNX Runtime con DirectML, chaiNNer, PyTorch.
- Latencia: 188 ms/Mpx en Neural Engine (Photo S), 485 ms/Mpx (Photo M); 9,1 s/Mpx en CPU de portátil de 2017 (Photo S).

## Comparativa con modelos similares

| Modelo | Parametros | Calidad (LPIPS) | Velocidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Photo S | 0,62M | 0,259 | Referencia rápida | CC BY 4.0 | HF, Core ML, ONNX |
| Photo M | 2,03M | 0,245 | 5-11x más rápida que NomosWebPhoto/Real-ESRGAN | CC BY 4.0 | HF, Core ML, ONNX |
| NomosWebPhoto RealPLKSR | 7,4M | 0,249 | Hasta 8x más lenta que Photo M | No disponible | No disponible |
| Real-ESRGAN x4plus | 16,7M | 0,242 | Hasta 11x más lenta que Photo M | No disponible | Disponible públicamente |

Real-ESRGAN mantiene la mejor métrica DISTS y A-FINE en fotos borrosas y ruidosas, pero a costa de un orden de magnitud más de cómputo. Photo M ofrece un equilibrio calidad/velocidad con una cuarta parte de los parámetros de NomosWebPhoto.

## Limitaciones y advertencias

- Photo M es claramente mejor que Photo S en fotos de cámara, pero Real-ESRGAN sigue por delante en A-FINE, sobre todo en fotos blandas y con ruido.
- La fidelidad (PSNR) no está igualada entre modelos en el conjunto de validación, por lo que las comparaciones de LPIPS/DISTS deben interpretarse con cautela.
- El modelo está especializado por dominio: usar Photo S en anime o Illustration S en fotos reales degradará la calidad.
- No procesa lenguaje ni texto; no es un modelo multimodal.
- La licencia CC BY 4.0 exige atribución en usos comerciales; el código de la app LocalSR es MIT, pero los pesos no.
- El dato de 20.430.401.088 parámetros del repo no coincide con los tamaños declarados y debe tratarse con escepticismo.
- No se documentan sesgos demográficos ni evaluaciones de robustez fuera de los conjuntos DIV2K, RealSR y DRealSR.
- Las variantes de vídeo son experimentales y no están cubiertas por los benchmarks principales.

## Enlaces

- Hugging Face: https://huggingface.co/HerRei/localsr-models
- Informe técnico (PDF): localsr-models-report.pdf (referenciado en la model card)
- Release v2 (Anime & Illustration): https://github.com/HerRei/localsr-models/releases/tag/v2
- Release v1 (Photo): https://github.com/HerRei/localsr-models/releases/tag/v1
- App LocalSR: https://github.com/HerRei/local-upscale
- Dataset: https://huggingface.co/datasets/Phips/lucid-cc0-v2-hc
