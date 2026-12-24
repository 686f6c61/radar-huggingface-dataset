# jlampel/u2net-sky-litert

## Resumen

`jlampel/u2net-sky-litert` es una version cuantizada y empaquetada para movil del modelo de segmentacion de cielo U²-Net de xiongzhu666, convertida al formato LiteRT (`.tflite`) con pesos en fp16. El autor, jlampel, la publica como base para la funcion "Sky Detection" de Unprocess, un editor de fotos estilo pelicula para movil, de modo que la inferencia pueda ejecutarse en el propio telefono mediante la API `CompiledModel` de LiteRT.

El modelo toma una imagen RGB completa reescalada a 320x320 y devuelve una mascara de segmentacion binaria en float32 (valor 1 = cielo), con salida fusionada unica. Frente al original en ONNX, se han almacenado los pesos en fp16 y se han eliminado las seis salidas laterales, reduciendo el artefacto a 88 MB con una desviacion maxima de 0,004 sobre 20 fotos de prueba.

Su relevancia es practica: es un ejemplo de despliegue on-device de segmentacion semantica con aceleracion GPU en Android (aproximadamente 0,1 s por imagen en un Pixel 9a), con licencia MIT y sin dependencia de servidores, lo que lo hace apto para apps de edicion fotografica con requisitos de privacidad y latencia estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U²-Net (nested U-structure para salient object detection, Qin et al., 2020) |
| Parametros totales | no disponible (artefacto de 88.068.384 bytes en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 320x320) |
| Tipos de cuantizacion | pesos en fp16; entrada y salida en float32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | TFLite / LiteRT (`skyseg_gpu_fp16.tflite`) |

