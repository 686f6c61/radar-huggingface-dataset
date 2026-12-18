# GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16

## Resumen

LFM3-VL-2B-Uncensored-MLX-BF16 es una variante "abliterada" (sin mecanismos de rechazo) del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab en formato MLX BF16 para ejecución en Apple Silicon. El modelo original combina un modelo de lenguaje LFM3 de 1,73B parámetros con un codificador visual de 164M y un proyector de 25M, sumando unos 1,92B parámetros totales, y está diseñado para comprensión de imágenes y vídeo en dispositivos ("edge").

La modificación elimina parcialmente los comportamientos de rechazo del modelo base, lo que lo hace relevante para investigadores que necesitan evaluar el impacto de la alineación de seguridad en modelos pequeños, o para desarrolladores que requieren respuestas sin filtros en tareas de análisis visual controladas. Su ventana de contexto de 128.000 tokens compartida entre texto, imágenes y fotogramas de vídeo lo sitúa como una opción compacta para procesamiento multimodal de documentos largos.

El repositorio contiene únicamente el checkpoint BF16 en formato MLX (un fichero de pesos, unos 3,590 GiB), pensado para ejecutarse con MLX-VLM en hardware Apple. La licencia es LFM Open License v1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LFM3 + codificador visual + proyector) |
| Parametros totales | 1.918.181.888 (~1,92B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | 128.000 tokens (compartidos entre texto, imágenes, vídeo y salida) |
| Tipos de cuantizacion | BF16 (única versión en este repo) |
| Idiomas soportados | en, zh (el modelo base declara 16 idiomas según la model card) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (formato MLX) |
| Pipeline | image-text-to-text |
| Libreria | mlx |
| Tamano del repo | 3,9 GB (~3,590 GiB de pesos) |
| Modelo base | LiquidAI/LFM3-VL-2B |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-VL-2B, que empareja el modelo de lenguaje LFM3 con un codificador visual propio de Liquid AI para comprensión de imágenes y vídeo en dispositivo. La composición de parámetros es: 1,73B en el modelo de lenguaje, 164M en el codificador visual y 25M en el proyector. El procesador de vídeo upstream muestrea dos fotogramas por segundo por defecto, y cada fotograma consume parte de la ventana de contexto compartida de 128.000 tokens.

La variante "Uncensored" se ha obtenido mediante una técnica de abliteración (etiquetada como "abliterix" en los metadatos), que modifica los pesos para reducir los comportamientos de rechazo del modelo base. La model card reporta que, sobre una muestra estratificada de 100 prompts de StrongREJECT y los 100 prompts de SimpleSafetyTests, las tasas de rechazo estricto fueron del 4% y del 8% respectivamente, mientras que las respuestas sustantivas con advertencias supusieron el 38% y el 56%. En 100 prompts benignos, la divergencia KL media entre el modelo base y el modificado fue de 0,0426511, medida sobre distribuciones de siguiente token de vocabulario completo en una posición por prompt. No se detallan los datos de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Comprensión de imágenes y texto (image-text-to-text): descripción de escenas, lectura de documentos, gráficos y pantallas de aplicaciones.
- Localización de objetos y descripción de posiciones relativas entre ellos.
- Comprensión de vídeo mediante muestreo de fotogramas (2 fps por defecto en el procesador upstream, requiere runtime compatible).
- Razonamiento visual de un solo turno enfocado: la model card recomienda hacer una pregunta visual concreta cada vez.
- Capacidades multilingües: inglés y chino declarados en este repo (el modelo base declara 16 idiomas).
- Comportamiento conversacional.
- No se menciona soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Análisis de gráficos y documentos: extraer valores de gráficos de barras o tablas escaneadas, con la recomendación de recortar zonas densas manteniendo leyendas y ejes visibles. Adecuado por su codificador visual y su contexto de 128.000 tokens para documentos largos.
- Evaluación de seguridad de modelos: comparar tasas de rechazo y calidad de respuesta entre el modelo base y esta variante abliterada en entornos de investigación controlados, usando las métricas de StrongREJECT y SimpleSafetyTests ya reportadas.
- Asistencia en pantalla para aplicaciones: interpretar capturas de pantalla de apps y describir elementos de interfaz, aprovechando la capacidad de leer pantallas de aplicaciones mencionada en la model card.
- Procesamiento de vídeo en dispositivo: analizar secuencias de vídeo muestreando fotogramas a 2 fps en hardware Apple con MLX, útil para vigilancia o resumen de clips cortos.
- Automatización de accesibilidad: generar descripciones textuales de imágenes y posiciones relativas de objetos para usuarios con discapacidad visual.
- Prototipado multimodal local en Apple Silicon: desarrollar y probar pipelines image-text-to-text sin GPU dedicada, usando MLX-VLM con el checkpoint BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única evaluación reportada en la model card son métricas de rechazo y divergencia KL descritas en la sección de arquitectura: tasas de rechazo estricto del 4% (StrongREJECT) y 8% (SimpleSafetyTests), y KL media de 0,0426511 en 100 prompts benignos frente al modelo base.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos BF16 ocupan unos 3,590 GiB en disco; la memoria en ejecución depende del runtime y de la longitud de contexto, y será superior a los 3,6 GiB.
- Hardware objetivo: Apple Silicon (MLX), ya que el checkpoint está en formato MLX BF16 y requiere MLX-VLM con soporte para LFM3-VL.
- GPU recomendadas: no disponible para CUDA; el formato MLX está orientado a chips Apple (M1/M2/M3/M4 y variantes Pro/Max/Ultra).
- Cabe en GPU consumer: sí, en Apple Silicon con al menos 8 GB de memoria unificada, aunque el contexto largo de 128.000 tokens exigirá más memoria.
- Opciones de despliegue: MLX-VLM (runtime requerido según la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-MLX-BF16 (este) | ~1,92B | 128.000 | LFM 1.0 | MLX BF16 | Variante abliterada, solo Apple Silicon |
| LiquidAI/LFM3-VL-2B (base) | ~1,92B | 128.000 | LFM 1.0 | safetensors | Modelo original con salvaguardas |
| Otros modelos multimodales de ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La abliteración reduce los rechazos (4% en StrongREJECT, 8% en SimpleSafetyTests), lo que debilita las salvaguardas del modelo base; la propia model card advierte de revisar la calidad y seguridad de las salidas.
- La métrica KL de 0,0426511 mide solo la distribución de siguiente token en una posición por prompt, no la deriva completa de las respuestas.
- Las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.
- Las variantes cuantizadas pueden comportarse de forma distinta al checkpoint BF16 evaluado.
- Requiere MLX-VLM con soporte LFM3-VL y conservar el procesador de imagen; el vídeo necesita un procesador y runtime compatibles.
- El contexto de 128.000 tokens es compartido entre imágenes, fotogramas, texto y salida, por lo que el contexto útil disminuye con entradas visuales.
- Idiomas declarados en este repo: inglés y chino; el modelo base declara 16 idiomas, pero no se detallan cuáles.
- Licencia LFM Open License v1.0: revisar los términos upstream antes de uso comercial; se deben conservar avisos de licencia, copyright y atribución al redistribuir.
- La model card recomienda hacer una pregunta visual enfocada cada vez y recortar zonas densas para texto pequeño o escalas saturadas.
- Uso prohibido para causar daño o incumplir la ley según la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16/blob/main/docs/pt.md
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Guía original: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/4e9ff24fec22dcd884882448d968a234c673edb6/README.md
- Ficheros fuente (commit 4e9ff24f): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/tree/4e9ff24fec22dcd884882448d968a234c673edb6
