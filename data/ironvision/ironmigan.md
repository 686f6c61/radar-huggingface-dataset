# IronVision/IronMIGAN

## Resumen

IronMIGAN es un modelo de inpainting orientado a la eliminación de objetos en dispositivos móviles, desarrollado por IronVision. Combina una etapa de segmentación tap-to-select basada en MobileSAM con un generador de inpainting MI-GAN 512 afinado por IronVision, y se distribuye como modelos TensorFlow Lite (LiteRT) con pesos int8 para ejecución local en teléfonos.

El modelo resuelve un problema concreto de producto: eliminar objetos no deseados de una foto sin subirla a la nube. La selección (encoder y decoder de SAM) y el relleno del hueco (MI-GAN 512) se ejecutan en el propio dispositivo, con un generador de 6,0 M de parámetros y ficheros TFLite de entre 4,5 y 11,3 MB.

Es relevante porque demuestra que un inpainting de calidad competitiva frente a métodos clásicos (OpenCV Telea y Navier-Stokes) y frente al MI-GAN original puede caber en un móvil: aproximadamente 8 veces menos parámetros y 19 veces más rápido en CPU que su modelo profesor Big-LaMa, con una pérdida mínima por cuantización int8 (LPIPS 0.0745 en PyTorch frente a 0.0748 en el TFLite distribuido).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador GAN de inpainting MI-GAN 512 (fine-tuned) + MobileSAM para segmentación tap-to-select |
| Parametros totales | 6,0 M (generador de inpainting IronMIGAN); MobileSAM se distribuye aparte como encoder (11,3 MB) y decoder (4,5 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | int8 (TFLite/LiteRT); checkpoints PyTorch en fp32 para referencia |
| Idiomas soportados | No disponible (modelo de imagen, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (int8) para despliegue móvil; PyTorch `.pt` para los checkpoints del generador |

## Arquitectura y entrenamiento

El pipeline tiene tres piezas: `sam_encoder.tflite` (encoder de imagen, 11,3 MB, se ejecuta una vez por foto y produce un embedding de 1×256×64×64), `sam_decoder.tflite` (convierte los puntos de toque en una máscara de logits 1×1×256×256, con hasta 8 puntos etiquetados como objeto, fondo o no usados) y `migan_512.tflite` (10,8 MB, rellena la región enmascarada). La entrada del generador es un tensor 1×512×512×4 formado por `[known − 0.5, R·known, G·known, B·known]`, con RGB en el rango −1..1 y `known` a 0 dentro del hueco.

El generador parte de MI-GAN 512 preentrenado en Places2 (6,0 M de parámetros) y se afina con supervisión de Big-LaMa (51 M) como profesor. La versión v2 añade un fine-tuning de textura con pérdida adversarial más fuerte y menor peso de la pérdida L1 frente al profesor; el checkpoint distribuido como `migan_512.tflite` es `G_ema_032576.pt` (29,6 MB). La evaluación se realizó sobre 1.000 fotos de validación de Open Images V7 a 512², con máscaras de silueta de objeto (68%), trazos de pincel (22%) y polígonos (10%) que cubren entre el 2% y el 50% de la imagen. No se indica en la información disponible el número de pasos de entrenamiento ni la composición completa del conjunto de entrenamiento.

## Capacidades

- Inpainting de imágenes a 512×512 en formato RGB.
- Eliminación de objetos mediante máscara de silueta, trazo de pincel o polígono.
- Segmentación tap-to-select integrada mediante MobileSAM (encoder ejecutado una vez por foto y decoder por toque).
- Entrada directa de máscara binaria (`known` a 0 en el hueco) para integración en otros pipelines.
- Inferencia 100% local en dispositivo, sin subida a servidores.
- Ejecución en CPU con latencia medida de 121 ms por imagen a 512².
- No dispone de capacidades de texto, tool calling, agentes, visión general ni audio.

## Casos de uso

- Eliminación de objetos en apps de fotografía móvil: el modelo rellena el área enmascarada en 121 ms en CPU a 512², lo que permite una interacción casi inmediata en el editor de una aplicación de retoque.
- Tap-to-select con MobileSAM: el encoder se ejecuta una vez por foto (unos 500 ms) y cada toque cuesta unos 20 ms, lo que hace viable seleccionar el objeto con un dedo en lugar de dibujar una máscara manual.
- Retoque de fondos en comercio electrónico: eliminar objetos parásitos en fotos de producto antes de publicarlas, manteniendo las texturas del fondo mediante la mejora de textura de la v2.
- Limpieza de fotos personales desde el propio dispositivo: al no subir la imagen a la nube, es adecuado para catálogos con requisitos de privacidad estrictos.
- Preprocesamiento para pipelines de visión por computador: generar versiones sin objetos molestos antes de alimentar modelos de detección o segmentación con datos propios.
- Sustitución de métodos clásicos de difusión OpenCV en aplicaciones existentes: IronMIGAN reduce LPIPS de 0.1207 (Telea) a 0.0748 y FID de 30.89 a 17.03, a cambio de 121 ms frente a 18 ms.
- Prototipado rápido en notebooks y Kaggle: los checkpoints `.pt` permiten evaluar el generador sin depender de LiteRT, con métricas reproducibles en el notebook publicado.
- Funciones de eliminación de cables y elementos distraentes en escenas urbanas o paisajes, donde las siluetas de objeto son la categoría de máscara más frecuente del conjunto de evaluación (68%).

## Benchmarks y rendimiento

Evaluación sobre 1.000 fotos de validación de Open Images V7 a 512² con máscaras fijas (siluetas 68%, pinceles 22%, polígonos 10%). Todos los métodos rellenan los mismos huecos y se puntúan contra la imagen original. Datos declarados por el autor (no verificados) y obtenidos en el notebook de Kaggle.

| Metodo | Parametros | LPIPS ↓ | FID ↓ | SSIM ↑ | PSNR ↑ | CPU, 512² |
|---|---|---|---|---|---|---|
| OpenCV Telea | – | 0.1207 | 30.89 | 0.9073 | 25.50 | 18 ms |
| OpenCV Navier–Stokes | – | 0.1201 | 32.47 | 0.9077 | 25.51 | 23 ms |
| MI-GAN 512 (Places2) | 6,0 M | 0.0827 | 19.13 | 0.8992 | 25.88 | 193 ms |
| IronMIGAN v1 (PyTorch) | 6,0 M | 0.0762 | 17.57 | 0.9146 | 27.63 | No disponible |
| IronMIGAN v2 (PyTorch) | 6,0 M | 0.0745 | 16.95 | 0.9130 | 27.50 | No disponible |
| IronMIGAN v2 (int8 TFLite, distribuido) | 6,0 M | 0.0748 | 17.03 | 0.9130 | 27.49 | 121 ms |
| Big-LaMa (profesor, referencia) | 51 M | 0.0679 | 13.76 | 0.9150 | 27.94 | 2.285 ms |

LPIPS desglosado por tipo de máscara:

| Mascara | OpenCV Telea | MI-GAN 512 | IronMIGAN v1 | IronMIGAN v2 (app) | Big-LaMa |
|---|---|---|---|---|---|
| Siluetas de objeto | 0.1484 | 0.1044 | 0.0970 | 0.0952 | 0.0873 |
| Trazos de pincel | 0.0555 | 0.0312 | 0.0268 | 0.0262 | 0.0218 |
| Poligonos | 0.0715 | 0.0452 | 0.0402 | 0.0394 | 0.0345 |

Notas del autor: la v2 reduce LPIPS un 2% y FID 0,6 frente a la v1 y mejora en todos los tipos de máscara; el coste es una ligera caída de PSNR. IronMIGAN supera al MI-GAN original en todas las métricas con el mismo tamaño (10% menos LPIPS, 2,1 menos FID, 1,6 dB más de PSNR). Big-LaMa sigue siendo mejor, sobre todo en FID (13,76 frente a 17,03), a cambio de unas 8 veces más parámetros y 19 veces más tiempo en CPU. La cuantización int8 apenas penaliza (LPIPS 0.0745 en PyTorch frente a 0.0748 en TFLite). El FID sobre 1.000 imágenes tiene un ruido aproximado de ±1. Los tiempos de CPU son la mediana de 7 ejecuciones en un Apple M4 con 4 hilos, cada modelo en su runtime habitual.

## Requisitos de hardware

- Pensado para ejecución en móvil sobre CPU con LiteRT (TensorFlow Lite). Los ficheros TFLite ocupados son 11,3 MB (encoder), 4,5 MB (decoder) y 10,8 MB (generador), con pesos int8.
- Latencia de referencia en CPU de escritorio: 121 ms por imagen a 512² en Apple M4 con 4 hilos; 121 ms es la mediana de 7 ejecuciones.
- Coste de la selección: aproximadamente 500 ms por foto (encoder MobileSAM) y 20 ms por toque (decoder).
- VRAM estimada: no disponible en la información proporcionada; el despliegue documentado es en CPU.
- GPU recomendadas: no aplica al despliegue documentado; la evaluación se reprodujo en una GPU T4 únicamente para las puntuaciones de calidad.
- Cabe en GPU de consumo por tamaño (6,0 M de parámetros, checkpoints PyTorch de 29,6 MB), aunque no se publican requisitos ni benchmarks de GPU.
- Opciones de despliegue: LiteRT/TensorFlow Lite (ruta documentada), PyTorch para los checkpoints `.pt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput: no disponible más allá de los tiempos por imagen indicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LPIPS ↓ | FID ↓ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IronMIGAN v2 (int8 TFLite) | 6,0 M | No aplica | 0.0748 | 17.03 | Apache 2.0 | Hugging Face, repo de 0,1 GB |
| MI-GAN 512 (Places2) | 6,0 M | No aplica | 0.0827 | 19.13 | No disponible | No disponible en la información |
| Big-LaMa | 51 M | No aplica | 0.0679 | 13.76 | No disponible | No disponible en la información |
| OpenCV Telea / Navier–Stokes | – | No aplica | 0.1207 / 0.1201 | 30.89 / 32.47 | OpenCV | Biblioteca OpenCV |

## Limitaciones y advertencias

- Resolución fija de trabajo a 512×512; no se documenta soporte para resoluciones mayores.
- El modelo está entrenado y evaluado con un rango de máscaras del 2% al 50% de la imagen; no se garantiza comportamiento fuera de ese rango.
- Big-LaMa, el profesor, obtiene mejor FID (13,76 frente a 17,03) y mejor LPIPS (0.0679 frente a 0.0748); IronMIGAN prioriza tamaño y velocidad.
- El FID medido sobre 1.000 imágenes tiene un ruido de aproximadamente ±1, por lo que las diferencias menores de 1 punto no son concluyentes.
- La PSNR cae ligeramente en la v2 respecto a la v1 (27,50 frente a 27,63) por un relleno menos suave pero con más estructura.
- Las métricas están declaradas por el autor y marcadas como no verificadas; solo se han reproducido mediante el notebook de Kaggle.
- La evaluación se realizó sobre Open Images V7 con máscaras fijas; no se informa de sesgos por tipo de escena, personas ni contenido sensible.
- Riesgo de artefactos repetitivos o alucinación de texturas en huecos grandes (>20-50%) y en texturas repetitivas, aunque la v2 mejora específicamente en beans, hojas y grava.
- No hay datos sobre rendimiento multilingüe ni sesgos demográficos; el modelo no recibe texto.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los modelos base (MI-GAN y MobileSAM) no detalladas en la información proporcionada.
- La cuantización int8 es la única ruta documentada para móvil; no se publican conversiones a fp16 ni GGUF.
- No se declara soporte oficial para ONNX Runtime ni TensorRT; el autor ejecuta Big-LaMa en ONNX Runtime fp32 como comparación, pero no IronMIGAN.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IronVision/IronMIGAN
- Sitio del autor: https://ironvision.tech/
- App Store (Iron Lens): https://apps.apple.com/app/id6840897429
- Google Play (Iron Lens): https://play.google.com/store/apps/details?id=cloud.ironcode.ironlens
- Notebook de benchmark en Kaggle: https://www.kaggle.com/code/vutonthat/ironmigan-benchmark
- Paper o blog técnico: no disponible en la información proporcionada.
- Repositorio de código: no disponible en la información proporcionada.