Detalles adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Entrada | float32 `[1, 3, 320, 320]`, RGB normalizado con media ImageNet `[0.485, 0.456, 0.406]` y desviacion `[0.229, 0.224, 0.225]` |
| Salida | float32 `[1, 1, 320, 320]`, rango 0-1 (1 = cielo) |
| SHA-256 | `3016649fbbaef67c8ee9ea8f013e41c266d997293593d7a98b726f612b25d692` |
| Libreria | LiteRT |
| Pipeline | image-segmentation |
| Modelo base | JianyuanWang/skyseg (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura U²-Net descrita por Qin et al. en "U²-Net: Going Deeper with Nested U-Structure for Salient Object Detection" (Pattern Recognition, 2020): una red encoder-decoder con bloques residuales anidados (RSU) que captura contexto multi-escala sin necesidad de un backbone preentrenado en ImageNet. En esta version se conserva unicamente la salida fusionada, descartando las seis salidas laterales del diseno original, lo que reduce el coste de postprocesado en dispositivo.

Los pesos provienen del modelo de segmentacion de cielo entrenado por xiongzhu666 (repositorio `Sky-Segmentation-and-Post-processing`) y fueron convertidos desde el archivo ONNX publicado en `JianyuanWang/skyseg`. No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de aumento o refinamiento adicionales. La conversion a fp16 mantiene la precision practicamente intacta: la diferencia maxima frente al ONNX original es de 0,004 sobre una muestra de 20 fotografias.

## Capacidades

- Segmentacion binaria de cielo en fotografias RGB, con mascara de probabilidad por pixel (0-1).
- Inferencia on-device en Android mediante LiteRT `CompiledModel`, con ejecucion en GPU o CPU.
- Entrada de resolucion fija 320x320 con reescalado de la imagen completa a cuadrado (sin recortes).
- Salida fusionada unica, sin las seis salidas laterales del U²-Net original.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues: es un modelo exclusivamente de vision.
- No dispone de modo "thinking" ni de procesamiento de audio.

## Casos de uso

- Edicion fotografica movil: reemplazo o ajuste selectivo del cielo (exposicion, saturacion, sustitucion por otro cielo) en apps como Unprocess, usando la mascara de 320x320 reescalada a la resolucion original.
- Borrado o sustitucion de cielo con inpainting: la mascara sirve de guia para pipelines de relleno generativo o de composicion por capas en aplicaciones de retoque.
- Segmentacion previa en tareas de vision en servidor: como primer paso rapido para separar cielo de escena en clasificacion de paisajes, estimacion de iluminacion o analisis meteorologico visual.
- Aplicaciones de realidad aumentada en Android: superposicion de elementos graficos en la zona de cielo (efectos, textos, cielos sinteticos) con latencia de ~0,1 s en GPU.
- Procesado por lotes de archivos fotograficos: generacion de mascaras de cielo para organizacion automatica de bibliotecas (p. ej. detectar fotos con horizonte visible o con cielo despejado) en un pipeline offline.
- Prototipado de efectos de color selectivos: aplicar gradientes o curvas distintas al cielo y al resto de la imagen en herramientas de revelado RAW o filtros de estilo pelicula.
- Base para modelos derivados: al estar en MIT y en formato TFLite, puede integrarse en SDK moviles propios o usarse como referencia para destilar variantes mas ligeras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos aportados por el autor son de rendimiento en dispositivo y de fidelidad frente al modelo original:

| Metrica | Valor |
|---|---|
| Latencia en Pixel 9a (GPU) | ~0,1 s tras la carga |
| Latencia en Pixel 9a (CPU) | ~0,9 s tras la carga |
| Diferencia maxima frente al ONNX base (20 fotos) | 0,004 |
| Tamano del archivo | 88.068.384 bytes (88 MB) |

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 88 MB en fp16, por lo que la huella de memoria en dispositivo es del orden de decenas a unos pocos cientos de MB segun el runtime y el backend (no se publica un valor exacto).
- GPU recomendadas: no se especifican; el modelo esta pensado para GPU integrada de movil (probado en Pixel 9a). En escritorio puede ejecutarse con cualquier GPU compatible con LiteRT, aunque no es el escenario objetivo.
- Cabida en GPU de consumo: si, el modelo cabe holgadamente en cualquier GPU consumer; incluso puede ejecutarse solo en CPU en movil con ~0,9 s por imagen.
- Opciones de despliegue: LiteRT / TFLite (`CompiledModel` en Android), con backend GPU o CPU. No hay versiones GGUF ni soporte documentado para vLLM, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: ~0,1 s por imagen en GPU de Pixel 9a y ~0,9 s en CPU; no se publican cifras de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Formato / despliegue | Estado |
|---|---|---|---|---|---|---|
| jlampel/u2net-sky-litert | U²-Net, fp16 | 320x320 RGB | Mascara fusionada 320x320 | MIT | TFLite / LiteRT (movil y escritorio) | Disponible |
| JianyuanWang/skyseg | U²-Net, ONNX | 320x320 RGB | Mascara (segun base) | no disponible en la informacion | ONNX | Modelo base |
| xiongzhu666 Sky-Segmentation-and-Post-processing | U²-Net, entrenamiento de cielo | 320x320 RGB | Mascara + salidas laterales | MIT (segun creditos del autor) | Codigo y pesos originales | Disponible en GitHub |

Los tres modelos comparten arquitectura y pesos de origen. Las diferencias relevantes son el formato (TFLite frente a ONNX), la precision (fp16 frente a fp32) y el recorte de salidas laterales. No se dispone de benchmarks comparativos publicados que permitan ordenarlos por calidad de segmentacion.

## Limitaciones y advertencias

- Segmentacion binaria de una unica clase (cielo): no distingue tipos de cielo ni separa nubes; tampoco cubre otras clases como agua, montanas o suelo.
- Precision limitada por la entrada fija de 320x320: los bordes de la mascara pueden ser poco finos en imagenes de alta resolucion y requeriran refinar o reescalar con cuidado.
- Riesgo de fallos en escenas atipicas: cielos nocturnos, atardeceres saturados, reflejos de cielo en agua o interiores con ventanas pueden producir falsos positivos; no hay datos cuantitativos de error publicados.
- Desviacion frente al modelo original de hasta 0,004 en probabilidad por pixel, por el paso a fp16 y la eliminacion de las salidas laterales.
- No hay informacion sobre sesgos del dataset de entrenamiento (composicion, geografia, condiciones climaticas) ni sobre su distribucion.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con la obligacion de mantener el aviso de copyright y la licencia. Conviene verificar las condiciones del modelo base y del repositorio de xiongzhu666 antes de publicar productos derivados.
- Modelo de vision sin capacidades de texto: no debe usarse como componente de tareas linguisticas ni de clasificacion semantica general.
- En produccion movil, la latencia depende del backend GPU del dispositivo y del coste de carga inicial del modelo; la primera inferencia suele ser mas lenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jlampel/u2net-sky-litert
- Modelo base: https://huggingface.co/JianyuanWang/skyseg
- Codigo y pesos originales: https://github.com/xiongzhu666/Sky-Segmentation-and-Post-processing
- Paper de U²-Net (Qin et al., Pattern Recognition 2020), referencia bibliografica citada en la model card; no se incluye URL en la informacion disponible.
- Sistema LiteRT: no se incluye URL directa en la informacion disponible.
