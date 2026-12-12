# lnminh1411/BetterRecall-models

## Resumen

BetterRecall-models es un repositorio de modelos convertidos que da soporte a BetterRecall, una alternativa local a Windows Recall desarrollada por lnminh1411. No se trata de un modelo entrenado desde cero, sino de una coleccion de grafos convertidos (OpenVINO IR y ONNX, con cuantizacion INT8 en algunos casos) que el worker de BetterRecall carga para ejecutar tareas de vision, texto, audio y OCR de forma totalmente local en el equipo del usuario.

El repositorio agrupa ocho componentes de distinta naturaleza: embedders multimodales (EmbeddingGemma 2 y SigLIP 2 como respaldo), reconocimiento de voz (Whisper large-v3-turbo con Silero VAD como puerta de voz), clasificacion de contenido explicito (dos detectores NSFW), OCR de pantalla (PP-OCRv6 y PP-OCRv5) y un clasificador de entidades nombradas para redaccion de datos personales. Cada carpeta conserva la licencia del modelo original, por lo que la licencia global del repositorio es mixta.

Su relevancia radica en que permite desplegar una pila completa de "recall" local sin depender de servicios en la nube ni de la GPU de Microsoft, con soporte para OpenVINO, ONNX Runtime y DirectML en CPU, GPU y NPU. El pipeline declarado es token-classification, aunque en la practica el repositorio cubre varias tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Varias: embedders transformer multimodales (EmbeddingGemma 2, SigLIP 2), encoder-decoder ASR (Whisper), ViT para clasificacion NSFW, YOLOv8n para deteccion de partes del cuerpo, detectores y reconocedores CNN para OCR, clasificador de tokens basado en mmBERT-small |
| Parametros totales | No disponible (agregado de varios modelos; el repo ocupa 8,5 GB y las carpetas suman unos 6,55 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 ONNX, INT8 (pesos INT8 en Whisper; INT8 dinamico para CPU y FP32 para NPU/GPU en el clasificador NSFW), bf16 en la tabla de tokens de EmbeddingGemma 2 |
| Idiomas soportados | No disponible como listado global; el OCR incluye reconocedores para coreano, cirilico, arabe, devanagari, tailandes, griego, tamil y telugu; el NER es multilingue |
| Licencia | Mixta (mixed): Apache-2.0, MIT y AGPL-3.0 segun la carpeta; el codigo de BetterRecall es MIT (UI) y AGPL-3.0 (resto) |
| Formato de pesos | OpenVINO IR y ONNX; silero_vad.onnx y 320n.onnx sin modificar |

Desglose por carpeta:

| Carpeta | Origen | Revision | Licencia | Tamano | Uso |
|---|---|---|---|---|---|
| embeddinggemma-2 | google/embeddinggemma-2 | f9972ac2 | Apache-2.0 | 2,78 GB | Vectores de imagen y texto; OpenVINO IR (grafo de texto y vision a 70/140/280 tokens), ONNX FP32 con presupuesto dinamico y tabla de tokens bf16; torre de audio descartada |
| siglip2-base | google/siglip2-base-patch16-224 | 75de2d55 | Apache-2.0 | 2,26 GB | Embedder de respaldo para NPU que rechazan el grafo de vision de EmbeddingGemma 2; OpenVINO IR y ONNX FP32, torres de imagen y texto |
| whisper-large-v3-turbo | openai/whisper-large-v3-turbo | 41f01f3f | MIT | 822 MB | Voz a texto; OpenVINO IR con pesos INT8 para WhisperPipeline de OpenVINO GenAI |
| silero-vad | snakers4/silero-vad v6.2.3 | v6.2.3 | MIT | 2 MB | Puerta de voz antes de Whisper; ONNX sin modificar |
| nsfw-classifier | Falconsai/nsfw_image_detection | 96cb0d03 | Apache-2.0 | 431 MB | Filtro NSFW (ViT-base/16, clases normal/nsfw); ONNX INT8 dinamico para CPU y FP32 para NPU/GPU |
| nsfw-detector | deepghs/nudenet_onnx (ONNX de notAI-tech/NudeNet) | 44956a05 | AGPL-3.0 | 12 MB | Segundo modelo NSFW (detector de partes del cuerpo YOLOv8n, 640 px); 320n.onnx renombrado a model.onnx |
| ocr | PaddlePaddle/PP-OCRv6_small det + rec, PP-OCRv5 mobile rec | det 28fe5895, rec b8f84f0b | Apache-2.0 | 100 MB | Texto de pantalla; un detector, un reconocedor principal y ocho reconocedores de escritura, cada uno con su diccionario |
| ner | Wismut/nym-pii-multilingual-small (mmBERT-small) | 4348999c | MIT | 151 MB | Nombres y direcciones para redaccion; ONNX de clasificacion de tokens y tokenizer.json, en CPU |

## Arquitectura y entrenamiento

No hay entrenamiento propio: todos los pesos proceden de modelos upstream fijados por revision y solo se han convertido mediante los scripts de `Scripts/models` del repositorio BetterRecall. La verificacion de la conversion se hace comparando la salida con el modelo original, con un umbral de similitud coseno mayor o igual a 0,999 para los embedders. Cada carpeta incluye un `manifest.json` con ficheros, tamanos, SHA-256, origen y revision upstream, nombres de tensores y preprocesamiento.

La pila combina arquitecturas diversas: EmbeddingGemma 2 aporta torres de texto y vision con presupuestos de tokens de 70, 140 y 280 para las imagenes, mientras que SigLIP 2 actua como alternativa cuando la NPU rechaza el grafo de vision del primero. Whisper large-v3-turbo se distribuye en INT8 para el pipeline de OpenVINO GenAI, precedido por Silero VAD como puerta de actividad de voz. El OCR se apoya en la familia PP-OCR con un detector y varios reconocedores por escritura, y el NER usa un clasificador de tokens mmBERT-small. La seleccion de dispositivo y la re-evaluacion de rendimiento las realiza el worker en el primer arranque tras cambiar un modelo.

## Capacidades

- Generacion de embeddings multimodales de imagen y texto para busqueda semantica local.
- Reconocimiento automatico de voz con Whisper large-v3-turbo y deteccion de actividad de voz con Silero VAD.
- OCR de texto en pantalla con deteccion y reconocimiento, incluyendo escrituras coreana, cirilica, arabe, devanagari, tailandesa, griega, tamil y telugu.
- Clasificacion de imagenes NSFW con dos modelos complementarios (clasificador ViT y detector de partes del cuerpo).
- Clasificacion de entidades nombradas para redaccion de nombres y direcciones (PII).
- Ejecucion en CPU, GPU y NPU mediante OpenVINO, ONNX Runtime y DirectML.
- Soporte de presupuesto dinamico de tokens de vision en ONNX y de grafos especificos por tamano en OpenVINO IR.
- No dispone de generacion de texto libre, razonamiento, codigo ni tool calling: es una coleccion de modelos de percepcion y clasificacion, no un LLM conversacional.

## Casos de uso

- Busqueda semantica local de capturas de pantalla: EmbeddingGemma 2 genera vectores de imagen y texto que permiten recuperar contenido por similitud sin enviar datos a la nube.
- Indexacion de audio y reuniones: Silero VAD segmenta la voz y Whisper large-v3-turbo transcribe en local, de modo que las grabaciones quedan buscables dentro de BetterRecall.
- Extraccion de texto de la pantalla: el detector y los reconocedores PP-OCR permiten buscar dentro de imagenes y ventanas capturadas; la opcion `ocr.engine=windows` delega en el OCR del sistema si se prefiere.
- Moderacion o filtrado de contenido explicito: los dos modelos `nsfw-*` actuan como puerta antes de almacenar o mostrar capturas, con variantes INT8 para CPU y FP32 para aceleradores.
- Redaccion de datos personales: el clasificador NER identifica nombres y direcciones para enmascararlos antes de exportar o compartir el historial.
- Despliegue en equipos sin GPU dedicada: la combinacion de OpenVINO IR y ONNX INT8 permite ejecutar la pila en CPU, con SigLIP 2 como respaldo en NPU incompatibles.
- Integracion en aplicaciones de escritorio Windows: el worker carga los grafos desde `%LOCALAPPDATA%\BetterRecall\models\` o desde `BETTERRECALL_MODELS`, lo que facilita empaquetar la aplicacion con los modelos elegidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara la verificacion de conversion con similitud coseno mayor o igual a 0,999 para los embedders y menciona que el worker re-evalua el rendimiento de los dispositivos en el primer arranque tras un cambio de modelo.

## Requisitos de hardware

- Espacio en disco: unos 6,55 GB para el conjunto completo; 2,78 GB solo para EmbeddingGemma 2 y 2,26 GB para SigLIP 2.
- VRAM estimada: no disponible de forma explicita; el repositorio incluye variantes INT8 y FP32 pensadas para CPU, GPU y NPU, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible; el soporte declarado es OpenVINO, ONNX Runtime y DirectML, sin lista de GPU verificadas.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el diseno apunta a ejecucion local en equipos de usuario, incluidos los que no tienen GPU dedicada.
- Opciones de despliegue: OpenVINO (IR), ONNX Runtime, DirectML y el pipeline WhisperPipeline de OpenVINO GenAI; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a esta pila.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BetterRecall-models | Pila de modelos convertidos (embeddings, ASR, OCR, NSFW, NER) | No disponible | No disponible | Mixta (Apache-2.0, MIT, AGPL-3.0) | Hugging Face, repo de 8,5 GB |
| Windows Recall | Funcion integrada del sistema operativo | No disponible | No disponible | Propietaria | Solo Windows Copilot+ PC |
| EmbeddingGemma 2 (upstream) | Embedder multimodal | No disponible | No disponible | Apache-2.0 | Hugging Face, google/embeddinggemma-2 |
| Whisper large-v3-turbo (upstream) | ASR | No disponible | No disponible | MIT | Hugging Face, openai/whisper-large-v3-turbo |

La comparativa con alternativas de la misma categoria es limitada: BetterRecall-models no es un modelo unico sino un paquete de conversion, por lo que la comparacion natural es con los modelos upstream y con la funcionalidad propietaria de Windows Recall.

## Limitaciones y advertencias

- No es un modelo generativo: no sirve para chat, razonamiento, codigo ni tool calling; su ambito es la percepcion y la clasificacion.
- Licencia mixta: cada carpeta conserva la licencia upstream. `nsfw-detector` se distribuye como AGPL-3.0 aunque el tag del origen indique Apache-2.0, lo que condiciona su uso comercial y su integracion en productos propietarios.
- El codigo de BetterRecall es AGPL-3.0 salvo la UI (MIT), lo que impone obligaciones de copyleft si se redistribuye.
- No se publican idiomas soportados de forma global ni datos de sesgo, alucinacion o robustez.
- Riesgo de error en OCR y ASR en condiciones de baja calidad de imagen o audio; no hay metricas publicadas que lo cuantifiquen.
- La torre de audio de EmbeddingGemma 2 se ha descartado, por lo que no hay embeddings de audio en esta pila.
- SigLIP 2 solo es necesario en NPU que rechazan el grafo de vision de EmbeddingGemma 2; usarlo en otros casos anade 2,26 GB sin ventaja declarada.
- No hay garantias de rendimiento ni de compatibilidad con hardware concreto mas alla de la re-evaluacion automatica del worker.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lnminh1411/BetterRecall-models
- Repositorio de codigo BetterRecall: https://github.com/lnminh1411/BetterRecall
- Scripts de conversion: https://github.com/lnminh1411/BetterRecall/tree/main/Scripts/models
- Licenciamiento de BetterRecall: https://github.com/lnminh1411/BetterRecall/blob/main/LICENSING.md
- EmbeddingGemma 2: https://huggingface.co/google/embeddinggemma-2
- SigLIP 2 base patch16-224: https://huggingface.co/google/siglip2-base-patch16-224
- Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Silero VAD: https://github.com/snakers4/silero-vad
- Clasificador NSFW: https://huggingface.co/Falconsai/nsfw_image_detection
- NudeNet ONNX: https://huggingface.co/deepghs/nudenet_onnx
- NudeNet original: https://github.com/notAI-tech/NudeNet
- PP-OCRv6 small: https://huggingface.co/PaddlePaddle/PP-OCRv6_small
- NER PII multilingue: https://huggingface.co/Wismut/nym-pii-multilingual-small
