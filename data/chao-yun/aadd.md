# Chao-Yun/AADD

## Resumen

AADD (Axis-Aligned Document Dewarping) es un modelo de vision por computador especializado en la rectificacion (dewarping) de documentos fotografiados con deformaciones geometricas, como curvaturas de pagina, perspectiva o pliegues. Lo desarrolla Chao-Yun Wang (con I-Chao Shen, Takeo Igarashi y Caigui Jiang) y se presento como ponencia oral en AAAI 2026. No es un modelo de lenguaje: es una red convolucional que predice una rejilla de deformacion inversa para recuperar la imagen plana del documento.

El modelo parte del backbone `UVDocnet` (8.003.463 parametros, `num_filter=32`, `kernel_size=5`), recibe entradas RGB de `(488, 712)` y predice una rejilla de deswarping hacia atras de forma `(2, 45, 31)`. Su aportacion principal es la Axis-Aligned Loss (L_AL), una funcion de perdida que impone alineacion axial a la rejilla predicha, combinada con Anchor Points (AP) para mejorar la precision geometrica.

Es relevante ahora porque el dewarping preciso es un paso critico en pipelines de digitalizacion y OCR: una rectificacion incorrecta degrada la calidad del reconocimiento de texto. El modelo se distribuye con pesos en `.pkl` y `.onnx` bajo licencia MIT, junto con artefactos de evaluacion sobre DocUNet, DIR300, UVDoc y DocReal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (backbone `UVDocnet`, `num_filter=32`, `kernel_size=5`) |
| Parametros totales | 8.003.463 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada RGB fija de 488x712) |
| Tipos de cuantizacion | no disponible (export ONNX estandar, Opset 17) |
| Idiomas soportados | no disponible (procesa imagenes, no texto) |
| Licencia | MIT |
| Formato de pesos | `.pkl` (PyTorch) y `.onnx` |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional basada en el backbone `UVDocnet`, inicializada con los pesos oficiales de UVDoc (`uvdoc_pretrained.pkl`). El modelo toma imagenes RGB de resolucion fija `(488, 712)` y produce una rejilla de deswarping hacia atras de dimensiones `(2, 45, 31)`, que se usa para muestrear la imagen rectificada. El repositorio incluye tres checkpoints PyTorch: el modelo completo con Axis-Aligned Loss (`aadd_full.pkl`), una ablacion sin dicha perdida (`aadd_wo_al.pkl`) y los pesos de inicializacion UVDoc (`uvdoc_pretrained.pkl`).

La innovacion tecnica central es la Axis-Aligned Loss (L_AL), que penaliza la desalineacion axial de la rejilla predicha, combinada con Anchor Points (AP) que actuan como restricciones geometricas con margenes especificos por dataset (DocUNet `[0.06]`, DIR300/DocReal `[0.01, 0.03]`, UVDoc `[0.03]`). El repositorio documenta la correspondencia entre configuraciones de ablacion y checkpoints. No se detalla en la informacion disponible el volumen de tokens ni la composicion exacta del dataset de entrenamiento, aunque la evaluacion se realiza sobre DocUNet (130 PNG), UVDoc (50 PNG), DIR300 y DocReal.

## Capacidades

- Rectificacion de documentos deformados: predice una rejilla de deswarping inversa para recuperar la imagen plana a partir de una fotografia con curvatura o perspectiva.
- Salida de rejilla geometrica estructurada `(2, 45, 31)` apta para muestreo bilineal posterior.
- Inferencia en dos formatos: PyTorch (`.pkl`) y ONNX (`.onnx`, Opset 17) con diferencia maxima verificada de `2.98e-7` respecto al modelo PyTorch.
- Integracion en pipelines de OCR como paso de preprocesado geometrico.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (es un modelo de vision puro).
- No tiene capacidades multilingues ni de generacion de texto.

## Casos de uso

- Digitalizacion masiva de documentos: el modelo rectifica fotografias de paginas curvadas antes de pasarlas a OCR, mejorando la tasa de reconocimiento en escaneos moviles.
- Preprocesado en pipelines de OCR movil: se aplica sobre la captura del usuario para enderezar la pagina antes del reconocimiento, reduciendo errores por perspectiva.
- Procesamiento de libros y archivos historicos: corrige la curvatura tipica de la encuadernacion en fotografias de libros abiertos.
- Digitalizacion de facturas y tickets: rectifica capturas tomadas con camara de movil para normalizar la geometria antes de la extraccion de datos.
- Extraccion de datos en entornos de produccion: el export ONNX permite desplegar el modelo en runtimes ligeros (ONNX Runtime) dentro de servicios de document AI.
- Investigacion en vision por computador: los checkpoints de ablacion (`aadd_full` frente a `aadd_wo_al`) y los resultados por imagen permiten reproducir y comparar el efecto de la Axis-Aligned Loss.
- Integracion en escaneres de software: como modulo de correccion geometrica en aplicaciones de captura documental.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. El repositorio remite al directorio `results/` (con metricas por imagen y logs de OCR sobre DocUNet, DIR300, UVDoc y DocReal) y a un espejo en Baidu Cloud, pero los valores concretos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB, dado el tamano del modelo (8 M de parametros, pesos de ~32 MB).
- GPU recomendadas: cualquier GPU moderna; el modelo cabe holgadamente en tarjetas consumer (RTX 3060, RTX 4090, etc.) e incluso puede ejecutarse en CPU.
- Cabe en GPU consumer: si, sin restricciones practicas.
- Opciones de despliegue: PyTorch nativo (`.pkl`) y ONNX Runtime (`.onnx`, Opset 17).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AADD | 8.003.463 | RGB 488x712 | `.pkl`, `.onnx` | MIT | Hugging Face |
| UVDoc (backbone base) | no disponible | no disponible | no disponible | no disponible | pesos de inicializacion incluidos en el repo |
| DocTr / DocUNet (referencias de la literatura) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos comparativos de rendimiento entre AADD y alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto ni mantiene conversaciones; no debe evaluarse como un LLM.
- Entrada de resolucion fija `(488, 712)`: las imagenes deben redimensionarse a ese tamano, lo que puede perder detalle en documentos de alta resolucion.
- No se documentan sesgos especificos, pero al entrenarse sobre datasets de documentos (DocUNet, DIR300, UVDoc, DocReal) puede generalizar peor en dominios visuales distintos.
- Riesgo de rectificacion incorrecta en deformaciones severas o fuera de distribucion, lo que degradaria el OCR posterior.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los datasets de evaluacion referenciados.
- Los resultados de benchmark no estan incluidos en la informacion disponible; la validacion en produccion requiere ejecutar la evaluacion sobre el directorio `results/`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de adopcion muy incipiente.

## Enlaces

- Hugging Face: https://huggingface.co/Chao-Yun/AADD
- Paper oficial (AAAI 2026 OJS): https://ojs.aaai.org/index.php/AAAI/article/view/37933 (DOI: `10.1609/aaai.v40i12.37933`)
- Preprint y suplemento (arXiv): https://arxiv.org/abs/2507.15000
- Demo interactiva y pagina del proyecto: https://chao-yun-aadd.static.hf.space/
- Space Card: https://huggingface.co/spaces/Chao-Yun/AADD
- Repositorio GitHub: https://github.com/chaoyunwang/AADD
- Espejo de resultados de benchmark (Baidu Cloud): https://pan.baidu.com/s/1tNYoC3yeM8dRJvEQzGTPWQ?pwd=j68u (`pwd=j68u`)
