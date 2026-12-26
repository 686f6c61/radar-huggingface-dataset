# chronexapp/model-yedek

## Resumen

`chronexapp/model-yedek` no es un modelo entrenado, sino un repositorio espejo (mirror) de descarga de copias sin modificar de modelos abiertos de terceros. Lo publica el usuario `chronexapp` y su contenido consiste en ficheros renombrados de modelos de audio (Whisper large-v3-turbo), vision-lenguaje (Qwen3-VL-4B-Instruct en GGUF), embeddings multilingues (multilingual-e5-small en ONNX), vision (SigLIP 2 base, RF-DETR nano, YuNet, SFace, AuraFace, PP-OCRv5) y deteccion de contenido NSFW, junto con el binario de llama.cpp para Windows x64.

El repositorio no aporta arquitectura, entrenamiento ni innovacion tecnica propios: su utilidad es actuar como punto de descarga alternativo con sumas SHA-256 documentadas para verificar integridad. El metadato del Hub declara 4.022.468.096 parametros agregados y un tamano de repositorio de 6,3 GB, cifras que reflejan la suma de los componentes alojados y no un unico modelo.

Es relevante ahora unicamente como espejo de disponibilidad y verificacion de integridad para despliegues on-device o en entornos sin acceso a los repositorios originales. Cualquier evaluacion tecnica debe hacerse sobre los modelos de origen listados en `LICENSES.txt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio espejo con multiples modelos (Whisper ASR encoder-decoder, Qwen3-VL transformer multimodal, SigLIP 2 ViT+text encoder, multilingual-e5-small, RF-DETR, ResNet34-LM, YuNet, SFace, PP-OCRv5) |
| Parametros totales | 4.022.468.096 (suma agregada de metadatos del Hub; no corresponde a un modelo unico) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible a nivel de repositorio; depende de cada componente (Qwen3-VL-4B-Instruct en origen soporta contexto largo, valor exacto no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 (Qwen3-VL-4B-Instruct y mmproj), GGML q5_0 (Whisper), ONNX int8/qint8 (SigLIP 2, multilingual-e5-small, detector NSFW), ONNX FP32 (YuNet, SFace, AuraFace, RF-DETR nano, PP-OCRv5) |
| Idiomas soportados | No disponibles en los metadatos del repo; por componente: Whisper large-v3-turbo es multilingue en reconocimiento de voz, multilingual-e5-small cubre ~100 idiomas, PP-OCRv5 Latin cubre alfabeto latino |
| Licencia | `mixed-see-licenses` (cada fichero bajo su propia licencia: MIT, Apache 2.0, CC BY 4.0; detalle en `LICENSES.txt`) |
| Formato de pesos | GGUF, GGML `.bin`, ONNX, SentencePiece, ZIP con binario llama.cpp |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo ni documenta proceso de entrenamiento, dataset, numero de tokens, RLHF o DPO. Los componentes incluidos son copias binarias sin modificar de modelos publicos, con nombres de fichero alterados en algunos casos: `ggml-large-v3-turbo.bin` y su variante `q5_0` (Whisper large-v3-turbo, OpenAI y autores de ggml, MIT), `Qwen3VL-4B-Instruct-Q4_K_M.gguf` y su `mmproj` en Q8_0 (Qwen3-VL-4B-Instruct de Alibaba Cloud, Apache 2.0), `e5_model.onnx` en qint8 (multilingual-e5-small de Microsoft, MIT), SigLIP 2 base patch16-224 en versiones vision y text int8 (Google y onnx-community, Apache 2.0), y los modelos de vision YuNet, SFace, AuraFace v1, RF-DETR nano y PP-OCRv5.

La unica innovacion tecnica atribuible al repositorio es la trazabilidad: la model card publica una tabla con fichero, modelo de origen, autores, licencia y SHA-256 de cada binario, lo que permite verificar que no hubo manipulacion. Se incluye tambien `llama-b12844-bin-win-cpu-x64.zip`, binario oficial de llama.cpp (MIT) para inferencia en CPU en Windows x64.

## Capacidades

- Reconocimiento de voz multilingue mediante Whisper large-v3-turbo (GGML), con version cuantizada q5_0 para reducir huella de memoria.
- Segmentacion de hablantes con pyannote segmentation 3.0 (ONNX, MIT) e identificacion de locutor con WeSpeaker ResNet34-LM entrenado en VoxCeleb (CC BY 4.0).
- Generacion de texto e inferencia multimodal imagen-texto con Qwen3-VL-4B-Instruct en GGUF Q4_K_M, con proyector multimodal separado en Q8_0.
- Codificacion de texto y vision con SigLIP 2 base patch16-224 en int8, util para busqueda y clasificacion imagen-texto.
- Embeddings de frases multilingues con multilingual-e5-small en ONNX qint8 junto con su tokenizer SentencePiece.
- Deteccion de rostros (YuNet 2023mar), reconocimiento facial (SFace 2021dec, AuraFace v1) y deteccion de objetos generica (RF-DETR nano).
- OCR con pipeline de deteccion PP-OCRv5 y reconocimiento en alfabeto latino.
- Clasificacion de contenido NSFW con ViT base int8.
- Ejecucion local en CPU en Windows x64 mediante el binario de llama.cpp suministrado.
- No incluye tool calling, modo de razonamiento con etiquetas think ni soporte de agentes a nivel de repositorio; esas capacidades solo aplicarian al componente Qwen3-VL si se invoca directamente.

## Casos de uso

- Transcripcion de audio a texto en local: usar `ggml-large-v3-turbo-q5_0.bin` con whisper.cpp en equipos sin GPU; la cuantizacion q5_0 reduce el consumo de memoria respecto al binario original manteniendo reconocimiento multilingue.
- Diarizacion de reuniones y podcasts: combinar Whisper large-v3-turbo para la transcripcion con pyannote segmentation 3.0 y WeSpeaker ResNet34-LM para segmentar y etiquetar locutores en un unico pipeline on-device.
- Busqueda semantica multilingue en corpus propios: desplegar `e5_model.onnx` (qint8) con su tokenizer para generar embeddings de documentos y consultas en decenas de idiomas sin depender de APIs externas.
- Indexado y busqueda de imagenes por texto: emplear SigLIP 2 base patch16-224 en int8 para calcular embeddings de imagen y texto y construir un indice vectorial con coseno.
- Asistente visual local: ejecutar Qwen3-VL-4B-Instruct Q4_K_M con su mmproj Q8_0 mediante el binario llama.cpp incluido para describir imagenes, responder preguntas sobre capturas o extraer texto de documentos fotografiados.
- Digitalizacion de documentos con OCR: usar PP-OCRv5 detection mas reconocimiento Latin para extraer texto de facturas, formularios o carteles en castellano y otras lenguas de alfabeto latino.
- Moderacion de contenido en plataformas: clasificar imagenes con `nsfw_int8.onnx` antes de subirlas a produccion, con coste bajo al ser un ViT base cuantizado a int8.
- Control de acceso o verificacion de identidad: deteccion con YuNet y comparacion de embeddings con SFace o AuraFace v1 para validar que una cara corresponde a una referencia registrada.
- Descarga reproducible en entornos aislados: servir este repositorio como espejo interno y validar cada fichero con los SHA-256 publicados antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta origen, licencia y hash de cada fichero, sin metricas de calidad, latencia ni throughput. Cualquier cifra de rendimiento debe consultarse en las tarjetas de los modelos originales (Whisper large-v3-turbo, Qwen3-VL-4B-Instruct, multilingual-e5-small, SigLIP 2 base).

## Requisitos de hardware

- VRAM para Qwen3-VL-4B-Instruct Q4_K_M: aproximadamente 3-4 GB de pesos mas overhead de contexto y del proyector multimodal Q8_0; el total del repositorio es 6,3 GB en disco.
- GPU recomendadas para Qwen3-VL-4B en Q4_K_M: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); en datacenter, A100 o H100 son sobredimensionadas para este tamano, aunque permiten mayor concurrencia y contexto.
- Cabe en GPU consumer: si, tanto los modelos ONNX int8 (SigLIP 2, e5-small, detector NSFW, YuNet, SFace, OCR) como Qwen3-VL-4B en Q4_K_M.
- CPU: el repositorio incluye `llama-b12844-bin-win-cpu-x64.zip`, por lo que Qwen3-VL-4B puede ejecutarse en CPU Windows x64, con latencia alta y throughput bajo; no se publican cifras.
- Whisper large-v3-turbo q5_0: apto para CPU o GPU con 4-6 GB de memoria; el binario sin cuantizar requiere mas memoria.
- Opciones de despliegue: llama.cpp (binario incluido y formato GGUF), ONNX Runtime (para todos los `.onnx`), whisper.cpp (para los `.bin` GGML), sherpa-onnx (para pyannote, WeSpeaker y e5), vLLM y TGI no son directamente aplicables a los ficheros GGUF/ONNX de este repositorio salvo conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | chronexapp/model-yedek (espejo) | Qwen/Qwen3-VL-4B-Instruct-GGUF | ggerganov/whisper.cpp | intfloat/multilingual-e5-small |
|---|---|---|---|---|
| Naturaleza | Repositorio espejo multi-modelo | Modelo VLM 4B en GGUF | Distribucion GGML de Whisper | Modelo de embeddings |
| Parametros | 4.022.468.096 agregados | ~4B (componente principal) | 1,55B (large-v3-turbo) | ~118M |
| Contexto | No disponible | No disponible aqui | Ventana de audio de 30 s por segmento | 512 tokens (tipico en origen, no confirmado aqui) |
| Licencia | Mixta (`LICENSES.txt`) | Apache 2.0 | MIT | MIT |
| Disponibilidad | Espejo, 0 descargas, 0 likes | Repositorio oficial | Repositorio oficial | Repositorio oficial |
| Rendimiento | No publicado | No publicado aqui | No publicado aqui | No publicado aqui |

No hay un modelo comparable directo: el repositorio agrupa piezas heterogeneas y su valor frente a los originales es la disponibilidad como copia de respaldo con hashes verificables, no el rendimiento.

## Limitaciones y advertencias

- No es un modelo entrenado por `chronexapp`: no hay garantia de soporte, mantenimiento ni actualizaciones; el repositorio se creo el 2026-12-25 con 0 descargas y 0 likes.
- Licencia mixta: cada fichero tiene su propia licencia (MIT, Apache 2.0, CC BY 4.0). El uso comercial exige revisar `LICENSES.txt` y cumplir la atribucion de WeSpeaker ResNet34-LM bajo CC BY 4.0.
- Algunos ficheros han sido renombrados; el contenido no cambio segun el autor, pero la verificacion debe hacerse con los SHA-256 de la tabla.
- La cifra de 4.022.468.096 parametros agregados no representa ningun modelo individual y puede inducir a error si se interpreta como tamano de una sola red.
- No hay informacion de idiomas, contexto, sesgos ni tasas de alucinacion a nivel de repositorio; deben consultarse las tarjetas de los modelos originales.
- Los modelos de reconocimiento facial (SFace, AuraFace) y el detector NSFW tratan datos biometricos y de moderacion; su uso en produccion exige cumplimiento normativo (RGPD, consentimiento, evaluacion de impacto) y no esta cubierto por la model card.
- El detector NSFW es un ViT base: puede producir falsos positivos y falsos negativos, particularmente en ilustracion o imagenes medicas; no debe usarse como unico filtro en moderacion automatica.
- Whisper large-v3-turbo presenta alucinaciones conocidas en audio con ruido, silencios largos o idiomas poco representados; conviene validacion humana en dominios sensibles.
- El binario de llama.cpp suministrado es para Windows x64 CPU: no cubre Linux, macOS ni aceleracion GPU.
- El campo `pipeline` no esta definido en el Hub y los tags (`onnx`, `gguf`, `endpoints_compatible`, `conversational`) son genericos y no describen un unico modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chronexapp/model-yedek
- Licencias por fichero: https://huggingface.co/chronexapp/model-yedek/blob/main/LICENSES.txt
- Whisper large-v3-turbo (ggml): https://huggingface.co/ggerganov/whisper.cpp
- pyannote segmentation 3.0 (ONNX): https://huggingface.co/csukuangfj/sherpa-onnx-pyannote-segmentation-3-0
- WeSpeaker / sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx y https://github.com/wenet-e2e/wespeaker
- multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- SigLIP 2 base patch16-224 (ONNX): https://huggingface.co/onnx-community/siglip2-base-patch16-224-ONNX
- SigLIP 2 base (original): https://huggingface.co/google/siglip2-base-patch16-224
- Qwen3-VL-4B-Instruct GGUF: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- YuNet: https://huggingface.co/opencv/face_detection_yunet
- SFace: https://huggingface.co/opencv/face_recognition_sface
- AuraFace v1: https://huggingface.co/fal/AuraFace-v1
- RF-DETR nano (ONNX): https://huggingface.co/onnx-community/rfdetr_nano-ONNX
- PaddleOCR ONNX: https://huggingface.co/monkt/paddleocr-onnx
- Detector NSFW (ViT base): https://huggingface.co/AdamCodd/vit-base-nsfw-detector
