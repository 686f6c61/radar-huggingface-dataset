# litert-community/MiniCPM-OCR-1.0

## Resumen

MiniCPM-OCR-1.0 es un modelo de visión-lenguaje de 1.3B parámetros especializado en OCR y parsing de documentos, desarrollado por OpenBMB y publicado el 21 de octubre de 2026. El repositorio analizado, `litert-community/MiniCPM-OCR-1.0`, es una conversión comunitaria del modelo original a formato LiteRT-LM (`.litertlm`) para su despliegue en dispositivos edge mediante el runtime LiteRT-LM de Google.

El modelo está construido sobre MiniCPM-V 4.6 e incorpora un encoder de visión de 27 capas junto a un decodificador de texto híbrido de estilo Qwen3.5, formado por 18 capas GatedDeltaNet y 6 capas de atención. Es capaz de leer texto, tablas, fórmulas, sellos y gráficos, además de extraer campos con nombre. Cada imagen de 448×448 se convierte en 256 tokens de imagen, y las imágenes mayores se dividen en una vista general más hasta 9 recortes.

Su relevancia radica en que ofrece capacidades de OCR de documentos en un paquete de 1.59–2.00 GB ejecutable íntegramente en CPU de móviles (Galaxy S26, Pixel 8a), con tiempos de 10 s por región y 25–26 s por página A4 en el Galaxy S26, lo que habilita casos de uso de digitalización documental sin conexión y sin nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida visión-lenguaje: encoder de visión de 27 capas + decodificador de texto híbrido Qwen3.5 (18 capas GatedDeltaNet + 6 capas de atención) |
| Parámetros totales | 1.3B |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 dinámico por canal en decodificador de texto (proyecciones decay/gate de GatedDeltaNet en float), tabla de embeddings int8, encoder de visión fp16 o int8 dinámico, adaptador de visión fp16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo base `openbmb/MiniCPM-OCR-1.0` se entrenó sobre MiniCPM-V 4.6. Su arquitectura combina un encoder de visión de 27 capas con un decodificador de texto híbrido de estilo Qwen3.5 que alterna 18 capas GatedDeltaNet (atención lineal con estado recurrente) y 6 capas de atención estándar. Esta combinación reduce el coste computacional en secuencias largas, algo crítico para el procesamiento de documentos con múltiples regiones de imagen.

El pipeline de visión convierte una imagen de 448×448 en 256 tokens de imagen. Para páginas completas, el procesador del modelo genera una vista general con relleno hasta un cuadrado blanco más hasta 9 recortes (máximo 10 imágenes en total), cada uno redimensionado a 448×448, y se envían en un único mensaje de usuario con el valor de contexto extra `slice_cols` fijado al número de columnas de la rejilla. El chat template marca estas imágenes como recortes, que es el layout con el que se entrenó el modelo.

La conversión a LiteRT-LM fue realizada con la herramienta `hf-to-litertlm` para LiteRT-LM 0.18.1 y 0.19.0. Se ofrecen tres variantes: `VL_int8` (decodificador int8 con activaciones fp32 declaradas para GPU, encoder de visión fp16, 2.00 GB), `VL_int8vis` (encoder de visión int8, 1.59 GB) y `VL_int8_gpu_composite_v0200` (decodificador reexportado con operaciones composite para GPU en LiteRT-LM 0.20, 1.95 GB). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de texto (OCR) en imágenes, con soporte para regiones individuales y páginas completas mediante segmentación en recortes.
- Reconocimiento de tablas y extracción de su estructura.
- Reconocimiento de fórmulas matemáticas con salida en LaTeX.
- Detección y lectura de sellos y gráficos.
- Extracción de campos con nombre (por ejemplo, `store_name`, `date`, `total` en recibos) con salida en JSON.
- Procesamiento de imágenes en dos modos: región (una línea, párrafo, tabla, fórmula o recibo centrado en un cuadrado blanco de 448×448) y página (vista general más hasta 9 recortes).
- Soporte multilingüe limitado a inglés y chino.
- Ejecución en dispositivo (on-device) mediante LiteRT-LM, con backend CPU o GPU.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de recibos y tickets en móvil: el modelo extrae campos con nombre (`store_name`, `date`, `total`) y devuelve JSON estructurado; con 1.59 GB y 10 s por región en el Galaxy S26, es viable procesar tickets sin conexión en el propio dispositivo.
- Parsing de tablas en documentos empresariales: con el prompt `Table Recognition:` el modelo reconstruye la estructura de tablas, útil para extraer datos de facturas, informes financieros o inventarios escaneados.
- Reconocimiento de fórmulas matemáticas en apuntes y libros: el modelo devuelve LaTeX (por ejemplo, `\frac{n (n + 1) (2 n + 1)}{6}`), lo que permite digitalizar material académico y alimentar editores de ecuaciones o sistemas de evaluación automática.
- Procesamiento de páginas A4 completas en movilidad: mediante la segmentación en vista general más hasta 9 recortes, se procesa una página A4 en 25–26 s en el Galaxy S26 y 74–75 s en el Pixel 8a, adecuado para escanear documentos en campo sin infraestructura de servidor.
- Extracción de campos en formularios y contratos: la capacidad de extracción con nombre y salida JSON permite poblar bases de datos o sistemas de gestión documental a partir de formularios escaneados.
- Digitalización de documentos con sellos y gráficos: el modelo lee sellos y gráficos además de texto, lo que cubre documentos administrativos y certificados que combinan texto con elementos visuales.
- Integración en aplicaciones Android mediante LiteRT-LM: el runtime de Google permite incrustar el modelo en apps nativas con backend CPU o GPU, habilitando funciones de OCR local sin enviar imágenes a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de rendimiento en dispositivo:

