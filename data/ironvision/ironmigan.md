# IronVision/IronMIGAN

## Resumen

IronMIGAN es un conjunto de tres modelos TensorFlow Lite publicados por IronVision para eliminar objetos de fotografías íntegramente en el dispositivo (on-device). Combina MobileSAM para segmentar el objeto que el usuario selecciona con un toque o un trazo, y una versión ajustada por IronVision de MI-GAN 512 para rellenar (inpainting) la zona eliminada. Es el motor que impulsa la herramienta de borrado de objetos de Iron Lens, la aplicación de fotografía de IronVision.

La propuesta técnica es un pipeline de dos fases con pesos int8 cuantizados para móvil: un codificador MobileSAM de 11,3 MB se ejecuta una vez por foto (~500 ms en CPU Apple M4) y un decodificador de 4,5 MB convierte los puntos de toque en una máscara (~20 ms por toque); después, MI-GAN de 10,8 MB rellena el hueco (~370 ms). En total, menos de 30 MB de artefactos desplegables y sin subida a servidor.

Su relevancia radica en que el ajuste fino con Big-LaMa como profesor mejora el LPIPS frente a MI-GAN 512 original de 0,066 a 0,037 (un 44% más cerca de Big-LaMa) manteniendo el tamaño y la velocidad del modelo base, con licencia Apache-2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: MobileSAM (codificador y decodificador) para segmentacion + MI-GAN 512 (generador tipo StyleGAN) para inpainting |
| Parametros totales | No disponible (tamanos de artefacto: 11,3 MB + 4,5 MB + 10,8 MB en int8; checkpoint PyTorch del generador 29,6 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; resolucion de entrada 1024×1024 en SAM y 512×512 en MI-GAN) |
| Tipos de cuantizacion | int8 en los tres modelos TFLite; checkpoint PyTorch en precision nativa |
| Idiomas soportados | No disponible (modelo de imagen, sin componente de texto) |
| Licencia | Apache-2.0 (IronMIGAN, © 2026 IronVision); componentes: MI-GAN MIT, MobileSAM Apache-2.0 |
| Formato de pesos | TensorFlow Lite (.tflite) y checkpoint PyTorch (.pt) para el generador |

## Arquitectura y entrenamiento

El pipeline encadena dos redes. MobileSAM, una versión reducida de SAM publicada por Zhang et al. (2023), aporta la segmentación interactiva: el codificador recibe una imagen RGB float32 de 1×1024×1024×3 (lado largo redimensionado a 1024 y relleno con el color medio) y produce un embedding de 1×256×64×64; el decodificador toma ese embedding junto con hasta 8 puntos etiquetados como objeto, fondo o no usados y devuelve logits de máscara de 1×1×256×256 que se umbralizan en 0.

La segunda etapa es MI-GAN 512 (Sargsyan et al., ICCV 2023), un generador para inpainting. IronVision lo ajustó con 100.000 fotos de Open Images V7 usando Big-LaMa (Suvorov et al., WACV 2022) como profesor, es decir, destilación del modelo de referencia hacia un generador mucho más pequeño. La entrada de MI-GAN es un tensor 1×512×512×4 con el canal `known` y la imagen RGB en el rango −1..1, y devuelve RGB en el mismo rango. El checkpoint del generador ajustado (G_ema_021280.pt) mide 29,6 MB.

No se detalla en la información disponible si hubo entrenamiento con refuerzo, DPO u otras técnicas adicionales, ni la composición exacta de las máscaras de entrenamiento.

## Capacidades

- Eliminación de objetos en fotografías mediante inpainting en el dispositivo, sin enviar imágenes a la nube.
- Segmentación interactiva por toque o por trazo (hasta 8 puntos por inferencia en el decodificador).
- Generación de máscaras con logits a 256×256 y relleno de la región a 512×512.
- Ejecución local en móviles: los tres modelos TFLite suman 26,6 MB en int8.
- Compatibilidad con TensorFlow Lite 2.11+ y LiteRT, incluido `tflite_flutter`.
- Salidas numéricamente estables entre TensorFlow Lite 2.11 y LiteRT (diferencia máxima < 3e-6).
- No dispone de capacidades de texto, razonamiento, tool calling ni agentes: es un modelo exclusivamente de imagen a imagen.

## Casos de uso

- Aplicaciones de edición fotográfica en móvil: integrar el pipeline en una app de retoque para que el usuario toque un objeto y lo borre sin conexión, aprovechando que todo el cómputo (menos de 1,5 s en CPU Apple M4) ocurre localmente.
- Privacidad en el tratamiento de imágenes: apps de salud, documentos o fotos personales donde no se puede subir contenido a un servidor; el diseño on-device garantiza que la foto no sale del dispositivo.
- Eliminación de marcas de agua o logotipos en imágenes propias: el flujo toque-selección-máscara-relleno cubre un caso frecuente en apps de publicación de contenido.
- Limpieza de catálogos e inventarios: borrar objetos no deseados de fotos de producto antes de subirlas a comercios electrónicos o marketplaces.
- Retoque rápido en apps de redes sociales: eliminar peatones, cables o elementos de fondo en fotos antes de publicarlas, con latencias por debajo de un segundo.
- Edición por lotes moderada en dispositivos: aunque el caso principal es interactivo, el coste por imagen (~0,9 s en CPU M4 sin contar E/S) permite procesar pequeños lotes en segunda plana.
- Integración en pipelines de visión previa a OCR o detección: usar la segmentación para enmascarar regiones y el inpainting para limpiar oclusiones antes de analizar la imagen.

