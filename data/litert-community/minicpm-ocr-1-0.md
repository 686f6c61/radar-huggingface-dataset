# litert-community/MiniCPM-OCR-1.0

## Resumen

MiniCPM-OCR-1.0 es un modelo de visión-lenguaje especializado en OCR y parsing de documentos, desarrollado por OpenBMB (publicado el 21 de octubre de 2026) y convertido a formato LiteRT-LM por la comunidad litert-community para su ejecución en dispositivos edge. Con 1,3B de parámetros, está entrenado sobre MiniCPM-V 4.6 y combina un codificador visual de 27 capas con un decodificador de texto híbrido de estilo Qwen3.5 (18 capas GatedDeltaNet y 6 capas de atención).

El modelo lee texto, tablas, fórmulas, sellos y gráficos, y extrae campos con nombre. Una imagen de 448×448 se convierte en 256 tokens de imagen; las imágenes mayores se dividen en una vista general más hasta 9 recortes. Su relevancia radica en que ofrece capacidades de OCR documental avanzado en un paquete de 1,55-2,00 GB ejecutable en móviles (Galaxy S26, Pixel 8a, Pixel 11 Pro) con latencias de 10-25 s por región y 25-75 s por página A4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: codificador visual de 27 capas + decodificador de texto híbrido (18 GatedDeltaNet + 6 capas de atención, estilo Qwen3.5) |
| Parametros totales | 1,3B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámico por canal (decodificador), int8 (tabla de embeddings y codificador visual en variante VL_int8vis), fp16 (codificador visual y adaptador en variante VL_int8), fp32 (activaciones GPU) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | .litertlm (LiteRT-LM); modelo base en Hugging Face de openbmb |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de visión-lenguaje con un codificador visual de 27 capas y un decodificador de texto híbrido que combina 18 capas GatedDeltaNet con 6 capas de atención estándar, un diseño de estilo Qwen3.5. Está entrenado sobre MiniCPM-V 4.6 como modelo base. Una imagen de 448×448 se tokeniza en 256 tokens de imagen; las páginas mayores se procesan mediante una vista general más hasta 9 recortes (máximo 10 imágenes), con el valor de contexto extra `slice_cols` indicando el número de columnas de la rejilla.

La conversión a LiteRT-LM la realizó litert-community mediante la herramienta hf-to-litertlm para LiteRT-LM 0.18.1, 0.19.0 y 0.20. Las variantes `gpu_composite_v0200` reexportan el decodificador con operaciones compuestas para GPU en LiteRT-LM 0.20. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Reconocimiento de texto (OCR) en imágenes y documentos.
- Parsing de documentos: extracción de estructura y campos con nombre.
- Reconocimiento de tablas.
- Reconocimiento de fórmulas matemáticas en LaTeX.
- Reconocimiento de sellos y gráficos.
- Visión-lenguaje (image-text-to-text).
- Procesamiento de páginas completas mediante división en vista general más hasta 9 recortes.
- Soporte multilingüe limitado a inglés y chino.
- Ejecución on-device en dispositivos edge (móviles Android, Mac).
- No se menciona soporte de tool calling, agentes ni modo de razonamiento en la información disponible.

## Casos de uso

- Digitalización de documentos en móvil: el modelo procesa páginas A4 completas en 25-26 s en un Galaxy S26 y 74-75 s en un Pixel 8a, lo que permite capturar y digitalizar documentos directamente en el dispositivo sin enviar datos a la nube.
- Extracción de campos de recibos y facturas: al leer campos con nombre de forma nativa, puede integrarse en aplicaciones de contabilidad móvil para extraer importes, fechas y emisores de recibos fotografiados.
- Reconocimiento de tablas en informes: el modelo identifica tablas y su estructura, útil para convertir informes financieros o científicos en datos estructurados.
- Conversión de fórmulas matemáticas a LaTeX: reconoce fórmulas y las devuelve en LaTeX (por ejemplo `\frac{n (n + 1) (2 n + 1)}{6}`), adecuado para digitalizar apuntes o libros técnicos.
- Verificación de sellos y documentos oficiales: la capacidad de reconocer sellos permite validar documentos administrativos en aplicaciones de gestión documental.
- Procesamiento offline en entornos sin conectividad: al ejecutarse en LiteRT-LM sobre CPU o GPU local, es apto para aplicaciones de campo, auditoría o entornos con requisitos de privacidad donde no se puede usar servicios en la nube.
- Digitalización de gráficos y diagramas: el modelo reconoce gráficos, útil para extraer información de figuras en publicaciones técnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye mediciones de latencia y memoria en dispositivos concretos:

