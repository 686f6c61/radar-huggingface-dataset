# litert-community/Unlimited-OCR

## Resumen

Unlimited-OCR en formato LiteRT-LM es una conversión del modelo de parsing de documentos Unlimited-OCR de Baidu (publicado el 22 de junio de 2026) realizada por la comunidad litert-community para ejecutarse en dispositivos de borde mediante Google LiteRT-LM. El modelo original es un vision-language de 3,3B parámetros orientado a extraer la estructura y el contenido de páginas de documentos: bloques de texto con etiqueta, caja delimitadora y contenido, tablas en HTML y fórmulas en LaTeX.

Esta conversión empaqueta el modelo en un único archivo `.litertlm` de 3,8 GB con cuantización int8 en las capas lineales del decodificador, tabla de embeddings en int8, encoder de visión y proyector en fp16, y activaciones fp32. El objetivo es permitir OCR y parsing documental completamente en local en móviles Android (probado en Galaxy S26 y Pixel 11 Pro) y en Apple Silicon, sin depender de la nube. La relevancia actual radica en que demuestra que un modelo de parsing documental con decoder MoE puede ejecutarse en un smartphone con latencias de 18–22 s por página en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision encoder (DeepEncoder: SAM ViT-B + CLIP-L con proyector, 401M params) + decoder MoE DeepSeek-V2 de 12 capas (2,9B params; primera capa densa, 11 capas MoE con 64 expertos enrutados, 6 activos por token y 2 compartidos) con sliding-window attention |
| Parámetros totales | 3,3B (401M encoder + 2,9B decoder) |
| Parámetros activos | No disponible (MoE con 6 de 64 expertos enrutados + 2 compartidos; no se especifica el total activo) |
| Longitud de contexto | 4.096 tokens (prompt de 277 tokens por página; ventana de generación de 3.819 tokens) |
| Tipos de cuantización | int8 en capas lineales del decoder y tabla de embeddings; fp16 en encoder de visión y proyector; fp32 en tabla posicional y activaciones |
| Idiomas soportados | Multilingüe (no se detalla la lista) |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM, secciones de pesos externos LiteRT) |

## Arquitectura y entrenamiento

El modelo combina un encoder de visión DeepEncoder (SAM ViT-B junto con CLIP-L y un proyector, 401M parámetros) que procesa la imagen de la página como una vista de 1.024 × 1.024 convertida en 273 tokens de imagen, y un decoder de texto basado en DeepSeek-V2 de 12 capas y 2,9B parámetros. La primera capa del decoder es densa y las 11 restantes son capas de mezcla de expertos (MoE) con 64 expertos enrutados (6 activos por token) y 2 compartidos. Emplea sliding-window attention: cada token generado atiende al prompt completo y a los últimos 128 tokens generados.

El modelo escribe la página como una secuencia de bloques de layout, cada uno con una etiqueta (`title`, `text`, `equation`, `table`, etc.), una caja delimitadora en escala 0–999 y el contenido del bloque. En las pruebas de la comunidad, las tablas se emiten como HTML y las fórmulas como LaTeX. No se han publicado en la información disponible datos sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO.

## Capacidades

- Parsing de documentos completo: extracción de bloques de layout con etiqueta, caja delimitadora y contenido.
- Reconocimiento de tablas con salida HTML.
- Reconocimiento de fórmulas matemáticas con salida LaTeX.
- Lectura de una página por petición, con resolución fija de 1.024 × 1.024 (273 tokens de imagen).
- Soporte multilingüe (etiqueta `multilingual`; no se detalla la lista de idiomas).
- Ejecución en dispositivo (on-device) en CPU o GPU mediante LiteRT-LM.
- No soporta prompts de usuario arbitrarios: la plantilla del archivo fija la instrucción `document parsing.`.
- No dispone de tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de facturas y recibos en móvil: la app captura la página, la centra en un cuadrado gris de 1.024 × 1.024 y obtiene bloques etiquetados con sus cajas, suficiente para extraer importes y líneas de detalle sin servidor.
- Extracción de tablas a HTML en aplicaciones de finanzas o inventario: el modelo devuelve directamente HTML de la tabla, evitando post-procesado de OCR plano a estructura.
- Conversión de artículos científicos a texto estructurado con fórmulas en LaTeX: la etiqueta `equation` y la salida LaTeX permiten reconstruir el contenido matemático de la página.
- Procesado de documentos multi-página en escritorio Apple Silicon: encadenando peticiones página a página (3 en un documento de prueba), con ~4,4 s por página en M4 Max una vez generada la caché.
- Archivo documental offline en zonas sin conectividad: el modelo corre entero en el dispositivo, con 18–22 s por página en CPU de un Galaxy S26.
- Pipeline de etiquetado y anotación de documentos: las cajas en escala 0–999 y las etiquetas de layout sirven como datos de entrenamiento para detectores de layout o clasificadores de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible. Sí se reportan datos de corrección y latencia de pruebas propias de la conversión:

