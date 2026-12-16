# GCSA-AiLab/LFM3-VL-2B-Uncensored-INT8

## Resumen

LFM3-VL-2B-Uncensored-INT8 es una cuantización en INT8 (formato compressed-tensors) de un derivado "uncensored" del modelo multimodal LiquidAI/LFM3-VL-2B, publicado por GCSA-AiLab. El modelo base combina el modelo de lenguaje LFM3 de Liquid AI con un codificador visual propio para comprensión de imagen y vídeo en dispositivo (edge). El derivado elimina parte de los mecanismos de rechazo del modelo original mediante la técnica de abliteration (etiqueta `abliterix`), manteniendo la arquitectura multimodal del original.

El modelo procesa entradas de texto, imagen o vídeo y genera texto, con una ventana de contexto compartida de 128.000 tokens entre imágenes, fotogramas de vídeo, texto y salida generada. El total de parámetros del modelo base ronda los 1,92B (1,73B de lenguaje, 164M de codificador visual y 25M de proyector). Es relevante para despliegues en hardware limitado que necesiten comprensión visual sin las restricciones de contenido del modelo original, aunque con las advertencias de licencia y seguridad que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL (modelo de lenguaje LFM3 + codificador visual + proyector) |
| Parametros totales | ~1,92B en el modelo base (1,73B lenguaje + 164M vision + 25M proyector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens compartidos entre imagen, vídeo, texto y salida |
| Tipos de cuantizacion | INT8 (compressed-tensors); el modelo base está en BF16 |
| Idiomas soportados | en, zh (el modelo original declara 16 idiomas; esta ficha solo confirma en y zh) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors (compressed-tensors, INT8) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3-VL de Liquid AI: un modelo de lenguaje LFM3 de 1,73B parámetros acoplado a un codificador visual de 164M y un proyector de 25M. El pipeline es `image-text-to-text` y admite vídeo mediante un procesador compatible que, por defecto, muestrea dos fotogramas por segundo, consumiendo cada fotograma parte de la ventana de contexto. La versión publicada por GCSA-AiLab aplica cuantización INT8 con `compressed-tensors` sobre un derivado sometido a abliteration (etiqueta `abliterix`), lo que reduce el tamaño del repositorio a unos 2,6 GB (2,446 GiB de ficheros del modelo).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card del derivado documenta una evaluación de rechazos sobre el modelo fuente en BF16: tasas de rechazo estrictas del 4% en 100 prompts StrongREJECT y del 8% en 100 prompts SimpleSafetyTests, con respuestas sustantivas con advertencias del 38% y 56% respectivamente. También reporta una divergencia KL media de 0,0426511 entre modelo base y modificado sobre 100 prompts benignos, medida en una única posición por prompt, por lo que no captura diferencias a lo largo de respuestas completas.

## Capacidades

- Generación de texto a partir de entradas de texto, imagen o vídeo.
- Comprensión de documentos, gráficos y pantallas de aplicaciones.
- Localización de objetos y descripción de posiciones relativas en imágenes.
- Comprensión de vídeo mediante muestreo de fotogramas (2 fps por defecto en el procesador original).
- Conversación multiturno con contexto compartido de 128.000 tokens.
- Capacidades multilingües limitadas al menos a inglés y chino en esta ficha (el original declara 16 idiomas).
- Modo "uncensored": reducción de rechazos respecto al modelo base, con respuestas sustantivas acompañadas de advertencias en parte de los casos.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Análisis de gráficos y documentos en dispositivos edge: el modelo puede leer gráficos de barras o tablas y extraer valores concretos; su ventana de 128.000 tokens permite incluir varias imágenes y texto de contexto en una misma consulta.
- Descripción y localización de objetos en imágenes para aplicaciones de accesibilidad: el modelo señala objetos y sus posiciones relativas, útil para asistentes que describan escenas a usuarios con discapacidad visual.
- Comprensión de capturas de pantalla de aplicaciones: permite extraer información de interfaces, útil en automatización de tareas de soporte o en herramientas de QA visual.
- Análisis de vídeo de baja frecuencia: con el muestreo de 2 fps del procesador original, sirve para resumir eventos en grabaciones de vigilancia o tutoriales, siempre que el runtime soporte el procesador de vídeo.
- Asistencia conversacional multimodal en local: al caber en hardware de consumo con cuantización INT8, puede desplegarse como chatbot que acepte imágenes en entornos sin conexión.
- Investigación sobre alineación y seguridad: el derivado permite estudiar el efecto de la abliteration sobre tasas de rechazo y divergencia KL, con métricas publicadas sobre el modelo fuente en BF16.
- Extracción de información de formularios y recibos: el modelo puede responder preguntas focalizadas sobre documentos escaneados, recomendándose recortar las zonas de letra pequeña manteniendo leyendas y ejes visibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de rechazo (4% en StrongREJECT, 8% en SimpleSafetyTests) y divergencia KL media de 0,0426511 frente al modelo base, medidas sobre el modelo fuente en BF16 y no sobre esta cuantización INT8.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa unos 2,6 GB (2,446 GiB de ficheros del modelo); el consumo real de memoria depende del runtime y de la longitud de contexto, y no se proporciona una cifra exacta.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: el tamaño de pesos en INT8 (unos 2,4 GiB) sugiere que puede cargarse en GPUs de consumo con al menos 4-6 GB de VRAM libres, pero no se confirma en la documentación.
- Opciones de despliegue: se requiere un runtime que soporte `lfm3_vl` y cuantización INT8 con `compressed-tensors`; la carga se realiza con `transformers` (librería declarada) y el comando `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-INT8 (este) | ~1,92B (base) | 128.000 tokens | lfm1.0 | Hugging Face, INT8 compressed-tensors |
| LiquidAI/LFM3-VL-2B (original) | ~1,92B | 128.000 tokens | lfm1.0 | Hugging Face, BF16 |
| Otros modelos multimodales de ~2B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este derivado y el modelo original más allá de las métricas de rechazo y divergencia KL citadas.

## Limitaciones y advertencias

- La licencia lfm1.0 (other) puede imponer restricciones al uso comercial; debe revisarse el fichero LICENSE antes de desplegar en producción.
- El modelo es un derivado "uncensored": la reducción de rechazos implica mayor probabilidad de generar contenido que el modelo original bloquearía, con los riesgos legales y de seguridad asociados.
- Las métricas de rechazo publicadas corresponden al modelo fuente en BF16, no a esta cuantización INT8; el comportamiento puede diferir.
- La divergencia KL reportada (0,0426511) se mide en una sola posición por prompt y no captura diferencias en respuestas completas.
- Riesgo de alucinación inherente a modelos de ~2B parámetros, especialmente en lectura de letra pequeña o escalas densas en gráficos.
- La ventana de 128.000 tokens es compartida entre imágenes, fotogramas de vídeo, texto y salida; el contexto útil se reduce con entradas visuales.
- El soporte de vídeo requiere un procesador y runtime compatibles; no todos los runtimes lo implementan.
- Idiomas confirmados en esta ficha: inglés y chino; el original declara 16 idiomas, pero no se detallan.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- Se recomienda formular una pregunta visual focalizada cada vez y recortar zonas relevantes para letra pequeña.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT8
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración oficial del base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Repositorio de archivo del derivado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT8/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT8/blob/main/docs/en.md
