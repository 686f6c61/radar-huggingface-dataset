# Celarvel/BetterRecall-models

## Resumen

BetterRecall-models es un repositorio de modelos convertidos y empaquetados para BetterRecall, una alternativa local al Windows Recall desarrollada por el usuario Celarvel (lnminh1411 en GitHub). No se trata de un modelo entrenado desde cero, sino de una coleccion de grafos convertidos a OpenVINO IR y ONNX, con cuantizacion INT8 en algunos casos, que el worker de BetterRecall carga para tareas de busqueda semantica, transcripcion de audio, OCR de pantalla, deteccion de contenido explicito y anonimizacion de datos personales.

El repositorio agrupa ocho carpetas independientes: embedders (EmbeddingGemma 2 y SigLIP2 como alternativa), reconocimiento de voz (Whisper large-v3-turbo con Silero VAD como puerta), clasificadores NSFW (ViT-base y YOLOv8n), OCR basado en PP-OCRv5/v6 y un clasificador de entidades nombradas multilingue (mmBERT-small). Cada carpeta incluye un manifest.json con tamanos, hashes SHA-256, revisiones upstream y nombres de tensores.

La relevancia actual radica en que demuestra un patron de despliegue de IA local en Windows combinando OpenVINO, ONNX y DirectML sobre hardware consumer, con verificacion de fidelidad (cosine >= 0.999 en los embedders) frente a los modelos originales. El tamano total del repositorio es de aproximadamente 6,55 GB y la licencia es mixta: cada subcarpeta conserva la licencia de su modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea: transformers (Gemma 2, SigLIP2, Whisper, ViT, mmBERT), YOLOv8n y PP-OCRv5/v6 |
| Parametros totales | No disponible (cada submodelo tiene su propio tamano; el repo completo ocupa 6,9 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma agregada; Whisper large-v3-turbo admite audio de hasta 30 s por ventana; los embedders no declaran contexto en la informacion disponible |
| Tipos de cuantizacion | INT8 (Whisper, NSFW ViT en CPU), FP32 ONNX, bf16 (tabla de tokens de EmbeddingGemma), OpenVINO IR |
| Idiomas soportados | No disponible de forma agregada; el OCR incluye reconocedores para latin, coreano, cirilico, arabe, devanagari, tailandes, griego, tamil y telugu; el NER es multilingue |
| Licencia | Mixta (Apache-2.0, MIT, AGPL-3.0 segun la subcarpeta) |
| Formato de pesos | OpenVINO IR, ONNX (FP32 e INT8), tokenizer.json, diccionarios OCR |

## Arquitectura y entrenamiento

El repositorio no entrena ni afina ningun modelo: solo convierte pesos upstream a formatos ejecutables en local mediante los scripts de `Scripts/models/prepare_all.py` del proyecto BetterRecall. Las conversiones se validan comparando la salida con el modelo original (cosine >= 0.999 para los embedders). Los componentes principales son: EmbeddingGemma 2 (torre de texto y torres de vision a 70/140/280 tokens, torre de audio descartada), SigLIP2-base-patch16-224 como embedder de respaldo para NPUs que rechazan el grafo de vision de EmbeddingGemma 2, Whisper large-v3-turbo en OpenVINO IR con pesos INT8 para OpenVINO GenAI WhisperPipeline, Silero VAD v6.2.3 como puerta de voz, un clasificador NSFW ViT-base/16 (Falconsai) y un detector de partes del cuerpo YOLOv8n (NudeNet), un pipeline OCR PP-OCRv6 small + PP-OCRv5 mobile con ocho reconocedores de escritura, y un clasificador de tokens mmBERT-small (Wismut/nym-pii-multilingual-small) para nombres y direcciones.

La innovacion tecnica no esta en el entrenamiento sino en el empaquetado: cada carpeta incluye un manifest.json con nombres de tensores, preprocesado, hashes SHA-256 y revisiones upstream fijas, lo que permite reproducibilidad y verificacion de integridad. El worker de BetterRecall re-benchmarkea los dispositivos en el primer arranque tras cambiar un modelo, lo que sugiere seleccion dinamica de backend (CPU, GPU, NPU) segun el hardware disponible.

## Capacidades

- Generacion de embeddings de imagen y texto (EmbeddingGemma 2) para busqueda semantica local.
- Embeddings de imagen y texto alternativos con SigLIP2-base para NPUs con limitaciones.
- Transcripcion de voz a texto con Whisper large-v3-turbo (audio de hasta 30 s por ventana).
- Deteccion de actividad de voz con Silero VAD como puerta previa a Whisper.
- OCR de texto en pantalla con PP-OCRv6 small (deteccion) y PP-OCRv5 mobile (reconocimiento) en nueve escrituras.
- Clasificacion NSFW de imagenes con dos modelos complementarios (ViT-base y YOLOv8n).
- Deteccion de entidades nombradas (nombres y direcciones) para redaccion, via clasificador de tokens mmBERT-small.
- Ejecucion en CPU, GPU y NPU mediante OpenVINO, ONNX Runtime y DirectML.
- No soporta tool calling, agentes ni razonamiento multi-paso: no es un modelo generativo de proposito general.

## Casos de uso

- Busqueda semantica local de capturas de pantalla: EmbeddingGemma 2 genera vectores de texto e imagen que permiten recuperar contenido por similitud, sin enviar datos a la nube.
- Transcripcion de reuniones y notas de voz: Whisper large-v3-turbo en INT8, precedido de Silero VAD para descartar silencios y reducir coste computacional.
- Indexacion de texto en pantalla: el pipeline OCR extrae texto de capturas para hacerlo buscable, con reconocedores para multiples escrituras (util en entornos multilingues).
- Moderacion de contenido explicito: los dos clasificadores NSFW actuan como puerta antes de indexar o mostrar imagenes, con umbral configurable por el worker.
- Redaccion de datos personales: el NER mmBERT-small identifica nombres y direcciones para anonimizar antes de almacenar o compartir capturas.
- Despliegue en equipos sin GPU dedicada: la combinacion de OpenVINO IR e INT8 permite ejecutar el pipeline completo en CPU, con SigLIP2 como respaldo en NPUs problematicas.
- Integracion en aplicaciones de escritorio Windows: el formato ONNX + DirectML facilita el empaquetado junto a la app sin dependencias de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica declarada es la fidelidad de conversion: cosine >= 0.999 para los embedders respecto al modelo original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el repo completo ocupa 6,9 GB en disco y unos 6,55 GB de pesos. EmbeddingGemma 2 (2,78 GB) y SigLIP2 (2,26 GB) son los componentes mas pesados.
- GPU recomendadas: no especificadas; el diseno apunta a ejecucion en CPU, GPU integrada y NPU mediante OpenVINO y DirectML.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 4-8 GB de VRAM si se cargan los submodelos por separado; no se confirma en la informacion disponible.
- Opciones de despliegue: OpenVINO (IR), ONNX Runtime, DirectML, OpenVINO GenAI WhisperPipeline. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BetterRecall-models | Coleccion de modelos convertidos | No disponible | Mixta (Apache-2.0, MIT, AGPL-3.0) | Hugging Face |
| Windows Recall (Microsoft) | Funcion integrada en Windows | No disponible | Propietaria | Solo Windows 11 Copilot+ PC |
| Rewind AI | App de memoria local | No disponible | Propietaria | macOS/Windows |
| openrecall | Proyecto open source de memoria local | No disponible | No disponible | GitHub |

La comparativa con modelos individuales (EmbeddingGemma 2, Whisper large-v3-turbo, SigLIP2) no aporta valor aqui porque este repositorio no es un modelo sino un paquete de despliegue; para evaluar calidad conviene consultar las fichas de cada modelo upstream.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas, no razona y no soporta tool calling ni agentes.
- La licencia es mixta y cada subcarpeta impone sus terminos; en particular, `nsfw-detector/` se distribuye como AGPL-3.0 aunque el upstream este etiquetado Apache-2.0, lo que puede afectar al uso comercial.
- El codigo de BetterRecall es MIT (UI) y AGPL-3.0 (resto), con implicaciones para redistribucion.
- La torre de audio de EmbeddingGemma 2 fue descartada, por lo que no hay embeddings de audio.
- El OCR depende de diccionarios por escritura; el rendimiento en escrituras no cubiertas no esta documentado.
- Riesgo de alucinacion en la transcripcion de Whisper en audio ruidoso o con acentos no representados en el dataset original.
- Los clasificadores NSFW pueden producir falsos positivos o negativos; se desconoce su calibracion en dominios especificos.
- El NER puede no cubrir todos los formatos de nombres y direcciones; la redaccion debe validarse antes de confiar en ella.
- No hay datos publicados de latencia, throughput ni consumo de memoria por dispositivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Celarvel/BetterRecall-models
- Repositorio BetterRecall: https://github.com/lnminh1411/BetterRecall
- Scripts de conversion: https://github.com/lnminh1411/BetterRecall/tree/main/Scripts/models
- Licencias de BetterRecall: https://github.com/lnminh1411/BetterRecall/blob/main/LICENSING.md
- EmbeddingGemma 2 (upstream): https://huggingface.co/google/embeddinggemma-2
- SigLIP2-base (upstream): https://huggingface.co/google/siglip2-base-patch16-224
- Whisper large-v3-turbo (upstream): https://huggingface.co/openai/whisper-large-v3-turbo
- Silero VAD (upstream): https://github.com/snakers4/silero-vad
- Clasificador NSFW ViT (upstream): https://huggingface.co/Falconsai/nsfw_image_detection
- NudeNet ONNX (upstream): https://huggingface.co/deepghs/nudenet_onnx
- NER mmBERT-small (upstream): https://huggingface.co/Wismut/nym-pii-multilingual-small