## Benchmarks y rendimiento

| Modelo | LPIPS vs Big-LaMa | LPIPS vs imagen original |
|---|---|---|
| MI-GAN 512 (Places2) | 0,066 | 0,073 |
| IronMIGAN | 0,037 | 0,064 |

LPIPS medido sobre 200 imágenes de validación (menor es mejor). IronMIGAN reduce el LPIPS frente a Big-LaMa un 44% respecto a MI-GAN 512 original.

Tiempos en CPU Apple M4 con LiteRT y XNNPACK, 4 hilos, mediana de 7 ejecuciones:

| Paso | Tiempo |
|---|---|
| Analizar foto (codificador SAM) | ~500 ms |
| Seleccionar objeto por toque (decodificador) | ~20 ms |
| Borrar (MI-GAN) | ~370 ms |

No se han publicado resultados en benchmarks generales de visión (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: no se dan medidas de memoria; los pesos ocupan 26,6 MB en int8, por lo que la huella es pequeña y apta para móviles.
- GPU recomendadas: no se especifican; el modelo está diseñado para inferencia en CPU móvil con XNNPACK.
- Cabe en GPU de consumo: no disponible como dato explícito, pero el tamaño de los artefactos hace evidente que no requiere GPU dedicada.
- Opciones de despliegue: TensorFlow Lite 2.11+ y LiteRT, incluido `tflite_flutter` en iOS y Android. El checkpoint PyTorch del generador permite entrenamiento o conversión adicional.
- Latencia: ~500 ms (codificador), ~20 ms por toque (decodificador) y ~370 ms (inpainting) medidos en CPU Apple M4 con 4 hilos.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano de artefacto | Resolucion de inpainting | LPIPS vs Big-LaMa | Licencia | Despliegue movil |
|---|---|---|---|---|---|
| IronMIGAN | 26,6 MB (3 TFLite int8) | 512×512 | 0,037 | Apache-2.0 | TFLite/LiteRT, on-device |
| MI-GAN 512 (Places2) | No disponible | 512×512 | 0,066 | MIT | Requiere conversion a TFLite |
| Big-LaMa | No disponible (modelo mucho mayor) | No disponible | 0 (referencia) | Apache-2.0 | No disenado para movil |
| MobileSAM | 15,8 MB (encoder + decoder int8) | No aplica (segmentacion) | No aplica | Apache-2.0 | TFLite/LiteRT |

IronMIGAN combina una alternativa de segmentacion (MobileSAM) con un generador de inpainting ajustado; frente a MI-GAN 512 reduce el LPIPS a casi la mitad con el mismo tamano de modelo y velocidad, y frente a Big-LaMa se queda a una distancia de 0,037 LPIPS con un coste computacional muy inferior.

## Limitaciones y advertencias

- Es un modelo de imagen, no de texto: no aplica a tareas de lenguaje, razonamiento simbólico ni tool calling.
- Los resultados de inpainting pueden presentar artefactos en huecos muy grandes, texturas repetitivas (rejillas, agua, vegetación) o estructuras con líneas rectas.
- La calidad depende del recorte y del suavizado de la máscara: la propia model card recomienda recortar una región de aproximadamente el doble del tamaño del hueco, dilatar la máscara unos píxeles y mezclar la salida con borde suave.
- El decodificador acepta hasta 8 puntos; selecciones complejas requerirán iterar o combinar con trazos.
- No hay información disponible sobre sesgos, comportamiento en escenas con personas ni evaluación de alucinación visual (inpainting plausible pero falso).
- Licencia Apache-2.0 permite uso comercial, pero obliga a incluir el archivo NOTICE y la atribución a IronMIGAN en las notificaciones de terceros.
- El repo tiene 0 descargas y fue creado en diciembre de 2026: es un modelo recién publicado y sin validación independiente conocida.
- Los tiempos publicados corresponden a una CPU Apple M4 con XNNPACK y 4 hilos; en dispositivos móviles de gama media la latencia será distinta (no disponible).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IronVision/IronMIGAN
- Sitio de IronVision: https://ironvision.tech/
- MI-GAN (repositorio original): https://github.com/Picsart-AI-Research/MI-GAN
- MobileSAM (repositorio original): https://github.com/ChaoningZhang/MobileSAM
- LaMa (repositorio original): https://github.com/advimman/lama
