# lnminh1411/BetterRecall-models

## Resumen

BetterRecall-models es un repositorio de pesos convertidos que agrupa todos los grafos de inferencia que necesita BetterRecall, una alternativa local a Windows Recall publicada en GitHub por lnminh1411. No es un unico modelo, sino una coleccion de ocho carpetas con modelos heterogeneos (embeddings multimodales, OCR, clasificacion de tokens, deteccion NSFW, VAD y reconocimiento de voz) empaquetados con un `manifest.json` que documenta ficheros, tamanos, SHA-256, fuente y revision upstream, nombres de tensores y preprocesado.

El objetivo practico es ejecutar busqueda semantica y extraccion de informacion sobre capturas y audio del usuario de forma totalmente local, sin depender de servicios en la nube. Para ello los modelos se convierten a OpenVINO IR y ONNX, con cuantizacion INT8 en el caso de los embedders, y se validan frente al modelo original exigiendo una similitud coseno de al menos 0,999.

Es relevante ahora porque demuestra un patron de despliegue hibrido en Windows: un unico repositorio de aproximadamente 8,8 GB (unos 6,55 GB sumando las carpetas) que cubre CPU, GPU y NPU mediante OpenVINO y DirectML, algo que permite replicar la funcionalidad de Recall sin salida de datos a terceros. Cada carpeta conserva la licencia de su modelo upstream, con una mezcla de Apache-2.0, MIT y AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea: embedders de imagen y texto (EmbeddingGemma 2 y SigLIP 2), codificador de voz Whisper, deteccion de VAD (Silero), clasificadores de imagen (ViT-base y YOLOv8n), OCR PaddlePaddle PP-OCRv5/v6 y token classifier mmBERT-small |
| Parametros totales | No disponible (no se publican recuentos por submodelo) |
| Parametros activos | No aplica (ningun componente es MoE) |
| Longitud de contexto | No disponible como ventana unica; el embedder de vision acepta 70, 140 o 280 tokens |
| Tipos de cuantizacion | OpenVINO IR FP32/INT8, ONNX FP32, FP16, BF16 e INT8 (dinamico para CPU y FP32 para NPU/GPU) |
| Idiomas soportados | No disponibles de forma global; el OCR incluye reconocedores para coreano, cirilico, arabe, devanagari, tailandes, griego, tamil y telugu, ademas del modelo principal; el NER es multilingue |
| Licencia | Mixta, heredada de cada modelo upstream (Apache-2.0, MIT y AGPL-3.0); el codigo BetterRecall usa MIT para la UI y AGPL-3.0 para el resto |
| Formato de pesos | OpenVINO IR y ONNX, con `manifest.json` por carpeta y `tokenizer.json` en el NER |

## Arquitectura y entrenamiento

El repositorio no entrena modelos desde cero: su valor esta en la conversion y verificacion reproducible. Los scripts de `Scripts/models` descargan las revisiones fijadas upstream, generan los grafos OpenVINO IR y ONNX, aplican cuantizacion INT8 en los embedders y comprueban la fidelidad numerica, con un umbral de coseno de 0,999 para los embedders. `prepare_all.py` permite regenerar todas las carpetas sin descargar el repositorio completo.

Las piezas principales son: `embeddinggemma-2`, derivado de `Celarvel/BetterRecall-Embedding-1.2`, a su vez afinado desde `google/embeddinggemma-2`, con torres de texto y vision en ONNX fp16 e int8 (70, 140 y 280 tokens) y una cabeza `nsfw_head` que etiqueta un vector de imagen como `safe`, `borderline` o `NSFW`; `siglip2-base`, embedder de respaldo en OpenVINO IR y ONNX FP32 para NPUs que rechazan el grafo de vision de EmbeddingGemma 2; y `whisper-large-v3-turbo`, convertido a OpenVINO IR con pesos INT8 para el pipeline Whisper de OpenVINO GenAI. El resto son modelos upstream sin modificar: `silero-vad` 6.2.3, el clasificador `Falconsai/nsfw_image_detection` (ViT-base/16), el detector `deepghs/nudenet_onnx` (YOLOv8n a 640 px), el paquete OCR de PaddlePaddle y el clasificador de tokens `Wismut/nym-pii-multilingual-small` basado en mmBERT-small.

