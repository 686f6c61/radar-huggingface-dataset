# inference4j/trocr-base-handwritten

## Resumen

TrOCR base handwritten es un modelo de reconocimiento óptico de caracteres (OCR) especializado en lectura de texto manuscrito en inglés. Desarrollado originalmente por Microsoft (Li et al., 2021) y redistribuido aquí como exportación ONNX por inference4j, combina un codificador de imágenes ViT-base con un decodificador transformer que genera la transcripción token a token. El modelo resuelve un problema concreto: transcribir una línea de escritura manual en inglés a partir de una imagen, tarea en la que los enfoques clásicos de OCR basados en segmentación de caracteres rinden mal.

La versión publicada en este repositorio es una exportación a ONNX pensada para inference4j, una biblioteca de inferencia en Java. Conserva la arquitectura y los pesos del checkpoint original `microsoft/trocr-base-handwritten` (334M parámetros) y añade los ficheros ONNX necesarios para ejecutar el encoder, el decoder y el decoder con caché KV. Su relevancia práctica está en que permite integrar OCR manuscrito en aplicaciones Java sin depender de PyTorch en producción.

La longitud de contexto del decoder es de 512 posiciones, aunque en la práctica está pensada para líneas de texto, no para páginas completas; el pipeline recomendado segmenta primero las líneas de una página y luego las reconoce una a una.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (ViT-base encoder de 12 capas, hidden 768, + decoder de 12 capas, hidden 1024) |
| Parámetros totales | 334M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 posiciones en el decoder (`max_position_embeddings`) |
| Tipos de cuantización | No disponible (los pesos exportados están en float32) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model.onnx`, `decoder_with_past_model.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR de Li et al. (2021): un codificador ViT-base de 12 capas y dimensión oculta 768, inicializado desde BEiT, que procesa la imagen de la línea (redimensionada a 384 × 384) y produce una secuencia de 577 estados ocultos. Un decodificador de 12 capas y dimensión 1024, inicializado desde RoBERTa-large, genera la transcripción token a token condicionada en esos estados. El vocabulario es BPE byte-level de RoBERTa con 50.265 tokens. Los decodificadores se exportaron sin máscara de atención del encoder, ya que la imagen no lleva padding.

El entrenamiento original consta de dos fases: preentrenamiento sobre líneas de texto sintéticas (impresas y manuscritas) y ajuste fino posterior sobre la base de datos IAM Handwriting (657 escritores en inglés). No se documenta en la información disponible el uso de RLHF ni DPO. La exportación se realizó con Hugging Face Optimum mediante el modo `image-to-text-with-past`, y se verificó la coincidencia con el checkpoint PyTorch en 500 líneas del conjunto de test de IAM (mismos tokens con decodificación greedy, logits del primer paso dentro de 0.0003 y confianzas dentro de 0.0001). La precisión reportada por los autores originales es de 3.42 CER en IAM con beam search.

## Capacidades

- Reconocimiento de texto manuscrito en inglés a partir de una imagen de una sola línea.
- Generación de transcripciones token a token con decodificación greedy o beam search.
- Preprocesado integrado: redimensionado a 384 × 384 con interpolación bilineal y normalización con media y desviación 0.5.
- Soporte de inferencia con caché KV mediante el par `decoder_model.onnx` y `decoder_with_past_model.onnx`, lo que acelera la generación.
- Lectura de líneas de color: el checkpoint lee texto de tinta coloreada, aunque inference4j convierte a gris por precaución.
- Integración en pipelines de OCR: inference4j incluye `OcrPipeline`, que segmenta las líneas de una página antes de reconocerlas.
- API en Java: `TrOcrRecognizer.baseHandwritten()` y `recognizer.recognize(lineImage)`.
- No dispone de tool calling, capacidades de agentes, visión general más allá de OCR ni reconocimiento multilingüe.

## Casos de uso

