# Ambarella/RTMDet

## Resumen

RTMDet es un detector de objetos en tiempo real desarrollado originalmente en el marco del estudio empírico "RTMDet: An Empirical Study of Designing Real-Time Object Detectors" (arXiv:2212.07784), y que Ambarella redistribuye en Hugging Face como parte de su ecosistema de modelos optimizados para sus chips de visión (Cooper SDK). Se trata de un detector de una etapa basado en convoluciones depth-wise de kernel grande y asignación dinámica de etiquetas con soft labels, pensado para superar a la serie YOLO en relación precisión/latencia.

La variante publicada en este repositorio es RTMDet-Nano entrenada específicamente para detección de personas sobre COCO, con resolución de entrada 3x320x320. Está diseñada para encadenarse con RTMPose (también de Ambarella) en un pipeline de dos etapas para estimación de pose humana en tiempo real: RTMDet localiza a las personas y RTMPose estima los keypoints de cada una.

Su relevancia práctica reside en que Ambarella ofrece binarios precompilados con activaciones en fp16 para sus aceleradores N1-655, X7, CV7, CV72 y CV75, lo que permite desplegar detección de personas en dispositivos de borde con presupuesto de cómputo muy limitado. El repositorio no incluye pesos en safetensors ni GGUF, sino binarios específicos para el hardware de Ambarella junto con la referencia a la implementación oficial en MMDetection.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa (RTMDet) con convoluciones depth-wise de kernel grande y asignación dinámica de etiquetas |
| Parametros totales | no disponible (variante Nano; cifra exacta no publicada en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 3x320x320) |
| Tipos de cuantizacion | Activaciones en fp16 (Activation_fp16) en los binarios publicados; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | Binarios precompilados por dispositivo (.bin) para N1-655, X7, CV7, CV72 y CV75; peso original en .pth (MMDetection) referenciado externamente |

## Arquitectura y entrenamiento

RTMDet es una arquitectura de detección de una etapa que combina convoluciones depth-wise de kernel grande en el backbone y en el cuello de la red, junto con una asignación dinámica de etiquetas basada en soft labels (dynamic label assignment), lo que según el paper permite superar a la serie YOLO en eficiencia. La misma arquitectura es extensible a segmentación de instancias y detección de objetos rotados.

La variante concreta de este repositorio es RTMDet-Nano, con resolución de entrada 3x320x320, entrenada para la clase persona. El peso original citado es `rtmdet_nano_8xb32-100e_coco-obj365-person-05d8511e.pth`, entrenado sobre COCO (con inicialización o preentrenamiento en Object365 según el nombre del fichero). No se especifica en la model card el número de tokens, la composición detallada del dataset ni si hubo etapas de ajuste fino adicionales por parte de Ambarella; sí se indica que los binarios distribuidos corresponden a compilaciones con activaciones fp16 para el SDK Cooper 3.0.0 / Cooper Foundry 3.0.

## Capacidades

- Detección de objetos en tiempo real, en concreto detección de la clase persona sobre imágenes de entrada de 320x320 píxeles.
- Localización de cajas delimitadoras de personas, pensada como primera etapa de un pipeline de estimación de pose con RTMPose.
- Integración con MMDetection como marco de referencia (configuraciones oficiales en el repositorio de OpenMMLab).
- Ejecución en hardware de borde de Ambarella (N1-655, X7, CV7, CV72, CV75) mediante binarios precompilados.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al ser un modelo puramente de visión.
- No se documentan capacidades de segmentación ni detección rotada en esta variante concreta, aunque la arquitectura RTMDet las soporta en otras configuraciones.

## Casos de uso

