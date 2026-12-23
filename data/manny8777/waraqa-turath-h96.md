# manny8777/waraqa-turath-h96

## Resumen

`waraqa-turath-h96` es un modelo OCR neuronal de tipo CTC para lectura de lineas de texto arabe, desarrollado por Al-Jami' (`hadith.dev`) bajo el usuario `manny8777`. Está especializado en patrimonio islámico clásico (*Turath*), colecciones de hadices, textos de fiqh y libros impresos con vocalización densa (*tashkeel* completo), desde ediciones litográficas de Bulaq de 1893 hasta ediciones críticas modernas.

El modelo parte de la arquitectura `ieasybooks-org/waraqa` (Apache-2.0) y se escala mediante `Net2WiderNet` con preservación de identidad: la altura de linea pasa de 64 a 96 píxeles, `d_model` de 384 a 512 y el número de capas de 6 a 10, resultando en 33,1 millones de parámetros. El repositorio pesa 0,3 GB e incluye exportaciones ONNX en FP16 y FP32, así como pesos en safetensors.

Su relevancia radica en que es un lector puramente visual (sin LLM generativo), lo que elimina la alucinación y las correcciones automáticas de grafías impresas raras, y mantiene compatibilidad directa con el paquete `waraqa` sin cambios de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal CTC para reconocimiento de lineas de texto (image-to-text); derivada de `ieasybooks-org/waraqa` con escalado `Net2WiderNet` |
| Parametros totales | 33,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo OCR); `max_width=3072`, altura de linea `H=96` |
| Tipos de cuantizacion | FP16 (ONNX, 67,2 MB) y FP32 (ONNX 133,2 MB y safetensors 132,3 MB); no se documentan cuantizaciones int8/int4 |
| Idiomas soportados | arabe (`ar`), con foco en arabe clásico vocalizado |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP16 y FP32) y safetensors (FP32) |
| Libreria / runtime | `onnx`, compatible con `pip install waraqa` (Python y Rust) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un lector CTC puramente visual de lineas de texto, sin componente generativo. Se obtuvo por escalado `Net2WiderNet` desde el modelo base `ieasybooks-org/waraqa`, ampliando altura de entrada (`H: 64 → 96`), anchura del modelo (`d_model: 384 → 512`) y profundidad (`layers: 6 → 10`), hasta 33,1 M de parámetros. El runtime lee automáticamente `line_height=96` y `max_width=3072` desde los metadatos ONNX.

El entrenamiento se realizó sobre 107.157 lineas de patrimonio de múltiples épocas, sin fugas (*leak-free*), con un 18 % de aumento de intrusión de descendentes de la linea superior y cinco tipografías Naskh clásicas: Amiri/Bulaq, Traditional Arabic/Halabi Monotype, Arabic Typesetting, Scheherazade New y Noto Naskh Arabic. No se documenta el uso de RLHF, DPO ni datos sintéticos adicionales. El repositorio incluye además un modelo de lenguaje de caracteres de orden visual de 6-gramas (`turath_char_lm6.pkl.gz`, 7,83 MB) aplicado únicamente a caracteres inciertos (`mean_conf < 0.96` o `min_conf < 0.78`, `beam_alpha=0.09`).

## Capacidades

- Reconocimiento óptico de caracteres (OCR) de lineas de texto en arabe clásico, incluyendo vocalización completa (*tashkeel*).
- Lectura de impresos litográficos históricos (Bulaq 1893, otomano 1911, comentarios multi-fuente de 1930) y ediciones críticas modernas.
- Preservación literal de grafías impresas raras y símbolos de transmisión de hadices (*al-Rumuz al-Hadithiyyah*: `ثنا`, `نا`, `أنا`, `أبنا`, `ح`) sin autocorrección.
- Inmunidad a la intrusión de descendentes de la linea superior (*descender bite*).
- Integración en pipelines de página completa (análisis de página, conversión y lectura de lineas) mediante el paquete `waraqa`.
- Compatibilidad directa con los runtimes Python y Rust de `waraqa` sin cambios de código.
- No dispone de tool calling, razonamiento multi-paso, visión general, audio ni modo de pensamiento: es un lector OCR especializado.

## Casos de uso

- Digitalización de colecciones de hadices: el modelo lee lineas de ediciones clásicas con vocalización densa y símbolos de transmisión, manteniendo fidelidad literal al texto impreso, lo que es crítico para la verificabilidad de las cadenas de transmisión (*isnad*).
- Procesamiento de libros históricos litográficos: con el limpiador de escaneos en escala de grises y el posprocesador de orden de lectura para diseños enmarcados del repositorio, permite convertir páginas de Bulaq y ediciones otomanas en texto estructurado.
- Creación de corpus académicos de fiqh: al no alucinar ni autocorregir, resulta adecuado para generar transcripciones de referencia en proyectos de humanidades digitales que requieren fidelidad al original.
- Integración en pipelines de OCR de página completa: el modelo se inserta como lector de lineas dentro del flujo `waraqa.book` (análisis, conversión y lectura), sustituyendo únicamente el lector sin reescribir el código.
- Digitalización de ediciones críticas modernas: la ventana de 3072 píxeles de anchura permite procesar lineas largas de libros con aparato crítico y notas al margen.
- Extracción de texto para motores de búsqueda especializados: la baja tasa de error en letras base (0,60 % CER base) facilita la indexación y recuperación de pasajes en corpus islámicos.
- Auditoría de impresiones con vocalización intensa: con un 32,1 % de harakat impresos, el modelo mantiene 0,57 % CER base, útil para validar transcripciones existentes.

