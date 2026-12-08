# masahiroid/manga-ocr-base-coreml

## Resumen

manga-ocr-base-coreml es una conversión no oficial a Core ML del modelo kha-white/manga-ocr-base, un sistema de reconocimiento óptico de caracteres (OCR) especializado en texto de bocadillos de manga en japonés. El autor de la conversión es masahiroid, y el modelo original pertenece a kha-white. El objetivo es permitir la inferencia directa en dispositivos iOS y macOS sin depender de PyTorch ni de Python en tiempo de ejecución, aprovechando el framework Core ML y la Neural Engine de Apple.

La arquitectura combina un codificador ViT que procesa imágenes RGB de 224x224 píxeles y un decodificador BERT de solo 2 capas que genera texto de forma autorregresiva a nivel de carácter. Al ser un decodificador tan superficial, el autor prescinde de caché KV y aun así mantiene velocidades prácticas, lo que simplifica la implementación en el dispositivo.

El modelo es relevante para desarrolladores de aplicaciones de lectura de manga, traducción automática de cómics y accesibilidad, porque ofrece un OCR ligero (unos 0,3 GB de repositorio) que cabe en un iPhone o un Mac y se distribuye en formato safetensors dentro de paquetes .mlpackage, evitando el pickle del modelo original. La licencia es Apache 2.0 y el contexto lingüístico se limita a japonés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ViT + decodificador BERT de 2 capas (image-to-text, autorregresivo a nivel de carácter) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el decodificador se compila con longitud de secuencia fija de 32 o 64 tokens |
| Tipos de cuantizacion | FP16 (todos los .mlpackage son fp16); no se documentan otras precisiones |
| Idiomas soportados | japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML .mlpackage (encoder y decoder por separado); el repositorio declara safetensors como formato de procedencia |
| Entrada de imagen | 224x224 RGB fija |
| Tamano del repositorio | 0,3 GB |
| Encoder | ~164 MB |
| Decoder seq32 | ~46 MB |
| Decoder seq64 | ~46 MB |
| Tokenizer | BertJapaneseTokenizer (basado en cl-tohoku/bert-base-japanese-char-v2), a nivel de carácter |
| Tokens especiales | decoder_start_token_id=2, eos_token_id=3, pad_token_id=0 |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema del modelo original: un codificador ViT transforma la imagen normalizada a 224x224 en un conjunto de estados ocultos, y un decodificador BERT de dos capas genera la secuencia de caracteres de forma autorregresiva. La conversión a Core ML separa ambos componentes en paquetes independientes, con el decodificador disponible en dos variantes de longitud de secuencia (32 y 64) para cubrir líneas de texto cortas y largas. La decodificación es greedy y sin caché KV, algo viable precisamente por la escasa profundidad del decodificador.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada; esos detalles corresponden al modelo original kha-white/manga-ocr-base y no se reproducen aquí. La innovación técnica de esta conversión es de ingeniería: sustituir el pytorch_model.bin original por pesos safetensors dentro de .mlpackage, fijar las formas de entrada para optimizar la ejecución en Neural Engine y verificar que la secuencia de tokens generada por Core ML coincide exactamente con la de model.generate() de PyTorch en dos imágenes de prueba.

## Capacidades

- Reconocimiento de texto japonés en imágenes, especialmente texto de bocadillos de manga, con salida a nivel de carácter.
- Conversión image-to-text dentro del pipeline de Hugging Face.
- Ejecución nativa en iOS y macOS mediante Core ML, sin dependencia de PyTorch en inferencia.
- Procesamiento de líneas cortas y largas gracias a los dos decodificadores (secuencia 32 y 64).
- Manejo de etiquetas en japonés e inglés en el tokenizer y en la metadata del modelo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.
- No se documenta capacidad multilingüe más allá del japonés y el inglés.

## Casos de uso