No consta informacion sobre datos de entrenamiento propios, numero de tokens, composicion del corpus ni etapas de RLHF o DPO.

## Capacidades

- Generacion de embeddings de imagen y texto para busqueda semantica, con soporte de `text` y `vision` en el embedder y una cabeza de clasificacion NSFW sobre el vector de imagen.
- Deteccion de texto en pantalla (OCR) sobre capturas, con un detector, un reconocedor principal y ocho reconocedores de escritura adicionales.
- Reconocimiento de voz sobre audio de sistema o microfono mediante Whisper large-v3-turbo, con compuerta previa de actividad de voz (Silero VAD).
- Clasificacion de imagenes explicitas con dos modelos complementarios: un clasificador ViT-base (`normal`/`nsfw`) y un detector de partes del cuerpo YOLOv8n.
- Clasificacion de tokens para entidades tipo nombre y direccion orientada a redaccion de informacion sensible.
- Ejecucion en CPU, GPU y NPU mediante OpenVINO y DirectML, con seleccion de dispositivo y re-benchmarking automatico del worker cuando cambia un modelo.
- Capacidad de integracion programatica: cada carpeta incluye manifiesto con tamanos, hashes, tensores y preprocesado, lo que permite trazabilidad y auditoria.
- No se ha documentado soporte de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento, al no ser un modelo conversacional.

## Casos de uso

- Busqueda semantica local de capturas y documentos: indexar los vectores generados por `embeddinggemma-2` (texto y vision) y recuperar por consulta natural sin enviar contenido a la nube; la validacion de coseno >= 0,999 frente al modelo original asegura paridad con la version de referencia.
- Indexado de audio de reuniones o clases: encadenar `silero-vad` para segmentar voz y `whisper-large-v3-turbo` para transcribir, manteniendo la transcripcion en disco local y reutilizandola como fuente de busqueda.
- Extraccion de texto de pantalla para busqueda por palabras: usar la carpeta `ocr/` sobre capturas periodicas y almacenar el texto junto a la imagen; los reconocedores adicionales cubren contenido en coreano, arabe, cirilico, devanagari, tailandes, griego, tamil y telugu.
- Filtrado de contenido sensible en el pipeline de captura: aplicar `nsfw-classifier/` y `nsfw-detector/` antes de almacenar o indexar una imagen, de modo que el material explicito se excluya o marque y no se convierta en texto recuperable por el OCR.
- Redaccion automatica de datos personales en registros: pasar transcripciones y texto de pantalla por `ner/` para localizar nombres y direcciones antes de exportar o compartir logs, ejecutando el clasificador en CPU por su tamano reducido (151 MB).
- Despliegue en equipos sin GPU dedicada: gracias a la cuantizacion INT8 y a los grafos OpenVINO, el conjunto de busqueda y audio puede ejecutarse en CPU; en portatiles con NPU se usar`siglip2-base` como respaldo si el grafo de vision de EmbeddingGemma 2 no es admitido.
- Reconstruccion auditable de un pipeline propio: usar `Scripts/models/prepare_all.py` y los ficheros `manifest.json` para verificar integralidad (SHA-256) y reproducir el mismo entorno en otra maquina con las revisiones upstream fijadas, util en entornos de investigacion con requisitos de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de calidad declarado por el autor es la fidelidad de conversion: similitud coseno igual o superior a 0,999 entre los embedders convertidos y los modelos originales.

## Requisitos de hardware

