# Enntity/Upscale-2x-Sparkle

## Resumen
Upscale-2x-Sparkle es una red neuronal convolucional extremadamente pequena (256.688 pesos, aproximadamente 1 MB) desarrollada por Enntity para superresolucion 2x de imagenes de 512 x 512 a 1024 x 1024 en tiempo real, pensada para integrarse dentro de una videollamada en directo con avatares. El problema que resuelve es la ampliacion de rostros y detalles en flujos de video de baja resolucion con una latencia inferior al milisegundo por fotograma en hardware Blackwell, algo inviable con redes de superresolucion convencionales de mayor tamano.

El modelo es un destilado (imitation learning) de la red 2xNomosUni_compact_otf_medium de Philip Hofmann, que actua como profesor. Se distribuye como grafo ONNX de entrada y salida fijas, junto con un motor TensorRT precompilado en FP16 para los chips GB10 y N1X de DGX Spark y RTX Spark, y un fichero de pesos safetensors para el motor Glitter que usa la aplicacion SparkLive.

Su relevancia actual reside en el nicho de avatares en vivo y filtros de video en tiempo real: demuestra que una red de aproximadamente 1 MB puede aproximar a un profesor unas diez veces mas lento con un coste de inferencia de alrededor de 1 ms por imagen en GPU, lo que la hace candidata a pipelines de video interactivo ejecutados en el borde.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional muy pequena (ficha no detalla capas; descrita como "Folded(64, 6)" en la herramienta de Empaquetado de Glitter) |
| Parametros totales | 256.688 (aproximadamente 1 MB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada fija de 512 x 512 píxeles RGB) |
| Tipos de cuantizacion | FP16 (motor TensorRT precompilado); el grafo ONNX opera con entradas y salidas uint8 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 (atribucion obligatoria a Philip Hofmann, autor del profesor, y a Enntity) |
| Formato de pesos | ONNX (upscale_2x.onnx), TensorRT plan (upscale_2x_fp16.plan) y safetensors (upscale_2x.safetensors) |

## Arquitectura y entrenamiento
La red es una CNN de reescalado 2x con un diseno compacto (denominado "Folded(64, 6)" en la herramienta Empaquetado de Glitter, que tambien se emplea para entrenarla). Toma un tensor uint8 de forma [1, 512, 512, 3] en RGB y devuelve un tensor uint8 de forma [1, 1024, 1024, 3]. El grafo ONNX tiene resolucion de entrada y salida fijas.

El entrenamiento se realizo por imitacion: el modelo aprendio a reproducir la salida de la red 2xNomosUni_compact_otf_medium, aproximadamente diez veces mas lenta. Se entrenaron unos 22.000 pasos en 15 minutos en un ordenador de sobremesa de Apple, utilizando 142 imagenes generadas con FLUX.2-klein-4B (licencia Apache-2.0) que cubrian personas de distintas edades y origenes, personajes dibujados y pintados, animales, manos y detalles finos. El autor indica que no se usaron fotografias obtenidas mediante raspado web; no se documenta un proceso de RLHF ni DPO, al no tratarse de un modelo de lenguaje.

## Capacidades
- Superresolucion de imagenes 2x: de 512 x 512 a 1024 x 1024 en RGB, con entradas y salidas de 8 bits.
- Imitacion fiel del profesor 2xNomosUni_compact_otf_medium medido en dB (más alto implica mayor similitud con el profesor).
- Inferencia de muy baja latencia: alrededor de 1 ms por imagen en una RTX Spark N1X con TensorRT 10.13 en FP16 y por lotes de uno.
- Compatibilidad con ONNX Runtime (CPU o GPU) y con el motor Glitter (formato de pack sparkle.json) usado por SparkLive para avatares en directo.
- Encaje en aplicaciones interactivas de video: el propio autor la situa dentro de una videollamada en directo.
- Recomposicion de detalle en piel, pelo, tela, animales y estilo dibujado o anime.
- No ofrece generacion de texto, razonamiento, codigo, tool calling, agentes ni atencion a multiples imagenes: procesa una única imagen sin memoria entre instancias.

## Casos de uso
- Avatares en videollamadas en directo: SparkLive utiliza este modelo mediante Glitter para ampliar de 512 a 1024 píxeles cada fotograma del avatar; con alrededor de 1 ms por imagen en Blackwell, el coste de inferencia cabe holgadamente en un presupuesto de 30 a 60 fotogramas por segundo.
- Filtros de video para streaming en el borde: al ser una red de aproximadamente 1 MB y con motor TensorRT precompilado para GB10 y N1X, puede ejecutarse dentro de un dispositivo DGX Spark o RTX Spark sin competir por recursos con el pipeline de captura.
- Ampliacion de miniaturas y retratos generados: util para subir de 512 a 1024 imágenes sinteticas de personas, animales o personajes dibujados, mejorando su nitidez respecto a un interpolado bicubico.
- Preprocesado en pipelines de imagen generativa: una vez obtenida una imagen de un modelo tipo FLUX en baja resolucion, esta red la duplica de tamano antes de aplicarle otros modulos de posprocesado o visor.
- Visualizacion de video en baja latencia para telepresencia roboticos o asistentes: permite enviar y recibir la cara a 512 x 512 por motivos de ancho de banda y ampliarla localmente antes de mostrarla al usuario sin retraso apreciable.
- Prototipado rapido de filtros de camara en Python: el snippet ofrecido con onnxruntime y PIL permite ejecutar la red en pocas lineas y validar el efecto sobre rostros, tela y detalles finos antes de integrarla en una aplicacion completa.

