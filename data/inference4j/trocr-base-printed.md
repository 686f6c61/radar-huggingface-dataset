# inference4j/trocr-base-printed

## Resumen

`inference4j/trocr-base-printed` es una exportación a ONNX de `microsoft/trocr-base-printed`, un modelo transformer de reconocimiento óptico de caracteres (OCR) diseñado para leer una línea de texto impreso en inglés a partir de una imagen, con énfasis en recibos escaneados. Lo publica el proyecto inference4j, una librería de inferencia en Java, y se apoya en el checkpoint original de Microsoft presentado en el artículo TrOCR (Li et al., 2021).

El modelo resuelve el problema de transcribir texto líneaa línea: un codificador ViT-base procesa la imagen (redimensionada a 384 × 384) y un decodificador transformer de 12 capas genera la secuencia de tokens de forma autorregresiva usando un vocabulario RoBERTa byte-level BPE de 50.265 tokens. El checkpoint completo tiene 334 millones de parámetros y una longitud máxima de decodificación de 512 posiciones.

Es relevante porque ofrece una alternativa ONNX portable y verificada numéricamente frente al checkpoint PyTorch original (coincidencia de tokens en 500 líneas de test de IAM, con logits del primer paso dentro de 0,0001), pensada para integrarse en aplicaciones Java mediante inference4j sin depender del ecosistema Python. Se distribuye con licencia MIT y se reporta un F1 de 96,34 en la tarea 2 de SROIE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder-decoder (ViT-base de 12 capas, hidden 768, inicializado desde BEiT; decoder de 12 capas, hidden 1024, inicializado desde RoBERTa-large) |
| Parametros totales | 334 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 posiciones máximas en el decoder (`decoder.max_position_embeddings`); por defecto inference4j lee hasta 64 tokens por línea |
| Tipos de cuantizacion | No disponible (se distribuye en float32; el repo ocupa 2,7 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model.onnx`, `decoder_with_past_model.onnx`), float32 |

## Arquitectura y entrenamiento

TrOCR es un modelo encoder-decoder estándar de tipo transformer: el codificador es un ViT-base de 12 capas con dimensión oculta 768 que recibe la imagen de línea redimensionada a 384 × 384 (salida `[batch, 577, 768]`) y el decodificador es un transformer de 12 capas con dimensión oculta 1024 que genera texto token a token. La exportación ONNX separa el decodificador en dos grafos, `decoder_model.onnx` (primer paso) y `decoder_with_past_model.onnx` (pasos con caché KV), lo que permite generación autorregresiva eficiente sin recomputar estados pasados. El tokenizador es RoBERTa byte-level BPE con 50.265 tokens y los tokens especiales `<s>` (0), `<pad>` (1), `</s>` (2), `<unk>` (3) y `<mask>` (50264).

El entrenamiento original de Microsoft consistió en preentrenamiento sobre líneas sintéticas de texto impreso y manuscrito, seguido de ajuste fino sobre SROIE (recibos escaneados en inglés, ICDAR 2019), que se publicó con los términos de la competición y no bajo una licencia abierta estándar. La exportación se realizó con Hugging Face Optimum (`image-to-text-with-past`) y se validó frente al checkpoint PyTorch: los tokens generados son idénticos en las 500 líneas de test de IAM evaluadas (decodificación greedy, ONNX Runtime 1.28 en CPU), con logits del primer paso y confidencias dentro de 0,0001.

## Capacidades

- Reconocimiento de texto impreso en inglés a partir de una imagen de una línea (pipeline `image-to-text`).
- Lectura de recibos escaneados (SROIE) y texto impreso en general; no está especializado en manuscrito.
- Generación autoregresiva con caché KV (`decoder_with_past_model.onnx`) para decodificación secuencial eficiente.
- Entrada de imagen RGB redimensionada a 384 × 384, normalizada con media y desviación 0,5 por canal en formato channels-first.
- Integración nativa con inference4j en Java: clase `TrOcrRecognizer.basePrinted()` y `OcrPipeline` para procesar una página completa localizando líneas y reconociéndolas una a una.
- Soporte para decodificación greedy y beam search (la precisión reportada de 96,34 F1 en SROIE se obtuvo con beam search).
- No dispone de tool calling, capacidades de agente, visión general ni audio; su alcance es exclusivamente OCR de línea de texto impreso.

## Casos de uso

- Digitalización de recibos y facturas: el modelo transcribe cada línea de un recibo escaneado en inglés; combinado con un detector de líneas en `OcrPipeline`, se recomponen los campos del recibo para contabilidad o gasto corporativo.
- Extracción de datos para procesos financieros: alimentar un pipeline Java que lea documentos impresos línea a línea y extraiga importes, fechas e identificadores de comercio para auditoría.
- Indexación de archivos escaneados: procesar lotes de documentos impresos en inglés y generar texto buscable para un sistema de gestión documental, aprovechando su salida ONNX portable.
- Automatización de entrada de datos en aplicaciones Java de escritorio o servidor: inference4j ofrece una API directa sin servidor Python, adecuada para integrar OCR en un backend JVM existente.
- Validación y control de calidad de impresión: leer pruebas de impresión línea a línea y comparar la transcripción con el texto esperado para detectar defectos de trazado.
- Extracción de texto en entornos con recursos limitados: al ser ONNX ejecutable en CPU con ONNX Runtime, puede desplegarse en servidores sin GPU para volumen moderado de líneas.
- Procesamiento de formularios impresos estructurados: tras segmentar filas y campos con un detector, reconocer cada línea para poblar bases de datos.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| SROIE task 2 (F1) | 96,34 | Reportado por los autores de TrOCR, beam search |
| Concordancia con PyTorch | 100 % de tokens idénticos en 500 líneas IAM | Decodificación greedy, ONNX Runtime 1.28 en CPU |
| Diferencia de logits primer paso | < 0,0001 | Frente al checkpoint PyTorch |
| Diferencia de confidencias | < 0,0001 | Frente al checkpoint PyTorch |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo es específico de OCR y estas métricas no son aplicables.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,3-1,5 GB para los 334 M de parámetros más overhead de activaciones; el repositorio ocupa 2,7 GB por incluir todos los grafos ONNX.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM efectiva; RTX 3050, RTX 4060 o superiores son suficientes. A100/H100 no son necesarias y resultarían sobredimensionadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna con 4 GB o más; también funciona en CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (validado en versión 1.28), inference4j para Java como vía principal, y cualquier runtime compatible con ONNX (por ejemplo, servidores de inferencia ONNX). No se indica soporte directo en vLLM, llama.cpp, Ollama o TGI para este checkpoint ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; el procesamiento es secuencial por línea y depende del hardware y de aplicar o no caché KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de decodificación | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inference4j/trocr-base-printed (este) | 334 M | 512 posiciones (64 tokens por defecto en inference4j) | SROIE task 2: 96,34 F1; validado frente a PyTorch en 500 líneas IAM | MIT | ONNX en Hugging Face, vía inference4j |
| microsoft/trocr-base-printed | 334 M | 512 posiciones | Idéntico al checkpoint original (el exportado coincide en tokens) | MIT (unilm) | PyTorch en Hugging Face y código en unilm |
| microsoft/trocr-large-printed | No disponible en la información | No disponible | No disponible | MIT (unilm) | PyTorch en Hugging Face |
| TrOCR small (handwritten/printed) | No disponible en la información | No disponible | No disponible | MIT (unilm) | PyTorch en Hugging Face |

La información proporcionada solo permite comparar con el checkpoint original de Microsoft del que deriva; el resto de variantes de la familia TrOCR no dispone de datos de especificaciones ni de rendimiento en esta ficha.

## Limitaciones y advertencias

- Alcance restringido a inglés impreso: no cubre manuscrito ni otros idiomas en la versión `printed`.
- Entrada limitada a una sola línea por inferencia; el procesamiento de páginas requiere un detector de líneas previo (como el que ofrece `OcrPipeline`).
- Redimensionado a 384 × 384 sin mantener la relación de aspecto: líneas muy largas o con fuentes muy pequeñas pueden perder detalle.
- Riesgo de alucinación de caracteres: como todo modelo generativo, puede producir transcripciones plausibles pero incorrectas en imágenes de baja calidad o con ruido; conviene verificar en documentos críticos.
- Límite de longitud: por defecto en Hugging Face `generate` se corta a 20 tokens, lo que trunca líneas largas; inference4j amplía el límite a 64 tokens, pero la longitud máxima de posición es 512.
- Manejo de color: inference4j convierte cada línea a escala de grises porque los checkpoints pequeños de TrOCR fallan con tinta de color; el checkpoint base sí lee líneas en color, pero la vía por defecto es en gris.
- Datos de entrenamiento con posible sesgo: el ajuste fino sobre SROIE (recibos en inglés) condiciona el comportamiento hacia ese dominio; SROIE se publicó bajo los términos de la competición ICDAR 2019 y no bajo una licencia abierta estándar, por lo que conviene verificar su idoneidad para uso comercial.
- Licencia MIT del checkpoint: el model card ascendente no declara licencia propia y la MIT proviene del repositorio unilm de Microsoft; conviene revisar los términos antes de redistribuir.
- Sin soporte cuantizado: el checkpoint se distribuye en float32 sin versiones cuantizadas, lo que implica mayores requisitos de memoria y cómputo que variantes int8.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/inference4j/trocr-base-printed
- Modelo base: https://huggingface.co/microsoft/trocr-base-printed
- Código y checkpoints originales (Microsoft unilm, TrOCR): https://github.com/microsoft/unilm/tree/master/trocr
- Licencia del repositorio unilm: https://github.com/microsoft/unilm/blob/master/LICENSE
- Artículo TrOCR (Li et al., 2021): https://arxiv.org/abs/2109.10282
- Librería inference4j: https://github.com/inference4j/inference4j
- Competición SROIE (ICDAR 2019): https://rrc.cvc.uab.es/?ch=13
