# inference4j/trocr-small-printed

## Resumen

TrOCR small (printed) en formato ONNX es una exportación del modelo `microsoft/trocr-small-printed` de Microsoft, un transformer vision-encoder-decoder de 62 millones de parámetros diseñado para reconocer una única línea de texto impreso en inglés a partir de una imagen. El modelo combina un encoder de imagen DeiT-small (12 capas, dimensión oculta 384) con un decoder de 6 capas (dimensión oculta 256) inicializado desde MiniLM, que genera el texto token a token.

La exportación la firma `inference4j`, una biblioteca de inferencia para Java, y se distribuye con los grafos ONNX listos para ejecutarse sin PyTorch: `encoder_model.onnx`, `decoder_model.onnx` y `decoder_with_past_model.onnx` con caché KV. Su licencia MIT y su tamaño reducido (0,4 GB de repositorio) lo hacen útil para integrar OCR de texto impreso, y en particular de recibos, en aplicaciones Java con dependencias ligeras.

Su relevancia es práctica: permite añadir reconocimiento de líneas impresas en un pipeline Java sin recurrir a servicios externos, con una fidelidad numérica certificada frente al checkpoint original de PyTorch (logits del primer paso dentro de 0,0003 y los mismos tokens en las 500 líneas de test IAM evaluadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (DeiT-small encoder + decoder transformer de 6 capas) |
| Parametros totales | 62 millones |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Entrada de imagen de 384 x 384 píxeles; `decoder.max_position_embeddings` = 512; inferencia4j genera hasta 64 tokens por línea |
| Tipos de cuantizacion | No disponible (la exportación se presenta en float32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model.onnx`, `decoder_with_past_model.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR presentada por Li et al. (2021): un encoder de visión tipo DeiT-small con 12 capas y dimensión oculta 384 procesa la imagen de la línea (redimensionada a 384 x 384, normalizada con media y desviación estándar 0,5) y produce un `last_hidden_state` de forma `[batch, 578, 384]`. Un decoder de 6 capas y dimensión oculta 256, inicializado desde MiniLM, consume ese estado y genera la secuencia de texto autorregresivamente, empezando por el token `</s>` (id 2) y deteniéndose al producirlo de nuevo. El tokenizador es SentencePiece Unigram con 64.002 piezas.

El entrenamiento original de Microsoft combinó un preentrenamiento sobre líneas sintéticas de texto impreso y manuscrito seguido de un ajuste fino sobre SROIE (recibos ingleses escaneados del ICDAR 2019). La exportación a ONNX se realizó con Hugging Face Optimum bajo la tarea `image-to-text-with-past`, separando el decoder del primer paso del decoder con caché KV (`decoder_with_past_model.onnx`). La conversión reproduce los mismos tokens que el checkpoint PyTorch en las 500 líneas del conjunto de test de IAM con decodificación greedy. Un detalle operativo importante: el checkpoint se ajustó sobre escaneos en escala de grises, por lo que la librería convierte previamente cada línea a gris (equivale a `Image.convert("L")` replicado en los tres canales) antes de normalizar.

## Capacidades

- Reconocimiento de texto impreso en inglés de una sola línea, con especialización en recibos escaneados.
- Generación de texto token a token mediante decoder autorregresivo con decodificación greedy o beam search (el autor reporta 95,86 F1 en SROIE tarea 2 con beam search).
- Inferencia directa en Java a través de `TrOcrRecognizer` y de un `OcrPipeline` que segmenta las líneas de una página antes de pasarlas al reconocedor.
- Ejecución sobre ONNX Runtime (probado en CPU con ONNX Runtime 1.28).
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo puramente de reconocimiento de imagen a texto.
- Sin capacidades multilingües fuera del inglés, ni visión general más allá de la lectura de líneas, ni audio, ni modo de razonamiento explícito.

## Casos de uso

- Extracción de líneas de recibos y facturas escaneadas: el pipeline `OcrPipeline` detecta las líneas de una página y el modelo reconoce cada una; está ajustado específicamente sobre SROIE, el corpus de recibos ingleses de ICDAR 2019, por lo que encaja en el dominio de los documentos de compra.
- Digitalización de formularios impresos en inglés: se segmentan los campos como líneas individuales y se reconocen con `TrOcrRecognizer.smallPrinted()`, integrando el resultado en sistemas de gestión documental Java.
- Automatización de la entrada de datos en back office: lectura de tickets de caja o comprobantes en un servicio Java sin salida a la nube, reduciendo la dependencia de APIs externas de OCR.
- Procesamiento masivo en lote con CPU: al ser ONNX de 62 M de parámetros y float32, puede ejecutarse en varios hilos de ONNX Runtime para digitalizar archivos históricos de documentos impresos en inglés.
- Microservicio embebido en una aplicación Java: la librería inference4j permite añadir OCR a un servicio existente con unas pocas líneas de código, sin infraestructura Python.
- Validación de calidad de escaneos: reconocer la misma línea con y sin preprocesado en gris sirve para detectar documentos con tinta de color o papel amarillento, que este checkpoint lee de forma incorrecta.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Contexto |
|---|---|---|---|
| SROIE task 2 | F1 | 95,86 | Reportado por los autores de TrOCR con beam search |
| IAM (500 líneas de test) | Coincidencia de tokens ONNX vs. PyTorch | 500/500 | Decodificación greedy, ONNX Runtime 1.28 en CPU |
| IAM (primer paso) | Diferencia de logits | < 0,0003 | ONNX frente a PyTorch |
| IAM (primer paso) | Diferencia de confianzas | < 0,0001 | ONNX frente a PyTorch |

## Requisitos de hardware

- VRAM estimada: el modelo tiene 62 millones de parámetros en float32; los pesos ocupan aproximadamente 250 MB, más las activaciones del encoder (estado de 578 x 384 por elemento del batch) y la caché KV del decoder. Cabe holgadamente en cualquier GPU con 1-2 GB libres, y funciona en CPU.
- GPU recomendadas: no requiere GPU dedicada; se ejecuta en CPU con ONNX Runtime. En GPU, cualquier tarjeta con 2 GB o más de VRAM (GTX 1050 Ti, RTX 2060, RTX 4090, A100, H100) es sobrada.
- Cabe en GPU de consumo: sí, en práctica cualquier GPU de consumo moderna, y también en Raspberry Pi o dispositivos con CPU multi-núcleo.
- Opciones de despliegue: ONNX Runtime (probado con la versión 1.28 en CPU), biblioteca inference4j para Java. No hay distribuciones GGUF, ni soporte documentado en vLLM, Ollama o TGI.
- Latencia y throughput: no se han publicado datos de latencia o throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| inference4j/trocr-small-printed (ONNX) | 62 M | 384 x 384 px, 64 tokens de salida por defecto en inference4j | MIT | Hugging Face, ONNX | Exportación ONNX del checkpoint de Microsoft para Java |
| microsoft/trocr-small-printed (PyTorch) | 62 M | 384 x 384 px, 20 tokens por defecto en `generate` | MIT | Hugging Face, PyTorch/fairseq | Modelo base original; requiere entorno Python |
| microsoft/trocr-base-printed | No disponible | No disponible | MIT | Hugging Face | Variante de mayor tamaño no incluida en la información de esta ficha |
| microsoft/trocr-large-printed | No disponible | No disponible | MIT | Hugging Face | Variante de mayor tamaño no incluida en la información de esta ficha |

## Limitaciones y advertencias

- Solo reconoce inglés y solo texto impreso de una línea; no cubre manuscrito ni otra lengua.
- El checkpoint se ajustó sobre escaneos en escala de grises: misread líneas con tinta azul o papel amarillento. inference4j convierte cada línea a gris antes de inferir; si se ejecutan los grafos directamente, debe aplicarse el mismo paso.
- La generación de Hugging Face se detiene por defecto a 20 tokens e trunca líneas largas; inference4j lee hasta 64 tokens por defecto.
- Riesgo de alucinación inherente a un decoder autorregresivo: puede producir caracteres plausibles pero incorrectos en imágenes de baja calidad o con ruido.
- La imagen se redimensiona a 384 x 384 sin conservar la relación de aspecto, lo que distorsiona líneas muy anchas o muy cortas.
- Licencia MIT, pero los datos de ajuste (SROIE, ICDAR 2019) se distribuyen bajo los términos de la competición, no bajo una licencia abierta estándar; conviene comprobar la idoneidad para el uso comercial previsto.
- La model card del modelo original de Microsoft no declara licencia propia; la MIT procede del repositorio unilm.
- El modelo en Hugging Face tiene 0 descargas y 0 me gusta, lo que indica que aún no cuenta con validación de la comunidad.
- En producción conviene añadir segmentación de líneas previa, ya que el modelo no procesa páginas completas por sí solo.

## Enlaces

- https://huggingface.co/inference4j/trocr-small-printed
- https://huggingface.co/microsoft/trocr-small-printed
- https://github.com/inference4j/inference4j
- https://github.com/microsoft/unilm/tree/master/trocr
- https://arxiv.org/abs/2109.10282
- https://rrc.cvc.uab.es/?ch=13
- https://github.com/microsoft/unilm/blob/master/LICENSE
