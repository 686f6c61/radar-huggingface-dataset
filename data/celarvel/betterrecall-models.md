# Celarvel/BetterRecall-models

## Resumen

BetterRecall-models es un repositorio de artefactos de inferencia (no un modelo único) publicado por el usuario Celarvel en Hugging Face, con un tamaño aproximado de 9 GB y unos 6,55 GB de pesos efectivos distribuidos en carpetas. Contiene las conversiones a OpenVINO IR y ONNX de todos los modelos que consume BetterRecall, una alternativa local a Windows Recall desarrollada en el repositorio `lnminh1411/BetterRecall`. Cada carpeta incluye los grafos que carga el worker, un `manifest.json` con tamaños, hashes SHA-256, revisión upstream, nombres de tensores y preprocesado, además de la licencia original.

El paquete cubre el pipeline completo de una herramienta de memoria de escritorio: detección de voz (Silero VAD v6.2.3), transcripción de audio (Whisper large-v3-turbo en INT8 para OpenVINO GenAI), OCR de pantalla (PP-OCRv6 small y PP-OCRv5 mobile con ocho reconocedores de escrituras no latinas), embeddings de imagen y texto (EmbeddingGemma 2 ajustado, con cabecera NSFW, y SigLIP2 base como respaldo para NPU), clasificación de entidades nombradas para redacción de PII en 41 idiomas (mmBERT-small ajustado) y dos filtros de contenido explícito (ViT-base/16 y YOLOv8n).

Su relevancia radica en que agrupa en un solo lugar conversiones verificadas (el autor reporta coseno ≥ 0,999 para los embedders frente al modelo original) y con cuantización INT8, pensadas para ejecutarse en CPU, GPU o NPU de Windows mediante OpenVINO y DirectML, sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo de modelos: ViT (SigLIP2, ViT-base/16), transformer encoder para embeddings y NER (EmbeddingGemma 2, mmBERT-small), encoder-decoder para ASR (Whisper large-v3-turbo), CNN/transformer para OCR (PP-OCRv6/v5), detector YOLOv8n y red VAD (Silero) |
| Parametros totales | No disponible de forma agregada; el repositorio ocupa ~9 GB y los pesos suman ~6,55 GB |
| Parametros activos | No aplica (no hay arquitecturas MoE) |
| Longitud de contexto | No disponible; el embedder de visión admite 70/140/280 tokens y Whisper large-v3-turbo procesa ventanas de audio de hasta 30 s |
| Tipos de cuantizacion | INT8 (Whisper, embeddinggemma-2, nsfw-classifier dinámico), FP16 (embeddinggemma-2, NER), BF16 (tabla de tokens de embeddinggemma-2), FP32 (siglip2-base, nsfw-classifier para NPU/GPU) |
| Idiomas soportados | 41 idiomas en la carpeta `ner/`; ASR multilingüe mediante Whisper large-v3-turbo; OCR con reconocedores para coreano, cirílico, árabe, devanagari, tailandés, griego, tamil y telugu, además del principal; el resto de componentes, no disponible |
| Licencia | Mixta (`other` / `mixed`): Apache-2.0, MIT y AGPL-3.0 según la carpeta; el repositorio no añade términos propios |
| Formato de pesos | OpenVINO IR y ONNX |

Detalle por carpeta:

| Carpeta | Origen | Licencia | Tamano | Uso |
|---|---|---|---|---|
| `embeddinggemma-2/` | Celarvel/BetterRecall-Embedding-1.2 (ajustado desde google/embeddinggemma-2) | Apache-2.0 | 1,44 GB | Vectores de imagen y texto, ONNX fp16 e int8; `nsfw_head` etiqueta como safe, borderline o NSFW |
| `siglip2-base/` | google/siglip2-base-patch16-224 | Apache-2.0 | 2,26 GB | Embedder de respaldo para NPU; OpenVINO IR + ONNX FP32 |
| `whisper-large-v3-turbo/` | openai/whisper-large-v3-turbo | MIT | 822 MB | Voz a texto, OpenVINO IR con pesos INT8 |
| `silero-vad/` | snakers4/silero-vad v6.2.3 | MIT | 2 MB | Puerta de voz antes de Whisper |
| `nsfw-classifier/` | Falconsai/nsfw_image_detection | Apache-2.0 | 431 MB | Filtro NSFW ViT-base/16 (`normal`/`nsfw`) |
| `nsfw-detector/` | deepghs/nudenet_onnx | AGPL-3.0 | 12 MB | Detector YOLOv8n de partes del cuerpo a 640 px |
| `ocr/` | PaddlePaddle PP-OCRv6_small y PP-OCRv5 mobile | Apache-2.0 | 100 MB | Texto de pantalla: 1 detector, 1 reconocedor principal y 8 de escritura |
| `ner/` | Celarvel/BetterRecall-NER-2.0 (ajustado desde Wismut/nym-pii-multilingual-small) | MIT | 269 MB | Nombres y direcciones para redacción de PII en 41 idiomas |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: agrega conversiones de terceros generadas por los scripts en `Scripts/models` del proyecto BetterRecall, que descargan las revisiones fijadas de cada modelo upstream y verifican la equivalencia numérica de la salida (coseno ≥ 0,999 en los embedders). De los ocho componentes, dos tienen ajuste fino propio: `embeddinggemma-2`, ajustado a partir de google/embeddinggemma-2 (revisión `f9972ac2`) con una cabecera adicional `nsfw_head` que clasifica imágenes en safe, borderline o NSFW (las atribuciones de las imágenes de entrenamiento están en `ATTRIBUTION.csv`), y `ner`, ajustado a partir de Wismut/nym-pii-multilingual-small (mmBERT-small, revisión `4348999c`) para etiquetar nombres y direcciones.

