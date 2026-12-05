# litert-community/Unlimited-OCR

## Resumen

Unlimited-OCR es un modelo de visión-lenguaje especializado en el análisis y extracción de contenido de documentos, desarrollado originalmente por Baidu (publicado el 22 de junio de 2026). Esta ficha corresponde a la conversión a formato LiteRT-LM realizada por la comunidad `litert-community`, orientada a la inferencia en dispositivos de borde (móviles Android, Apple Silicon) sin necesidad de servidores. El modelo resuelve el problema del parseo estructurado de documentos: a partir de una imagen de página devuelve el contenido organizado en bloques con etiquetas de layout, coordenadas de caja y contenido (texto, tablas en HTML, fórmulas en LaTeX).

Técnicamente combina un codificador visual DeepEncoder (SAM ViT-B más CLIP-L con proyector, 401M parámetros) con un decodificador de texto de 12 capas basado en DeepSeek-V2 (2.9B parámetros, con mezcla de expertos en 11 de sus capas). El total ronda los 3.3B parámetros. La conversión a LiteRT-LM cuantiza el decodificador a int8 y el codificador visual a fp16, produciendo un único archivo de 3.80 GB.

Su relevancia actual radica en que demuestra OCR de documentos complejos (tablas, ecuaciones, recibos) ejecutándose íntegramente en un teléfono de gama alta: una página tarda 18-22 s en CPU en un Galaxy S26 y unos 4.4 s en un Mac con M4 Max con el decodificador en GPU. Es una alternativa práctica a pipelines OCR en la nube para aplicaciones con requisitos de privacidad o de funcionamiento offline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision encoder DeepEncoder (SAM ViT-B + CLIP-L + proyector) + decodificador de texto de 12 capas tipo DeepSeek-V2 con MoE y sliding-window attention |
| Parámetros totales | ~3.3B (401M vision encoder + 2.9B text decoder) |
| Parámetros activos | 6 expertos enrutados de 64 + 2 compartidos por token en las 11 capas MoE; la primera capa es densa |
| Longitud de contexto | 4.096 tokens (plantilla del archivo LiteRT-LM) |
| Tipos de cuantización | Decodificador int8 en capas lineales (tabla posicional en float, activaciones fp32 declaradas para GPU); embedding int8; vision encoder y proyector fp16 |
| Idiomas soportados | Multilingüe (sin lista cerrada en la información disponible) |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM, con secciones de pesos externos para decodificador y embedding) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de dos etapas. Un codificador visual DeepEncoder compuesto por SAM ViT-B y CLIP-L con un proyector transforma la imagen de página en tokens visuales; en esta conversión la entrada se estandariza a una vista única de 1.024 × 1.024 píxeles que produce 273 tokens de imagen. El decodificador de texto, de 12 capas, replica el esquema de DeepSeek-V2: primera capa densa seguida de 11 capas de mezcla de expertos con 64 expertos enrutados (6 activos por token) y 2 compartidos, más atención de ventana deslizante en la que cada token generado atiende al prompt completo y a los últimos 128 tokens generados.

La salida se estructura como bloques de layout: para cada bloque emite una etiqueta (`title`, `text`, `equation`, `table`, etc.), una caja delimitadora en escala 0-999 sobre la página original y el contenido del bloque, con tablas en HTML y fórmulas en LaTeX. El prompt es fijo (`document parsing.`) y no configurable por el usuario en esta conversión. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada.

## Capacidades

- Parseo de documentos con estructura de layout: etiqueta cada bloque (título, texto, ecuación, tabla) con coordenadas de caja.
- Reconocimiento de tablas, devueltas como HTML.
- Reconocimiento de fórmulas matemáticas, devueltas como LaTeX.
- Procesamiento de una página por petición, con soporte de documentos multipágina mediante peticiones secuenciales.
- Capacidad multilingüe declarada (sin detalle de idiomas concretos).
- Inferencia en dispositivo (on-device) en CPU o GPU mediante LiteRT-LM.
- No dispone de tool calling, function calling ni modo de razonamiento multi-paso en la información disponible.
- No soporta prompts arbitrarios: la plantilla del archivo fija la instrucción de parseo.

## Casos de uso