- Lectura de manga en el iPhone: la aplicación captura el bocadillo con la cámara, redimensiona a 224x224, ejecuta el encoder y el decoder en Core ML y muestra el texto reconocido en pantalla sin conexión a red.
- Traducción automática de cómics: el OCR extrae el texto japonés en el dispositivo y lo pasa a un motor de traducción local o remoto, reduciendo la latencia y evitando enviar imágenes a servidores externos.
- Accesibilidad para personas con discapacidad visual: la app lee en voz alta el contenido de los bocadillos usando el texto generado por el modelo y el sintetizador de voz del sistema.
- Digitalización de colecciones: un pipeline en macOS procesa páginas escaneadas por lotes, detecta regiones de texto y ejecuta el OCR para generar transcripciones indexables.
- Herramientas de estudio de japonés: superponer furigana o definiciones sobre el texto reconocido en un lector de manga, aprovechando la salida a nivel de carácter.
- Aplicaciones de catalogación y búsqueda: indexar el texto de un catálogo de manga para permitir búsquedas por diálogo o personaje sin subir las imágenes a la nube.
- Prototipado rápido en macOS: usar los .mlpackage con Core ML Tools para validar la integración antes de portar la app a iOS, gracias a la separación encoder/decoder y a las formas fijas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es cualitativa: en dos imágenes de prueba generadas ("瑠璃色の空" y "ありがとうございます"), la secuencia de tokens producida por Core ML coincide exactamente con la de PyTorch model.generate().

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo está pensado para memoria unificada de Apple. El encoder ocupa ~164 MB y cada decoder ~46 MB en FP16, por lo que el conjunto ronda los 250 MB de pesos.
- GPU recomendadas: Neural Engine de chips Apple A-series y M-series; también funciona en CPU y GPU de Apple vía Core ML.
- Cabe en GPU de consumo: sí, en cualquier iPhone o Mac reciente con Core ML; no está orientado a GPUs NVIDIA.
- Opciones de despliegue: Core ML (Core ML Tools, Xcode), ejecución en iOS/macOS; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo indica que la decodificación greedy sin caché KV alcanza velocidad práctica gracias a las 2 capas del decodificador.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| masahiroid/manga-ocr-base-coreml | ViT + BERT 2 capas, Core ML | Secuencia fija 32/64 | ja, en | Apache 2.0 | Hugging Face, .mlpackage |
| kha-white/manga-ocr-base | ViT + BERT 2 capas, PyTorch | no disponible | ja, en | Apache 2.0 | Hugging Face, pytorch_model.bin |
| OCR genéricos tipo Tesseract | Motores clásicos de OCR | no aplica | múltiples | Apache 2.0 | Amplia |

La comparación directa con otros OCR especializados en manga no está disponible en la información proporcionada. Frente al modelo original, la diferencia principal es el formato de despliegue (Core ML frente a PyTorch) y la eliminación del pickle; el rendimiento de reconocimiento debería ser equivalente al del modelo base, según la verificación de coincidencia de tokens.

## Limitaciones y advertencias

- Es una conversión no oficial: no cuenta con el respaldo del autor original y puede no recibir mantenimiento.
- El alcance es OCR de texto japonés en imágenes de manga; no es un modelo de propósito general ni un sistema de visión amplio.
- La longitud de salida está limitada por la longitud de secuencia fija del decodificador (32 o 64 tokens), lo que puede truncar líneas largas.
- La decodificación es greedy y sin caché KV, lo que limita estrategias de muestreo y puede afectar a la calidad en casos ambiguos.
- Riesgo de errores de reconocimiento en tipografías no vistas, texto vertical, ruido de escaneo o bocadillos con arte superpuesto; no se documentan métricas de error.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse sobre manga japonés puede fallar con registros lingüísticos distintos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- La validación reportada es muy reducida (dos imágenes), por lo que no hay garantía de equivalencia con PyTorch en todos los casos.
- Requiere preprocesado de imagen idéntico al del modelo original (ViTImageProcessor, 224x224) para obtener resultados correctos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/manga-ocr-base-coreml
- Modelo base original: https://huggingface.co/kha-white/manga-ocr-base
- README en japonés: https://huggingface.co/masahiroid/manga-ocr-base-coreml/blob/main/README.ja.md
- Documento de seguridad: https://huggingface.co/masahiroid/manga-ocr-base-coreml/blob/main/SECURITY.md
- Herramienta de auditoría model-audit-lite: https://github.com/masahiroid/model-audit-lite
- Tokenizer de referencia: https://huggingface.co/cl-tohoku/bert-base-japanese-char-v2
