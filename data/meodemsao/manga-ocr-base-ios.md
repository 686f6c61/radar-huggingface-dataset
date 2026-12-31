# meodemsao/manga-ocr-base-ios

## Resumen

`meodemsao/manga-ocr-base-ios` es una conversión para iOS del modelo de OCR japonés `kha-white/manga-ocr-base`, pensada para leer texto japonés en cómics (manga) directamente en el dispositivo. El autor, meodemsao, lo publica como artefacto auxiliar de su aplicación Mangabble para iPhone, con el encoder convertido a Core ML y el decoder exportado a ONNX en fp16.

Técnicamente no es un modelo nuevo: los pesos no se han reentrenado. Se trata de un empaquetado de inferencia (image-to-text) que toma imágenes de 224×224 píxeles y produce texto japonés, con el objetivo de ejecutar OCR de manga sin conexión y sin depender de servidores. Su relevancia es práctica: facilita el despliegue en Apple Silicon/iOS de un pipeline OCR ya existente, con dos artefactos listos para integrar en una app nativa.

El repositorio ocupa 0,4 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer para image-to-text (heredada de kha-white/manga-ocr-base); encoder en Core ML, decoder en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Decoder en fp16; encoder convertido a Core ML (precisión no especificada) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`encoder.mlpackage/`) y ONNX (`decoder_model_fp16_fixed.onnx`) |

## Arquitectura y entrenamiento

El modelo es una conversión de formato del OCR japonés `kha-white/manga-ocr-base`, un modelo image-to-text de tipo encoder-decoder. El encoder recibe `pixel_values` con forma 1×3×224×224 y devuelve `last_hidden_state`; el decoder genera la secuencia de texto japonés a partir de esa representación. El encoder se ha convertido a Core ML (`.mlpackage`) y el decoder se ha exportado a ONNX en fp16, con 12 objetivos de operaciones `Cast` modificados de float32 a float16 para corregir incompatibilidades de tipos en la exportación.

No se ha realizado ningún reentrenamiento: los cambios respecto al original son únicamente de formato y de corrección de casts. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; esos detalles corresponden al modelo base `kha-white/manga-ocr-base`, no documentados en esta ficha.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de manga en japonés, con salida de texto.
- Procesamiento de imágenes de entrada de 224×224 píxeles mediante encoder Core ML.
- Generación de texto japonés mediante decoder ONNX en fp16.
- Ejecución en dispositivo (on-device) en iOS, sin necesidad de servidor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al japonés.

## Casos de uso

- Lectura de manga en una app de iPhone: el encoder Core ML procesa cada viñeta o bocadillo en el dispositivo y el decoder ONNX devuelve el texto japonés, permitiendo traducción o búsqueda posterior sin enviar imágenes a la nube.
- Traducción asistida sin conexión: integrado en una app nativa, el OCR extrae el texto japonés y un módulo de traducción local o remoto lo convierte al idioma del usuario, manteniendo la privacidad de las imágenes.
- Digitalización de colecciones personales: extraer texto de páginas escaneadas o fotografiadas para crear índices buscables de diálogos y títulos.
- Accesibilidad: convertir el texto de las viñetas en voz o en subtítulos para usuarios con discapacidad visual, ejecutando el pipeline localmente en el dispositivo.
- Herramientas de estudio de japonés: resaltar vocabulario o kanji detectados en manga para generar listas de repaso, aprovechando la salida de texto del OCR.
- Archivado y catalogación: procesar lotes de imágenes de manga para etiquetar contenido por texto detectado en un pipeline de gestión documental.
- Prototipado en iOS: servir como componente listo para Core ML/ONNX en pruebas de concepto de apps de lectura, al evitar la conversión manual de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB y el decoder está en fp16, por lo que la huella en memoria es reducida y apta para dispositivos móviles.
- GPU recomendadas: orientado a Apple Silicon (iPhone/iPad con Neural Engine para el encoder Core ML); no se especifican GPU de escritorio.
- Cabe en GPU de consumo: sí, por el tamaño reducido del artefacto, aunque el objetivo declarado es iOS.
- Opciones de despliegue: Core ML para el encoder en iOS/macOS; ONNX Runtime para el decoder; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo image-to-text de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meodemsao/manga-ocr-base-ios | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (Core ML + ONNX) |
| kha-white/manga-ocr-base | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base original) |
| onnx-community/manga-ocr-base-ONNX | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (exportación ONNX) |

La diferencia principal frente a los dos anteriores es el formato: este repositorio aporta el encoder en Core ML y un decoder ONNX con la corrección de `Cast` en fp16, orientado a iOS.

## Limitaciones y advertencias

- Los pesos no se han reentrenado: cualquier limitación del modelo base `kha-white/manga-ocr-base` se hereda íntegramente.
- Solo soporta japonés; no hay capacidades multilingües documentadas.
- Riesgo de alucinación y errores de OCR en imágenes de baja calidad, tipografías decorativas o texto vertical complejo, propio de los modelos de OCR generativos.
- No se documentan sesgos específicos, pero al estar entrenado sobre manga japonés puede reflejar sesgos del corpus original.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; conviene revisar también la licencia del modelo base.
- El decoder en fp16 puede introducir pequeñas diferencias numéricas frente al original en float32; no se han publicado evaluaciones de precisión tras la conversión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y mantenimiento no verificables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/meodemsao/manga-ocr-base-ios
- Modelo base: https://huggingface.co/kha-white/manga-ocr-base
- Exportación ONNX de referencia: https://huggingface.co/onnx-community/manga-ocr-base-ONNX
