# litert-community/Unlimited-OCR-2

## Resumen

Unlimited-OCR-2 es un modelo de vision-lenguaje especializado en análisis de documentos (OCR estructurado) desarrollado originalmente por Baidu el 27 de octubre de 2026 y redistribuido por la comunidad litert-community en formato LiteRT-LM para ejecución en dispositivo (on-device) y edge. El modelo convierte una imagen de página en una representación estructurada por bloques de maquetación: cada bloque lleva una etiqueta (`title`, `text`, `table`, `equation`, etc.), una caja delimitadora y su contenido, con tablas en HTML y fórmulas en LaTeX.

La arquitectura combina un codificador visual DeepEncoder (SAM ViT-B + CLIP-L con proyector, 401M de parámetros) y un decodificador de texto DeepSeek-V2 de 12 capas y 2,9B de parámetros con mezcla de expertos (MoE) y atención block-sparse DASH. En total suma unos 3,3B de parámetros. Esta conversión a LiteRT-LM ofrece dos ficheros cuantizados en int8 (3,79 GB y 3,81 GB) que permiten ejecutar OCR de documentos en iPhone, Mac con Apple Silicon, Android con Snapdragon y CPU x86-64.

Es relevante porque lleva un modelo de parsing documental de calidad de servidor a hardware de consumo y móvil con licencia MIT, sin dependencia de la nube, y porque incluye dos variantes de decodificador que optimizan el coste computacional del MoE (6 de 64 expertos enrutados frente a los 64 completos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder DeepEncoder (SAM ViT-B + CLIP-L con proyector) + decodificador de texto DeepSeek-V2 con MoE y atención block-sparse DASH |
| Parametros totales | 3,3B (401M encoder + 2,9B decoder) |
| Parametros activos | 6 de 64 expertos enrutados por token (más 2 expertos compartidos) en las 11 capas MoE |
| Longitud de contexto | No disponible explícitamente; la conversión LiteRT-LM procesa una página por petición como una vista de 1.024 × 1.024 (273 tokens de imagen) |
| Tipos de cuantizacion | int8 (decodificador y embeddings), fp16 (encoder visual y proyector), fp32 (activaciones GPU y proyecciones router DASH) |
| Idiomas soportados | Multilingüe |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base también en safetensors en `baidu/Unlimited-OCR-2` |

## Arquitectura y entrenamiento

El modelo sigue un esquema estándar de vision-language para parsing documental: un codificador visual que transforma la imagen de la página en tokens de imagen y un decodificador de texto autorregresivo que genera la salida estructurada. El encoder DeepEncoder agrupa un SAM ViT-B y un CLIP-L con un proyector, sumando 401M de parámetros. El decodificador es un DeepSeek-V2 adaptado de 12 capas y 2,9B de parámetros: la primera capa es densa y las 11 restantes son capas MoE con 64 expertos enrutados (6 seleccionados por token) y 2 expertos compartidos. La atención utiliza DASH, una atención block-sparse en la que un router elige para cada consulta 12 bloques de 32 posiciones.

Las dos distribuciones LiteRT-LM difieren en cómo tratan el MoE: el fichero `Unlimited-OCR-2_int8_litert-lm-0.20.1.litertlm` implementa la operación `moe` de LiteRT para calcular solo los 6 expertos enrutados, mientras que `Unlimited-OCR-2_int8.litertlm` calcula los 64 expertos. Ambos parten del mismo checkpoint, con pesos int8 en las capas lineales del decodificador, tabla de embeddings int8, y encoder y proyector en fp16. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, composición del dataset ni procesos de RLHF o DPO.

## Capacidades

- OCR de documentos con preservación de la estructura de maquetación: devuelve bloques con etiqueta, caja delimitadora y contenido.
- Reconocimiento de tablas con salida en HTML.
- Reconocimiento de fórmulas matemáticas con salida en LaTeX.
- Parsing de documentos multilingüe.
- Modelo vision-language (image-text-to-text) de extremo a extremo.
- Ejecución en dispositivo (on-device/edge) con LiteRT-LM, tanto en CPU como en GPU.
- Procesamiento de una página por petición en el formato LiteRT-LM.
- No se indica en la información disponible soporte de tool calling, function calling, agentes ni modos de razonamiento extendido.

## Casos de uso

- Digitalización de documentos en móvil: el modelo puede ejecutarse en iPhone (GPU Metal o CPU) y Android (CPU) para convertir fotos de páginas en texto estructurado sin enviar datos a la nube, con tiempos de 6,59 s a 19–31 s por página según dispositivo.
- Extracción de tablas para pipelines de datos: la salida en HTML permite volcar directamente tablas financieras, informes o censos a bases de datos o hojas de cálculo sin postprocesado de OCR lineal.
- Conversión de artículos científicos a LaTeX: el reconocimiento de ecuaciones en LaTeX sirve para reconstruir papers en formato editable y alimentar repositorios de conocimiento.
- Análisis de facturas y recibos en aplicaciones macOS: con la variante para GPU Metal en Mac Apple Silicon, que alcanza 98–99 tok/s, se pueden procesar lotes de documentos locales de forma interactiva.
- Archivado offline de documentación legal o histórica: la licencia MIT y la ejecución local permiten desplegar OCR sobre CPU x86-64 en entornos sin conectividad, por ejemplo archivos municipales o notariales.
- Indexación y búsqueda documental en servidores: el modelo puede actuar como paso de ingesta que separa título, párrafos, tablas y fórmulas con etiquetas de bloque útiles para construir índices de recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos medidos en la model card son de rendimiento de ejecución: en iPhone 18 Pro, el fichero con MoE optimizado leyó una página en 6,59 s frente a 12,45 s del fichero completo (mediana de peticiones en caliente, LiteRT-LM 0.20.1, 2026-12-16); en Mac M4 Max, el fichero completo decodificó a 98–99 tok/s en GPU frente a 55–56 tok/s en CPU y superó 18 de 19 tests en GPU frente a 17 en CPU; en Snapdragon Galaxy S26, 19–25 s por página en CPU frente a 25–31 s con el decodificador en GPU.

## Requisitos de hardware

- VRAM/RAM estimada de inferencia: los ficheros ocupan 3,79 GB (variante optimizada) y 3,81 GB (variante completa), lo que marca el mínimo de memoria de trabajo; en pruebas en Galaxy S26 con decodificador y encoder en GPU la memoria disponible cayó a 0,82 GiB y el proceso se detuvo.
- GPU recomendadas: GPU de iPhone 18 Pro (Metal), Mac M4 Max, GPU de Android Snapdragon Galaxy S26 (con cuidado por memoria).
- CPU: Snapdragon Galaxy S26, CPU de iPhone 18 Pro, y CPU x86-64 (Linux, con LiteRT-LM 0.20.0 o superior).
- Cabe en hardware de consumo: sí, en iPhone, Mac Apple Silicon y smartphones Android de gama alta; no se ha probado en teléfonos Android de 8 GB.
- Opciones de despliegue: LiteRT-LM 0.20.1 para la variante optimizada; LiteRT-LM 0.20.0 o anterior para la variante completa; script `ocr_unlimited.py` del repositorio `john-rocky/hf-to-litertlm` con backend `--backend gpu` o CPU.
- Latencia y throughput: 6,59 s/página (optimizado) y 12,45 s (completo) en iPhone 18 Pro; 19–25 s/página en CPU de Galaxy S26; 98–99 tok/s (GPU) y 55–56 tok/s (CPU) en Mac M4 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-OCR-2 (litert-community, LiteRT-LM) | 3,3B (401M encoder + 2,9B decoder) | una página (1.024 × 1.024, 273 tokens de imagen) | 6,59–31 s por página según dispositivo; 98–99 tok/s en Mac GPU | MIT | Hugging Face, formato `.litertlm` |
| baidu/Unlimited-OCR-2 (original) | 3,3B | multipágina en una petición | no disponible | MIT | Hugging Face, formato original |
| OCRs basados en transformers convencionales (p. ej. TrOCR, Donut) | ~0,2–1B | una página | no disponible en esta información | variable | no disponible |

No se dispone en la información proporcionada de resultados de benchmarks que permitan comparar Unlimited-OCR-2 con modelos como GOT-OCR2.0, Nougat o PaddleOCR, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Riesgo de alucinación en tablas y fórmulas: la variante con encoder en CPU y decodificador en GPU en Galaxy S26 falló en reconocer una foto de recibo y una página de ecuaciones densas; en iPhone, GPU falló el recibo y CPU falló una foto de formulario.
- La variante optimizada (`litert-lm-0.20.1`) no funciona en versiones anteriores de LiteRT-LM: en 0.19.0 la operación `moe` estaba sin implementar.
- En Galaxy S26 con decodificador y encoder en GPU, la memoria disponible se redujo a 0,82 GiB; con el decodificador en GPU y encoder en CPU, la variante optimizada se quedó sin memoria.
- No se ha validado en teléfonos Android de 8 GB.
- La conversión LiteRT-LM limita a una página por petición, mientras que el modelo original admite varias páginas en una sola petición.
- El modelo es multilingüe según la model card, pero no se detallan los idiomas concretos ni sus coberturas.
- La licencia MIT permite uso comercial y modificaciones, pero conviene verificar la licencia del modelo base Baidu para redistribución.
- No se han publicado evaluaciones de sesgos, robustez frente a documentos degradados ni métricas de exactitud (CER/WER) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Unlimited-OCR-2
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Fichero variante 0.20.1: https://huggingface.co/litert-community/Unlimited-OCR-2/blob/main/Unlimited-OCR-2_int8_litert-lm-0.20.1.litertlm
- Fichero variante completa: https://huggingface.co/litert-community/Unlimited-OCR-2/blob/main/Unlimited-OCR-2_int8.litertlm
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Script de inferencia: https://github.com/john-rocky/hf-to-litertlm/blob/main/unlimitedocr2_work/ocr_unlimited.py
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