El resto son idénticos a los originales, salvo por la conversión de formato: OpenVINO IR para el pipeline de inferencia y ONNX para compatibilidad, con cuantización INT8 aplicada a Whisper, al embedder y al clasificador NSFW (INT8 dinámico en CPU, FP32 en NPU/GPU). No hay información sobre el número de tokens de entrenamiento, la composición del dataset del ajuste fino ni el uso de RLHF o DPO. La innovación técnica está en la integración: un worker que selecciona grafos por dispositivo, re-benchmarkea en el primer arranque tras cambiar un modelo y aplica puertas en cascada (VAD antes de ASR, filtro NSFW sobre imagen y vector).

## Capacidades

- Reconocimiento de voz a texto con Whisper large-v3-turbo, precedido de detección de actividad de voz con Silero VAD v6.2.3.
- OCR de texto en pantalla con PP-OCRv6_small (detector y reconocedor principal) y PP-OCRv5 mobile para ocho escrituras adicionales.
- Embeddings multimodales de imagen y texto con ventanas de 70, 140 y 280 tokens en el preset de visión.
- Búsqueda semántica local sobre contenido capturado del escritorio, sin envío a la nube.
- Clasificación de entidades nombradas (nombres y direcciones) para redacción de PII.
- Clasificación de imágenes como safe, borderline o NSFW mediante tres vías: cabecera `nsfw_head`, ViT-base/16 y detección de partes del cuerpo con YOLOv8n.
- Inferencia sobre CPU, GPU y NPU mediante OpenVINO y DirectML.
- Multilingüismo parcial: 41 idiomas en NER, ASR multilingüe en Whisper, ocho escrituras no latinas en OCR.
- No hay soporte documentado de tool calling, agentes, modo de razonamiento ni generación de texto conversacional.

## Casos de uso

- Búsqueda semántica local de contenido en el escritorio: los vectores de imagen y texto de `embeddinggemma-2` permiten consultar capturas y texto OCR en lenguaje natural sin salir del equipo, con `siglip2-base` como alternativa en NPU incompatibles.
- Indexación de audio como fuente de memoria: `silero-vad` filtra silencio y música, y `whisper-large-v3-turbo` transcribe reuniones o notas de voz localmente con pesos INT8 para reducir el coste en CPU.
- Memoria de contenido textual en pantalla: el detector y los reconocedores de `ocr/` extraen texto de capturas, incluidos documentos en coreano, cirílico, árabe, devanagari, tailandés, griego, tamil y telugu, y alimentan la búsqueda semántica.
- Redacción automática de datos personales: la carpeta `ner/` identifica nombres y direcciones en 41 idiomas antes de exponer cualquier captura o transcripción, útil en flujos donde el usuario comparte el historial con terceros.
- Cribado de contenido explícito en el corpus personal: las tres vías NSFW (cabecera del embedder, ViT-base/16 y YOLOv8n) actúan como puerta antes de indexar la imagen, con precisión variable según el modelo.
- Despliegue en portátiles Windows con NPU: el empaquetado OpenVINO IR con variantes FP32 e INT8 y el fallback a SigLIP2 permite ejecutar el pipeline completo sin GPU dedicada.
- Reproducción de un entorno de inferencia: quien necesite reconstruir los artefactos puede ejecutar `Scripts/models/prepare_all.py`, que descarga las revisiones fijadas y valida la salida frente a los originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la verificación de conversión: coseno ≥ 0,999 en los embedders frente al modelo upstream.

## Requisitos de hardware

- VRAM y memoria: los pesos totales ascienden a unos 6,55 GB; la carga se hace por carpeta, de modo que el pico depende del componente activo. `embeddinggemma-2` ocupa 1,44 GB, `siglip2-base` 2,26 GB y `whisper-large-v3-turbo` 822 MB en INT8.
- GPU recomendadas: no hay una lista oficial. El empaquetado OpenVINO IR y DirectML permite ejecutar sobre GPU integradas, Arc, GeForce y Radeon; los modelos son de tamaño pequeño a medio, aptos para hardware de consumo.
- Compatibilidad con GPU de consumo: sí; el componente más pesado (`siglip2-base`, 2,26 GB en FP32) cabe en cualquier GPU con 4 GB o más, y el resto se adapta a equipos con NPU o CPU exclusiva.
- Opciones de despliegue: el worker de BetterRecall carga OpenVINO IR; `whisper-large-v3-turbo` está preparado para OpenVINO GenAI WhisperPipeline; las partes ONNX se pueden servir con cualquier runtime ONNX (DirectML, CPUExecutionProvider). No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI, al no tratarse de modelos generativos de texto.
- Latencia y throughput: no disponible; el worker re-benchmarkea sus dispositivos en el primer arranque tras cambiar un modelo.