| Dispositivo | Configuración | Región 448×448 | Página A4 | Memoria |
|---|---|---|---|---|
| Galaxy S26 | VL_int8vis, CPU | 10 s | 25-26 s | máx. 2,9 GB |
| Pixel 8a | VL_int8vis, CPU | 24-25 s | 74-75 s | máx. 2,9 GB |
| Pixel 8a | VL_int8, CPU | 32 s | 88 s (visión en GPU) | 2,0 GB (región, visión en GPU) |
| Mac | VL_int8vis, CPU | 12,9 s | 22,2 s | no disponible |
| Mac | VL_int8, CPU | 14,7 s | 20,0 s (visión en GPU) | no disponible |

En el Galaxy S26 el modelo leyó las diez regiones de prueba con respuesta conocida sin errores (archivo `VL_int8vis`, 2026-10-29).

## Requisitos de hardware

- VRAM/RAM estimada: entre 1,55 GB y 2,00 GB según la variante del archivo `.litertlm`; hasta 2,9 GB en uso máximo en móviles.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo está diseñado para ejecutarse en CPU o GPU de móviles (Galaxy S26, Pixel 8a, Pixel 11 Pro) y Mac. Las variantes `gpu_composite_v0200` requieren LiteRT-LM 0.20.
- Cabe en dispositivos consumer: sí, en móviles Android y Mac; no se mencionan requisitos para GPUs de escritorio (A100, H100, RTX 4090).
- Opciones de despliegue: LiteRT-LM (runtime principal, versiones 0.18.1, 0.19.0 y 0.20); la herramienta hf-to-litertlm para conversión; script `ocr_page.py` (Pillow + litert-lm) para preprocesado de páginas.
- Latencia y throughput: 10 s por región y 25-26 s por página A4 en Galaxy S26; 24-25 s y 74-75 s en Pixel 8a; 12,9-14,7 s por región y 20,0-22,2 s por página en Mac.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada. El modelo base es openbmb/MiniCPM-OCR-1.0, del que esta ficha es una conversión cuantizada a LiteRT-LM para ejecución on-device; no se han encontrado alternativas comparables documentadas en la información disponible.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se garantiza soporte de otros idiomas.
- El runtime redimensiona cada imagen a 448×448 sin mantener la relación de aspecto y sin orientación EXIF, por lo que el preprocesado debe hacerse manualmente (centrar en un cuadrado blanco o dividir páginas en rejilla).
- En la variante `VL_int8vis` el codificador visual debe mantenerse en CPU: en la GPU del Mac con directorio de caché devolvió `[Non-Text]`.
- Una fórmula de prueba devuelve espacios extra en el LaTeX (`\frac{n (n + 1) (2 n + 1)}{6}`); para obtener el espaciado exacto del modelo original se recomienda la variante `VL_int8` con codificador visual fp16.
- Las variantes `gpu_composite_v0200` requieren LiteRT-LM 0.20 y solo se han probado en un Pixel 11 Pro con build Android de LiteRT-LM v0.20.2.
- No se dispone de información sobre sesgos, riesgo de alucinación ni restricciones adicionales de licencia; la licencia Apache 2.0 permite uso comercial.
- El repositorio ocupa 10,7 GB en total, aunque los archivos individuales son de 1,55-2,00 GB.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/MiniCPM-OCR-1.0
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Script de preprocesado ocr_page.py: https://github.com/john-rocky/hf-to-litertlm/blob/main/minicpmocr_work/ocr_page.py
