# mrx-31415/stash-models

## Resumen

`mrx-31415/stash-models` no es un modelo de lenguaje, sino un repositorio de artefactos ONNX que dan soporte a dos plugins de la aplicacion de gestion de bibliotecas multimedia Stash: Stash Curator y Auto Seek (con su plugin Auto Cover). El repositorio agrupa tres modelos de vision por computador (un extractor de caracteristicas visuales basado en Perception Encoder, un "picker" de portadas basado en CLIP ViT-B/16 y un segmentador de personas basado en DeepLabV3) junto con buildes de ONNX Runtime que los plugins comparten y descargan en el primer uso.

El activo mas relevante es `curator-visual-pecore-t-224-v1.onnx`, derivado de `facebook/PE-Core-T16-384` (torre de imagen, pesos sin modificar) y exportado a 224 px para calcular un vector de 512 dimensiones por escena a partir de 12 fotogramas de su scrubber sprite, lo que permite detectar escenas visualmente parecidas. El repositorio es relevante como ejemplo de distribucion de modelos de vision ligeros (27 MB el extractor, 217 MB el picker, 22 MB el segmentador) encapsulados en grafos ONNX autocontenidos con SHA-256 fijado por commit, pensados para ejecucion local en el escritorio del usuario final.

El proyecto esta en fase temprana (0 descargas, 0 likes en el momento de la consulta) y su licencia es heterogenea, archivo por archivo, lo que obliga a revisar cada componente antes de reutilizarlo en un producto propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torres de imagen de tipo ViT (Perception Encoder PE-Core-T16-384 para el extractor visual; CLIP ViT-B/16 LAION-2B con dos colas para el picker; DeepLabV3-MobileNetV3-Large para segmentacion de personas) |
| Parametros totales | No disponible de forma agregada; el extractor visual exportado ocupa 27.065.251 bytes en float32, el picker 217.138.116 bytes con pesos fp16 y el segmentador 22.130.725 bytes con pesos fp16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de vision; el extractor admite cualquier N, h y w de entrada en el grafo exportado) |
| Tipos de cuantizacion | El extractor visual en float32 (opset 17); el picker y el segmentador con pesos fp16 calculados en float32; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles (modelos de imagen; no procesan texto en los grafos documentados) |
| Licencia | Heterogenea por archivo: Apache-2.0 (extractor PE-Core), MIT (picker basado en OpenCLIP), BSD 3-Clause (segmentador basado en torchvision), etiqueta global `other` con nombre `per-file` |
| Formato de pesos | ONNX (opset 17 para el extractor; ONNX Runtime 1.17 o superior) |

## Arquitectura y entrenamiento

El repositorio se organiza por plugin (`curator/`, `auto-cover/` y `runtime/`), y cada plugin descarga sus archivos fijados a un commit concreto y verificados contra un SHA-256 fijo. El extractor visual de Curator es la torre de imagen de `facebook/PE-Core-T16-384` sin cambios de pesos, obtenida via `timm/PE-Core-T-16-384` y exportada con open_clip 4.2.1 y PyTorch. El grafo ONNX integra el preprocesado y el pooling: redimensiona cada fotograma a 224 x 224 con interpolacion bilineal, lo escala a [-1, 1], lo embebe, normaliza L2, promedia los embeddings de los N fotogramas y vuelve a normalizar; el resultado es un vector float32 de 512 dimensiones y la similitud entre dos escenas se mide con producto escalar. El autor indica que la exportacion coincide con el modelo PyTorch original a una coseno de 1,0000 en fotogramas reales y que bajar de 384 a 224 px no empeora la concordancia con juicios humanos de "se parece" en fotogramas de 160 px de ancho, con un coste de tiempo de aproximadamente una cuarta parte.

El picker de Auto Cover parte de CLIP ViT-B/16 (LAION-2B) y se ajusto sobre fotogramas de una biblioteca privada que no se distribuye. Su encoder es compartido hasta el bloque 8 y luego se bifurca: una cola (las ultimas tres capas originales) alimenta cinco scorers de portada entrenados con semillas distintas, y una copia de esas capas ajustada como scorer de rostro alimenta la salida `face`. La salida `pref` se obtiene mediante un re-ranking logistico sobre el embedding de la cola de portadas, ajustado con fotogramas etiquetados por una persona como buenas o malas portadas. El segmentador de personas son los pesos sin cambios de DeepLabV3-MobileNetV3-Large (torchvision, entrenado con etiquetas COCO/VOC). El grader es una pipeline fija de color sin red neuronal (niveles y balance de blancos), si bien su descripcion se corta en la model card.

