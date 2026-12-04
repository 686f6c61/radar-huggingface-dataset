# hironow/manga-ocr-base-ONNX

## Resumen

manga-ocr-base-ONNX es una exportación a formato ONNX del modelo kha-white/manga-ocr-base, un sistema de reconocimiento óptico de caracteres (OCR) especializado en texto japonés presente en páginas de manga. El modelo original fue desarrollado por kha-white y esta versión ONNX ha sido generada por el usuario hironow mediante un script de conversión reproducible a partir de los pesos PyTorch originales, verificando cada fichero mediante SHA-256 antes de su uso. Resuelve el problema del OCR en un dominio especialmente difícil: texto vertical y horizontal, furigana, texto superpuesto sobre imágenes, multitud de tipografías y escaneos de baja calidad.

La relevancia de esta variante radica en su empaquetado para inferencia sin dependencia de PyTorch: ofrece tres niveles de precisión (fp32, fp16 e int8 dinámico) con ficheros separados de encoder y decoder, lo que facilita el despliegue en entornos ligeros como ONNX Runtime, navegadores o dispositivos sin GPU. El repositorio ocupa 0,8 GB e incluye comprobaciones de integridad, verificaciones con `onnx.checker` y comparaciones numéricas frente al modelo original.

Arquitectónicamente se trata de un modelo vision-encoder-decoder de tipo transformer, con un vocabulario japonés de 24 KB en `vocab.txt` y un pipeline image-to-text. Está entrenado sobre el dataset manga109s y su licencia es Apache 2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (transformer), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16 (entradas y salidas en float32), int8 dinamico |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model.onnx` y variantes `_fp16` y `_quantized`) |
| Tamano del repositorio | 0,8 GB |
| Vocabulario | 24.072 bytes en `vocab.txt` |
| Tokens especiales | inicio id 2, fin id 3 |
| Dataset de entrenamiento | manga109s |
| Modelo base | kha-white/manga-ocr-base (revision `aa6573bd10b0d446cbf622e29c3e084914df9741`) |

## Arquitectura y entrenamiento

El modelo es un vision-encoder-decoder: un encoder procesa la imagen de la página o viñeta y un decoder autorregresivo genera la secuencia de tokens de texto japonés. La inferencia se realiza en dos pasos: primero se ejecuta el encoder sobre la imagen y después se invoca el decoder token a token pasando `input_ids` y `encoder_hidden_states`, comenzando con el token de inicio (id 2) y deteniéndose con el token de fin (id 3). Los ids se traducen a texto mediante `vocab.txt`.

Los pesos originales proceden de kha-white/manga-ocr-base, entrenado sobre el dataset manga109s. Esta exportación no reentrena el modelo: únicamente convierte los pesos PyTorch a ONNX con `optimum` (tarea `image-to-text`) y genera variantes fp16 e int8. La variante fp16 se obtiene con `convert_float_to_float16(keep_io_types=True)` de onnxconverter-common, ajustando después el atributo `to` en 12 nodos Cast del decoder para que `onnx.checker` y la creación de sesiones de ONNX Runtime funcionen correctamente. La variante int8 se genera con `quantize_dynamic` de onnxruntime usando pesos int8 con signo. El proceso se ejecutó con Python 3.14.5 sobre win32, transformers 4.57.6, onnx 1.21.0 y onnxruntime 1.24.4, entre otras versiones documentadas.

Las comprobaciones incluyen que todos los ficheros ONNX pasan `onnx.checker.check_model(full_check=True)`, que dos compilaciones en la misma máquina producen ficheros idénticos byte a byte, y una comparación frente a PyTorch sobre 16 imágenes sintéticas con decodificación voraz hasta 20 tokens: fp32 y fp16 coinciden en 16/16 imágenes, int8 en 15/16, con diferencias máximas absolutas de 4,86e-05 en la salida del encoder y 4,91e-05 en los logits del decoder.

## Capacidades

- OCR de texto japonés en imágenes, con soporte para texto vertical y horizontal.
- Reconocimiento de texto con furigana.
- Detección de texto superpuesto sobre ilustraciones o fondos complejos.
- Robustez frente a multitud de tipografías y a imágenes de baja calidad.
- Generación de texto (image-to-text) mediante decodificación autorregresiva.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de PyTorch.
- Tres niveles de precisión intercambiables (fp32, fp16, int8) para equilibrar exactitud y coste.
- No soporta tool calling, function calling, agentes, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalización y traducción de manga: el modelo extrae el texto japonés de cada viñeta y lo entrega a un pipeline de traducción automática, lo que permite generar ediciones multilingües de forma semiautomática.
- Creación de bases de datos de texto para investigación: permite indexar y buscar diálogos dentro de colecciones de manga escaneado, aprovechando su tolerancia a texto vertical y furigana.
- Lectura asistida para personas con dificultades visuales: integrado en una aplicación móvil, convierte el texto de una viñeta capturada con la cámara en texto seleccionable o en voz sintetizada.
- Moderación y análisis de contenido: extrae el texto de imágenes para aplicar filtros de contenido o clasificadores sobre los diálogos sin intervención manual.
- Procesamiento por lotes en servidores sin GPU: la variante int8 (encoder de 86,9 MB y decoder de 29,6 MB) permite ejecutar OCR sobre grandes volúmenes de imágenes en CPU con un consumo de memoria reducido.
- Despliegue en el navegador o en el borde: los ficheros ONNX pueden ejecutarse con ONNX Runtime Web o en dispositivos de baja potencia, habilitando OCR local sin enviar imágenes a la nube.
- Enriquecimiento de catálogos editoriales: extracción de metadatos textuales de portadas y páginas promocionales para alimentar sistemas de recomendación o búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta comprobaciones de equivalencia numérica frente al modelo PyTorch original sobre 16 imágenes sintéticas, no sobre conjuntos de evaluación de OCR:

| Variante | Coincidencia de tokens con PyTorch | Diferencia maxima absoluta |
|---|---|---|
| fp32 | 16/16 imagenes | 4,86e-05 (encoder), 4,91e-05 (decoder) |
| fp16 | 16/16 imagenes | no disponible |
| int8 | 15/16 imagenes | no disponible |

## Requisitos de hardware

- VRAM estimada: el modelo es pequeño y funciona en CPU; no se especifica VRAM concreta. El encoder fp32 ocupa 343 MB, el decoder fp32 117 MB, el encoder fp16 172 MB, el decoder fp16 59 MB, el encoder int8 87 MB y el decoder int8 30 MB.
- GPU recomendadas: no se documentan requisitos específicos; cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT) puede acelerar la inferencia. Para uso en CPU, un procesador moderno es suficiente.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño reducido de los ficheros (el total en fp32 ronda los 460 MB).
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, Web), integración con `optimum` y `optimum-onnx`, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| hironow/manga-ocr-base-ONNX | no disponible | no disponible | ja | Apache 2.0 | ONNX (fp32, fp16, int8) | Exportación verificada con SHA-256 y comparación numérica frente a PyTorch |
| kha-white/manga-ocr-base | no disponible | no disponible | ja | Apache 2.0 | PyTorch (safetensors/bin) | Modelo original del que deriva esta exportación |
| onnx-community/manga-ocr-base-ONNX | no disponible | no disponible | ja | Apache 2.0 | ONNX | Exportación alternativa; los ficheros fp32 e int8 son idénticos byte a byte, el fp16 difiere en 12 nodos Cast |

## Limitaciones y advertencias

- El modelo está especializado en japonés y en el dominio del manga; su rendimiento fuera de ese contexto (documentos administrativos, texto manuscrito, otros idiomas) no está garantizado.
- Es un modelo de OCR, no un modelo conversacional: no soporta tool calling, agentes ni razonamiento multi-paso.
- Puede producir errores de reconocimiento en tipografías muy estilizadas, texto deformado por perspectiva o imágenes con ruido extremo; la variante int8 mostró una discrepancia de token en 1 de 16 imágenes sintéticas frente a PyTorch.
- Las comprobaciones de equivalencia se realizaron sobre imágenes sintéticas, no sobre páginas reales de manga, por lo que la fidelidad en producción puede variar.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y del dataset manga109s si redistribuye derivados.
- El repositorio tiene un número muy bajo de descargas (19) y ningún "like", lo que indica poca validación por parte de la comunidad; conviene evaluar su comportamiento en el dominio concreto antes de adoptarlo en producción.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre un corpus japonés puede reflejar sesgos lingüísticos y culturales de dicho corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hironow/manga-ocr-base-ONNX
- Modelo base: https://huggingface.co/kha-white/manga-ocr-base
- Exportación ONNX alternativa de la comunidad: https://huggingface.co/onnx-community/manga-ocr-base-ONNX
- Espacio de conversión de referencia: https://huggingface.co/spaces/onnx-community/convert-to-onnx
- Dataset manga109s: https://huggingface.co/datasets/manga109s
