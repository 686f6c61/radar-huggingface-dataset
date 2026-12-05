# HerRei/localsr-models

## Resumen

LocalSR Photo models es una familia de dos modelos de superresolución de imagen (upscaling 4x) desarrollada por Hermes Reisner (HerRei) para su aplicación de escritorio LocalSR. A diferencia de los upscalers habituales basados en GAN de gran tamano, estos modelos estan disenados para ejecutarse integramente en la Neural Engine de Apple y en CPU/iGPU de equipos antiguos, con un coste computacional muy bajo. La familia se compone de Photo S (0,62 millones de parametros, 2,5 MB) y Photo M (2,03 millones de parametros, 8,1 MB), ambos basados en la red PULSE y entrenados exclusivamente con fotografias CC0 del dataset Phips/lucid-cc0-v2-hc.

El repositorio incluye los pesos en safetensors, exportaciones ONNX en fp32 y fp16, y variantes experimentales para video. La relevancia actual reside en su eficiencia: Photo M es entre 5 y 11 veces mas rapido que modelos mucho mayores como NomosWebPhoto o Real-ESRGAN, manteniendo una fidelidad superior en PSNR-Y, lo que lo hace atractivo para procesamiento por lotes y para equipos sin acelerador dedicado.

Nota importante: el dato de parametros totales reportado por la plataforma (20.430.401.088) no coincide con el tamano real de los modelos descritos en la model card (0,62M y 2,03M); probablemente refleje el conjunto agregado de artefactos del repositorio. Se documentan ambos datos de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PULSE (red neuronal convolucional para superresolucion, variantes 64x8 y 96x12) |
| Parametros totales | Photo S: 0,62M; Photo M: 2,03M (el campo de la plataforma indica 20.430.401.088 para el repo completo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | fp32 y fp16 (exportaciones ONNX); safetensors en precision original |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | CC BY 4.0 para los pesos; MIT para el codigo |
| Formato de pesos | safetensors, ONNX (fp32 y fp16), Core ML (Neural Engine) |

## Arquitectura y entrenamiento

Los modelos emplean la arquitectura PULSE, una red convolucional disenada especificamente para upscaling fotografico de 4x. La nomenclatura de los ficheros indica el numero de canales y bloques (64x8 para Photo S, 96x12 para Photo M). El entrenamiento se realizo exclusivamente sobre el dataset Phips/lucid-cc0-v2-hc, compuesto por fotografias con licencia CC0, lo que elimina restricciones de derechos sobre los datos de entrenamiento. Photo M incorpora un regimen de degradaciones con desenfoque de lente (lens-blur regime) que le permite aprender el blur caracteristico de camaras reales, lo que explica su ventaja en fotos de camara frente a Photo S.

La exportacion a Core ML esta optimizada para que todas las operaciones se ejecuten en la Neural Engine de Apple. Las exportaciones ONNX en fp32 coinciden con PyTorch con un error maximo de 3e-6, y las versiones fp16 alcanzan al menos 75 dB de PSNR respecto al original. Existen ademas dos variantes experimentales de video (light y calm) obtenidas por fine-tuning de Photo S para reducir el parpadeo (flicker) entre fotogramas consecutivos.

## Capacidades

- Superresolucion de imagen 4x para fotografias en color RGB.
- Ejecucion integra en la Neural Engine de Apple (Core ML) sin intervencion de CPU/GPU.
- Inferencia en CPU e iGPU mediante ONNX Runtime y DirectML, con resultados equivalentes al CPU.
- Procesamiento por lotes de imagenes (preset Quick en LocalSR para Photo S).
- Tratamiento de fotos de camara real con desenfoque de lente (Photo M).
- Variantes experimentales para video con reduccion de flicker entre fotogramas.
- No dispone de tool calling, capacidades de agente ni procesamiento de lenguaje; es un modelo puramente de vision image-to-image.

## Casos de uso

- Mejora de fotografias personales en escritorio: Photo S permite upscalear una imagen de 1 megapixel a 16 megapixeles en unos 9 segundos en un portatil de 2017 sin NPU, lo que lo hace viable para bibliotecas fotograficas grandes en segundo plano.
- Procesamiento por lotes en equipos sin acelerador: con 25 segundos por megapixel en CPU antigua, Photo M ofrece una relacion calidad/tiempo muy superior a Real-ESRGAN (4,5 minutos) para catalogos de imagenes.
- Restauracion de fotos de camara con desenfoque: Photo M aprende el blur optico real y obtiene mejores metricas A-FINE en RealSR y DRealSR, adecuado para digitalizar archivos fotograficos.
- Integracion en aplicaciones macOS nativas: la exportacion Core ML con todas las operaciones en Neural Engine permite upscaling en segundo plano sin consumir GPU, ideal para apps de edicion fotografica.
- Pipelines de automatizacion con chaiNNer u ONNX Runtime: los ficheros ONNX fp32/fp16 se integran en flujos existentes de procesamiento de imagen sin dependencia de PyTorch.
- Previsualizacion rapida en herramientas de edicion: Photo S como preset Quick permite generar vistas previas upscaleadas casi instantaneas antes de aplicar modelos mayores.
- Investigacion sobre eficiencia en superresolucion: la comparativa de parametros frente a calidad (0,62M y 2,03M frente a 7,4M y 16,7M) sirve como referencia para estudios de destilacion y compresion de redes.

## Benchmarks y rendimiento

Calidad en hold-out sellado (99 fotos DIV2K como copias web; menor es mejor en LPIPS y DISTS):

| Modelo | Parametros | PSNR-Y | LPIPS | DISTS |
|---|---|---|---|---|
| Photo S | 0,62M | 28,40 | 0,259 | 0,148 |
| Photo M | 2,03M | 28,40 | 0,245 | 0,139 |
| SPAN NomosUni | 2,24M | 26,97 | 0,276 | 0,159 |
| NomosWebPhoto RealPLKSR | 7,4M | 25,78 | 0,249 | 0,137 |
| Real-ESRGAN x4plus | 16,7M | 26,22 | 0,242 | 0,128 |

Calidad en fotos de camara real (RealSR y DRealSR, A-FINE, menor es mejor):

| Modelo | Parametros | RealSR | DRealSR |
|---|---|---|---|
| Photo S | 0,62M | 70,8 | 69,1 |
| Photo M | 2,03M | 65,1 | 67,2 |
| NomosWebPhoto RealPLKSR | 7,4M | 58,6 | 70,2 |
| Real-ESRGAN x4plus | 16,7M | 39,5 | 40,0 |

Rendimiento (segundos por megapixel de entrada, menor es mejor):

| Modelo | Portatil 2017 i7-8550U (CPU) | iGPU Intel UHD 620 | Mac mini 2012 i7-3720QM (CPU) | Neural Engine M1 Pro |
|---|---|---|---|---|
| Photo S | 9,1 | 15,0 | 22,3 | 0,188 |
| Photo M | 25,1 | 48,5 | 58,9 | 0,485 |
| SPAN NomosUni | 10,1 | 15,5 | 22,1 | no disponible |
| NomosWebPhoto RealPLKSR | 200,8 | 340,9 | 317,1 | no disponible |
| Real-ESRGAN x4plus | 272,1 | 462,5 | 554,0 | no disponible |

## Requisitos de hardware

- VRAM: los modelos son muy pequenos (2,5 MB y 8,1 MB de pesos), por lo que la memoria necesaria es minima; el cuello de botella es el tamano de la imagen de salida (4x en cada dimension).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, iGPU Intel UHD 620 y Neural Engine de Apple (M1 Pro medido a 188 ms/Mpx para Photo S y 485 ms/Mpx para Photo M).
- Cabe en cualquier GPU de consumo, incluida la RTX 4090, aunque el modelo esta optimizado para CPU/NPU y no explota la potencia de GPUs de gama alta.
- Opciones de despliegue: Core ML (Neural Engine), ONNX Runtime con DirectML (Windows), PyTorch con safetensors, chaiNNer. No se menciona soporte de vLLM, llama.cpp ni Ollama (no aplica a modelos de vision).
- Latencia y throughput: en M1 Pro, Photo S procesa 1 Mpx de entrada en 188 ms; Photo M en 485 ms. En un portatil de 2017 sin NPU, Photo M tarda 25 segundos por megapixel de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | PSNR-Y (DIV2K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Photo S | 0,62M | 4x | 28,40 | CC BY 4.0 | Hugging Face, ONNX, Core ML |
| Photo M | 2,03M | 4x | 28,40 | CC BY 4.0 | Hugging Face, ONNX, Core ML |
| SPAN NomosUni | 2,24M | 4x | 26,97 | no disponible | LocalSR (preset Quick previo) |
| NomosWebPhoto RealPLKSR | 7,4M | 4x | 25,78 | no disponible | LocalSR (preset Best Quality) |
| Real-ESRGAN x4plus | 16,7M | 4x | 26,22 | no disponible en la informacion | Ampliamente disponible |

Photo S supera a SPAN en LPIPS y DISTS con 1,4 dB mas de fidelidad y la mitad de parametros. Photo M iguala a NomosWebPhoto en metricas perceptuales con un cuarto de parametros y 2,6 dB mas de PSNR-Y, aunque Real-ESRGAN mantiene el mejor DISTS a costa de menor fidelidad y un coste computacional 9-11 veces mayor.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes; cualquier uso en esos dominios queda fuera de su alcance.
- El dato de parametros totales de la plataforma (20.430.401.088) no concuerda con los tamanos reales de los modelos; conviene verificar el contenido exacto del repositorio antes de integrarlo.
- Las variantes de video (light y calm) son experimentales y no superaron el criterio de calidad fijado por el autor; se recomienda usar Photo S directamente para video.
- En fotos muy suaves o con ruido, Real-ESRGAN sigue siendo claramente superior segun A-FINE, pese a su mayor coste.
- El entrenamiento se limita a fotos CC0; puede haber sesgos de dominio hacia ese tipo de imagenes y menor robustez ante contenido no fotografico (ilustracion, capturas, arte).
- La licencia CC BY 4.0 exige atribucion al autor para uso comercial; el codigo es MIT, pero los pesos tienen esa restriccion.
- No se han documentado sesgos demograficos ni evaluaciones de robustez fuera de los conjuntos DIV2K, RealSR y DRealSR.
- El rendimiento en iGPU depende de ONNX Runtime DirectML 1.24.4; versiones distintas pueden alterar la latencia.

## Enlaces

- Hugging Face: https://huggingface.co/HerRei/localsr-models
- Informe tecnico (PDF): localsr-models-report.pdf (referenciado en la model card)
- GitHub del proyecto: https://github.com/HerRei/localsr-models
- Aplicacion LocalSR: https://github.com/HerRei/local-upscale
- Dataset de entrenamiento: https://huggingface.co/datasets/Phips/lucid-cc0-v2-hc
- Paper referenciado (arXiv): https://arxiv.org/abs/2512.05000