## Comparativa con modelos similares

| Criterio | BetterRecall-models | Windows Recall | WhisperKit / Whisper.cpp | EmbeddingGemma 2 sin ajustar |
|---|---|---|---|---|
| Tipo | Paquete de artefactos de inferencia multimodal | Solución cerrada integrada en Windows | Runtime de ASR local | Modelo de embeddings burnt-in |
| Parametros | Cinco arquitecturas distintas en un repo de ~9 GB | No disponible | Variable segun variante de Whisper | Segun tamaño de EmbeddingGemma 2 |
| Contexto | 70/140/280 tokens en visión; 30 s de audio | No disponible | 30 s por ventana | No disponible |
| Rendimiento | Coseno ≥ 0,999 tras conversión; sin benchmarks | No disponible | Depende del backend | No disponible en esta ficha |
| Licencia | Mixta: Apache-2.0, MIT y AGPL-3.0 | Propietaria | MIT en Whisper base | Apache-2.0 |
| Disponibilidad | Descargable en Hugging Face y reconstruible con scripts | Solo en Copilot+ PCs | Repositorios públicos | Hugging Face |

No hay modelos directamente equivalentes con los que comparar el paquete completo; las alternativas son soluciones parciales (motores de ASR, embedders genéricos) o la propia característica cerrada de Windows.

## Limitaciones y advertencias

- Licencias mixtas: `nsfw-detector/` es AGPL-3.0 (la model card indica que, aunque deepghs/nudenet_onnx se etiqueta como Apache-2.0, el proyecto original NudeNet es AGPL-3.0, por lo que se distribuye como AGPL-3.0); integrar ese componente en un producto comercial exige revisar el cumplimiento. El código de BetterRecall se licencia como MIT (UI) y AGPL-3.0 (resto).
- La fotografía base es de terceros: el usuario no es el autor de siete de los ocho modelos y solo mantiene las conversiones; los fallos numéricos durante la conversión se declaran cubiertos con coseno ≥ 0,999, sin garantía de paridad exacta.
- `embeddinggemma-2` está ajustado para el dominio de capturas de pantalla personales; su comportamiento fuera de ese dominio no está medido.
- No hay benchmarks publicados, por lo que cualquier comparativa de calidad frente a los modelos originales es una inferencia.
- El texto de la model card contiene una instrucción de descarga con la ruta `lnminh1411/BetterRecall-models`, mientras que el ID real del repositorio es `Celarvel/BetterRecall-models`; conviene usar el ID de Hugging Face y verificar las rutas.
- Los sesgos y tasas de alucinación no están documentados. Los modelos de clasificación NSFW pueden producir falsos positivos sobre imágenes legítimas (capturas médicas o educativas), y la redacción NER puede dejar pasar PII fuera de su cobertura de 41 idiomas.
- El OCR y el ASR dependen de la calidad de la entrada: capturas a baja resolución, texto en columnas o audio con ruido degradan el resultado.
- La licencia del repositorio no añade términos propios; cada carpeta hereda la del modelo original, de modo que el conjunto no tiene una licencia unificada.
- No se dispone de datos de los idiomas soportados por los componentes distintos de NER, ASR y OCR.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Celarvel/BetterRecall-models
- Repositorio BetterRecall: https://github.com/lnminh1411/BetterRecall
- Scripts de conversión: https://github.com/lnminh1411/BetterRecall/tree/main/Scripts/models
- Licencias de BetterRecall: https://github.com/lnminh1411/BetterRecall/blob/main/LICENSING.md
- Embedding ajustado: https://huggingface.co/Celarvel/BetterRecall-Embedding-1.2
- Atribución de imágenes del embedder: https://huggingface.co/Celarvel/BetterRecall-Embedding-1.2/blob/main/ATTRIBUTION.csv
- NER ajustado: https://huggingface.co/Celarvel/BetterRecall-NER-2.0
- Modelo base del NER: https://huggingface.co/Wismut/nym-pii-multilingual-small
- Modelo base del embedder: https://huggingface.co/google/embeddinggemma-2
- Embedder de respaldo: https://huggingface.co/google/siglip2-base-patch16-224
- Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Silero VAD: https://github.com/snakers4/silero-vad
- Clasificador NSFW: https://huggingface.co/Falconsai/nsfw_image_detection
- Detector NSFW: https://huggingface.co/deepghs/nudenet_onnx
- OCR PaddlePaddle: https://github.com/PaddlePaddle/PaddleOCR
