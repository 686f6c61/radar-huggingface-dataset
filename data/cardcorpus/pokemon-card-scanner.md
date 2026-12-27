# cardcorpus/pokemon-card-scanner

## Resumen

CardCorpus Scanner es un sistema multimodal de visión por computador desarrollado por cardcorpus para identificar cartas coleccionables de Pokémon en fotografías, devolviendo la impresión exacta (conjunto y número) de la carta. El repositorio agrupa seis modelos especializados (detector QuadDet, matcher DINOv3, cabezas de orientación, lector de números CRNN, picker PE-Core y clasificador de idioma LCNet-050) junto con un índice de referencia de 312.652 huellas de 223.092 cartas distintas.

El sistema cubre 16 idiomas de impresión (inglés, japonés, chino simplificado y tradicional, coreano, tailandés, indonesio, francés, alemán, italiano, español, portugués, español latinoamericano, neerlandés, ruso y polaco) para cartas publicadas entre 1996 y 2026. Su relevancia radica en combinar detección de esquinas, recuperación de imágenes con embeddings DINOv3, lectura OCR de números de coleccionista y fusión con verificación SIFT/homografía, todo empaquetado como librería Python.

El repositorio ocupa 4,3 GB en Hugging Face, con pesos en safetensors float32 (float16 para el índice) y un modelo ONNX para clasificación de idioma. La librería `cardcorpus-scanner` incluye CLI y una interfaz web local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de visión por computador: QuadDet (MobileNetV4-small) + DINOv3 ViT-S/16 + PE-Core S/16 + CRNN + LCNet-050 |
| Parametros totales | Aproximadamente 47,4 M sumando todos los componentes (1,4 M detector + 21,8 M matcher + 0,1 M heads + 1,1 M number-reader + 23,8 M picker + 1,1 M corner-reader; LCNet-050 sin cifra explícita) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no texto) |
| Tipos de cuantizacion | No disponible; pesos en float32 safetensors e índice en float16, más un modelo ONNX |
| Idiomas soportados | 16 idiomas de impresión de cartas (inglés, japonés, chino simplificado/tradicional, coreano, tailandés, indonesio, francés, alemán, italiano, español, portugués, español latinoamericano, neerlandés, ruso, polaco) |
| Licencia | cardcorpus-scanner-mixed (licencia propietaria definida en LICENSE.md) |
| Formato de pesos | Safetensors (float32), ONNX y JSON para pipeline |

## Arquitectura y entrenamiento

El sistema es un pipeline modular de extracción de características de imagen y recuperación. QuadDet es un detector MobileNetV4-small (1,4 M parámetros) que predice centro, tamaño y cuatro esquinas de cada carta sobre una rejilla stride-4 a partir de fotos de lado mayor 1280. El matcher es un DINOv3 ViT-S/16 afinado (21,8 M) con un mapa lineal de 384 a 512 dimensiones que procesa la carta rectificada en 224×224. Las cabezas de orientación (0,1 M) determinan el giro correcto entre cuatro turnos. El lector de números es un CRNN con CTC sobre 40 caracteres a partir de tiras grises de 48×384; el picker usa PE-Core S/16 afinado (23,8 M) sobre la carta completa a 448×320; y el clasificador de idioma usa LCNet-050 afinado en ONNX sobre bandas apiladas de 448×336.

El entrenamiento se realizó con aumentación foto-realista (perspectiva, rotación, iluminación, color, desenfoque, brillo especular y compresión) usando tanto imágenes de catálogo como fotos reales. El detector se entrenó desde pesos ImageNet sobre escenas sintéticas y fotos con esquinas revisadas manualmente. El clasificador de idioma promedia tres ejecuciones de entrenamiento en un único modelo, y el lector de esquinas reutiliza la forma del lector de números para leer códigos de set y marcas de idioma. El proceso completo incluye verificación sin entrenamiento con SIFT y homografía, además de detección de sello de 1st Edition y holo inverso e-Card.

## Capacidades

- Detección de múltiples cartas en una misma fotografía (páginas de archivador, mesas o manos) mediante QuadDet.
- Rectificación y orientación automática de cada carta según su rotación en cuatro turnos.
- Reconocimiento exacto de la impresión de la carta: conjunto, número y dirección en el catálogo CardCorpus.
- Lectura OCR del número de coleccionista en 180 tiras alrededor de las posiciones típicas de impresión.
- Clasificación del idioma de impresión entre 12 clases (unifica los dos españoles y excluye neerlandés, ruso y polaco).
- Lectura de códigos de set y marcas de idioma en el pie de la carta.
- Detección de sello 1ª edición y de holo inverso e-Card mediante plantillas y periodicidad de las tiras.
- Recuperación de candidatas por imagen con un índice de 312.652 huellas.
- No soporta tool calling, agentes ni generación de texto; es un sistema de visión puro.

## Casos de uso