- Digitalización de formularios manuscritos: dado un escaneo de una línea rellenada a mano (un campo de dirección, una firma legible, una respuesta breve), el modelo devuelve la transcripción, y el pipeline puede procesar el formulario campo a campo.
- Archivo de manuscritos históricos en inglés: para colecciones de cartas o notas del siglo XX en inglés, el modelo ofrece transcripción automática a nivel de línea con un CER reportado de 3.42 sobre IAM, suficiente para indexación y búsqueda.
- Extracción de datos en procesos administrativos: en pipelines de digitalización de documentos donde la escritura manual es frecuente, el modelo se integra en Java sin salir de la JVM, reduciendo la dependencia de Python en producción.
- Revisión de cheques o albaranes: para líneas cortas de importe o texto manuscrito en inglés, la ventana efectiva de 64 tokens del pipeline de inference4j es adecuada y el coste de inferencia por línea es bajo.
- Procesamiento batch en backend Java: inference4j permite ejecutar el reconocimiento dentro de servicios Java existentes, lo que evita desplegar un servidor Python aparte y simplifica el mantenimiento en entornos corporativos.
- Control de calidad con doble pasada: ejecutar el modelo con greedy y con beam search y marcar para revisión humana las líneas donde las dos transcripciones discrepan, aprovechando que el checkpoint ONNX se validó contra PyTorch con mismas salidas.
- Prototipado de OCR en aplicaciones de escritorio: el formato ONNX se ejecuta en CPU con ONNX Runtime sin GPU dedicada, lo que permite integrar OCR manuscrito en herramientas de escritorio con recursos limitados.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| CER en IAM (beam search, autores originales) | 3.42 |
| Coincidencia de tokens con PyTorch (500 líneas IAM, greedy, ONNX Runtime 1.28 en CPU) | 100 % |
| Diferencia máxima de logits en el primer paso | ≤ 0.0003 |
| Diferencia máxima de confianzas | ≤ 0.0001 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es específico de OCR y no genera texto libre.

## Requisitos de hardware

- El modelo tiene 334M parámetros en float32, lo que supone aproximadamente 1,3 GB de pesos si se cargan todas las partes en memoria.
- Cabe en GPU de consumo: RTX 4090, RTX 3090, RTX 3060 de 12 GB o superiores sobran para inferencia.
- Ejecutable en CPU con ONNX Runtime; la exportación se validó precisamente en CPU con ONNX Runtime 1.28.
- Opciones de despliegue: inference4j (Java), ONNX Runtime. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo vision-encoder-decoder y no un LLM de texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto decoder | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inference4j/trocr-base-handwritten | 334M | 512 | OCR manuscrito inglés | MIT | Hugging Face, ONNX |
| microsoft/trocr-base-handwritten | 334M | 512 | OCR manuscrito inglés | MIT | Hugging Face, PyTorch |
| microsoft/trocr-large-handwritten | No disponible | No disponible | OCR manuscrito inglés | MIT | Hugging Face |

La versión ONNX de inference4j reproduce el checkpoint PyTorch de Microsoft con la misma precisión en 500 líneas de IAM. La diferenciación está en el formato (ONNX frente a PyTorch) y en la librería de inferencia (inference4j frente a transformers). No se dispone de datos comparativos de rendimiento frente a modelos como TrOCR-large en la información proporcionada.

## Limitaciones y advertencias

- Solo reconoce inglés; no existe soporte multilingüe documentado.
- Está diseñado para líneas individuales, no para páginas completas: hay que segmentar las líneas antes (con `OcrPipeline` o un detector externo).
- El límite de 512 posiciones del decoder es amplio para una línea, pero la generación por defecto de transformers se corta a 20 tokens; inference4j usa 64 tokens por defecto, lo que conviene revisar para líneas muy largas.
- La base de datos IAM está publicada solo para investigación no comercial; aunque los pesos son MIT, el uso comercial debe evaluarse con cautela.
- Riesgo de alucinación en escritura muy degradada o ilegible: el modelo puede generar texto plausible donde no lo hay.
- Sesgos conocidos: entrenado con escritura inglesa de 657 escritores de IAM, por lo que su rendimiento en otras caligrafías o alfabetos es desconocido.
- El modelo convierte por precaución las líneas a gris en inference4j, lo que puede perder información en tintas de bajo contraste.
- La precisión reportada (3.42 CER) procede de beam search; con decodificación greedy variará.
- Validado con ONNX Runtime 1.28 en CPU; no hay datos de rendimiento en GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/inference4j/trocr-base-handwritten
- Modelo base original: https://huggingface.co/microsoft/trocr-base-handwritten
- Código y checkpoints originales: https://github.com/microsoft/unilm/tree/master/trocr
- Librería inference4j: https://github.com/inference4j/inference4j
- Paper TrOCR: https://arxiv.org/abs/2109.10282
- Base de datos IAM Handwriting: https://fki.tic.heia-fr.ch/databases/iam-handwriting-database
- Model card original: https://huggingface.co/microsoft/trocr-base-handwritten