| Dispositivo | Configuración | Región 448×448 | Página A4 |
|---|---|---|---|
| Galaxy S26 | `VL_int8vis`, CPU | 10 s | 25–26 s |
| Galaxy S26 | siguiente configuración más rápida | 11 s | 34 s |
| Pixel 8a | `VL_int8vis`, CPU | 24–25 s | 74–75 s |
| Pixel 8a | `VL_int8`, CPU | 32 s | 88 s |
| Mac | `VL_int8vis`, CPU (región) | 12.9 s | — |
| Mac | `VL_int8`, CPU (región) | 14.7 s | — |
| Mac | `VL_int8`, encoder de visión en GPU (página) | — | 20.0 s |
| Mac | `VL_int8vis`, CPU (página) | — | 22.2 s |

En el Galaxy S26, el modelo leyó las diez regiones de prueba con respuesta conocida sin errores con el archivo `VL_int8vis` (fecha 2026-10-29). En el Pixel 8a, la configuración de menor memoria es `VL_int8` con el encoder de visión en GPU (2.0 GB por región frente a 2.3 GB, a 36 s en lugar de 24–25 s).

## Requisitos de hardware

- VRAM/RAM estimada: entre 1.59 GB (`VL_int8vis`) y 2.00 GB (`VL_int8`) en disco; en ejecución, hasta 2.9 GB en el Galaxy S26 y 2.0–2.3 GB por región en el Pixel 8a.
- GPU recomendadas: no se especifican GPU de escritorio; el modelo está orientado a CPU y GPU integradas de móviles. Se ha probado en GPU de Mac M4 Max (con LiteRT-LM 0.20.1), en CPU x86 con LiteRT-LM 0.20.1 y en GPU de Pixel 11 Pro con build Android de LiteRT-LM v0.20.2.
- Cabe en GPU de consumo: sí, en el sentido de que se ejecuta en GPU integradas de móviles y en GPU de Mac M4 Max; no se reportan pruebas en RTX 4090, A100 o H100.
- Opciones de despliegue: LiteRT-LM (runtime de Google para edge), con backend CPU o GPU (`--backend gpu`, `--vision-backend gpu`) y directorio de caché (`--cache`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10 s por región y 25–26 s por página A4 en Galaxy S26; 24–25 s y 74–75 s en Pixel 8a; 12.9–14.7 s por región en Mac. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoría.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM-OCR-1.0 (LiteRT-LM) | 1.3B | No disponible | Apache 2.0 | Hugging Face (litert-community) |
| openbmb/MiniCPM-OCR-1.0 | 1.3B | No disponible | Apache 2.0 | Hugging Face (openbmb) |
| Alternativas de OCR visión-lenguaje | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta soporte para castellano ni otros idiomas.
- El runtime redimensiona cada imagen a 448×448 sin mantener la relación de aspecto y sin aplicar la orientación EXIF, por lo que las imágenes deben prepararse manualmente (región centrada en cuadrado blanco o página segmentada en vista general más recortes).
- Una fórmula de prueba devuelve espacios extra en el LaTeX (`\frac{n (n + 1) (2 n + 1)}{6}`), aunque el LaTeX es equivalente; para obtener el espaciado exacto del modelo original debe preferirse `VL_int8` frente a `VL_int8vis`.
- En el encoder de visión de `VL_int8vis` ejecutado en GPU de Mac con directorio de caché, el modelo respondió `[Non-Text]`; se recomienda mantener el encoder de visión de `VL_int8vis` en CPU.
- El archivo `VL_int8_gpu_composite_v0200` requiere LiteRT-LM 0.20; en el Pixel 11 Pro el encoder de visión se ejecutó en CPU.
- No se documentan sesgos conocidos, tasas de alucinación ni límites de longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero la conversión es comunitaria y no está avalada formalmente por OpenBMB.
- El modelo está orientado a OCR y parsing documental; no se documentan capacidades generales de razonamiento, código o matemáticas fuera del reconocimiento de fórmulas.

## Enlaces

- Repositorio LiteRT-LM: https://huggingface.co/litert-community/MiniCPM-OCR-1.0
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Script de ejemplo ocr_page.py: https://github.com/john-rocky/hf-to-litertlm/blob/main/minicpmocr_work/ocr_page.py