- Catalogación de colecciones personales: el sistema detecta cada carta en una foto de archivador y devuelve su impresión exacta en el catálogo, lo que permite inventariar una colección en pocos segundos sin introducir datos manualmente.
- Valoración y tasación de lotes: al identificar cada impresión, conjunto y edición, un servicio de tasación puede enlazar automáticamente el precio de mercado de la carta concreta, incluidas variantes de 1ª edición y holo inverso.
- Comercio electrónico de cartas: en un sistema de gestión de inventario, el escáner procesa fotos de producto para rellenar título, número y set, reduciendo errores humanos en publicaciones de lotes.
- Detección de fraude y autenticidad: la verificación por SIFT y homografía contra la imagen de referencia de cada impresión hermanada ayuda a detectar falsificaciones groseras o cartas manipuladas.
- Clasificación multilingüe de catálogos: el clasificador de idioma y el lector de esquinas permiten localizar la impresión por idioma cuando dos variantes comparten dibujo y número, útil para gestionar stock internacional.
- Reconocimiento en aplicaciones móviles: los modelos ligeros (detector de 1,4 M y head de orientación de 0,1 M) pueden ejecutarse en dispositivos locales, sirviendo de pie a una app que escanee cartas desde el móvil.
- Digitalización de archivos históricos: al cubrir cartas de 1996 a 2026 y 16 idiomas, permite construir bases de datos de colecciones de museos o archivos de jugadores sin transcripción manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el sistema es ligero a nivel de modelo (pocas decenas de millones de parámetros en total), pero el índice de 312.652 huellas ocupa varios cientos de MB en float16; se recomienda al menos 4-8 GB de VRAM o RAM para cargar el índice y ejecutar el pipeline completo.
- GPU recomendadas: cualquier GPU moderna con soporte PyTorch (RTX 3060 o superior); funciona también en CPU, aunque con mayor latencia por el número de tiras OCR (180 por carta).
- Cabe en GPU de consumo: sí, el conjunto de modelos cabe holgadamente en GPUs como RTX 3060, RTX 4060 o superiores; los pesos float32 suman menos de 200 MB y el índice en float16 se mueve en cientos de MB.
- Opciones de despliegue: la librería Python `cardcorpus-scanner` (con CLI y web local), PyTorch para los modelos safetensors y ONNX Runtime para el clasificador de idioma. No consta soporte nativo para vLLM, llama.cpp, Ollama ni TGI al no ser modelos de lenguaje.
- Latencia y throughput: no disponible. El proceso por carta incluye rectificación, recuperación de 20 vecinos, 180 tiras OCR y verificación SIFT, lo que sugiere latencias del orden de décimas a varios segundos por carta, pero el autor no publica cifras.

## Comparativa con modelos similares

| Aspecto | CardCorpus Scanner | Tesseract OCR + plantillas | DINOv2 base como extractor |
|---|---|---|---|
| Enfoque | Pipeline especializado para cartas Pokémon | OCR genérico con reglas | Extracción de características general |
| Impresión exacta | Sí, con índice de 312.652 huellas | No permite distinguir impresiones hermanadas | No sin índice propio |
| Idiomas de carta | 16 | Pocos idiomas con calidad | No aplica |
| Componentes | 6 modelos + índice | Motor único | Modelo único |
| Licencia | Propietaria (cardcorpus-scanner-mixed) | Apache 2.0 | MIT / Apache 2.0 |
| Disponibilidad | Hugging Face y GitHub | Amplia | Amplia |

No se dispone de datos comparativos de benchmarks publicados para esta categoría.

## Limitaciones y advertencias

- Licencia propietaria `cardcorpus-scanner-mixed`: revisar LICENSE.md antes de cualquier uso comercial o redistribución; las condiciones concretas no están resumidas en la información disponible.
- El clasificador de idioma cubre 12 clases y excluye neerlandés, ruso y polaco, por lo que cartas en esos idiomas pueden clasificarse erróneamente aunque el índice sí los contenga.
- Los dos españoles (peninsular y latinoamericano) se agrupan en una única clase, lo que impide distinguir impresiones españolas de latinoamericanas por idioma.
- Riesgo de error en cartas con arte muy compartido entre impresiones hermanadas (por ejemplo Base Set, Base Set 2 y Legendary Collection), donde la imagen no basta y depende de la verificación SIFT y del picker.
- El lector de números está diseñado en torno a 40 caracteres y 180 tiras; cartas con numeración atípica, daños o brillos intensos pueden degradar el OCR.
- El sistema es de visión y catálogo; no genera texto, no razona y no debe usarse para tareas fuera de la identificación de cartas.
- No hay datos públicos de precisión ni de benchmarks que permitan evaluar tasas de error en producción.
- El tamaño real del repositorio (4,3 GB en Hugging Face), frente a los 645 MB que menciona la model card, sugiere diferencias de versión o de contenido; verificar el tamaño real antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cardcorpus/pokemon-card-scanner
- Código del escáner: https://github.com/cardcorpus/pokemon-card-scanner
- Dataset CardCorpus: https://github.com/cardcorpus/pokemon-card-dataset
- Catálogo online: https://cardcorpus.com
- Ejemplo de conjunto: https://pokemon.cardcorpus.com/v1/sets/english/base-set.json