| Prueba | Resultado |
|---|---|
| Galaxy S26, CPU | 18–22 s por página (incluye creación del motor) |
| Galaxy S26, decoder en GPU y encoder en CPU | 25–27 s por página |
| Galaxy S26 y Pixel 11 Pro, GPU | 5 fallos de 18 pruebas de una página |
| Galaxy S26 y Pixel 11 Pro, CPU | 3 empates cercanos de 18 pruebas |
| Mac M4 Max, CPU | 16 de 18 pruebas de una página + documento de 3 páginas correctos |
| Mac M4 Max, GPU | 15 de 18 pruebas de una página + documento de 3 páginas correctos |
| Mac M4 Max, decoder GPU + encoder CPU (caché caliente) | 4,4 s por página |
| Mac M4 Max, ambos en GPU (caché caliente) | 4,7 s por página |
| Mac M4 Max, CPU (caché caliente) | 6,6 s por página |

## Requisitos de hardware

- Archivo único de 3,8 GB; en el primer uso se generan archivos de caché del runtime de 1,6 a 4,4 GB según backend y dispositivo.
- Móviles Android: recomendado CPU para todo el modelo (Galaxy S26: 18–22 s/página). En un Pixel 8a (8 GB de RAM) con decoder en GPU el dispositivo se quedó sin memoria y la prueba se detuvo.
- Apple Silicon: Mac con M4 Max probado; CPU y GPU válidos, ~4,4–6,6 s/página en caliente.
- iPhone: no probado todavía según la model card.
- No cabe cómodamente en GPU de consumo de gama media: 3,8 GB en int8 exige al menos ~4 GB de VRAM/RAM disponibles además del runtime y la caché.
- Despliegue: exclusivamente vía LiteRT-LM (probado con 0.19.2 y 0.19.1) usando el script `ocr_unlimited.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Decodificación greedy (top-p con k = 1 fijado por el runtime).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / despliegue | Licencia |
|---|---|---|---|---|
| litert-community/Unlimited-OCR (esta ficha) | 3,3B (401M encoder + 2,9B MoE decoder) | 4.096 tokens | `.litertlm`, LiteRT-LM en dispositivo | MIT |
| baidu/Unlimited-OCR (modelo base) | 3,3B | No disponible | Pesos originales (no disponible el formato) | No disponible |
| Otros modelos de OCR documental de ~3B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de disponibilidad de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Un solo prompt fijo (`document parsing.`): no se puede guiar ni adaptar la extracción con instrucciones.
- Resolución fija 1.024 × 1.024 sin preservación de aspecto: es obligatorio aplicar orientación EXIF y rellenar con gris (127, 127, 127) para evitar deformación; sin padding los resultados no están validados.
- Una página por petición, con conversación nueva en cada una; no hay procesado nativo de documentos multipágina más allá de iterar.
- Cajas delimitadoras en escala 0–999 referidas a la página original antes del padding.
- Fallos observados: la GPU en Android falló 5 de 18 pruebas de una página; el CPU tuvo 3 empates cercanos.
- Riesgo de alucinación no cuantificado en la información disponible; se recomienda validar en documentos críticos.
- Consumo de memoria alto para móviles de 8 GB: con GPU el proceso puede agotar memoria.
- El primer uso genera caché de 1,6–4,4 GB adicionales en disco; gestionar con `--cache-dir` o `--no-cache`.
- Licencia MIT, sin restricciones comerciales declaradas; el modelo base debería verificarse igualmente antes de producción.
- No probado en iPhone.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Unlimited-OCR
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Script de inferencia: https://huggingface.co/litert-community/Unlimited-OCR/blob/main/ocr_unlimited.py