- Almacenamiento: aproximadamente 8,8 GB para el repositorio completo; el autor indica unos 6,55 GB como suma de las carpetas.
- VRAM estimada: no se publica cifra por componente. Los tamanos de fichero van desde 2 MB (`silero-vad`) y 12 MB (`nsfw-detector`) hasta 2,26 GB (`siglip2-base`) y 1,44 GB (`embeddinggemma-2`), lo que permite ajustar la VRAM al subconjunto que se despliegue.
- GPU compatibles: no se detallan modelos concretos; los grafos se orientan a OpenVINO (CPU, GPU, NPU) y DirectML en Windows.
- Ajuste en GPU de consumo: pueden cargarse por separado los modelos pequenos en VRAM baja; no se especifica el comportamiento de las torres grandes (`siglip2-base`, `embeddinggemma-2`, `whisper-large-v3-turbo`).
- Opciones de despliegue: OpenVINO IR con OpenVINO GenAI (pipeline Whisper), ONNX Runtime con DirectML, y ejecucion directa en CPU para los modelos ONNX clasicos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el worker recalcula los benchmarks de dispositivo en el primer arranque tras un cambio de modelo.

## Comparativa con modelos similares

| Aspecto | BetterRecall-models | Windows Recall | Pipeline manual con modelos upstream |
|---|---|---|---|
| Tipo de entrega | Paquete de pesos convertidos y verificados | Funcionalidad del sistema operativo | Descarga individual de cada modelo |
| Formatos | OpenVINO IR y ONNX, con INT8, FP16 y BF16 | No disponible | Depende de cada repositorio |
| Ejecucion local | Si | Si (Windows 11) | Si |
| Cobertura funcional | Embeddings, OCR, ASR, VAD, NSFW y NER | Capturas y busqueda integradas | Segun los componentes elegidos |
| Verificacion de fidelidad | Coseno >= 0,999 y SHA-256 en manifiesto | No aplica | No garantizada |
| Licencia | Mixta, heredada upstream (Apache-2.0, MIT, AGPL-3.0) | Propietaria | Licencias individuales |
| Disponibilidad | Repositorio publico en Hugging Face | Incluida en Windows | Repositorios publicos |

No hay datos de rendimiento del conjunto frente a otras alternativas, por lo que la comparacion se limita a cobertura, formatos y trazabilidad.

## Limitaciones y advertencias

- El repositorio no contiene un modelo propio; la calidad final depende de cada componente upstream y de la revision fijada en el manifiesto.
- Las licencias son heterogeneas: `nsfw-detector/` se distribuye como AGPL-3.0 por precaucion, pese a que la fuente ONNX este etiquetada como Apache-2.0, porque el proyecto NudeNet original es AGPL-3.0. Esto condiciona el uso comercial y la redistribucion de ese componente.
- El codigo BetterRecall no es completamente permisivo: la interfaz es MIT, pero el resto es AGPL-3.0.
- No se han publicado idiomas soportados de forma global ni evaluaciones de sesgo o alucinacion; los recursos de OCR adicionales cubren solo las escrituras listadas.
- La seccion `embeddinggemma-2/` usa imagenes de entrenamiento cuya atribucion se publica en un `ATTRIBUTION.csv` externo, lo que obliga a revisar terminos de terceros antes de reutilizar la cabeza NSFW.
- No hay datos de contexto largo ni de tolerancia a entradas de audio o imagen extensas; el embedder de vision se limita a 70, 140 o 280 tokens.
- El soporte de NPU depende del backend: si rechaza el grafo de vision de EmbeddingGemma 2 hay que cambiar a `siglip2-base`, lo que implica un vector de otra naturaleza y no es intercambiable sin reindexar.
- Al tratarse de software de captura de pantalla y audio, el cumplimiento normativo (consentimiento, retencion de datos, privacidad) recae en el integrador, no en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lnminh1411/BetterRecall-models
- Proyecto BetterRecall en GitHub: https://github.com/lnminh1411/BetterRecall
- Scripts de conversion: https://github.com/lnminh1411/BetterRecall/tree/main/Scripts/models
- Politica de licencias del proyecto: https://github.com/lnminh1411/BetterRecall/blob/main/LICENSING.md
- EmbeddingGemma 2 afinado (Celarvel): https://huggingface.co/Celarvel/BetterRecall-Embedding-1.2
- Atribucion de imagenes de entrenamiento: https://huggingface.co/Celarvel/BetterRecall-Embedding-1.2/blob/main/ATTRIBUTION.csv
