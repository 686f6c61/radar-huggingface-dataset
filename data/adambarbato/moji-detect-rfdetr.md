# adambarbato/moji-detect-rfdetr

## Resumen

Moji Detect - RF-DETR es un detector de regiones de texto para manga y comic, desarrollado por adambarbato como componente del traductor de manga Yatta. Se basa en RF-DETR Large, un detector de objetos de la familia DETR que emplea un backbone DINOv2, y clasifica cada region de texto en cinco categorias: `bubble`, `box`, `diegetic`, `free` y `sfx`. La prediccion se realiza en un unico paso hacia delante sobre la pagina completa, tanto en blanco y negro como a color.

El modelo se distribuye como un unico fichero ONNX (opset 17, 115,9 MB, entrada RGB de 704x704) acompanado de un `config.json` con metadatos de arquitectura, parametros de preprocesado, mapa de clases y presets de umbrales. El checkpoint PyTorch EMA sin optimizador tambien esta incluido en el repositorio. Su relevancia practica radica en que la deteccion de texto es el primer eslabon de cualquier pipeline de traduccion automatica de manga u OCR, y este modelo ofrece una variante Apache-2.0 apta para uso comercial, a diferencia de la variante mas precisa basada en Deformable DETR v2, distribuida bajo licencia no comercial.

La model card advierte explicitamente que el entrenamiento priorizo la localizacion de regiones sobre la clasificacion fina, por lo que recomienda emparejar este detector con un clasificador mayor (por ejemplo, un LLM) cuando se necesite una categoria precisa. No se publican datos de idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector tipo DETR) con backbone DINOv2; variante RF-DETR Large |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada RGB 704x704) |
| Tipos de cuantizacion | no disponible (exportacion ONNX en FP32; el autor no documenta cuantizacion) |
| Idiomas soportados | no disponible (detector de regiones de texto, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17) y PyTorch `.pth` (EMA, `weights_only=True` seguro) |

| Parametro adicional | Valor |
|---|---|
| Clases detectadas | `bubble` (0), `box` (1), `diegetic` (2), `free` (3), `sfx` (4) |
| Salida | 300 consultas con cajas normalizadas `cxcywh` y logits por clase (6 columnas) |
| Tamano del repo | 0,3 GB |
| Fichero ONNX | `model.onnx`, 115,9 MB |
| Presets de postprocesado | `recommended` (umbral 0,25 por clase; NMS IoU 0,60) y `high_precision` (0,28/0,25/0,38/0,35/0,32; NMS IoU 0,70) |
| Verificacion de integridad | `SHA256SUMS` incluido en el repositorio |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RF-DETR, un detector de objetos de la familia DETR (prediccion directa de conjuntos de cajas mediante consultas aprendidas, sin generacion de propuestas ni anclas) con un backbone DINOv2 preentrenado. La variante empleada es RF-DETR Large. La entrada se reduce a RGB de 704x704 con remuestreo bilineal y normalizacion con media y desviacion tipica definidas en `config.json`. El head emite hasta 300 detecciones con cajas en formato `cxcywh` normalizado y logits sigmoidales por clase, que se postprocesan con umbrales por clase y NMS segun el preset seleccionado.

No se documentan en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se aplico RLHF o ajuste por preferencias (no aplica a un detector de objetos). La unica informacion sobre datos de entrenamiento es que se uso para entrenar Yatta y que cubre paginas de manga monocromo y a color; las imagenes de ejemplo proceden de obras de pixiv. Tampoco se detalla si hubo data augmentation, tecnicas de destilacion o ajustes especificos de la funcion de perdida.

## Capacidades

- Deteccion de regiones de texto en paginas de manga y comic en un unico paso hacia delante, tanto en blanco y negro como a color.
- Clasificacion en cinco categorias: bocadillos de dialogo/pensamiento/narracion con cola (`bubble`), cajas rectangulares de narracion y rotulos (`box`), texto diegetico como carteles, pantallas etiquetas o portadas (`diegetic`), dialogo sin borde o texto flotante (`free`) y onomatopeyas o efectos sonoros estilizados (`sfx`).
- Salida en coordenadas normalizadas y escalado a la resolucion original de la pagina, con umbrales por clase configurables y NMS.
- Ejecucion mediante ONNX Runtime con proveedores CUDA y CPU.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de vision puro.
- No dispone de soporte multilingue en el sentido de generacion de texto; la deteccion es independiente del idioma del texto detectado.

## Casos de uso