## Benchmarks y rendimiento

Resultados sobre 88 páginas ciegas verificadas por humanos (0 % pseudo-GT, 0 % solapamiento con entrenamiento):

| Modelo | Tamano | Runtime | Strict CER (65p, con tashkeel) | Base CER (65p) | Seemorg Full-Tashkeel 20 (Base / Strict) | Gold-24 Hadith 1-Dot | Velocidad (RTX 4080S) |
|---|---:|---|---:|---:|---:|---:|---:|
| `waraqa-turath-h96` (+LM6 +FramedLayout) | 67,2 MB | ONNX | 4,05 % | 0,60 % | 0,57 % / 4,54 % | 23/24 (95,8 %) | no disponible en el extracto |
| `Waraqa v1` (stock) | no disponible | no disponible | 7,81 % | 4,62 % | 7,64 % / 10,37 % | no disponible | no disponible |
| `Nuqta-4B` | no disponible | no disponible | 9,08 % | 1,93 % | no disponible | no disponible | no disponible |

Datos adicionales citados en la model card: 12/12 en la prueba de letterpress de *Sahih Muslim* de 1955; reducción de 7,7× en error de letras base y ~2× en error estricto con tashkeel frente a `Waraqa v1`; 13,4× menos errores base en impresos con vocalización intensa; `Nuqta-4B` es 85× más grande y 29× más lento según el autor. La columna de velocidad del modelo propio queda truncada en el extracto disponible.

## Requisitos de hardware

- VRAM estimada: el modelo FP16 ocupa 67,2 MB de pesos; la inferencia en CPU es viable y en GPU el consumo es mínimo (no se documenta cifra exacta de VRAM).
- GPU recomendadas: el autor reporta mediciones de velocidad en una RTX 4080S; al ser un modelo de 33,1 M de parámetros, cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Despliegue: runtime ONNX mediante `pip install waraqa` (Python y Rust), con soporte de CPU o CUDA; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo OCR CTC).
- Latencia y throughput: no disponibles en el extracto; el autor menciona que `Nuqta-4B` es 29× más lento, pero no se incluye la cifra absoluta de `waraqa-turath-h96`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (Strict / Base CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `waraqa-turath-h96` | 33,1 M | `H=96`, `max_width=3072` | 4,05 % / 0,60 % | Apache-2.0 | Hugging Face + GitHub |
| `ieasybooks-org/waraqa` (v1) | no disponible | `H=64` | 7,81 % / 4,62 % | Apache-2.0 | Hugging Face |
| `Nuqta-4B` | ~4 B (85× mayor) | no disponible | 9,08 % / 1,93 % | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo exclusivamente de arabe; no soporta otros idiomas ni traducción.
- No es un LLM: no realiza razonamiento, tool calling ni generación libre; su salida es transcripción literal.
- Aunque el autor reporta 0 % de alucinación por ser CTC puro, los errores de reconocimiento en caracteres poco frecuentes o escaneos degradados siguen siendo posibles.
- El modelo de lenguaje de 6-gramas es opcional y solo debe aplicarse a caracteres inciertos; su uso indiscriminado puede alterar grafías impresas raras.
- Para escaneos vintage enmarcados se recomienda el limpiador en escala de grises del repositorio; el autor advierte explícitamente contra la binarización agresiva (Otsu/Sauvola de 1 bit).
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `ieasybooks-org/waraqa` también es Apache-2.0; conviene verificar las condiciones del repositorio GitHub para los scripts auxiliares.
- No se documentan sesgos demográficos ni de contenido; el riesgo principal es la precisión en tipografías o calidades de escaneo no cubiertas por el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manny8777/waraqa-turath-h96
- Repositorio GitHub (código, posprocesador de layout, limpiador de escaneos, trainer): https://github.com/Manny8777/waraqa-turath-h96
- Modelo base: https://huggingface.co/ieasybooks-org/waraqa
- Sitio del autor: https://hadith.dev
- Imagen antes/despues (lectura de lineas): https://raw.githubusercontent.com/Manny8777/waraqa-turath-h96/main/assets/01_before_after_ocr_lines.png
- Imagen antes/despues (layout enmarcado Bulaq 1893): https://raw.githubusercontent.com/Manny8777/waraqa-turath-h96/main/assets/02_before_after_bulaq_framed_layout.png