## Benchmarks y rendimiento
El autor publica una comparacion de similitud con la salida del profesor (PSNR en dB, mayor es mas proximo al profesor) sobre 38 imagenes generadas que no participaron en el entrenamiento:

| Categoria | Imagenes | Bicubico | Este modelo |
|---|---|---|---|
| Personas | 18 | 28.7 | 32.2 |
| Loros | 7 | 28.6 | 33.0 |
| Gatos | 4 | 27.8 | 31.8 |
| Dibujo | 4 | 27.7 | 33.1 |
| Anime | 3 | 27.7 | 34.5 |
| Buho | 1 | 29.4 | 33.6 |
| Joyeria | 1 | 29.1 | 33.1 |

El propio autor advierte de que la tabla mide cuanto se parece el resultado al del profesor, no cuanto se parece a la realidad. En velocidad se reporta aproximadamente 1 ms por imagen en una NVIDIA RTX Spark N1X (Blackwell de 6144 nucleos) con TensorRT 10.13 en FP16 y una imagen a la vez; las cifras de 1.06 ms correspondian a un conjunto de pesos anterior y no se han medido de nuevo para estos pesos. No hay otras metricas publicadas (no se reportan LPIPS, SSIM ni comparativas contra otros modelos de superresolucion).

## Requisitos de hardware
- VRAM/hardware: el modelo pesa aproximadamente 1 MB, por lo que la huella en memoria es minima; no se publican cifras de VRAM ocupada.
- GPU de referencia: NVIDIA RTX Spark N1X (6144 nucleos Blackwell) y chips GB10/N1X de DGX Spark y RTX Spark para el plan FP16 precompilado con TensorRT 10.13.3.9.
- Cabe con holgura en cualquier GPU de consumo con soporte de ONNX Runtime o TensorRT, aunque el rendimiento de 1 ms solo esta documentado en Blackwell.
- Opciones de despliegue: ONNX Runtime (Python, tambien valido en CPU), TensorRT via trtexec para reconstruir el plan en otra GPU, y el motor Glitter (instalacion con "glitter install hf:Enntity/Upscale-2x-Sparkle").
- Latencia: aproximadamente 1 ms por imagen de 512 x 512 a 1024 x 1024 en RTX Spark N1X con FP16. No se documenta el throughput de la red este modelo.
- Para otro GPU o version de TensorRT debe reconstruirse: "trtexec --onnx=upscale_2x.onnx --saveEngine=upscale_2x_fp16.plan --fp16".

## Comparativa con modelos similares
| Aspecto | Upscale-2x-Sparkle | 2xNomosUni_compact_otf_medium (profesor) | Interpolado bicubico |
|---|---|---|---|
| Parametros | 256.688 (aproximadamente 1 MB) | no disponible | no aplica (sin parametros) |
| Entrada/salida | 512x512 a 1024x1024, fija | no disponible | arbitraria |
| Velocidad | aproximadamente 1 ms por imagen en RTX Spark N1X | aproximadamente 10 veces mas lento (segun el autor) | trivial |
| Similitud con el profesor | 31.8-34.5 dB segun categoria | referencia | 27.7-29.4 dB |
| Licencia | CC BY 4.0 | CC BY 4.0 | no aplica |
| Disponibilidad | ONNX, TensorRT plan y safetensors en Hugging Face | por confirmar con el autor | universal |

Otras alternativas del mismo nicho (por ejemplo redes de superresolucion genericas) no se han comparado en la informacion disponible.

## Limitaciones y advertencias
- Piel, pelaje y tejidos salen mas suaves que en el profesor.
- No repara rostros, dientes ni manos: solo agudiza lo que ya esta en la imagen, de modo que los artefactos de la entrada tambien se ven mas nítidos.
- Resolucion fija en el fichero ONNX: 512 x 512 de entrada y 1024 x 1024 de salida.
- Procesa una imagen cada vez, sin memoria entre imagenes consecutivas, por lo que no hay consistencia temporal garantizada en video.
- Las cifras publicadas miden fidelidad al profesor, no calidad objetiva ni realismo.
- Licencia CC BY 4.0 con obligacion de credito a Philip Hofmann (profesor) y a Enntity; no se indican restricciones adicionales para uso comercial.
- El plan TensorRT precompilado solo es valido para GB10/N1X con TensorRT 10.13.3.9; en otras GPU debe reconstruirse.
- Entrenada solo con imagenes generadas por FLUX.2-klein-4B, por lo que no hay datos publicados de comportamiento sobre fotografias reales de camara.
- En la ficha de Hugging Face no constan descargas ni "likes" (0 y 0) y el repositorio aparece con tamano de 0.0 GB, lo que sugiere que los ficheros pueden no estar disponibles en el momento de redactar estas notas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Enntity/Upscale-2x-Sparkle
- Motor Glitter: https://github.com/Enntity/glitter
- Aplicacion SparkLive: https://github.com/Enntity/sparklive
