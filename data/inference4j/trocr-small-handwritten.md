# inference4j/trocr-small-handwritten

## Resumen

TrOCR small (handwritten) en formato ONNX es una exportación del punto de control `microsoft/trocr-small-handwritten` de Microsoft, realizado por inference4j para su uso en la biblioteca Java de inferencia inference4j. El modelo es un encoder-decoder de visión y texto que reconoce una única línea de texto manuscrito en inglés a partir de una imagen, transcribiéndola token a token. Es una herramienta de OCR específica para líneas (no para páginas completas), pensada para integrarse en pipelines que primero detectan las líneas y luego las reconocen.

El modelo base combina un encoder DeiT-small de 12 capas con un decoder de 6 capas inicializado desde MiniLM, sumando unos 62 millones de parámetros. Fue preentrenado con líneas de texto impreso y manuscrito sintéticas y ajustado posteriormente con el conjunto IAM Handwriting Database. Su relevancia práctica radica en su tamaño reducido (el repositorio ONNX ocupa unos 0,4 GB en float32) y en la disponibilidad de grafos ONNX con caché KV, lo que facilita la inferencia en CPU y en entornos JVM sin dependencias de Python.

Esta ficha se centra en la exportación ONNX del autor inference4j, que mantiene la arquitectura del modelo original de Microsoft e incluye utilidades específicas para la preprocesar imágenes (conversión a escala de grises y normalización) y para la decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (Transformer): encoder DeiT-small de 12 capas y hidden 384; decoder de 6 capas y hidden 256 inicializado desde MiniLM |
| Parametros totales | ~62M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 posiciones máximas del decoder (`decoder.max_position_embeddings`); inferencia por defecto hasta 64 tokens en inference4j |
| Tipos de cuantizacion | Float32 (ONNX); no se indica cuantización adicional |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model.onnx`, `decoder_with_past_model.onnx`) + `config.json`, `generation_config.json`, `preprocessor_config.json`, `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR descrita por Li et al. (2021): un encoder de imágenes DeiT-small de 12 capas con dimensión oculta 384 procesa la entrada de 384 x 384 píxeles y produce una secuencia de 578 estados ocultos; un decoder Transformer de 6 capas con dimensión oculta 256, inicializado desde MiniLM, genera la transcripción token a token de forma autorregresiva. El tokenizador es SentencePiece Unigram con 64.002 piezas y tokens especiales como `<s>` (0), `<pad>` (1), `</s>` (2) y `<unk>` (3). Los grafos ONNX exportados con Hugging Face Optimum (`image-to-text-with-past`) incluyen dos variantes del decoder: una para el primer paso y otra con caché KV para los pasos posteriores, lo que acelera la generación.

El entrenamiento del modelo original consistió en un preentrenamiento con líneas sintéticas de texto impreso y manuscrito, seguido de ajuste fino con el conjunto IAM Handwriting Database, que contiene escritura manuscrita en inglés de 657 escritores. No se indica en la información disponible si hubo etapas de RLHF o DPO. El exportador (inference4j) aporta dos detalles de uso: la imagen debe convertirse a escala de grises antes de la inferencia (el punto de control fue ajustado con escaneos grises y falla con tinta azul o papel amarillento) y, por defecto, se generan hasta 64 tokens (frente a los 20 de la configuración `generate` de Hugging Face), lo que evita truncar líneas largas. La concordancia con el punto de control original en PyTorch sobre 500 líneas del conjunto de prueba IAM es prácticamente idéntica en decodificación voraz.

## Capacidades

- Reconocimiento de texto manuscrito en inglés para una única línea de imagen.
- Generación de texto a partir de imagen (pipeline `image-to-text`) con encoder de visión y decoder autorregresivo.
- Normalización y preprocesamiento de imagen integrados en la biblioteca inference4j (redimensionado a 384 x 384, normalización con media y desviación 0,5).
- Uso de caché KV en el decoder para acelerar la generación más allá del primer token.
- No incluye capacidades de detección de líneas o de páginas completas; el pipeline debe segmentar previamente las líneas.
- No se indica soporte de tool calling, agentes, razonamiento multi-paso, visión general (solo OCR de líneas) ni capacidades multilingües más allá del inglés.

## Casos de uso