## Capacidades

- Generacion de caracteristicas visuales por escena: vector float32 de 512 dimensiones a partir de un lote arbitrario de fotogramas uint8 RGB (`[N, h, w, 3]`), con preprocesado, pooling y normalizacion L2 dentro del grafo.
- Estimacion de similitud visual entre escenas mediante producto escalar de los vectores normalizados.
- Seleccion de portada de escena: cinco scorers de portada, estadisticas de pixel (58 valores por fotograma) para el grading, rango de valores para descartar fotogramas negros o fundidos, puntuacion de calidad de rostro y una puntuacion de preferencia.
- Segmentacion de personas por pixel y deteccion de nitidez (varianza laplaciana sobre la region de persona dilata) para sustituir el fotograma elegido por otro cercano en 1,5 s mas nitido.
- Extraccion de una miniatura en gris de 64 x 36 en cero media y longitud unitaria.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni generacion de texto, ni capacidades multilingues: son modelos de vision puros.

## Casos de uso

- Indexado y deduplicacion visual de bibliotecas de video: usar el extractor PE-Core exportado para calcular un vector de 512 dimensiones por escena a partir de 12 fotogramas y agrupar escenas parecidas mediante producto escalar, tal como hace la similitud visual opcional de Stash Curator.
- Seleccion automatica de portadas: ejecutar el picker para puntuar cada fotograma de una escena y colocar como portada el de mayor puntuacion, combinando los cinco scorers estandarizados entre fotogramas.
- Control de calidad de portadas existentes: reutilizar `pref` y `face` para reordenar o marcar portadas con mal encuadre, ausencia de rostro o baja nitidez antes de publicarlas.
- Deteccion de personas en fotogramas: emplear DeepLabV3-MobileNetV3-Large para obtener una mascara de persona por pixel y evitar portadas donde la persona quede cortada por el borde.
- Grading determinista de fotogramas: aplicar la pipeline fija de niveles y balance de blancos a la portada seleccionada para homogeneizar el aspecto de las miniaturas de una biblioteca.
- Integracion en escritorio sin nube: los grafos ONNX son autocontenidos (entrada uint8, salida vectorial o mapas) y pesan entre 22 MB y 217 MB, por lo que un cliente de escritorio puede ejecutarlos en CPU con ONNX Runtime 1.17 o superior sin enviar fotogramas a servidores externos.
- Prototipado de similitud de imagen en pipelines de vision: el grafo de 27 MB con preprocesado y pooling incluidos simplifica el despliegue de un embedding de imagen rapido a 224 px frente a instalar PyTorch y open_clip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de validacion publicado es cualitativo e interno: la exportacion ONNX del extractor coincide con el modelo PyTorch benigno a una similitud coseno de 1,0000 en fotogramas reales, y la resolucion de 224 px, frente a la nativa de 384 px, concuerda igual de bien con juicios humanos de "se parece" en fotogramas de sprite de 160 px de ancho, con un tiempo de ejecucion de aproximadamente una cuarta parte.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia por tamano, el grafo de 27 MB en float32 cabe en cualquier GPU integrada o dedicada, y el picker de 217 MB con pesos fp16 cabe comodamente en GPUs con 2-4 GB de VRAM.
- El repositorio completo ocupa 1,5 GB, lo que incluye ademas los buildes de ONNX Runtime compartidos en `runtime/`; el espacio en disco, no la VRAM, es el requisito dominante.
- GPU recomendadas: no disponible en la documentacion. Por sus tamaños, los tres modelos son aptos para ejecucion en CPU y para GPU consumer de gama baja (GTX 1650, RTX 3050 o superiores); no se documentan pruebas con A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, con amplio margen en el caso del extractor y del segmentador; el picker (217 MB, ~57 M parametros estimados por la arquitectura CLIP ViT-B/16) tambien cabe en tarjetas de 4 GB o menos.
- Opciones de despliegue: ONNX Runtime 1.17 o superior (requisito explicito para el extractor, explicita para el picker en la model card), y los plugins Stash referenciados (Stash Curator, Auto Seek con Auto Cover). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision ONNX.
- Latencia y throughput: no se publican cifras absolutas. El autor afirma que ejecutar a 224 px toma aproximadamente un cuarto del tiempo que a 384 px en fotogramas de scrubber sprite de 160 px.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| mrx-31415/stash-models (extractor PE-Core T-16 384 exportado) | ViT de imagen, ONNX | Cualquier N, h, w; salida 512 d | Apache-2.0 por archivo | Hugging Face, repo de 1,5 GB |
| facebook/PE-Core-T16-384 | ViT de imagen, PyTorch | Entrada nativa 384 px | Apache-2.0 (segun el repo de base) | Hugging Face |
| timm/PE-Core-T-16-384 | ViT de imagen, PyTorch (timm) | Entrada nativa 384 px | Apache-2.0 (segun el repo de base) | Hugging Face |
| mrx-31415/stash-models (picker CLIP ViT-B/16 ajustado) | ViT de imagen con dos colas, ONNX fp16 | 448 x 448 RGB + posicion | MIT por archivo | Hugging Face |
| LAION CLIP ViT-B/16 (LAION-2B) | ViT de imagen, PyTorch | 224 x 224 estandar | MIT (OpenCLIP) | Repos de OpenCLIP / LAION |
| torchvision DeepLabV3-MobileNetV3-Large | CNN de segmentacion | H x W arbitrario | BSD 3-Clause | PyTorch / torchvision |

