# litert-community/WeVisOne-VL-4B

## Resumen

WeVisOne-VL-4B para LiteRT-LM es una conversión cuantizada del modelo visión-lenguaje tencent/WeVisOne-VL-4B, desarrollada por el equipo WeChat Vision de Tencent y empaquetada por la comunidad litert-community para el runtime LiteRT-LM de Google AI Edge. Resuelve tareas de percepción visual estructurada: detección de objetos, comprensión de expresiones referenciales (referring expression comprehension), conteo de objetos, point grounding y OCR, devolviendo las respuestas como texto estructurado con coordenadas codificadas en tokens numéricos del 0 al 1000 (milésimas del ancho y alto de la imagen).

La relevancia de esta conversión reside en que permite ejecutar un modelo de 4.000 millones de parámetros de forma completamente local en el GPU de un móvil o de un Mac, sin depender de la nube. Según la model card, el archivo int4 responde a una pregunta sobre una imagen de 512 × 512 con el primer token a los 4,86 s y genera a 15,2 tokens por segundo en el GPU de un Galaxy S26, con una precisión equivalente al modelo original en float32 sobre 21 preguntas de prueba.

El repositorio ofrece tres archivos precompilados con cuantizaciones distintas según el hardware objetivo (GPU de móvil/PC, GPU de Mac con LiteRT-LM 0.21.0 y CPU), cada uno con el encoder de visión, el adaptador de visión, el embedder de tokens y el decoder en un único paquete `.litertlm`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en Qwen3-VL (decoder de 36 capas, encoder de visión, adaptador de visión y embedder de tokens) |
| Parametros totales | 4.000 millones (4B, según el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (límite impuesto por el tipo `fast_vlm` de LiteRT-LM, para prompt y respuesta) |
| Tipos de cuantizacion | int4 (bloques de 32 valores con una escala por bloque) en decoder y capa de salida + int8 en embedder + float16 en encoder y adaptador de visión; int8 (una escala por canal de salida) en decoder, salida y embedder + float16 en visión; el archivo Mac reutiliza exactamente los pesos int4 con un grafo distinto para GPU |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); tres archivos: `WeVisOne-VL-4B_int4.litertlm` (3,51 GB), `WeVisOne-VL-4B_int4_mac_gpu_v0210.litertlm` (3,49 GB) y `WeVisOne-VL-4B_int8.litertlm` (5,36 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura visión-lenguaje común basada en Qwen3-VL: un encoder de visión procesa la imagen (redimensionada a 512 × 512), un adaptador proyecta las características visuales al espacio del modelo de lenguaje y un decoder transformer de 36 capas genera la respuesta en texto. Las coordenadas espaciales se representan como tokens `<0>` … `<1000>` correspondientes a milésimas del ancho y alto de la imagen. Esta conversión no incluye el decoder de píxeles de 9,6 M de parámetros del modelo original, por lo que no realiza segmentación ni matting.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La conversión fue realizada con litert-torch 0.10.0 y LiteRT-LM v0.19.1; el archivo int4 y el archivo Mac comparten pesos numerados bit a bit, difiriendo únicamente en el grafo del decoder y en el tipo numérico solicitado a la GPU. Los archivos incluyen el `tokenizer.json` del repositorio original.

## Capacidades

- Detección de objetos devolviendo cajas delimitadoras como tokens de coordenadas `<0>` … `<1000>`.
- Comprensión de expresiones referenciales (referring expression comprehension): localizar objetos descritos en lenguaje natural.
- Conteo de objetos en la imagen.
- Point grounding: señalar puntos concretos de la imagen.
- OCR: extracción de texto en imágenes (por ejemplo, lectura de carteles o etiquetas en formato de cajas).
- Procesamiento de una única imagen por consulta (tipo `fast_vlm` de LiteRT-LM).
- Generación de texto y respuesta a preguntas sobre la imagen en formato estructurado.
- No incluye segmentación ni matting (requieren el decoder de píxeles de 9,6 M del modelo original, ausente en estos archivos).

## Casos de uso

- Digitalización de documentos en móvil: el archivo int4 permite ejecutar OCR local en el GPU de un teléfono, extrayendo texto y coordenadas de facturas, tickets o etiquetas sin subir imágenes a la nube.
- Accesibilidad para personas con discapacidad visual: describir objetos y localizar su posición en la escena mediante point grounding y detección de cajas, ejecutándose íntegramente en el dispositivo.
- Control de inventario en retail: contar productos en estanterías o identificar existencias faltantes mediante consultas de conteo y detección de objetos, con el modelo en un dispositivo de borde.
- Automatización de tareas de robótica o AR: localizar objetos descritos en lenguaje natural (referring expression comprehension) para guiar a un manipulador o anclar anotaciones en la escena.
- Extracción de información de carteles y señalética: el OCR con formato de cajas permite leer indicaciones en imágenes (el ejemplo de la model card detecta el texto "EXIT 12" en una imagen dibujada).
- Verificación de fotografías en aplicaciones de campo: procesar imágenes de inspección localmente en un Mac o un móvil, prescindiendo de conectividad y manteniendo los datos en el dispositivo.
- Prototipado de aplicaciones on-device para Android: integrar LiteRT-LM con `litert_lm_advanced_main` compilado para `android_arm64` y usar el tipo `fast_vlm` para responder preguntas sobre una única imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta medidas de rendimiento y precisión del archivo int4:

| Metrica | Valor | Contexto |
|---|---|---|
| Tiempo al primer token | 4,86 s | Galaxy S26 GPU, imagen 512 × 512, LiteRT-LM v0.19.1 |
| Velocidad de generación | 15,2 tokens/s | Galaxy S26 GPU, LiteRT-LM v0.19.1 |
| Precisión vs. float32 | Igual en 21 preguntas (11 de imagen, 10 de texto) | Archivo int4 frente al modelo original |
| Aceleración del archivo Mac | 1,44× en escritura de respuestas y 1,18× en lectura de prompt de 1.024 tokens | Apple M5 Max, LiteRT-LM 0.21.0, solo texto, contexto 2.048 |
| OCR | Detecta "EXIT 12" en imagen de prueba | Apple M5 Max, archivo Mac, GPU |

## Requisitos de hardware

- VRAM/disco para inferencia: 3,51 GB (int4, GPU de móvil o PC), 3,49 GB (int4 Mac GPU, LiteRT-LM 0.21.0), 5,36 GB (int8 para CPU). El archivo int4 deja unos 2,9 GB de caché junto al modelo en Apple M5 Max.
- GPU recomendadas: GPU de Galaxy S26 (Snapdragon SM8850) y Pixel 9 Pro con LiteRT-LM 0.21.0 (probado sin medir velocidad); Apple M4 Max y M5 Max (Mac, probado); GPU de iPhone, Windows o Linux sin pruebas publicadas.
- Cabe en GPU de consumo: sí, en móviles de gama alta y Apple Silicon; no hay datos publicados sobre GPUs de escritorio consumer (RTX 4090, etc.).
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run`, librería Python `litert-lm==0.21.0` con Python 3.11 o superior, programa `litert_lm_advanced_main` en Android `android_arm64`). Otros runtimes como vLLM o llama.cpp no están documentados en la información disponible.
- Latencia y throughput: primer token a 4,86 s y 15,2 tokens/s en Galaxy S26 GPU; lectura de prompt de 1.024 tokens 1,18× más rápida en el archivo Mac frente al int4 en M5 Max.
- Aviso de compatibilidad: en Android con LiteRT-LM 0.18.0 o 0.18.1 los archivos int4 e int8 pueden fallar; LiteRT-LM 0.20.0 y 0.20.1 no reconocen el tipo numérico del archivo Mac.

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos alternativos en la información disponible. El único punto de referencia indicado es el modelo original `tencent/WeVisOne-VL-4B` en float32, que obtiene la misma puntuación en las 21 preguntas de prueba pero cuenta con el decoder de píxeles de 9,6 M que permite segmentación y matting, capacidades ausentes en esta conversión cuantizada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WeVisOne-VL-4B (LiteRT-LM, int4) | 4B | 2.048 tokens | Apache 2.0 | Hugging Face, LiteRT-LM |
| tencent/WeVisOne-VL-4B (original) | 4B | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El archivo int4 puede fallar en Android con LiteRT-LM 0.18.0 y 0.18.1; usar LiteRT-LM v0.19.1 o superior.
- El archivo Mac requiere LiteRT-LM 0.21.0 (0.20.0 y 0.20.1 no reconocen su tipo numérico).
- Solo el archivo Mac conserva las posiciones correctas en una conversación sin imagen más allá del token 271.
- El contexto está limitado a 2.048 tokens por el tipo `fast_vlm` de LiteRT-LM.
- Las imágenes deben reorientarse según la orientación EXIF y redimensionarse a 512 × 512 con filtro bicúbico y sin relleno ni recorte; otras técnicas de redimensionado no se han probado.
- No realiza segmentación ni matting: esas capacidades requieren el decoder de píxeles de 9,6 M del modelo original.
- El rendimiento en GPU de iPhone, Windows y Linux no está probado; solo hay mediciones en Galaxy S26 y Apple M4 Max/M5 Max.
- No hay datos publicados sobre sesgos, riesgo de alucinación o idiomas soportados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base tencent/WeVisOne-VL-4B.
- En producción, el tiempo al primer token (4,86 s) limita la interactividad en aplicaciones de baja latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/WeVisOne-VL-4B
- Modelo base: https://huggingface.co/tencent/WeVisOne-VL-4B
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Mediciones: https://huggingface.co/litert-community/WeVisOne-VL-4B/blob/main/MEASUREMENTS.md
