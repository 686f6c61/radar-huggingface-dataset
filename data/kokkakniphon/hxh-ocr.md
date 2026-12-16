# KokkakNiphon/hxh-ocr

## Resumen

hxh-ocr es una familia de modelos ligeros de OCR desarrollada por KokkakNiphon para reconocer el alfabeto de Hunter × Hunter (ハンター文字), la escritura inventada del manga y anime homónimos, que funciona como cifrado uno a uno de kana japoneses. El repositorio agrupa cinco conjuntos de modelos: cada uno incluye un detector de líneas de texto y dos lectores CTC (líneas horizontales y columnas verticales), más dos carpetas con lectores reducidos para Nintendo DSi. Todos los modelos usan una columna vertebral MobileNetV4-small preentrenada en ImageNet desde timm, restringida a convoluciones y ReLU, y se entrenaron exclusivamente con imágenes sintéticas.

La relevancia del proyecto radica en su enfoque de despliegue extremo: los pesos se distribuyen en ONNX con cuantización int8 obtenida mediante quantization-aware training, con tamaños de 0,34-0,37 MB por componente, lo que permite ejecutar el pipeline completo en navegador (WebAssembly) y en objetivos de clase microcontrolador (ESP-DL). El modelo base de detección DBNet-lite tiene 350k parámetros y 1,57 G MACs a 640×640, mientras que los lectores tienen 323k parámetros y 154 M MACs por línea a 48×768. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4-small (timm) restringida a convoluciones y ReLU; detector DBNet-lite; lectores CTC |
| Parametros totales | Detector: 350k; lector: 323k (conjunto v4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | int8 (quantization-aware training), ONNX |
| Idiomas soportados | ja (alfabeto Hunter × Hunter, cifrado de kana) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

Cada modelo parte de una columna vertebral MobileNetV4-small preentrenada en ImageNet desde timm (variantes `mobilenetv4_conv_small.e2400_r224_in1k` y `mobilenetv4_conv_small_050.e3000_r224_in1k`), con el stem sumado a un único canal de entrada y restringida a convoluciones y ReLU para facilitar el despliegue en hardware limitado. El detector es un DBNet-lite de 640×640 con 350k parámetros y 1,57 G MACs; los lectores CTC procesan líneas de 48×768 con 323k parámetros y 154 M MACs por línea. El conjunto `tiny` reutiliza la arquitectura del detector `det_v2` afinada con páginas de estilo fotográfico y lectores de la arquitectura v4 reentrenados.

Todo el entrenamiento se realizó únicamente sobre imágenes generadas sintéticamente, publicadas en los datasets `KokkakNiphon/hxh-ocr-lines` y `KokkakNiphon/hxh-ocr-pages`. La cuantización int8 se aplica mediante quantization-aware training, lo que permite tamaños de 0,34-0,37 MB por componente y ejecución en WebAssembly y ESP-DL. Las clases de los lectores son hiragana (las aplicaciones muestran la lectura en katakana); katakana y kana pequeños se emiten como kana de tamaño completo porque los glifos no permiten distinguirlos. Los lectores más nuevos leen además dígitos y `! ? : / . -` en línea, y los lectores v7 leen la cruz `×` que separa palabras en los títulos de episodios del anime.

## Capacidades

- Detección de líneas de texto en páginas mediante DBNet-lite (salida de cuadriláteros, métrica quad IoU).
- Reconocimiento de líneas horizontales y columnas verticales mediante CTC.
- Reconocimiento del alfabeto Hunter × Hunter como cifrado de kana japoneses (clases hiragana).
- Lectura de dígitos y signos `! ? : / . -` en línea en los lectores más nuevos.
- Lectura de la cruz `×` separadora de palabras en los lectores v7 y en `dsi_v2`.
- Ejecución en navegador vía WebAssembly sin subida de datos (demo online).
- Ejecución en Nintendo DSi (`dsi_v1`, `dsi_v2`) y objetivos de clase microcontrolador (ESP-DL).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del japonés.

## Casos de uso

- Traducción de material impreso de Hunter × Hunter: el pipeline detector + lector convierte páginas escaneadas del manga o guías en texto kana legible, aprovechando la correspondencia uno a uno con el japonés.
- Digitalización de títulos de episodios del anime: los lectores v7 reconocen la cruz `×` que separa palabras en títulos como "A×ト×B", permitiendo indexar y buscar episodios automáticamente.
- Demo interactiva en navegador: los archivos int8 se ejecutan en WebAssembly sin subir imágenes al servidor, adecuado para herramientas públicas de consulta del alfabeto.
- Aplicación en Nintendo DSi: los lectores `dsi_v1` y `dsi_v2` (32×512) permiten OCR en tiempo real en hardware de 2009, útil para proyectos de preservación y homebrew.
- Despliegue en microcontroladores: con 0,34-0,37 MB por componente y soporte ESP-DL, el pipeline cabe en objetivos de clase ESP32-S3 para lectores portátiles de bajo consumo.
- Generación de datasets sintéticos y aumento de datos: los modelos y los datasets `hxh-ocr-lines` y `hxh-ocr-pages` sirven para entrenar o validar otros sistemas de OCR sobre escrituras inventadas.
- Investigación en OCR de baja potencia: la combinación de MobileNetV4-small, DBNet-lite y CTC con QAT int8 es un caso de estudio reproducible para pipelines de visión en dispositivos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Tarea | Conjunto | Dataset de evaluacion | Metrica | Valor |
|---|---|---|---|---|
| Page reading, Accurate set (base_v7, int8, browser pipeline) | v5 | pages_v5 validation [900:1000] | line F1 (%), quad IoU >= 0.5 | 83,56 |
| Page reading, Fast set (tiny_v7, int8, browser pipeline) | v5 | pages_v5 validation [900:1000] | line F1 (%), quad IoU >= 0.5 | 76,75 |
| Page reading, Accurate set (base_v7, int8, browser pipeline) | v3o | pages_v3o validation [900:1000] | line F1 (%), quad IoU >= 0.5 | 91,74 |
| Line recognition, horizontal (int8 qat_fam_base_h48) | synth_v4 | synth_v4 validation, 512 lineas reservadas | CER (%) | 1,11 |
| Line recognition with the cross, horizontal (int8 qat_v7bs_base_h48) | v7_cross | v7_cross validation (2.185 de 7.018 lineas con cruces) | CER (%) | 8,30 |
| Line recognition, horizontal (int8 qat_dsi_v1, 32 x 512) | v6_digits | v6_digits validation | CER (%) | 13,35 |
| Line recognition with the cross, horizontal (int8 qat_dsi_v2h, 32 x 512) | v7_cross | v7_cross validation | CER (%) | 13,27 |
| Line recognition, horizontal (int8 qat_v4_mnv4s_h48) | synth_v4 | synth_v4 validation, 512 lineas reservadas | CER (%) | 0,84 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB por componente en int8 (0,34-0,37 MB de pesos por modelo); el pipeline completo cabe en unos pocos MB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU, navegador (WebAssembly) y microcontroladores (ESP-DL).
- Cabe en cualquier GPU de consumo e integrada; el detector a 640×640 y los lectores a 48×768 son el principal coste computacional (1,57 G MACs y 154 M MACs por línea, respectivamente).
- Opciones de despliegue: ONNX Runtime, WebAssembly en navegador, ESP-DL para ESP32-S3, aplicación para Nintendo DSi; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hxh-ocr | OCR (DBNet-lite + CTC, MobileNetV4-small) | 350k detector + 323k lector | No aplica | CER 0,84-13,35 %; F1 76,75-91,74 % | Apache 2.0 | ONNX int8, demo web, DSi |
| Tesseract | OCR clásico | No disponible | No aplica | No disponible | Apache 2.0 | Multiplataforma |
| EasyOCR | OCR basado en deep learning | No disponible | No aplica | No disponible | Apache 2.0 | PyTorch/ONNX |
| PaddleOCR | OCR basado en deep learning | No disponible | No aplica | No disponible | Apache 2.0 | Paddle/ONNX |

Los modelos comparables no están especializados en el alfabeto Hunter × Hunter ni en despliegue en microcontroladores; no se dispone de datos de benchmarks comparativos directos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo reconoce el alfabeto Hunter × Hunter como cifrado de kana; no es un OCR general para japonés estándar ni para otros idiomas.
- Katakana y kana pequeños se emiten como kana de tamaño completo porque los glifos no permiten distinguirlos.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- El entrenamiento se realizó únicamente con imágenes sintéticas; el rendimiento en material real puede degradarse respecto a las métricas reportadas.
- Los lectores para DSi (32×512) presentan CER notablemente superior (13,27-13,35 %) frente a los lectores de mayor resolución (0,84-1,11 %).
- La lectura de la cruz `×` reduce la precisión en el conjunto v7_cross (CER 8,30 % frente a 1,11 % sin cruces).
- Licencia Apache 2.0: permite uso comercial con atribución, pero no se documentan garantías de precisión para producción.
- No dispone de capacidades de razonamiento, tool calling ni agentes; es exclusivamente un modelo de visión para OCR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KokkakNiphon/hxh-ocr
- Demo en navegador: https://hxh-ocr.kokkakniphon.workers.dev
- Código, entrenamiento y cuaderno de laboratorio: https://github.com/KokkakNiphon/hxh-ocr
- Blog explicativo: https://hxh-ocr.kokkakniphon.workers.dev/blog/
- Deep dive de investigación: https://hxh-ocr.kokkakniphon.workers.dev/blog/deep-dive
- Dataset de líneas: https://huggingface.co/datasets/KokkakNiphon/hxh-ocr-lines
- Dataset de páginas: https://huggingface.co/datasets/KokkakNiphon/hxh-ocr-pages