El repositorio no publica datos comparativos de rendimiento frente a estos modelos base; los repositorios base (`facebook/PE-Core-T16-384`, `timm/PE-Core-T-16-384`) y las arquitecturas de origen son las referencias naturales para comparar.

## Limitaciones y advertencias

- Licencia heterogenea: la etiqueta global es `other` con nombre `per-file`; cada archivo tiene una licencia distinta (Apache-2.0, MIT, BSD 3-Clause) y es obligatorio revisar el archivo concreto antes de cualquier uso comercial.
- El picker (`auto-cover-v3.onnx`) se ajusto sobre fotogramas de una biblioteca privada que no se distribuye, lo que limita la reproducibilidad y puede introducir sesgos ligados a ese material.
- El repositorio esta orientado a contenido para adultos gestionado con Stash; los modelos heredan los sesgos de sus datasets base (CLIP LAION-2B, COCO/VOC) y del ajuste descrito.
- No hay evaluacion publica cuantitativa: 0 descargas y 0 likes en la fecha de actualizacion, sin benchmarks independientes.
- Los modelos son de vision exclusivamente: no hay procesamiento de lenguaje, por lo que no sirven para tareas de texto, razonamiento ni dialogos.
- El extractor visual trabaja a 224 px en lugar de los 384 px nativos de PE-Core-T16-384; para imagenes con detalle fino puede perder informacion frente al modelo original.
- El grading de Auto Cover solo se documenta parcialmente en la model card (se corta tras "levels, white balance que"); no hay descripcion completa del comportamiento de ese componente.
- La documentacion no indica licencia ni permisos de forma agregada para el directorio `runtime/` (buildes de ONNX Runtime); hay que verificar la licencia de ONNX Runtime y de cada binario.
- No se documentan requisitos de atribucion, avisos legales ni clausulas de redistribucion mas alla de los enlaces `LICENSE-PE-Core`, `LICENSE-OpenCLIP`, `LICENSE` y `LICENSE-torchvision`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mrx-31415/stash-models
- Modelo base: https://huggingface.co/facebook/PE-Core-T16-384
- Modelo base (timm): https://huggingface.co/timm/PE-Core-T-16-384
- Stash: https://github.com/stashapp/stash
- Plugin Stash Curator: https://github.com/mrx-31415/stash-curator
- Plugin Auto Seek: https://github.com/mrx-31415/stash-auto-seek
- Seccion de licencias (README): https://huggingface.co/mrx-31415/stash-models/blob/main/README.md#licences
- DeepLabV3 de torchvision: https://pytorch.org/vision/stable/models/deeplabv3.html