- Pipeline de traduccion automatica de manga: este detector localiza las regiones de texto como primer eslabon; a continuacion se recortan las cajas y se envian a OCR y traduccion. Su baja latencia al ser un unico paso y su licencia Apache-2.0 permiten integrarlo en un producto comercial como Yatta.
- Preprocesado para OCR de comics: al separar bocadillos de onomatopeyas (`sfx`) y texto diegetico (`diegetic`), se puede evitar que el OCR intente transcribir onomatopeyas estilizadas que degradarian la calidad de la traduccion.
- Remaquetado y limpieza de paginas: las cajas detectadas de `bubble` y `box` sirven para delimitar las zonas donde aplicar tecnicas de inpaint que eliminen el texto original antes de insertar la traduccion.
- Emparejamiento con el modelo `adambarbato/fukidashi-mask`: a partir de las cajas `bubble`, se obtienen mascaras de precision de pixel de los bocadillos y sus colas, utiles para la composicion final de la pagina traducida.
- Indexacion y analisis de corpus de manga: deteccion de regiones de texto para estadisticas de densidad textual, extraccion de texto diegetico (portadas, carteles) o localizacion de onomatopeyas en estudios de estilo.
- Sistema de lectura asistida para personas con discapacidad visual: deteccion de regiones de texto que luego se recortan y se pasan por un TTS o un lector de pantalla, priorizando bocadillos y cajas de narracion.
- Automatizacion editorial: revision rapida de paginas para localizar texto flotante (`free`) o cajas de narracion que hayan quedado fuera de la composicion, con alertas en un sistema de control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero ONNX ocupa 115,9 MB en FP32, por lo que la inferencia se puede ejecutar en CPU con ONNX Runtime (sin necesidad de GPU) y en cualquier GPU consumer con CUDA.
- GPU recomendadas: no disponibles datos de recomendacion por parte del autor; por tamano del modelo y resolucion de entrada (704x704), cabe en cualquier GPU NVIDIA con soporte CUDA, incluidas RTX 3050 o superiores. En CPU, ONNX Runtime es viable aunque con mayor latencia.
- Opciones de despliegue: ONNX Runtime (`onnxruntime-gpu` o `onnxruntime` para CPU), segun el quickstart de la model card. No se documentan integraciones con vLLM, llama.cpp u Ollama (no aplica a un modelo de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Licencia | Pros | Contras |
|---|---|---|---|---|
| moji-detect-rfdetr (este) | RF-DETR Large + DINOv2 | Apache-2.0 | Licencia comercial; un unico fichero ONNX; 5 clases de texto de manga | Clasificacion de categorias secundaria; sin benchmarks publicados |
| adambarbato/moji-detect-deimv2 | Deformable DETR v2 (según la model card) | No comercial | Mayor precision segun el autor | Restricciones para uso comercial; no apropiado para producto |
| adambarbato/fukidashi-mask | Modelo de segmentacion de bocadillos | MIT | Mascaras de pixel y colas; complementario al detector | No detecta regiones de texto genericas; requiere cajas de entrada |

No se dispone de datos comparativos de rendimiento numerico entre estas variantes en la informacion proporcionada. Como alternativas genericas de deteccion de texto en imagenes no se identifican modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- La model card indica que el entrenamiento priorizo la localizacion sobre la clasificacion: las categorias (`bubble`, `box`, `diegetic`, `free`, `sfx`) pueden ser imprecisas y se recomienda validar con un clasificador mayor como un LLM si importa la categoria exacta.
- No hay resultados de benchmarks publicados, por lo que no es posible comparar su precision objetivamente frente a alternativas.
- No se documentan sesgos conocidos, pero al ser un detector entrenado con paginas de manga y comic (incluidas obras de pixiv) puede tener sesgos hacia estilos graficos concretos y menor rendimiento en otros formatos de texto en imagen, como documentos o fotografias.
- Riesgo de alucinacion: como detector de objetos, puede producir falsos positivos en paginas con texturas o tramas densas; el preset `high_precision` reduce este riesgo a costa de menor exhaustividad.
- La licencia Apache-2.0 es apta para uso comercial y permite modificacion y redistribucion, siempre con las obligaciones de atribucion y aviso de licencia.
- No se indica el idioma de los textos detectados (el modelo detecta regiones, no reconoce el contenido), por lo que no se puede asumir soporte especifico de idiomas de escritura no latinos o verticales mas alla de lo que el autor haya entrenado.
- El上线 del modelo en el repositorio es reciente (25 de diciembre de 2026) con 0 descargas y 0 likes, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/adambarbato/moji-detect-rfdetr
- Variante no comercial (Deformable DETR v2): https://huggingface.co/adambarbato/moji-detect-deimv2
- Segmentador de bocadillos complementario: https://huggingface.co/adambarbato/fukidashi-mask