- Digitalización de formularios manuscritos: el modelo reconoce cada línea tras un paso previo de segmentación (por ejemplo, con el pipeline `OcrPipeline` de inference4j) y resulta adecuado para formularios con campos de texto claro.
- Indexación de archivos históricos escaneados: convierte líneas de manuscritos en inglés en texto indexable para búsqueda y preservación, siempre que las imágenes se conviertan a escala de grises como especifica el autor.
- Verificación de firmas o inscripciones en la industria: como etapa de lectura de texto breve en vision artificial embarcada, su tamaño (~62M) y la ejecución ONNX en CPU permiten desplegar reconocimiento de líneas sin GPU.
- Integración en aplicaciones Java empresariales: la biblioteca inference4j permite incorporar OCR de líneas en servicios JVM sin depender de Python, gracias a los grafos ONNX y a la API `TrOcrRecognizer.smallHandwritten()`.
- Procesamiento por lotes de cartas y notas: con la ventana de 512 posiciones y la generación por defecto de 64 tokens por línea, puede procesar conjuntos de líneas de forma secuencial en CPU para digitalizar correo o notas breves.
- Asistencia a la accesibilidad: transcripción de notas manuscritas cortas introducidas mediante escáner o cámara como entrada a sistemas de texto a voz, usando el pipeline OcrPipeline para el reconocimiento de línea.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| CER en IAM test | 4,22 | Informado por los autores de TrOCR (beam search) |
| Concordancia con PyTorch | Mismos tokens en 500 líneas de test IAM | Decodificación voraz, ONNX Runtime 1.28 en CPU; logits del primer paso dentro de 0,0008 |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25 GB en float32 (62M parámetros) más los buffers de activaciones, inferior a 1 GB en la práctica.
- GPU recomendadas: no es necesaria GPU; cualquier GPU con más de 1 GB de memoria puede ejecutarlo (RTX 4090, A100, H100, T4, etc.).
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos ~1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), biblioteca inference4j para Java; el punto de control original de Microsoft puede ejecutarse con Transformers de Hugging Face. No hay conversión a GGUF ni soporte de llama.cpp/Ollama indicado en la información, ya que es un modelo de imagen a texto.
- Latencia y throughput estimados: no disponibles de forma explícita; el autor informa de que la decodificación voraz sobre 500 líneas IAM se ejecutó con ONNX Runtime 1.28 en CPU sin incidencias, y la caché KV acelera los pasos posteriores al primero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inference4j/trocr-small-handwritten (ONNX) | ~62M | 512 posiciones decoder | CER 4,22 en IAM | MIT | ONNX, inference4j |
| microsoft/trocr-small-handwritten | ~62M | 512 posiciones decoder | CER 4,22 en IAM | MIT | PyTorch (Transformers) |
| microsoft/trocr-base-handwritten | ~334M | no disponible en la información | no disponible en la información | MIT | PyTorch (Transformers) |
| inference4j/trocr-small-printed (ONNX) | ~62M | 512 posiciones decoder | no disponible en la información | MIT | ONNX, inference4j |

La tabla compara variantes de la familia TrOCR; no se dispone de datos de otros comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo reconoce una línea de texto por imagen; no realiza detección de líneas ni de páginas completas.
- Entrenado en inglés: no se garantiza respuesta ante otros idiomas.
- Depende de escaneos en escala de grises: falla con tinta azul o papel amarillento si no se convierte la imagen a gris antes de la inferencia.
- La longitud máxima del decoder es de 512 posiciones y la generación por defecto de inference4j se limita a 64 tokens; líneas extremadamente largas pueden truncarse.
- El conjunto de ajuste IAM está publicado únicamente para investigación no comercial, aunque los pesos son MIT; conviene revisar si el uso comercial encaja con las restricciones del conjunto de datos.
- La model card de Microsoft no declara licencia propia; el autor de la exportación fundamenta la licencia MIT en el repositorio unilm de Microsoft.
- Al ser un modelo pequeño (62M), puede presentar errores en escrituras muy cursivas, caracteres poco comunes o calidad de imagen baja; no se dispone de datos sobre tasas de alucinación (tarea de transcripción, no de generación abierta).
- Si se ejecutan los grafos ONNX directamente, hay que replicar el preprocesamiento exacto (redimensionado bicúbico a 384 x 384, normalización `pixel / 127.5 - 1` en formato channels-first) y omitir los ids de 64.002 a 64.043 sin pieza.

## Enlaces

- [Hugging Face: inference4j/trocr-small-handwritten](https://huggingface.co/inference4j/trocr-small-handwritten)
- [Modelo base: microsoft/trocr-small-handwritten](https://huggingface.co/microsoft/trocr-small-handwritten)
- [Paper TrOCR (arXiv:2109.10282)](https://arxiv.org/abs/2109.10282)
- [Código y checkpoints originales: microsoft/unilm/trocr](https://github.com/microsoft/unilm/tree/master/trocr)
- [Licencia del repositorio unilm](https://github.com/microsoft/unilm/blob/master/LICENSE)
- [Biblioteca inference4j](https://github.com/inference4j/inference4j)
- [IAM Handwriting Database](https://fki.tic.heia-fr.ch/databases/iam-handwriting-database)