- Estimación de pose humana en dos etapas: RTMDet-Nano detecta las personas en el fotograma y RTMPose calcula los keypoints de cada una; es el caso de uso principal declarado por el autor y el más adecuado por su resolución de 320x320 y su latencia baja.
- Sistemas de conteo y aforo en interiores: detección de personas por fotograma para contar ocupantes en tiendas, oficinas o transporte, aprovechando los binarios optimizados para chips CV7/CV72/CV75 en cámaras inteligentes.
- Videovigilancia en el borde: ejecución local en dispositivos Ambarella sin enviar vídeo a la nube, reduciendo ancho de banda y cumpliendo requisitos de privacidad al procesar solo detecciones.
- Análisis de comportamiento y ergonomía: combinado con RTMPose para detectar posturas en puestos de trabajo o líneas de producción a partir de las cajas de persona.
- Robótica y automatización industrial: detección de operarios para zonas de seguridad o interacción persona-robot en entornos con recursos de cómputo limitados.
- Prototipado con MMDetection: uso del peso original `.pth` en el ecosistema OpenMMLab para evaluar o reentrenar el detector de personas antes de compilarlo para el hardware destino con Cooper Foundry.
- Aplicaciones deportivas o de fitness: localización de atletas en vídeo para alimentar el estimador de pose en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión (AP, mAP) ni de latencia para esta variante de persona; únicamente remite al paper original de RTMDet y a las configuraciones oficiales de MMDetection para consultar resultados generales de la familia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño de entrada (320x320) y la variante Nano, el consumo es muy reducido, pero no se publica cifra concreta.
- GPU recomendadas: no se indica ninguna GPU de propósito general; los binarios publicados están orientados a aceleradores Ambarella N1-655, X7, CV7, CV72 y CV75.
- Cabe en GPU consumer: no disponible (no hay binarios CUDA ni GGUF publicados en este repositorio; el peso original `.pth` podría ejecutarse en PyTorch/MMDetection en GPU, pero no se documenta).
- Opciones de despliegue: MMDetection con el peso `.pth` original; Cooper SDK 3.0.0 / Cooper Foundry 3.0 para compilar y ejecutar los binarios `.bin` en los chips Ambarella.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en la información proporcionada para establecer una comparativa cuantitativa. A modo de contexto, la familia RTMDet se compara en su paper con detectores de una etapa como la serie YOLO, y dentro del propio repositorio se plantea como complemento de RTMPose en un pipeline de dos etapas. No se indican alternativas concretas con especificaciones verificables en la model card.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RTMDet-Nano (persona) | no disponible | 3x320x320 | no disponible | no disponible | Hugging Face (Ambarella/RTMDet) |
| RTMPose | no disponible | entrada por persona detectada | no disponible | no disponible | Hugging Face (Ambarella/RTMPose) |
| Serie YOLO | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- Modelo de visión puro: no procesa lenguaje ni texto; no es apto para tareas de generación o razonamiento.
- Entrenado específicamente para la clase persona; no detecta otras categorías de objetos aunque el backbone RTMDet esté preentrenado en COCO/Object365.
- Resolución de entrada fija de 320x320: objetos pequeños o personas lejanas pueden detectarse con menor precisión.
- Licencia no disponible: antes de un uso comercial es imprescindible verificar los términos del repositorio y, en su caso, la licencia del código y pesos originales de MMDetection/OpenMMLab.
- Dependencia fuerte del hardware Ambarella: los binarios `.bin` solo son ejecutables con Cooper SDK/Foundry en los chips listados; para otras plataformas habría que recompilar o usar el peso `.pth` en MMDetection.
- Riesgo de falsos positivos y negativos en condiciones de oclusión, poca luz o multitudes densas, como en cualquier detector de una etapa a baja resolución.
- No se documentan sesgos específicos del dataset COCO para esta variante, pero los sesgos inherentes a COCO (distribución demográfica y de escenas) son aplicables.
- Repositorio con muy baja adopción (26 descargas, 1 like) y tamaño de repo 0.0 GB; conviene verificar la integridad de los binarios antes de usarlos en producción.
- El modelo se actualizó por última vez el 2026-12-23 y se creó el 2026-03-30; no hay garantía de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ambarella/RTMDet
- Paper RTMDet: https://arxiv.org/abs/2212.07784
- RTMPose en Hugging Face: https://huggingface.co/Ambarella/RTMPose
- Configuraciones oficiales RTMDet en MMDetection: https://github.com/open-mmlab/mmdetection/tree/main/configs/rtmdet
- Peso original RTMDet-Nano persona: https://download.openmmlab.com/mmpose/v1/projects/rtmpose/rtmdet_nano_8xb32-100e_coco-obj365-person-05d8511e.pth
- Dataset COCO: https://cocodataset.org/#home
- Binario N1-655: https://huggingface.co/Ambarella/RTMDet/blob/main/n1-655_rtmdet_nano_act16.bin
- Binario X7: https://huggingface.co/Ambarella/RTMDet/blob/main/x7_rtmdet_nano_act16.bin
- Binario CV7: https://huggingface.co/Ambarella/RTMDet/blob/main/cv7_rtmdet_nano_act16.bin
- Binario CV72: https://huggingface.co/Ambarella/RTMDet/blob/main/cv72_rtmdet_nano_act16.bin
- Binario CV75: https://huggingface.co/Ambarella/RTMDet/blob/main/cv75_rtmdet_nano_act16.bin