- Digitalización de documentos en el móvil sin conexión: la aplicación captura una página, la rellena a 1.024 × 1.024 con fondo gris y obtiene el texto estructurado localmente en 18-22 s en un Galaxy S26, sin enviar datos a ningún servidor.
- Extracción de tablas de facturas y albaranes: el modelo devuelve las tablas en HTML con sus cajas, lo que permite mapear filas y columnas a un esquema de datos estructurado en el propio dispositivo.
- Conversión de apuntes científicos y libros técnicos: las ecuaciones se devuelven en LaTeX, listas para insertarse en documentos o repositorios de investigación.
- Procesamiento de recibos y tickets en aplicaciones de finanzas personales: el parseo por bloques con coordenadas permite separar comercio, líneas de artículo y total sin depender de plantillas rígidas.
- Archivado documental con requisitos de privacidad: al ejecutarse en el dispositivo, el contenido no sale del terminal, lo que encaja en entornos sanitarios, legales o administrativos con datos sensibles.
- Accesibilidad: lectura en voz alta o reflow de documentos escaneados en tiempo real desde un teléfono, con el texto estructurado por bloques y su orden de layout.
- Digitalización por lotes en un Mac: con un M4 Max se procesan páginas a ~4.4 s con el decodificador en GPU, útil para preprocesar corpus documentales antes de indexarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento disponibles son medidas de latencia y pruebas de corrección cualitativas de la propia model card:

| Escenario | Backend | Latencia por página | Pruebas superadas (de 18) |
|---|---|---|---|
| Galaxy S26 | CPU | 18-22 s | 3 casi empates |
| Galaxy S26 | Decodificador GPU + vision CPU | 25-27 s | — |
| Pixel 11 Pro (caché escrita) | CPU | 28-31 s | — |
| Pixel 11 Pro (caché escrita) | GPU | 44 s | fallos en 5 de 18 |
| Mac M4 Max (caché escrita) | GPU decodificador + CPU visión | 4.4 s | — |
| Mac M4 Max (caché escrita) | GPU completa | 4.7 s | 15 de 18 |
| Mac M4 Max (caché escrita) | CPU | 6.6 s | 16 de 18 + documento de 3 páginas |
| Pixel 8a (8 GB) | CPU | 97 s (1.0 tok/s) | — |

## Requisitos de hardware

- Tamaño del archivo: 3.80 GB (`Unlimited-OCR_int8.litertlm`), más caché del runtime de 1.6 a 4.4 GB según backend y dispositivo en la primera petición.
- Móviles Android de gama alta (Galaxy S26, Pixel 11 Pro): funcionamiento viable, preferiblemente en CPU.
- Móviles de 8 GB (Pixel 8a): el decodificador en GPU agota la memoria disponible (0.29 GiB libres) y el arnés de pruebas detiene la ejecución; en CPU funciona pero a 1.0 tok/s.
- Apple Silicon: Mac con M4 Max probado; GPU (`--backend gpu`) o configuración mixta GPU/CPU.
- iPhone: no probado por los autores en la información disponible.
- Despliegue: exclusivamente mediante LiteRT-LM (probado con 0.19.2 y una página con 0.19.1); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Script de referencia: `ocr_unlimited.py`, con opciones `--backend`, `--vision-backend`, `--max-tokens`, `--cache-dir` y `--no-cache`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-OCR (esta conversión) | ~3.3B | 4.096 tokens | LiteRT-LM on-device | MIT | Hugging Face |
| baidu/Unlimited-OCR (original) | ~3.3B | no disponible | Pesos originales (framework no especificado) | no disponible en la información | Hugging Face |
| Alternativas OCR de propósito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Una página por petición: los documentos multipágina requieren peticiones secuenciales y no hay procesamiento por lotes nativo.
- Prompt fijo: la plantilla del archivo impone la instrucción `document parsing.`; no se puede personalizar la tarea.
- Redimensionado forzado: LiteRT-LM escala toda imagen a 1.024 × 1.024 sin preservar la relación de aspecto ni leer la orientación EXIF; sin el relleno gris del script, las páginas no cuadradas se deforman y los resultados no están validados en ese modo.
- Las coordenadas de las cajas se expresan en escala 0-999 sobre la página original previa al relleno, lo que exige gestionar la transformación en la aplicación.
- Respuesta limitada a 3.819 tokens por página (4.096 menos los 277 del prompt); páginas con contenido muy denso podrían truncarse.
- Fallos de corrección observados: 5 de 18 pruebas fallidas con GPU en móviles y 2-3 fallos o casi empates en CPU según dispositivo.
- Riesgo de alucinación en texto poco legible o imágenes de baja calidad; no se documentan evaluaciones de fidelidad.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Idiomas: la cobertura multilingüe está declarada pero no detallada; no se garantiza el rendimiento en todos los idiomas.
- Licencia MIT, que permite uso comercial, pero conviene verificar las condiciones del modelo base original de Baidu.
- El consumo de memoria en dispositivos de 8 GB puede impedir el uso del backend GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Unlimited-OCR
- Modelo base original: https://huggingface.co/baidu/Unlimited-OCR
- Script de inferencia: https://huggingface.co/litert-community/Unlimited-OCR/blob/main/ocr_unlimited.py
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
